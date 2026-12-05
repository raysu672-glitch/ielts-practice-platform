"""口语练习录音：保留 48 小时，登录后才能取，到期删除。

文件放在数据库旁边的 data/speaking_recordings/，和模考录音一样走本机磁盘。
部署不会覆盖 data/，也不会把这个目录暴露成静态资源。
"""

from __future__ import annotations

import os
import secrets
import sqlite3
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Optional

RETENTION_SECONDS = 48 * 60 * 60
RETENTION_HOURS = 48
_ALLOWED_EXT = {".webm", ".wav", ".ogg", ".mp3", ".m4a", ".mp4", ".weba"}
_ID_SAFE = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_")

_cleanup_lock = threading.Lock()
_cleanup_started = False


def utc_now() -> datetime:
    return datetime.now(timezone.utc).replace(microsecond=0)


def iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def connect(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    return conn


def ensure_speaking_recording_tables(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS speaking_practice_recordings (
            id TEXT PRIMARY KEY,
            owner_role TEXT NOT NULL,
            owner_id TEXT NOT NULL,
            created_at TEXT NOT NULL,
            expires_at TEXT NOT NULL,
            rel_path TEXT NOT NULL,
            mime TEXT NOT NULL,
            byte_size INTEGER NOT NULL,
            part TEXT NOT NULL DEFAULT '',
            question_text TEXT NOT NULL DEFAULT ''
        );
        CREATE INDEX IF NOT EXISTS idx_speaking_rec_owner
            ON speaking_practice_recordings(owner_role, owner_id);
        CREATE INDEX IF NOT EXISTS idx_speaking_rec_expires
            ON speaking_practice_recordings(expires_at);
        """
    )


def _new_id() -> str:
    token = secrets.token_urlsafe(18)
    return "".join(ch if ch in _ID_SAFE else "_" for ch in token)


def _extension(filename: str) -> str:
    ext = Path(filename or "").suffix.lower()
    if ext in _ALLOWED_EXT:
        return ext
    return ".webm"


def recording_path(audio_dir: Path, rel_path: str) -> Optional[Path]:
    """只允许读 audio_dir 里面的文件。"""
    if not rel_path or rel_path.startswith(("/", "\\")) or ".." in Path(rel_path).parts:
        return None
    root = audio_dir.resolve()
    target = (audio_dir.parent / rel_path).resolve()
    if target.parent != root:
        return None
    return target


def save_recording(
    conn: sqlite3.Connection,
    audio_dir: Path,
    *,
    owner_role: str,
    owner_id: str,
    audio_bytes: bytes,
    filename: str = "recording.webm",
    mime: str = "application/octet-stream",
    part: str = "",
    question_text: str = "",
    now: Optional[datetime] = None,
) -> dict[str, Any]:
    if not audio_bytes or len(audio_bytes) < 1000:
        raise ValueError("录音太短，没有保存")
    if owner_role not in ("student", "teacher") or not str(owner_id or "").strip():
        raise ValueError("缺少录音所有者")
    moment = now or utc_now()
    expires = moment + timedelta(seconds=RETENTION_SECONDS)
    rec_id = _new_id()
    ext = _extension(filename)
    audio_dir.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(audio_dir, 0o750)
    except OSError:
        pass
    stored_name = f"{rec_id}{ext}"
    path = audio_dir / stored_name
    path.write_bytes(audio_bytes)
    try:
        os.chmod(path, 0o640)
    except OSError:
        pass
    rel = f"{audio_dir.name}/{stored_name}"
    ensure_speaking_recording_tables(conn)
    conn.execute(
        """
        INSERT INTO speaking_practice_recordings (
            id, owner_role, owner_id, created_at, expires_at,
            rel_path, mime, byte_size, part, question_text
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            rec_id,
            owner_role,
            str(owner_id),
            iso(moment),
            iso(expires),
            rel,
            mime or "application/octet-stream",
            len(audio_bytes),
            (part or "")[:16],
            (question_text or "")[:500],
        ),
    )
    conn.commit()
    return {
        "id": rec_id,
        "expires_at": iso(expires),
        "retention_hours": RETENTION_HOURS,
        "url": f"/api/speaking/recordings/{rec_id}",
        "byte_size": len(audio_bytes),
    }


def get_recording(conn: sqlite3.Connection, rec_id: str) -> Optional[dict[str, Any]]:
    if not rec_id or any(ch not in _ID_SAFE for ch in rec_id):
        return None
    ensure_speaking_recording_tables(conn)
    row = conn.execute(
        "SELECT * FROM speaking_practice_recordings WHERE id = ?",
        (rec_id,),
    ).fetchone()
    return dict(row) if row else None


def can_read(row: dict[str, Any], session: Optional[dict[str, Any]]) -> bool:
    if not session or not row:
        return False
    role = str(session.get("role") or "")
    subject = str(session.get("id") or "")
    if role == "teacher" and subject:
        return True
    return role == str(row.get("owner_role") or "") and subject == str(row.get("owner_id") or "") and bool(subject)


def is_expired(row: dict[str, Any], now: Optional[datetime] = None) -> bool:
    expires = str(row.get("expires_at") or "")
    if not expires:
        return True
    return expires <= iso(now or utc_now())


def delete_recording(conn: sqlite3.Connection, audio_dir: Path, row: dict[str, Any]) -> None:
    path = recording_path(audio_dir, str(row.get("rel_path") or ""))
    if path is not None:
        try:
            path.unlink(missing_ok=True)
        except OSError:
            pass
    conn.execute(
        "DELETE FROM speaking_practice_recordings WHERE id = ?",
        (row["id"],),
    )
    conn.commit()


def open_recording(
    conn: sqlite3.Connection,
    audio_dir: Path,
    rec_id: str,
    session: Optional[dict[str, Any]],
    now: Optional[datetime] = None,
) -> tuple[str, Optional[Path], Optional[dict[str, Any]]]:
    """返回 (status, path, row)。status: ok / missing / expired / forbidden。"""
    row = get_recording(conn, rec_id)
    if not row:
        return "missing", None, None
    if is_expired(row, now):
        delete_recording(conn, audio_dir, row)
        return "expired", None, None
    if not can_read(row, session):
        return "forbidden", None, row
    path = recording_path(audio_dir, str(row.get("rel_path") or ""))
    if path is None or not path.is_file():
        delete_recording(conn, audio_dir, row)
        return "missing", None, None
    return "ok", path, row


def cleanup_expired(
    db_path: Path,
    audio_dir: Path,
    now: Optional[datetime] = None,
) -> int:
    """删掉已过 48 小时的录音和更老的无主文件。"""
    moment = now or utc_now()
    now_iso = iso(moment)
    cutoff = moment.timestamp() - RETENTION_SECONDS
    removed = 0
    live: set[Path] = set()
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with connect(db_path) as conn:
        ensure_speaking_recording_tables(conn)
        rows = conn.execute(
            "SELECT id, rel_path, expires_at FROM speaking_practice_recordings"
        ).fetchall()
        for row in rows:
            item = dict(row)
            path = recording_path(audio_dir, str(item.get("rel_path") or ""))
            if str(item.get("expires_at") or "") <= now_iso:
                if path is not None:
                    try:
                        path.unlink(missing_ok=True)
                    except OSError:
                        pass
                conn.execute(
                    "DELETE FROM speaking_practice_recordings WHERE id = ?",
                    (item["id"],),
                )
                removed += 1
            elif path is not None:
                live.add(path.resolve())
        conn.commit()
    if audio_dir.is_dir():
        for path in audio_dir.iterdir():
            if not path.is_file():
                continue
            try:
                resolved = path.resolve()
            except OSError:
                continue
            if resolved in live:
                continue
            try:
                if path.stat().st_mtime < cutoff:
                    path.unlink()
                    removed += 1
            except OSError:
                pass
    return removed


def start_cleanup_thread(
    db_path: Path,
    audio_dir: Path,
    interval_s: int = 900,
) -> None:
    """在现有 ielts 进程里周期清理。部署重启服务时 main() 也会先清一次。"""
    global _cleanup_started
    with _cleanup_lock:
        if _cleanup_started:
            return
        _cleanup_started = True

    def loop() -> None:
        while True:
            time.sleep(max(30, int(interval_s)))
            try:
                removed = cleanup_expired(db_path, audio_dir)
                if removed:
                    print(f"Cleaned {removed} speaking practice recording(s) older than 48 hours")
            except Exception as exc:
                print(f"Speaking practice recording cleanup skipped: {exc}")

    threading.Thread(target=loop, name="speaking-recording-cleanup", daemon=True).start()
