#!/usr/bin/env python3
"""Deploy the IELTS practice platform to a Linux server.

The script intentionally reads all credentials from environment variables.
It backs up the existing remote deployment before replacing code files.
"""

from __future__ import annotations

import argparse
import os
import shlex
import sys
import tarfile
import tempfile
import time
from pathlib import Path, PurePosixPath
from typing import Iterable

import paramiko


ROOT = Path(__file__).resolve().parents[1]
SOURCES_DIR = ROOT / "sources"
SCRIPTS_DIR = ROOT / "scripts"
CONFIG_DIR = ROOT / "config"
LOGO_SRC = ROOT / "logo.png"
DATA_DIR = ROOT / "data"
AUDIO_EXTENSIONS = {".mp3", ".wav", ".m4a", ".ogg"}

_SCRIPTS_DIR = Path(__file__).resolve().parent
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))
from ai_config import AI_ENV_PATH  # noqa: E402

ADMIN_ENV_PATH = CONFIG_DIR / "admin.env"
OSS_ENV_PATH = CONFIG_DIR / "oss.env"


def env(name: str, default: str = "") -> str:
    return os.environ.get(name, default).strip()


SERVER_HOST = env("IELTS_DEPLOY_HOST")
SERVER_PORT = int(env("IELTS_DEPLOY_PORT", "22"))
SERVER_USER = env("IELTS_DEPLOY_USER", "root")
SERVER_PASSWORD = os.environ.get("IELTS_DEPLOY_PASSWORD")
SERVER_KEY = env("IELTS_DEPLOY_KEY")
DOMAIN = env("IELTS_DEPLOY_DOMAIN", "training.oyenglish.com.cn")
DEPLOY_DIR = env("IELTS_DEPLOY_DIR", "/var/www/ielts")
BACKUP_DIR = env("IELTS_BACKUP_DIR", "/root/ielts_backups")
# Keep only the newest N remote whole-site tar backups (0 = keep all).
BACKUP_KEEP = int(env("IELTS_BACKUP_KEEP", "5") or "5")
SERVICE_PORT = int(env("IELTS_SERVICE_PORT", "49182"))
CERTBOT_EMAIL = env("IELTS_CERTBOT_EMAIL")
# Writing reports DB: under data/ so source unpack cannot wipe it.
WRITING_DB_DATA = f"{DEPLOY_DIR}/data/writing_ielts_data.db"
WRITING_DB_LEGACY = (
    f"{DEPLOY_DIR}/sources/xiezuopigai/ielts-writing-backend/ielts_data.db"
)


def log(message: str) -> None:
    print(f"[deploy] {message}", flush=True)


def shell_quote(value: str) -> str:
    return shlex.quote(value)


def ensure_safe_remote_dir() -> None:
    if DEPLOY_DIR.startswith("/var/www/"):
        return
    if env("IELTS_DEPLOY_ALLOW_UNSAFE_DIR") == "1":
        return
    raise RuntimeError(
        "IELTS_DEPLOY_DIR must be under /var/www/ unless "
        "IELTS_DEPLOY_ALLOW_UNSAFE_DIR=1 is set."
    )


def run(ssh: paramiko.SSHClient, command: str, check: bool = True, timeout: int = 180) -> str:
    log(f"  $ {command}")
    _, stdout, stderr = ssh.exec_command(command, timeout=timeout)
    out = stdout.read().decode("utf-8", errors="replace")
    err = stderr.read().decode("utf-8", errors="replace")
    if out.strip():
        print(out.rstrip())
    if err.strip():
        print(err.rstrip(), file=sys.stderr)
    exit_code = stdout.channel.recv_exit_status()
    if check and exit_code != 0:
        raise RuntimeError(f"Remote command failed with exit {exit_code}: {command}")
    return out


