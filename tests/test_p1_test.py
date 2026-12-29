"""口语 P1 过关测试。"""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import p1_test as pt  # noqa: E402
from test_v2_progress_api import _connect  # noqa: E402
from v2_progress_api import build_route_facts  # noqa: E402

UNIT = "speaking_p1_u01"


def _ai(on_topic=True, missing=()):
    def ai(_s, _u):
        return json.dumps({"on_topic": on_topic, "steps": [{"ok": i not in missing} for i in range(4)]})
    return ai


class P1Test(unittest.TestCase):
    def test_grading_rules(self) -> None:
        bank = pt._questions()
        self.assertEqual(len(bank), 174)
        for q in bank.values():
            self.assertEqual(len(q["steps"]), 4)
            self.assertTrue(all(s in pt._STEP_MEANING for s in q["steps"]))
            self.assertGreaterEqual(pt._word_count(q["sample"]), pt.MIN_WORDS, q["key"])
        q = bank["shishi:1"]
        self.assertTrue(pt.grade_answer(q, q["sample"], ai=_ai())["passed"])
        self.assertFalse(pt.grade_answer(q, q["sample"], ai=_ai(on_topic=False))["passed"])
        r = pt.grade_answer(q, q["sample"], ai=_ai(missing=(2,)))
        self.assertFalse(r["passed"])
        self.assertFalse(r["steps"][2]["ok"])
        self.assertFalse(pt.grade_answer(q, "Yes I went there last week with my mum.", ai=_ai())["passed"])

        def down(_s, _u):
            raise RuntimeError("down")
        self.assertFalse(pt.grade_answer(q, "", ai=down)["passed"])
        with self.assertRaises(pt.GraderUnavailable):
            pt.grade_answer(q, q["sample"], ai=down)

    def _run(self, conn, unit, fails):
        r = pt.start_round(conn, "s1", unit)
        out = None
        for n, it in enumerate(r["items"]):
            body = {"unit_id": unit, "round_id": r["round_id"], "key": it["key"],
                    "transcript": pt._questions()[it["key"]]["sample"], "duration_seconds": 30}
            out = pt.submit_answer(conn, "s1", body, ai=_ai(missing=(3,) if n < fails else ()))
            if n == 0:
                self.assertEqual(pt.start_round(conn, "s1", unit)["round_id"], r["round_id"])
                with self.assertRaises(ValueError):
                    pt.submit_answer(conn, "s1", body, ai=_ai())
        return r, out

    def test_round(self) -> None:
        conn = _connect()
        conn.execute("DELETE FROM pass_standards WHERE module_type='speaking_p1'")
        conn.execute("INSERT INTO pass_standards (module_type, module_name, score_6, score_6_5, score_7, is_active) "
                     "VALUES ('speaking_p1', '口语P1', 5.5, 6, 6.5, 1)")
        self.assertEqual(build_route_facts(conn, "s1")["pass_thresholds"]["speaking_p1"], 80)
        r1, failed = self._run(conn, UNIT, 2)
        self.assertEqual((len(r1["items"]), r1["pass_count"]), (5, 4))
        self.assertFalse(failed["unit_passed"])
        r2, passed = self._run(conn, UNIT, 1)
        self.assertNotEqual(r1["round_id"], r2["round_id"])
        self.assertTrue(passed["unit_passed"])
        self.assertEqual(passed["unit_score"], 80)
        attempts = build_route_facts(conn, "s1")["test_attempts"]
        self.assertEqual([(x["unit_id"], x["passed"]) for x in attempts], [(UNIT, False), (UNIT, True)])
        last, out = self._run(conn, "speaking_p1_u18", 1)
        self.assertEqual((len(last["items"]), last["pass_count"]), (4, 3))
        self.assertTrue(out["unit_passed"])


if __name__ == "__main__":
    unittest.main()
