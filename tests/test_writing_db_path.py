"""Writing SQLite path resolution must prefer protected data/ and never shrink."""

from __future__ import annotations

import importlib.util
import sqlite3
import tempfile
import unittest
from pathlib import Path


def _load_db_path_module():
    path = (
        Path(__file__).resolve().parents[1]
        / "sources"
        / "xiezuopigai"
        / "ielts-writing-backend"
        / "db_path.py"
    )
    spec = importlib.util.spec_from_file_location("writing_db_path", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


db_path = _load_db_path_module()
ensure_writing_db = db_path.ensure_writing_db
prefer_richer_db = db_path.prefer_richer_db
record_count = db_path.record_count
resolve_writing_db_path = db_path.resolve_writing_db_path


def _make_db(path: Path, n: int) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    try:
        conn.execute(
            """
            CREATE TABLE practice_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                essay TEXT NOT NULL,
                checkpoints TEXT NOT NULL,
                total_stats TEXT NOT NULL
            )
            """
        )
        for i in range(n):
            conn.execute(
                "INSERT INTO practice_records(student_name, essay, checkpoints, total_stats) "
                "VALUES (?, ?, ?, ?)",
                (f"s{i}", "essay", "[]", "{}"),
            )
        conn.commit()
    finally:
        conn.close()


class WritingDbPathTests(unittest.TestCase):
    def test_resolve_prefers_data_dir_when_present(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            backend = root / "sources" / "xiezuopigai" / "ielts-writing-backend"
            backend.mkdir(parents=True)
            (root / "data").mkdir()
            path = resolve_writing_db_path(backend_dir=backend, project_root=root, env={})
            self.assertEqual(path, root / "data" / "writing_ielts_data.db")

    def test_env_override(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            backend = root / "backend"
            backend.mkdir()
            override = root / "custom.db"
            path = resolve_writing_db_path(
                backend_dir=backend,
                project_root=root,
                env={"IELTS_WRITING_DB_PATH": str(override)},
            )
            self.assertEqual(path, override)

    def test_ensure_migrates_legacy_and_prefers_richer(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            legacy = root / "legacy.db"
            data = root / "data" / "writing_ielts_data.db"
            _make_db(legacy, 5)
            _make_db(data, 2)
            out = ensure_writing_db(data, legacy)
            self.assertEqual(out, data)
            self.assertEqual(record_count(data), 5)

    def test_prefer_richer_db(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            a = root / "a.db"
            b = root / "b.db"
            _make_db(a, 1)
            _make_db(b, 4)
            self.assertEqual(prefer_richer_db(a, b), b)
            self.assertEqual(prefer_richer_db(b, a), b)


if __name__ == "__main__":
    unittest.main()
