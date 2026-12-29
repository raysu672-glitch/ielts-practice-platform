"""口语复合句过关测试。"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import complex_test as ct  # noqa: E402
from task_api import load_complex_bank, seed_mvp_units  # noqa: E402
from test_v2_progress_api import _connect  # noqa: E402
from v2_progress_api import build_route_facts  # noqa: E402

UNIT = "speaking_complex_pattern_p1"


class ComplexTest(unittest.TestCase):
    def test_bank_and_titles(self) -> None:
        bank = load_complex_bank()
        self.assertEqual(len(bank), 17)
        self.assertTrue(all(len(u["items"]) == 10 for u in bank.values()))
        conn = _connect()
        conn.execute("UPDATE task_units SET title='复合句 · 句型p1' WHERE unit_id=?", (UNIT,))
        seed_mvp_units(conn)
        row = conn.execute("SELECT title FROM task_units WHERE unit_id=?", (UNIT,)).fetchone()
        self.assertEqual(row["title"], "复合句 · 形式主语")

    def test_every_reference_sentence_passes(self) -> None:
        for unit in load_complex_bank().values():
            for i, item in enumerate(unit["items"]):
                r = ct.grade_sentence(unit, i, item["en"])
                self.assertTrue(r["passed"], (unit["id"], i, r))
                self.assertTrue(12 <= ct.time_limit(item["en"]) <= 30)

    def test_grading_rules(self) -> None:
        bank = load_complex_bank()
        p1 = bank["p1"]
        ok = "It's cheerful and enjoyable for me to hang out with my besties in the shopping mall on weekends"
        self.assertTrue(ct.grade_sentence(p1, 0, ok)["passed"])
        no_skeleton = "Hanging out with my besties in the shopping mall at weekends is cheerful and enjoyable"
        r = ct.grade_sentence(p1, 0, no_skeleton)
        self.assertFalse(r["passed"])
        self.assertIn("骨架", r["note"])
        self.assertFalse(ct.grade_sentence(p1, 0, "It is fun for me to play football")["passed"])
        self.assertFalse(ct.grade_sentence(p1, 0, p1["items"][4]["en"])["passed"])
        self.assertFalse(ct.grade_sentence(p1, 0, "")["passed"])
        a1 = bank["a1"]
        self.assertTrue(ct.grade_sentence(a1, 0, "I'm a big fan of movies.")["passed"])
        self.assertFalse(ct.grade_sentence(a1, 0, "I really like movies.")["passed"])
        self.assertFalse(ct.grade_sentence(a1, 0, "I'm a big fan of music.")["passed"])
        p6 = bank["p6"]
        self.assertFalse(ct.grade_sentence(p6, 1, "My father and I went to Hainan and spend our holiday")["passed"])

    def _run(self, conn, fails: int):
        bank = load_complex_bank()["p1"]
        r = ct.start_round(conn, "s1", UNIT)
        self.assertEqual(len(r["items"]), 5)
        self.assertNotIn("en", r["items"][0])
        self.assertNotIn("name", r)
        out = None
        for n, it in enumerate(r["items"]):
            text = "I don't know" if n < fails else bank["items"][it["index"]]["en"]
            out = ct.submit_answer(conn, "s1", {"unit_id": UNIT, "round_id": r["round_id"],
                                                "index": it["index"], "transcript": text, "duration_seconds": 8})
            if n == 0:
                self.assertEqual(ct.start_round(conn, "s1", UNIT)["round_id"], r["round_id"])
                with self.assertRaises(ValueError):
                    ct.submit_answer(conn, "s1", {"unit_id": UNIT, "round_id": r["round_id"],
                                                  "index": it["index"], "transcript": text})
        return r, out

    def test_round_pass_and_fail(self) -> None:
        conn = _connect()
        r1, failed = self._run(conn, 2)
        self.assertFalse(failed["unit_passed"])
        self.assertIn("en", failed["round"]["items"][0])
        r2, passed = self._run(conn, 1)
        self.assertNotEqual(r1["round_id"], r2["round_id"])
        self.assertTrue(passed["unit_passed"])
        self.assertEqual(passed["unit_score"], 80)
        attempts = build_route_facts(conn, "s1")["test_attempts"]
        self.assertEqual([(x["unit_id"], x["passed"]) for x in attempts], [(UNIT, False), (UNIT, True)])


if __name__ == "__main__":
    unittest.main()