def connect() -> paramiko.SSHClient:
    if not SERVER_HOST:
        raise RuntimeError("Missing IELTS_DEPLOY_HOST.")
    if not SERVER_PASSWORD and not SERVER_KEY:
        raise RuntimeError("Set IELTS_DEPLOY_PASSWORD or IELTS_DEPLOY_KEY before deploying.")

    log(f"Connecting to {SERVER_USER}@{SERVER_HOST}:{SERVER_PORT} ...")
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    connect_kwargs = {
        "hostname": SERVER_HOST,
        "port": SERVER_PORT,
        "username": SERVER_USER,
        "timeout": 30,
        "allow_agent": False,
        "look_for_keys": False,
    }
    if SERVER_KEY:
        connect_kwargs["key_filename"] = SERVER_KEY
    if SERVER_PASSWORD:
        connect_kwargs["password"] = SERVER_PASSWORD
    ssh.connect(**connect_kwargs)
    log("Connected")
    return ssh


def tar_filter(include_data: bool):
    excluded_prefixes = {
        "sources/_zips",
        "sources/_extract",
        ".git",
        ".agents",
        ".browser-ops",
        ".claude",
        ".nezha",
        ".venv",
    }

    def _filter(info: tarfile.TarInfo) -> tarfile.TarInfo | None:
        name = info.name.replace("\\", "/")
        base = Path(name).name
        if any(name == prefix or name.startswith(prefix + "/") for prefix in excluded_prefixes):
            return None
        if not include_data and (name == "data" or name.startswith("data/")):
            return None
        if Path(name).suffix.lower() in AUDIO_EXTENSIONS or "/audio/" in name:
            return None
        if "__pycache__" in name or name.endswith((".pyc", ".pyo", ".log")):
            return None
        # Never overwrite live writing SQLite with a stale local copy.
        # Writing DB lives under sources/ (not data/) and was wiped by past deploys.
        if base == "ielts_data.db" or (
            name.endswith(".db")
            and "ielts-writing-backend" in name.replace("\\", "/")
        ):
            return None
        # Never ship secrets; server keeps its own config/*.env unless --sync-*-env
        if base in ("ai.env", "admin.env", "oss.env") or base == ".env" or (
            base.startswith(".env.") and base != ".env.example"
        ):
            return None
        if name.endswith(".pem") or name.endswith(".key"):
            return None
        return info

    return _filter


def add_existing(tar: tarfile.TarFile, paths: Iterable[tuple[Path, str]], include_data: bool) -> None:
    filter_func = tar_filter(include_data)
    for local_path, archive_name in paths:
        if local_path.exists():
            tar.add(str(local_path), arcname=archive_name, filter=filter_func)


def prune_remote_backups(ssh: paramiko.SSHClient) -> None:
    """Delete old whole-site tar backups; keep the newest BACKUP_KEEP files."""
    if BACKUP_KEEP <= 0:
        log("Remote backup prune skipped (IELTS_BACKUP_KEEP<=0)")
        return
    command = (
        "set -eu; "
        f"dir={shell_quote(BACKUP_DIR)}; "
        "mkdir -p \"$dir\"; "
        "mapfile -t files < <(ls -1t \"$dir\"/ielts_*.tar.gz 2>/dev/null || true); "
        f"keep={BACKUP_KEEP}; "
        "total=${#files[@]}; "
        "if [ \"$total\" -le \"$keep\" ]; then "
        "echo \"prune: keep_all total=$total keep=$keep\"; "
        "exit 0; "
        "fi; "
        "deleted=0; "
        "for ((i=keep; i<total; i++)); do "
        "rm -f -- \"${files[$i]}\"; "
        "deleted=$((deleted+1)); "
        "done; "
        "echo \"prune: total=$total keep=$keep deleted=$deleted\""
    )
    out = run(ssh, command, check=False).strip()
    log(f"Remote backup prune: {out or 'done'}")


