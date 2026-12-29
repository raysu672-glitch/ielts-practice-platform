"""闯关地图单元测试成绩回写。"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import v2_unit_test as ut  # noqa: E402
from task_api import ensure_task_tables, seed_mvp_units  # noqa: E402
from test_v2_progress_api import _connect  # noqa: E402
from v2_progress_api import build_route_facts  # noqa: E402


class V2UnitTest(unittest.TestCase):
    def setUp(self) -> None:
        self.conn = _connect()
        ensure_task_tables(self.conn)
        seed_mvp_units(self.conn)

    def _unit(self, module_type: str) -> str:
        return self.conn.execute(
            "SELECT unit_id FROM task_units WHERE module_type=? ORDER BY unit_no LIMIT 1", (module_type,)
        ).fetchone()["unit_id"]

    def test_records_every_module_without_plan(self) -> None:
        for mt in sorted(ut.UNIT_TEST_MODULES - {ut.GENDU_MODULE}):
            uid = self._unit(mt)
            low = ut.handle(self.conn, "s1", {"unit_id": uid, "score": 10, "correct_count": 1, "total_count": 10})
            high = ut.handle(self.conn, "s1", {"unit_id": uid, "score": 100, "correct_count": 10, "total_count": 10})
            self.assertFalse(low["passed"], mt)
            self.assertTrue(high["passed"], mt)
        attempts = build_route_facts(self.conn, "s1")["test_attempts"]
        self.assertEqual(len(attempts), 2 * (len(ut.UNIT_TEST_MODULES) - 1))
        self.assertTrue(all(a.get("unit_id") for a in attempts))

    def test_wrong_items_go_to_unit(self) -> None:
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS wrong_items (id INTEGER PRIMARY KEY, student_id TEXT, module_type TEXT, "
            "item_key TEXT, title TEXT, payload TEXT, wrong_count INTEGER, correct_streak INTEGER, "
            "last_tested TEXT, is_mastered INTEGER)"
        )
        uid = self._unit("writing_translate")
        ut.handle(self.conn, "s1", {
            "unit_id": uid, "score": 0, "correct_count": 0, "total_count": 1,
            "wrong_items": [{"item_key": "1", "title": "x", "payload": {}, "is_correct": False}],
        })
        row = self.conn.execute("SELECT source_unit_id FROM wrong_items WHERE student_id='s1'").fetchone()
        self.assertEqual(row["source_unit_id"], uid)

    def test_gendu_needs_speed_and_70(self) -> None:
        self.assertEqual(build_route_facts(self.conn, "s1")["pass_thresholds"][ut.GENDU_MODULE], 70)
        base = {"lesson_id": "C4T1S1", "correct_count": 70, "total_count": 100}
        self.assertFalse(ut.handle(self.conn, "s1", {**base, "score": 90, "speed": 0.9})["recorded"])
        self.assertFalse(ut.handle(self.conn, "s1", {**base, "score": 69, "speed": 1})["recorded"])
        out = ut.handle(self.conn, "s1", {**base, "score": 70, "speed": 1})
        self.assertTrue(out["recorded"])
        self.assertEqual(out["unit_id"], "listening_gendu_c4t1s1")
        attempts = build_route_facts(self.conn, "s1")["test_attempts"]
        self.assertEqual([(a["unit_id"], a["passed"]) for a in attempts], [("listening_gendu_c4t1s1", True)])
        with self.assertRaises(ValueError):
            ut.handle(self.conn, "s1", {**base, "unit_id": "listening_p4_u01", "score": 90, "speed": 1})

    def test_rejects_bad_input(self) -> None:
        uid = self._unit("sentence")
        for body in (
            {"unit_id": "nope", "score": 50, "total_count": 5},
            {"unit_id": "speaking_p1_u01", "score": 100, "total_count": 5},
            {"unit_id": uid, "score": 101, "total_count": 5},
            {"unit_id": uid, "score": "nan", "total_count": 5},
            {"unit_id": uid, "score": 50, "total_count": 0},
        ):
            with self.assertRaises(ValueError):
                ut.handle(self.conn, "s1", body)


if __name__ == "__main__":
    unittest.main()
