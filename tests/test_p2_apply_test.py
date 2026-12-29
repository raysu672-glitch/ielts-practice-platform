"""口语 P2 套题过关测试。"""

from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import p2_apply_test as pat  # noqa: E402
from task_api import EXPECTED_TASK_UNIT_COUNTS, SPEAKING_P2_APPLY_QUESTION_COUNT, load_p2_questions, seed_mvp_units  # noqa: E402
from test_v2_progress_api import _connect  # noqa: E402
from v2_progress_api import build_route_facts  # noqa: E402

UNIT = "speaking_p2_apply_u01"


def _ai(**over):
    def ai(_s, user):
        n = int(re.search(r"cues 必须正好 (\d+) 项", user).group(1))
        data = {"on_topic": True, "cues": [{"ok": True}] * n, "material_fit": True, "material_linked": True}
        data.update(over)
        return json.dumps(data)
    return ai


def _q(i):
    return load_p2_questions()[i]


class P2ApplyTest(unittest.TestCase):
    def test_all_questions_are_units(self) -> None:
        self.assertEqual(SPEAKING_P2_APPLY_QUESTION_COUNT, len(load_p2_questions()))
        self.assertEqual(EXPECTED_TASK_UNIT_COUNTS["speaking_p2_apply"], 13)
        conn = _connect()
        conn.execute("DELETE FROM task_units WHERE unit_id='speaking_p2_apply_u13'")
        conn.execute("UPDATE task_units SET study_url='x&to=55' WHERE unit_id='speaking_p2_apply_u12'")
        seed_mvp_units(conn)
        row = conn.execute("SELECT study_url FROM task_units WHERE unit_id='speaking_p2_apply_u13'").fetchone()
        self.assertTrue(row["study_url"].endswith("from=60&to=62"))

    def test_grading_rules(self) -> None:
        q = _q(0)
        ans = q["sampleEn"]
        self.assertTrue(pat.grade_answer(q, ans, 90, ai=_ai())["passed"])
        self.assertFalse(pat.grade_answer(q, ans, 40, ai=_ai())["passed"])
        self.assertFalse(pat.grade_answer(q, ans, 90, ai=_ai(on_topic=False))["passed"])
        unlinked = ans.split(q["spiritEnSteps"][-1])[0]
        self.assertFalse(pat.grade_answer(q, unlinked, 90, ai=_ai(material_linked=False))["passed"])
        cues = [{"ok": True}] * (len(q["cuePoints"]) - 1) + [{"ok": False}]
        self.assertFalse(pat.grade_answer(q, ans, 90, ai=_ai(cues=cues))["passed"])
        no_mat = ans.split(q["spiritEn"][:30])[0]
        self.assertFalse(pat.grade_answer(q, no_mat + " " + no_mat, 90, ai=_ai())["passed"])

        def down(_s, _u):
            raise RuntimeError("down")
        with self.assertRaises(pat.GraderUnavailable):
            pat.grade_answer(q, ans, 90, ai=down)

    def test_round_keeps_passed_question(self) -> None:
        conn = _connect()
        r = pat.start_round(conn, "s1", UNIT)
        self.assertEqual(len(r["items"]), 2)
        a, b = (it["index"] for it in r["items"])
        self.assertTrue(0 <= a < 5 and 0 <= b < 5 and a != b)

        def send(i, ai):
            return pat.submit_answer(conn, "s1", {"unit_id": UNIT, "round_id": r["round_id"], "index": i,
                                                  "transcript": _q(i)["sampleEn"], "duration_seconds": 90}, ai=ai)

        self.assertTrue(send(a, _ai())["passed"])
        self.assertEqual(build_route_facts(conn, "s1")["test_attempts"], [])
        self.assertFalse(send(b, _ai(on_topic=False))["passed"])
        again = pat.start_round(conn, "s1", UNIT)
        self.assertEqual(again["round_id"], r["round_id"])
        self.assertTrue(again["items"][0]["passed"])
        with self.assertRaises(ValueError):
            send(a, _ai())
        done = send(b, _ai())
        self.assertTrue(done["round"]["done"])
        attempts = build_route_facts(conn, "s1")["test_attempts"]
        self.assertEqual([(x["unit_id"], x["passed"]) for x in attempts], [(UNIT, False), (UNIT, True)])
        self.assertNotEqual(pat.start_round(conn, "s1", UNIT)["round_id"], r["round_id"])


if __name__ == "__main__":
    unittest.main()