def backup_remote(ssh: paramiko.SSHClient) -> str:
    log("Backing up current remote deployment...")
    deploy_path = PurePosixPath(DEPLOY_DIR)
    parent = str(deploy_path.parent)
    base = deploy_path.name
    command = (
        "set -eu; "
        f"if [ -d {shell_quote(DEPLOY_DIR)} ]; then "
        f"mkdir -p {shell_quote(BACKUP_DIR)}; "
        f"backup={shell_quote(BACKUP_DIR)}/ielts_$(date +%Y%m%d_%H%M%S).tar.gz; "
        # tar exits 1 if files change while reading (e.g. parallel deploy); still usable.
        f"tar -czf \"$backup\" -C {shell_quote(parent)} {shell_quote(base)} || "
        "{ ec=$?; if [ \"$ec\" -eq 1 ]; then echo \"$backup\"; exit 0; else exit \"$ec\"; fi; }; "
        "echo \"$backup\"; "
        "else echo 'no-existing-deploy-dir'; fi"
    )
    result = run(ssh, command, timeout=600).strip().splitlines()
    backup_path = result[-1] if result else ""
    log(f"Remote backup: {backup_path}")
    prune_remote_backups(ssh)
    return backup_path


def _remote_writing_count(ssh: paramiko.SSHClient, path: str) -> int:
    """Return practice_records count, or -1 if the file is missing/unreadable."""
    script = (
        "import os,sqlite3,sys\n"
        "p=sys.argv[1]\n"
        "if not os.path.isfile(p) or os.path.getsize(p)<=0:\n"
        "    print(-1)\n"
        "    raise SystemExit(0)\n"
        "try:\n"
        "    c=sqlite3.connect(p)\n"
        "    print(c.execute('select count(*) from practice_records').fetchone()[0])\n"
        "    c.close()\n"
        "except Exception:\n"
        "    print(-1)\n"
    )
    out = run(
        ssh,
        f"python3 -c {shell_quote(script)} {shell_quote(path)}",
        check=False,
    )
    try:
        return int((out or "").strip().splitlines()[-1])
    except Exception:
        return -1


def protect_writing_db_before_upload(ssh: paramiko.SSHClient) -> dict[str, object]:
    """Snapshot the richer writing DB and remember its record count."""
    run(ssh, f"mkdir -p {shell_quote(BACKUP_DIR)} {shell_quote(DEPLOY_DIR)}/data")
    n_data = _remote_writing_count(ssh, WRITING_DB_DATA)
    n_legacy = _remote_writing_count(ssh, WRITING_DB_LEGACY)
    source = WRITING_DB_DATA if n_data >= n_legacy else WRITING_DB_LEGACY
    pre_count = max(n_data, n_legacy)
    stamp = run(ssh, "date +%Y%m%d_%H%M%S", check=False).strip() or "manual"
    snap = f"{BACKUP_DIR}/writing_ielts_data_predeploy_{stamp}.db"
    if pre_count >= 0 and (n_data >= 0 or n_legacy >= 0):
        run(ssh, f"cp -a {shell_quote(source)} {shell_quote(snap)}")
        log(f"Writing DB pre-deploy snapshot: {snap} (records={pre_count})")
    else:
        snap = ""
        log("Writing DB pre-deploy: no existing practice_records DB found")
    return {"pre_count": pre_count, "snap": snap, "source": source}


