# -*- coding: utf-8 -*-
import sqlite3
import tempfile
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from practice_speaking_audio import (  # noqa: E402
    DEFAULT_RETENTION_HOURS,
    build_download_filename,
    cleanup_old_practice_audio,
    ensure_practice_speaking_tables,
    get_practice_audio_row,
    is_practice_audio_expired,
    practice_audio_dir,
    resolve_practice_audio_file,
    save_practice_audio,
    update_practice_report,
)


class PracticeSpeakingAudioTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.db_path = Path(self.tmp.name) / "ielts_local.db"
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        ensure_practice_speaking_tables(self.conn)
        self.audio_dir = practice_audio_dir(self.db_path)

    def tearDown(self):
        try:
            self.conn.close()
        except Exception:
            pass
        self.tmp.cleanup()

    def test_save_and_resolve(self):
        payload = b"x" * 1200
        saved = save_practice_audio(
            self.conn,
            student_id="2025001",
            audio_bytes=payload,
            audio_dir=self.audio_dir,
            filename="recording.webm",
            part="p1",
            question_text="Do you work or are you a student?",
            category_name="Work",
            duration_seconds=12.5,
        )
        self.assertTrue(saved["id"])
        self.assertTrue(saved["audio_url"].endswith(f"/{saved['id']}"))
        row = get_practice_audio_row(self.conn, saved["id"], student_id="2025001")
        self.assertIsNotNone(row)
        self.assertEqual(row["question_text"], "Do you work or are you a student?")
        path = resolve_practice_audio_file(self.db_path, row["audio_path"])
        self.assertIsNotNone(path)
        self.assertEqual(path.read_bytes(), payload)

    def test_student_cannot_read_others(self):
        saved = save_practice_audio(
            self.conn,
            student_id="2025001",
            audio_bytes=b"y" * 800,
            audio_dir=self.audio_dir,
        )
        denied = get_practice_audio_row(
            self.conn, saved["id"], student_id="2025002", allow_teacher=False
        )
        self.assertIsNone(denied)
        teacher = get_practice_audio_row(
            self.conn, saved["id"], student_id="teacher1", allow_teacher=True
        )
        self.assertIsNotNone(teacher)

    def test_reject_path_traversal(self):
        self.assertIsNone(
            resolve_practice_audio_file(self.db_path, "../secrets/ai.env")
        )
        self.assertIsNone(
            resolve_practice_audio_file(
                self.db_path, "practice_recordings/../../config/ai.env"
            )
        )

    def test_update_report(self):
        saved = save_practice_audio(
            self.conn,
            student_id="2025001",
            audio_bytes=b"r" * 900,
            audio_dir=self.audio_dir,
            question_text="Do you work or are you a student?",
        )
        updated = update_practice_report(
            self.conn,
            audio_id=saved["id"],
            student_id="2025001",
            report={"scores": {"FC": 6, "LR": 6, "GRA": 6, "PR": 6, "overall": 6.0}},
            meta_patch={"overall": 6.0, "transcript": "I am a student."},
        )
        self.assertEqual(updated["report"]["scores"]["overall"], 6.0)
        self.assertEqual(updated["meta"]["transcript"], "I am a student.")
        self.assertTrue(updated["audio_url"].endswith(f"/{saved['id']}"))

    def test_attempt_and_download_name(self):
        q = "Do you work or are you a student?"
        first = save_practice_audio(
            self.conn,
            student_id="2025001",
            audio_bytes=b"a" * 900,
            audio_dir=self.audio_dir,
            question_text=q,
        )
        second = save_practice_audio(
            self.conn,
            student_id="2025001",
            audio_bytes=b"b" * 900,
            audio_dir=self.audio_dir,
            question_text=q,
        )
        self.assertEqual(first["attempt_no"], 1)
        self.assertEqual(second["attempt_no"], 2)
        self.assertEqual(
            first["download_filename"],
            build_download_filename(question_text=q, attempt_no=1, ext=".webm"),
        )
        self.assertIn("第2遍", second["download_filename"])
        self.assertEqual(first["retention_hours"], DEFAULT_RETENTION_HOURS)
        self.assertFalse(is_practice_audio_expired(first["created_at"]))

    def test_cleanup_removes_old(self):
        saved = save_practice_audio(
            self.conn,
            student_id="2025001",
            audio_bytes=b"z" * 900,
            audio_dir=self.audio_dir,
        )
        path = resolve_practice_audio_file(self.db_path, saved["audio_path"])
        self.assertTrue(path.exists())
        # force old mtime（超过 48 小时）
        import os
        import time

        old = time.time() - 50 * 3600
        os.utime(path, (old, old))
        # Windows：先关本测试连接，避免 cleanup 再开库时文件锁冲突
        self.conn.close()
        removed = cleanup_old_practice_audio(self.db_path, self.audio_dir, hours=48)
        self.assertGreaterEqual(removed, 1)
        self.assertFalse(path.exists())
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row


if __name__ == "__main__":
    unittest.main()
