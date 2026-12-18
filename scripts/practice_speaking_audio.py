"""口语练习录音落盘：打分时自动保存，便于原音复核。"""

from __future__ import annotations

import json
import re
import sqlite3
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

DEFAULT_RETENTION_HOURS = 48
# 兼容旧调用名
DEFAULT_RETENTION_DAYS = DEFAULT_RETENTION_HOURS / 24.0
AUDIO_DIR_NAME = "practice_recordings"
RETENTION_HINT = "录音仅在服务器保留 48 小时，请尽快下载到本地。"


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def ensure_practice_speaking_tables(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS speaking_practice_recordings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            part TEXT NOT NULL DEFAULT 'p1',
            question_text TEXT NOT NULL DEFAULT '',
            category_name TEXT NOT NULL DEFAULT '',
            audio_path TEXT NOT NULL,
            duration_seconds REAL,
            file_size INTEGER NOT NULL DEFAULT 0,
            meta_json TEXT NOT NULL DEFAULT '{}',
            report_json TEXT NOT NULL DEFAULT '{}',
            created_at TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_speaking_practice_student
            ON speaking_practice_recordings(student_id, created_at DESC);
        """
    )
    cols = {
        str(r[1])
        for r in conn.execute("PRAGMA table_info(speaking_practice_recordings)").fetchall()
    }
    if "report_json" not in cols:
        conn.execute(
            "ALTER TABLE speaking_practice_recordings "
            "ADD COLUMN report_json TEXT NOT NULL DEFAULT '{}'"
        )
        conn.commit()


def practice_audio_dir(db_path: Path) -> Path:
    return db_path.parent / AUDIO_DIR_NAME


def _safe_part(part: str) -> str:
    p = str(part or "p1").strip().lower()
    if p in ("p1", "p2", "p3", "practice", "mock"):
        return p if p != "practice" else "p1"
    return "p1"


def _ext_from_filename(filename: str) -> str:
    suffix = Path(filename or "").suffix.lower()
    if suffix in (".webm", ".wav", ".mp3", ".m4a", ".ogg", ".mp4"):
        return suffix
    return ".webm"


def sanitize_download_stem(text: str, *, max_len: int = 48) -> str:
    """题目文本 → 下载文件名主体（保留中英文，去掉路径非法字符）。"""
    raw = str(text or "").strip()
    raw = re.sub(r'[\\/:*?"<>|\r\n\t]+', " ", raw)
    raw = re.sub(r"\s+", " ", raw).strip(" .")
    if not raw:
        raw = "口语练习"
    if len(raw) > max_len:
        raw = raw[:max_len].rstrip(" .")
    return raw or "口语练习"


def next_attempt_no(
    conn: sqlite3.Connection,
    *,
    student_id: str,
    question_text: str,
    part: str = "p1",
) -> int:
    q = str(question_text or "").strip()[:500]
    part_n = _safe_part(part)
    if not q:
        row = conn.execute(
            """
            SELECT COUNT(*) AS c FROM speaking_practice_recordings
            WHERE student_id = ? AND part = ?
            """,
            (str(student_id), part_n),
        ).fetchone()
    else:
        row = conn.execute(
            """
            SELECT COUNT(*) AS c FROM speaking_practice_recordings
            WHERE student_id = ? AND part = ? AND question_text = ?
            """,
            (str(student_id), part_n, q),
        ).fetchone()
    count = int(row[0] if row is not None else 0)
    return max(1, count + 1)


def build_download_filename(
    *,
    question_text: str,
    attempt_no: int,
    ext: str = ".webm",
) -> str:
    stem = sanitize_download_stem(question_text)
    n = max(1, int(attempt_no or 1))
    suffix = ext if str(ext).startswith(".") else f".{ext}"
    return f"{stem}_第{n}遍{suffix}"


def expires_at_iso(created_at: str, *, hours: float = DEFAULT_RETENTION_HOURS) -> str:
    try:
        raw = str(created_at or "").replace("Z", "+00:00")
        dt = datetime.fromisoformat(raw)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
    except ValueError:
        dt = datetime.now(timezone.utc)
    end = dt.timestamp() + float(hours) * 3600
    return datetime.fromtimestamp(end, timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def is_practice_audio_expired(
    created_at: str,
    *,
    hours: float = DEFAULT_RETENTION_HOURS,
    now_ts: Optional[float] = None,
) -> bool:
    try:
        raw = str(created_at or "").replace("Z", "+00:00")
        dt = datetime.fromisoformat(raw)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        created_ts = dt.timestamp()
    except ValueError:
        return False
    now = time.time() if now_ts is None else float(now_ts)
    return now > created_ts + float(hours) * 3600


def save_practice_audio(
    conn: sqlite3.Connection,
    *,
    student_id: str,
    audio_bytes: bytes,
    audio_dir: Path,
    filename: str = "recording.webm",
    part: str = "p1",
    question_text: str = "",
    category_name: str = "",
    duration_seconds: Optional[float] = None,
    meta: Optional[dict[str, Any]] = None,
) -> dict[str, Any]:
    if not student_id:
        raise ValueError("缺少学生标识")
    if not audio_bytes or len(audio_bytes) < 200:
        raise ValueError("录音太短，无法保存")
    audio_dir.mkdir(parents=True, exist_ok=True)
    now = utc_now()
    part_n = _safe_part(part)
    ext = _ext_from_filename(filename)
    q_text = str(question_text or "")[:500]
    attempt_no = next_attempt_no(
        conn, student_id=str(student_id), question_text=q_text, part=part_n
    )
    meta_obj = dict(meta or {})
    meta_obj["attempt_no"] = attempt_no
    meta_obj["retention_hours"] = DEFAULT_RETENTION_HOURS
    meta_obj["retention_hint"] = RETENTION_HINT
    # 先占位拿 id，再写文件名含 id，便于人工翻目录
    cur = conn.execute(
        """
        INSERT INTO speaking_practice_recordings (
            student_id, part, question_text, category_name,
            audio_path, duration_seconds, file_size, meta_json, created_at
        ) VALUES (?, ?, ?, ?, '', ?, ?, ?, ?)
        """,
        (
            str(student_id),
            part_n,
            q_text,
            str(category_name or "")[:200],
            float(duration_seconds) if duration_seconds is not None else None,
            len(audio_bytes),
            json.dumps(meta_obj, ensure_ascii=False),
            now,
        ),
    )
    row_id = int(cur.lastrowid)
    safe_sid = re.sub(r"[^A-Za-z0-9_-]+", "_", str(student_id))[:40] or "anon"
    fname = f"practice_{row_id}_{safe_sid}_{int(time.time())}{ext}"
    path = audio_dir / fname
    path.write_bytes(audio_bytes)
    rel = f"{AUDIO_DIR_NAME}/{fname}"
    conn.execute(
        "UPDATE speaking_practice_recordings SET audio_path = ? WHERE id = ?",
        (rel, row_id),
    )
    conn.commit()
    download_name = build_download_filename(
        question_text=q_text, attempt_no=attempt_no, ext=ext
    )
    return {
        "id": row_id,
        "audio_path": rel,
        "audio_url": f"/api/speaking/practice-audio/{row_id}",
        "download_url": f"/api/speaking/practice-audio/{row_id}?download=1",
        "download_filename": download_name,
        "attempt_no": attempt_no,
        "retention_hours": DEFAULT_RETENTION_HOURS,
        "expires_at": expires_at_iso(now),
        "retention_hint": RETENTION_HINT,
        "file_size": len(audio_bytes),
        "part": part_n,
        "question_text": q_text,
        "created_at": now,
    }


def get_practice_audio_row(
    conn: sqlite3.Connection,
    audio_id: int,
    *,
    student_id: Optional[str] = None,
    allow_teacher: bool = False,
) -> Optional[dict[str, Any]]:
    row = conn.execute(
        "SELECT * FROM speaking_practice_recordings WHERE id = ?",
        (audio_id,),
    ).fetchone()
    if not row:
        return None
    item = dict(row)
    if not allow_teacher and student_id and item.get("student_id") != student_id:
        return None
    return item


def _parse_json_field(raw: Any, fallback: Any) -> Any:
    if isinstance(raw, (dict, list)):
        return raw
    text = str(raw or "").strip()
    if not text:
        return fallback
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return fallback


def practice_recording_public(row: dict[str, Any]) -> dict[str, Any]:
    audio_id = int(row.get("id") or 0)
    report = _parse_json_field(row.get("report_json"), {})
    meta = _parse_json_field(row.get("meta_json"), {})
    if not isinstance(meta, dict):
        meta = {}
    question_text = row.get("question_text") or ""
    attempt_no = meta.get("attempt_no")
    try:
        attempt_no = int(attempt_no) if attempt_no is not None else 1
    except (TypeError, ValueError):
        attempt_no = 1
    ext = Path(str(row.get("audio_path") or "")).suffix or ".webm"
    download_name = build_download_filename(
        question_text=str(question_text), attempt_no=attempt_no, ext=ext
    )
    created_at = row.get("created_at") or ""
    return {
        "id": audio_id,
        "student_id": row.get("student_id"),
        "part": row.get("part") or "p1",
        "question_text": question_text,
        "category_name": row.get("category_name") or "",
        "duration_seconds": row.get("duration_seconds"),
        "file_size": row.get("file_size") or 0,
        "audio_url": f"/api/speaking/practice-audio/{audio_id}" if audio_id else "",
        "download_url": f"/api/speaking/practice-audio/{audio_id}?download=1" if audio_id else "",
        "download_filename": download_name,
        "attempt_no": attempt_no,
        "retention_hours": DEFAULT_RETENTION_HOURS,
        "expires_at": expires_at_iso(created_at),
        "retention_hint": RETENTION_HINT,
        "expired": is_practice_audio_expired(created_at),
        "meta": meta,
        "report": report if isinstance(report, dict) else {},
        "created_at": created_at,
    }


def update_practice_report(
    conn: sqlite3.Connection,
    *,
    audio_id: int,
    student_id: str,
    report: Optional[dict[str, Any]] = None,
    meta_patch: Optional[dict[str, Any]] = None,
    allow_teacher: bool = False,
) -> dict[str, Any]:
    row = get_practice_audio_row(
        conn,
        audio_id,
        student_id=student_id,
        allow_teacher=allow_teacher,
    )
    if not row:
        raise ValueError("录音不存在或无权访问")
    meta = _parse_json_field(row.get("meta_json"), {})
    if not isinstance(meta, dict):
        meta = {}
    if isinstance(meta_patch, dict) and meta_patch:
        meta.update(meta_patch)
    report_obj = report if isinstance(report, dict) else _parse_json_field(row.get("report_json"), {})
    if not isinstance(report_obj, dict):
        report_obj = {}
    conn.execute(
        """
        UPDATE speaking_practice_recordings
        SET report_json = ?, meta_json = ?
        WHERE id = ?
        """,
        (
            json.dumps(report_obj, ensure_ascii=False),
            json.dumps(meta, ensure_ascii=False),
            audio_id,
        ),
    )
    conn.commit()
    refreshed = get_practice_audio_row(conn, audio_id, allow_teacher=True) or row
    return practice_recording_public(refreshed)


def list_student_practice_recordings(
    conn: sqlite3.Connection,
    student_id: str,
    *,
    limit: int = 30,
) -> list[dict[str, Any]]:
    rows = conn.execute(
        """
        SELECT id, student_id, part, question_text, category_name,
               duration_seconds, file_size, meta_json, report_json, created_at
        FROM speaking_practice_recordings
        WHERE student_id = ?
        ORDER BY created_at DESC
        LIMIT ?
        """,
        (str(student_id), max(1, min(100, int(limit or 30)))),
    ).fetchall()
    return [practice_recording_public(dict(r)) for r in rows]


def resolve_practice_audio_file(db_path: Path, rel: str) -> Optional[Path]:
    if not rel:
        return None
    # 只允许 data/ 下 practice_recordings 内的相对路径
    raw = str(rel).replace("\\", "/").lstrip("/")
    if ".." in raw or not raw.startswith(f"{AUDIO_DIR_NAME}/"):
        return None
    root = practice_audio_dir(db_path).resolve()
    path = (db_path.parent / raw).resolve()
    try:
        path.relative_to(root)
    except ValueError:
        return None
    if not path.is_file():
        return None
    return path


def cleanup_old_practice_audio(
    db_path: Path,
    audio_dir: Optional[Path] = None,
    hours: float = DEFAULT_RETENTION_HOURS,
    days: Optional[float] = None,
) -> int:
    """删除超期练习音频，并清理对应库记录。默认保留 48 小时。"""
    if days is not None:
        hours = float(days) * 24.0
    cutoff = time.time() - float(hours) * 3600
    audio_dir = audio_dir or practice_audio_dir(db_path)
    removed = 0
    if audio_dir.exists():
        for path in audio_dir.glob("practice_*"):
            try:
                if path.is_file() and path.stat().st_mtime < cutoff:
                    path.unlink()
                    removed += 1
            except OSError:
                pass
    try:
        with sqlite3.connect(db_path) as conn:
            ensure_practice_speaking_tables(conn)
            cutoff_iso = datetime.fromtimestamp(cutoff, timezone.utc).strftime(
                "%Y-%m-%dT%H:%M:%S.000Z"
            )
            conn.execute(
                "DELETE FROM speaking_practice_recordings WHERE created_at < ?",
                (cutoff_iso,),
            )
            conn.commit()
    except sqlite3.Error:
        pass
    return removed