def protect_writing_db_after_upload(ssh: paramiko.SSHClient, state: dict[str, object]) -> None:
    """Keep writing reports under data/ and never allow a count drop after deploy."""
    run(ssh, f"mkdir -p {shell_quote(DEPLOY_DIR)}/data")
    pre_count = int(state.get("pre_count") or -1)
    snap = str(state.get("snap") or "")
    n_data = _remote_writing_count(ssh, WRITING_DB_DATA)
    n_legacy = _remote_writing_count(ssh, WRITING_DB_LEGACY)

    # Prefer the richest available copy into the protected data/ path.
    richest = -1
    richest_path = ""
    for path, n in (
        (WRITING_DB_DATA, n_data),
        (WRITING_DB_LEGACY, n_legacy),
        (snap, _remote_writing_count(ssh, snap) if snap else -1),
    ):
        if n > richest:
            richest = n
            richest_path = path
    if richest_path and richest >= 0:
        if richest_path != WRITING_DB_DATA:
            run(ssh, f"cp -a {shell_quote(richest_path)} {shell_quote(WRITING_DB_DATA)}")
        # Keep a legacy mirror only when empty/missing, never overwrite a richer legacy file.
        if n_legacy < richest:
            run(
                ssh,
                f"mkdir -p {shell_quote(str(PurePosixPath(WRITING_DB_LEGACY).parent))} && "
                f"cp -a {shell_quote(WRITING_DB_DATA)} {shell_quote(WRITING_DB_LEGACY)}",
                check=False,
            )

    final_n = _remote_writing_count(ssh, WRITING_DB_DATA)
    log(f"Writing DB post-deploy records={final_n} (pre={pre_count})")
    if pre_count > 0 and final_n >= 0 and final_n < pre_count:
        if snap:
            run(ssh, f"cp -a {shell_quote(snap)} {shell_quote(WRITING_DB_DATA)}")
            restored = _remote_writing_count(ssh, WRITING_DB_DATA)
            log(f"Writing DB count dropped; restored snapshot -> records={restored}")
            if restored < pre_count:
                raise RuntimeError(
                    f"Writing DB shrank after deploy ({pre_count} -> {restored}); aborting."
                )
        else:
            raise RuntimeError(
                f"Writing DB shrank after deploy ({pre_count} -> {final_n}) and no snapshot exists."
            )
    run(
        ssh,
        f"chown www-data:www-data {shell_quote(WRITING_DB_DATA)} "
        f"{shell_quote(WRITING_DB_LEGACY)} 2>/dev/null || true",
        check=False,
    )


def upload_files(ssh: paramiko.SSHClient, include_data: bool) -> None:
    log("Packing and uploading project files...")
    sftp = ssh.open_sftp()
    with tempfile.NamedTemporaryFile(suffix=".tar.gz", delete=False) as tmp:
        tmp_path = Path(tmp.name)

    try:
        with tarfile.open(tmp_path, "w:gz") as tar:
            add_existing(
                tar,
                [
                    (SOURCES_DIR, "sources"),
                    (SCRIPTS_DIR, "scripts"),
                    (ROOT / "vendor", "vendor"),
                    (CONFIG_DIR, "config"),
                    (LOGO_SRC, "logo.png"),
                    (DATA_DIR, "data"),
                ],
                include_data=include_data,
            )

        log(f"  Uploading {tmp_path.stat().st_size // 1024} KB ...")
        sftp.put(str(tmp_path), "/tmp/ielts_deploy.tar.gz")
    finally:
        tmp_path.unlink(missing_ok=True)
        sftp.close()

    run(ssh, f"mkdir -p {shell_quote(DEPLOY_DIR)}")
    cleanup_targets = f"{shell_quote(DEPLOY_DIR)}/scripts {shell_quote(DEPLOY_DIR)}/logo.png"
    if include_data:
        cleanup_targets += f" {shell_quote(DEPLOY_DIR)}/data"
    run(ssh, f"rm -rf {cleanup_targets}")
    run(ssh, f"tar -xzf /tmp/ielts_deploy.tar.gz -C {shell_quote(DEPLOY_DIR)} --overwrite", timeout=600)
    run(ssh, "rm -f /tmp/ielts_deploy.tar.gz")
    log("Upload complete")


def install_deps(ssh: paramiko.SSHClient) -> None:
    log("Installing system dependencies...")
    run(ssh, "apt-get update -qq", timeout=600)
    run(
        ssh,
        "apt-get install -y -qq nginx python3 python3-pip python3-venv certbot python3-certbot-nginx ufw fail2ban",
        timeout=1200,
    )
    log("Dependencies installed")


def setup_writing_venv(ssh: paramiko.SSHClient) -> None:
    """Create project venv and install writing AI backend dependencies."""
    req = f"{DEPLOY_DIR}/sources/xiezuopigai/ielts-writing-backend/requirements.txt"
    venv_dir = f"{DEPLOY_DIR}/.venv"
    log("Setting up writing AI virtualenv...")
    run(ssh, "apt-get install -y -qq python3-venv", timeout=600, check=False)
    run(
        ssh,
        f"set -eu; "
        f"if [ ! -x {shell_quote(venv_dir)}/bin/python ]; then "
        f"python3 -m venv {shell_quote(venv_dir)}; fi; "
        f"{shell_quote(venv_dir)}/bin/pip install -q -U pip; "
        f"{shell_quote(venv_dir)}/bin/pip install -q -r {shell_quote(req)}; "
        f"chown -R www-data:www-data {shell_quote(venv_dir)}",
        timeout=1200,
    )
    log("Writing AI virtualenv ready")


