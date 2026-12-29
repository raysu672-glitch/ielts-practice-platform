"""口语 P2 素材背诵测试：判分与闯关记录。"""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "scripts"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import p2_material_test as p2t  # noqa: E402
from task_api import SPEAKING_P2_MATERIALS, put_plan_draft  # noqa: E402
from test_v2_progress_api import _connect  # noqa: E402
from v2_progress_api import build_route_facts  # noqa: E402


def _steps(mid: str = "spirit-1"):
    return p2t.pack_steps(p2t.load_pack(mid))


def _full(mid: str = "spirit-1") -> str:
    return " ".join(s["en"].replace("him/her", "her").replace("he/she", "she") for s in _steps(mid))


class P2MaterialTest(unittest.TestCase):
    def test_full_recitation_passes_every_material(self) -> None:
        for mid, _ in SPEAKING_P2_MATERIALS:
            steps = _steps(mid)
            res = p2t.grade(steps, _full(mid), ai=None)
            self.assertTrue(res["passed"], mid)
            for i in range(len(steps)):
                partial = " ".join(s["en"] for j, s in enumerate(steps) if j != i)
                miss = p2t.grade(steps, partial, ai=None)
                self.assertFalse(miss["passed"], f"{mid} 缺第 {i + 1} 步")
                self.assertFalse(miss["steps"][i]["ok"])
            swapped = [steps[1]["en"], steps[0]["en"]] + [s["en"] for s in steps[2:]]
            res = p2t.grade(steps, " ".join(swapped), ai=None)
            self.assertFalse(res["order_ok"], mid)
            self.assertFalse(res["passed"], mid)

    def test_each_material_has_own_cues(self) -> None:
        seen = set()
        for mid, _ in SPEAKING_P2_MATERIALS:
            pack = p2t.load_pack(mid)
            for steps in [pack["steps"]] + [v["steps"] for v in pack.get("variants") or []]:
                labels = tuple(s["label"] for s in steps)
                self.assertNotIn("说这不是一下子的事", labels)
                self.assertNotIn(labels, seen)
                seen.add(labels)

    def test_materials_last_at_least_30_seconds(self) -> None:
        for mid, _ in SPEAKING_P2_MATERIALS:
            if mid == "spirit-gain":
                continue
            pack = p2t.load_pack(mid)
            for steps in [pack["steps"]] + [v["steps"] for v in pack.get("variants") or []]:
                words = sum(len(s["en"].split()) for s in steps)
                self.assertTrue(80 <= words <= 90, f"{mid}: {words}")

    def test_skipping_a_sentence_inside_a_step_fails(self) -> None:
        for mid, _ in SPEAKING_P2_MATERIALS:
            steps = _steps(mid)
            for i, s in enumerate(steps):
                parts = s["en"].split(". ")
                if len(parts) < 2 or len(parts[-1].split()) < 7:
                    continue
                said = [x["en"] for x in steps]
                said[i] = ". ".join(parts[:-1]) + "."
                res = p2t.grade(steps, " ".join(said), ai=None)
                self.assertFalse(res["steps"][i]["ok"], f"{mid} 第 {i + 1} 步")

    def test_gain_has_three_steps(self) -> None:
        self.assertEqual(len(_steps("spirit-gain")), 3)

    def test_ai_grading_and_fallback(self) -> None:
        steps = _steps()

        def ai(_s, _u):
            return json.dumps({"steps": [{"ok": True, "quality": 0.8, "quote": s["en"]} for s in steps]})

        res = p2t.grade(steps, _full(), ai=ai)
        self.assertEqual(res["grader"], "ai")
        self.assertTrue(res["passed"])
        self.assertFalse(p2t.grade(steps, "hello world banana", ai=ai)["passed"])

        def broken(_s, _u):
            raise RuntimeError("down")

        self.assertEqual(p2t.grade(steps, _full(), ai=broken)["grader"], "lexical")

    def test_attempt_without_plan_reaches_map(self) -> None:
        conn = _connect()
        res = p2t.handle_attempt(conn, "s1", {"material_id": "spirit-4", "transcript": _full("spirit-4"),
                                              "variant_id": "v1", "duration_seconds": 30}, ai=None)
        self.assertTrue(res["passed"])
        facts = build_route_facts(conn, "s1")
        self.assertEqual(facts["test_attempts"][0]["unit_id"], "speaking_p2_mat_spirit-4")
        self.assertEqual(facts["pass_thresholds"]["speaking_p2_material"], 80.0)
        self.assertIn("p2test=1", facts["module_test_urls"]["speaking_p2_material"])

    def test_attempt_updates_plan_tests(self) -> None:
        conn = _connect()
        a, b = "speaking_p2_mat_spirit-1", "speaking_p2_mat_spirit-2"
        put_plan_draft(conn, "s1", [
            {"item_type": "study", "unit_id": a},
            {"item_type": "study", "unit_id": b},
            {"item_type": "test", "test_unit_ids": [a], "module_type": "speaking_p2_material"},
            {"item_type": "test", "test_unit_ids": [a, b], "module_type": "speaking_p2_material"},
        ])

        def passed():
            return {r["test_unit_ids"]: r["test_passed"] for r in conn.execute(
                "SELECT test_unit_ids, test_passed FROM plan_items WHERE item_type='test'")}

        p2t.handle_attempt(conn, "s1", {"material_id": "spirit-1", "transcript": _full()}, ai=None)
        state = passed()
        self.assertEqual(state[json.dumps([a])], 1)
        self.assertEqual(state[json.dumps([a, b])], 0)
        p2t.handle_attempt(conn, "s1", {"material_id": "spirit-2", "transcript": _full("spirit-2")}, ai=None)
        self.assertEqual(passed()[json.dumps([a, b])], 1)

    def test_practice_does_not_record(self) -> None:
        conn = _connect()
        v = p2t.pack_steps(p2t.load_pack("spirit-4"), "v1")
        res = p2t.handle_attempt(conn, "s1", {"material_id": "spirit-4", "practice": True, "variant_id": "v1",
                                              "step_index": 0, "transcript": v[0]["en"]}, ai=None)
        self.assertTrue(res["steps"][0]["ok"])
        self.assertEqual(conn.execute("SELECT COUNT(*) FROM test_records").fetchone()[0], 0)
        with self.assertRaises(ValueError):
            p2t.handle_attempt(conn, "s1", {"material_id": "nope", "transcript": "hi"}, ai=None)


if __name__ == "__main__":
    unittest.main()
