"""Resolve and protect the writing SQLite path.

Reports used to live under sources/.../ielts_data.db and were wiped by past
deploys that unpacked stale/empty copies. Prefer data/writing_ielts_data.db
(same protected area as the main platform DB) and never silently shrink.
"""

from __future__ import annotations

import os
import shutil
import sqlite3
from pathlib import Path


def record_count(path: Path) -> int:
    if not path.is_file() or path.stat().st_size <= 0:
        return -1
    try:
        conn = sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True)
        try:
            row = conn.execute("SELECT COUNT(*) FROM practice_records").fetchone()
            return int(row[0] or 0) if row else 0
        finally:
            conn.close()
    except Exception:
        return -1


def prefer_richer_db(primary: Path, fallback: Path) -> Path:
    """Pick the SQLite file with more practice_records; prefer primary on ties."""
    n_primary = record_count(primary)
    n_fallback = record_count(fallback)
    if n_fallback > n_primary:
        return fallback
    if n_primary >= 0:
        return primary
    if n_fallback >= 0:
        return fallback
    return primary


def resolve_writing_db_path(
    *,
    backend_dir: str | Path,
    project_root: str | Path,
    env: dict[str, str] | None = None,
) -> Path:
    environ = env if env is not None else os.environ
    override = (environ.get("IELTS_WRITING_DB_PATH") or "").strip()
    backend = Path(backend_dir)
    root = Path(project_root)
    legacy = backend / "ielts_data.db"
    data_dir = root / "data"
    data_path = data_dir / "writing_ielts_data.db"

    if override:
        return Path(override)

    # Platform layout: keep the writing DB next to ielts_local.db.
    if data_dir.is_dir() or data_path.exists() or legacy.exists():
        data_dir.mkdir(parents=True, exist_ok=True)
        return data_path

    return legacy


def ensure_writing_db(path: Path, legacy: Path) -> Path:
    """Ensure ``path`` exists, migrating from legacy when needed.

    If both files exist and legacy has more rows, replace path with a copy of
    legacy so a truncated DB cannot remain in place.
    """
    path = Path(path)
    legacy = Path(legacy)
    path.parent.mkdir(parents=True, exist_ok=True)

    if path.resolve() == legacy.resolve():
        return path

    if path.exists() and legacy.exists():
        if record_count(legacy) > record_count(path):
            shutil.copy2(legacy, path)
        return path

    if not path.exists() and legacy.exists():
        shutil.copy2(legacy, path)
    return path