def sync_ai_env(ssh: paramiko.SSHClient) -> None:
    """Upload local config/ai.env to the server (platform-wide AI key/model)."""
    if not AI_ENV_PATH.is_file():
        raise RuntimeError(
            f"Missing local {AI_ENV_PATH}. Copy config/ai.env.example to config/ai.env first."
        )
    remote_path = f"{DEPLOY_DIR}/config/ai.env"
    log(f"Syncing AI config to {remote_path} ...")
    run(ssh, f"mkdir -p {shell_quote(DEPLOY_DIR)}/config")
    sftp = ssh.open_sftp()
    try:
        sftp.put(str(AI_ENV_PATH), remote_path)
    finally:
        sftp.close()
    run(ssh, f"chmod 640 {shell_quote(remote_path)}")
    run(ssh, f"chown root:www-data {shell_quote(remote_path)}")
    log("AI config synced (not committed to GitHub)")


def sync_oss_env(ssh: paramiko.SSHClient) -> None:
    """Upload local config/oss.env to the server (OSS AccessKey for recorded courses)."""
    if not OSS_ENV_PATH.is_file():
        raise RuntimeError(
            f"Missing local {OSS_ENV_PATH}. Copy config/oss.env.example to config/oss.env first."
        )
    remote_path = f"{DEPLOY_DIR}/config/oss.env"
    log(f"Syncing OSS config to {remote_path} ...")
    run(ssh, f"mkdir -p {shell_quote(DEPLOY_DIR)}/config")
    sftp = ssh.open_sftp()
    try:
        sftp.put(str(OSS_ENV_PATH), remote_path)
    finally:
        sftp.close()
    run(ssh, f"chmod 640 {shell_quote(remote_path)}")
    run(ssh, f"chown root:www-data {shell_quote(remote_path)}")
    log("OSS config synced (not committed to GitHub)")


def _local_admin_env_content() -> str | None:
    if ADMIN_ENV_PATH.is_file():
        return ADMIN_ENV_PATH.read_text(encoding="utf-8")
    password = env("IELTS_ADMIN_PASSWORD")
    if password:
        return f"IELTS_ADMIN_PASSWORD={password}\n"
    return None


def sync_admin_env(ssh: paramiko.SSHClient) -> None:
    """Upload local config/admin.env (or IELTS_ADMIN_PASSWORD env) to the server."""
    content = _local_admin_env_content()
    if not content:
        raise RuntimeError(
            f"Missing admin credentials. Copy config/admin.env.example to {ADMIN_ENV_PATH} "
            "or set IELTS_ADMIN_PASSWORD before --sync-admin-env."
        )
    remote_path = f"{DEPLOY_DIR}/config/admin.env"
    log(f"Syncing admin config to {remote_path} ...")
    run(ssh, f"mkdir -p {shell_quote(DEPLOY_DIR)}/config")
    sftp = ssh.open_sftp()
    try:
        with sftp.open(remote_path, "w") as remote_file:
            remote_file.write(content)
    finally:
        sftp.close()
    run(ssh, f"chmod 640 {shell_quote(remote_path)}")
    run(ssh, f"chown root:www-data {shell_quote(remote_path)}")
    log("Admin config synced (not committed to GitHub)")


def setup_systemd(ssh: paramiko.SSHClient) -> None:
    log("Configuring systemd service...")
    service = f"""[Unit]
Description=IELTS Practice Platform Python Backend
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory={DEPLOY_DIR}
EnvironmentFile=-{DEPLOY_DIR}/config/ai.env
EnvironmentFile=-{DEPLOY_DIR}/config/admin.env
EnvironmentFile=-{DEPLOY_DIR}/config/oss.env
Environment=IELTS_WRITING_DB_PATH={WRITING_DB_DATA}
ExecStart=/usr/bin/python3 {DEPLOY_DIR}/scripts/local_server.py \\
    --host 127.0.0.1 \\
    --port {SERVICE_PORT} \\
    --static-dir {DEPLOY_DIR}/sources \\
    --db {DEPLOY_DIR}/data/ielts_local.db
Restart=always
RestartSec=5
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
"""
    run(ssh, f"mkdir -p {shell_quote(DEPLOY_DIR)}/data {shell_quote(DEPLOY_DIR)}/config")
    run(ssh, f"chown -R www-data:www-data {shell_quote(DEPLOY_DIR)}")
    # Keep AI secrets readable by the service user if the file already exists
    run(
        ssh,
        f"if [ -f {shell_quote(DEPLOY_DIR)}/config/ai.env ]; then "
        f"chmod 640 {shell_quote(DEPLOY_DIR)}/config/ai.env; "
        f"chown root:www-data {shell_quote(DEPLOY_DIR)}/config/ai.env; fi",
        check=False,
    )
    run(
        ssh,
        f"if [ -f {shell_quote(DEPLOY_DIR)}/config/admin.env ]; then "
        f"chmod 640 {shell_quote(DEPLOY_DIR)}/config/admin.env; "
        f"chown root:www-data {shell_quote(DEPLOY_DIR)}/config/admin.env; fi",
        check=False,
    )
    run(
        ssh,
        f"if [ -f {shell_quote(DEPLOY_DIR)}/config/oss.env ]; then "
        f"chmod 640 {shell_quote(DEPLOY_DIR)}/config/oss.env; "
        f"chown root:www-data {shell_quote(DEPLOY_DIR)}/config/oss.env; fi",
        check=False,
    )

    sftp = ssh.open_sftp()
    try:
        with sftp.open("/etc/systemd/system/ielts.service", "w") as remote_file:
            remote_file.write(service)
    finally:
        sftp.close()

    run(ssh, "systemctl daemon-reload")
    run(ssh, "systemctl enable ielts")
    run(ssh, "systemctl restart ielts")
    time.sleep(2)
    run(ssh, "systemctl is-active ielts")
    log("systemd service ready")


def repair_tracking_data(ssh: paramiko.SSHClient) -> None:
    log("Repairing legacy duplicate tracking data...")
    run(ssh, "systemctl stop ielts", check=False)
    try:
        run(
            ssh,
            f"python3 {shell_quote(DEPLOY_DIR)}/scripts/repair_tracking_data.py "
            f"--db {shell_quote(DEPLOY_DIR)}/data/ielts_local.db --apply",
            timeout=600,
        )
    finally:
        run(ssh, "systemctl start ielts", check=False)
    log("Tracking data repair complete")


def build_static_audio_locations() -> str:
    """Serve practice audio files directly from disk via nginx.

    Keeps /api and dynamic pages on Python; only known audio URL prefixes bypass
    the app server so concurrent listening does not contend with login/progress.
    """
    root = f"{DEPLOY_DIR}/sources"
    common = f"""        root {root};
        access_log off;
        expires 7d;
        add_header Cache-Control "public, max-age=604800";
        add_header X-Audio-Source nginx always;
        try_files $uri =404;"""
    prefixes = (
        "/tinglidanciceshi/audio/",
        "/kouyulianxi/audio/",
        "/kouyulianxi/complex-audio/",
        "/daanjutingxie/A听力答案句/",
    )
    blocks = [
        f"""    location ^~ {prefix} {{
{common}
    }}"""
        for prefix in prefixes
    ]
    # P4 module has HTML/JS that must stay on Python; only audio files bypass.
    blocks.append(
        f"""    location ~* ^/P4gendu/.+\\.(mp3|wav|m4a|ogg)$ {{
{common}
    }}"""
    )
    return "\n\n".join(blocks)


def build_app_proxy_directives() -> str:
    """Proxy headers shared by the site root and the larger /api/p4 upload location."""
    return f"""        proxy_pass http://127.0.0.1:{SERVICE_PORT};
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 300s;
        proxy_connect_timeout 10s;"""


def build_nginx_conf(*, with_https: bool) -> str:
    static_audio = build_static_audio_locations()
    app_proxy = build_app_proxy_directives()
    # nginx 默认 client_max_body_size 为 1m。
    # - 跟读：POST /api/p4/transcribe，4～6 分钟 webm 常 3～8MB
    # - 口语 Omni：POST /api/speaking/omni-score，几十秒 webm 也常 >1MB
    # 两处都必须抬高，否则进 Python 前就被 413。
    proxy = f"""{static_audio}

    client_max_body_size 32m;

    location /api/p4/ {{
        client_max_body_size 32m;
        client_body_timeout 300s;
{app_proxy}
    }}

    location /api/speaking/ {{
        client_max_body_size 32m;
        client_body_timeout 300s;
{app_proxy}
    }}

    location / {{
{app_proxy}
    }}"""
    if with_https:
        return f"""server {{
    listen 80;
    listen [::]:80;
    server_name {DOMAIN} www.{DOMAIN};

    location /.well-known/acme-challenge/ {{
        root /var/www/certbot;
    }}

    location / {{
        return 301 https://$host$request_uri;
    }}
}}

server {{
    listen 443 ssl;
    listen [::]:443 ssl;
    server_name {DOMAIN} www.{DOMAIN};

    ssl_certificate /etc/letsencrypt/live/{DOMAIN}/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/{DOMAIN}/privkey.pem;
    include /etc/letsencrypt/options-ssl-nginx.conf;
    ssl_dhparam /etc/letsencrypt/ssl-dhparams.pem;

{proxy}
}}
"""
    return f"""server {{
    listen 80;
    listen [::]:80;
    server_name {DOMAIN} www.{DOMAIN};

    location /.well-known/acme-challenge/ {{
        root /var/www/certbot;
    }}

{proxy}
}}
"""


def remote_has_tls_cert(ssh: paramiko.SSHClient) -> bool:
    out = run(
        ssh,
        f"test -f /etc/letsencrypt/live/{shell_quote(DOMAIN)}/fullchain.pem "
        f"&& test -f /etc/letsencrypt/live/{shell_quote(DOMAIN)}/privkey.pem "
        f"&& echo yes || echo no",
        check=False,
    )
    return "yes" in out


def setup_nginx(ssh: paramiko.SSHClient) -> None:
    log("Configuring Nginx...")
    with_https = remote_has_tls_cert(ssh)
    if with_https:
        log(f"Found existing TLS cert for {DOMAIN}; enabling HTTPS in nginx.")
    nginx_conf = build_nginx_conf(with_https=with_https)
    sftp = ssh.open_sftp()
    try:
        with sftp.open("/etc/nginx/sites-available/ielts", "w") as remote_file:
            remote_file.write(nginx_conf)
    finally:
        sftp.close()

    run(ssh, "ln -sf /etc/nginx/sites-available/ielts /etc/nginx/sites-enabled/ielts", check=False)
    run(ssh, "rm -f /etc/nginx/sites-enabled/default", check=False)
    run(ssh, "nginx -t")
    run(ssh, "systemctl restart nginx")
    log("Nginx ready")


def setup_https(ssh: paramiko.SSHClient) -> None:
    if remote_has_tls_cert(ssh):
        # Cert already present (e.g. previous certbot run). Ensure nginx SSL vhost is active.
        setup_nginx(ssh)
        log("HTTPS already available via existing certificate.")
        return
    if not CERTBOT_EMAIL:
        log("Skipping HTTPS setup because IELTS_CERTBOT_EMAIL is not set and no existing cert was found.")
        return
    log("Requesting or renewing Let's Encrypt certificate...")
    run(ssh, "mkdir -p /var/www/certbot")
    result = run(
        ssh,
        f"certbot --nginx -d {shell_quote(DOMAIN)} --non-interactive --agree-tos "
        f"--email {shell_quote(CERTBOT_EMAIL)} --redirect 2>&1 || true",
        check=False,
        timeout=600,
    )
    if any(marker in result for marker in ("Congratulations", "Certificate not yet due", "Successfully")):
        log("HTTPS is configured")
        setup_nginx(ssh)
    else:
        log("HTTPS setup did not report success. Check DNS and certbot logs if needed.")
    run(ssh, "systemctl is-enabled certbot.timer 2>/dev/null || true", check=False)


def setup_firewall(ssh: paramiko.SSHClient) -> None:
    log("Configuring firewall...")
    run(ssh, "ufw default deny incoming")
    run(ssh, "ufw default allow outgoing")
    run(ssh, "ufw allow 22/tcp comment 'SSH'")
    run(ssh, "ufw allow 80/tcp comment 'HTTP'")
    run(ssh, "ufw allow 443/tcp comment 'HTTPS'")
    run(ssh, "ufw --force enable")
    run(ssh, "ufw status")
    log("Firewall ready")


def verify_deployment(ssh: paramiko.SSHClient) -> None:
    log("Running remote verification...")
    run(ssh, f"curl -s -o /dev/null -w '%{{http_code}}' http://127.0.0.1:{SERVICE_PORT}/api/health")
    run(ssh, f"curl -s -o /dev/null -w '%{{http_code}}' http://127.0.0.1:{SERVICE_PORT}/tinglidanciceshi/")
    run(ssh, "systemctl is-active ielts nginx")
    log("Remote verification complete")


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Deploy IELTS practice platform")
    parser.add_argument(
        "--provision",
        action="store_true",
        help="Install packages and configure Nginx/HTTPS/firewall",
    )
    parser.add_argument(
        "--include-data",
        action="store_true",
        help="Upload local data directory and replace remote data",
    )
    parser.add_argument("--no-backup", action="store_true", help="Skip remote backup")
    parser.add_argument("--skip-nginx", action="store_true", help="Do not rewrite Nginx config")
    parser.add_argument("--skip-systemd", action="store_true", help="Do not rewrite or restart systemd service")
    parser.add_argument(
        "--repair-tracking-data",
        action="store_true",
        help="Repair legacy duplicate study/test rows after the remote backup",
    )
    parser.add_argument(
        "--sync-ai-env",
        action="store_true",
        help="Upload local config/ai.env to the server (AI key/model). Default deploy never overwrites it.",
    )
    parser.add_argument(
        "--sync-admin-env",
        action="store_true",
        help="Upload config/admin.env (or IELTS_ADMIN_PASSWORD) to the server. Default deploy never overwrites it.",
    )
    parser.add_argument(
        "--sync-oss-env",
        action="store_true",
        help="Upload local config/oss.env to the server (OSS keys). Default deploy never overwrites it.",
    )
    parser.add_argument(
        "--setup-writing-venv",
        action="store_true",
        help="Create/update /var/www/ielts/.venv and install writing AI dependencies",
    )
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    ensure_safe_remote_dir()

    ssh = connect()
    try:
        if args.provision:
            install_deps(ssh)
        if not args.no_backup:
            backup_remote(ssh)
        writing_guard = protect_writing_db_before_upload(ssh)
        upload_files(ssh, include_data=args.include_data)
        protect_writing_db_after_upload(ssh, writing_guard)
        if args.sync_ai_env:
            sync_ai_env(ssh)
        if args.sync_admin_env:
            sync_admin_env(ssh)
        if args.sync_oss_env:
            sync_oss_env(ssh)
        if args.provision or args.setup_writing_venv:
            setup_writing_venv(ssh)
        if args.repair_tracking_data:
            repair_tracking_data(ssh)
        if not args.skip_systemd:
            setup_systemd(ssh)
        if args.provision and not args.skip_nginx:
            setup_nginx(ssh)
            setup_https(ssh)
            setup_firewall(ssh)
        elif not args.skip_nginx:
            setup_nginx(ssh)
            setup_https(ssh)
        verify_deployment(ssh)
        print("\n" + "=" * 60)
        print("Deployment complete")
        print(f"Site: https://{DOMAIN}/tinglidanciceshi/")
        print(f"Teacher: https://{DOMAIN}/tinglidanciceshi/?role=teacher")
        print("=" * 60)
        return 0
    finally:
        ssh.close()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
