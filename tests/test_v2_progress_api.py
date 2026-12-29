"""新版学习路线 /api/v2/progress/me 的原始事实。"""

from __future__ import annotations

import sqlite3
import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from task_api import (  # noqa: E402
    apply_draft_to_live,
    ensure_task_tables,
    put_plan_draft,
    seed_mvp_units,
    submit_stage_test,
)
from v2_progress_api import build_route_facts  # noqa: E402


def _connect() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.executescript(
        """
        CREATE TABLE students (
            student_id TEXT PRIMARY KEY, name TEXT NOT NULL,
            password TEXT NOT NULL DEFAULT 'x', target_score REAL DEFAULT 6.5,
            status TEXT DEFAULT 'active'
        );
        CREATE TABLE test_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT, student_id TEXT NOT NULL,
            module_type TEXT DEFAULT 'dictation', module_name TEXT DEFAULT '',
            test_type TEXT NOT NULL DEFAULT 'module_test', score REAL NOT NULL,
            correct_count INTEGER NOT NULL DEFAULT 0, total_count INTEGER NOT NULL DEFAULT 0,
            is_passed INTEGER NOT NULL, pass_threshold REAL NOT NULL,
            duration_seconds INTEGER DEFAULT 0, details TEXT DEFAULT '[]',
            started_at TEXT, ended_at TEXT,
            created_at TEXT DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
        );
        CREATE TABLE study_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT, student_id TEXT NOT NULL,
            module_type TEXT NOT NULL, module_name TEXT, session_kind TEXT DEFAULT 'study',
            plan_item_id INTEGER, unit_id TEXT, duration_seconds INTEGER NOT NULL DEFAULT 0,
            created_at TEXT
        );
        INSERT INTO students (student_id, name) VALUES ('s1', '测试生');
        CREATE TABLE pass_standards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            module_type TEXT UNIQUE NOT NULL,
            module_name TEXT NOT NULL,
            score_6 REAL DEFAULT 70,
            score_6_5 REAL DEFAULT 80,
            score_7 REAL DEFAULT 95,
            is_active INTEGER DEFAULT 1
        );
        INSERT INTO pass_standards (module_type, module_name, score_6, score_6_5, score_7)
        VALUES ('dictation', '听力1000词', 70, 80, 90);
        """
    )
    ensure_task_tables(conn)
    seed_mvp_units(conn)
    return conn


def _plan(conn: sqlite3.Connection, units: list[str], tests: list[list[str]]) -> None:
    items = [{"item_type": "study", "unit_id": u} for u in units]
    for covered in tests:
        items.append({"item_type": "test", "test_unit_ids": covered, "module_type": "dictation"})
    put_plan_draft(conn, "s1", items)


class RouteFactsTest(unittest.TestCase):
    def test_empty_plan(self) -> None:
        conn = _connect()
        facts = build_route_facts(conn, "s1")
        self.assertEqual(facts["source"], "platform_db")
        self.assertEqual(facts["plan_items"], [])
        self.assertTrue(facts["catalog_units"], "空计划也要带出全部关卡")
        self.assertTrue(any(u["unit_id"] == "dictation_u01" for u in facts["catalog_units"]))
        self.assertEqual(facts["student"]["name"], "测试生")
        self.assertEqual(facts["student"]["target_score"], 6.5)
        self.assertIn("dictation", facts["pass_thresholds"])
        self.assertEqual(facts["pass_thresholds"]["dictation"], 80.0)
        self.assertIn("writing_phrase", facts["module_test_urls"])
        self.assertTrue(facts["module_test_urls"]["writing_phrase"].startswith("/xiezuocihuoceshi/"))

    def test_plan_and_stage_attempts(self) -> None:
        conn = _connect()
        _plan(conn, ["dictation_u01", "dictation_u02"], [["dictation_u01"], ["dictation_u01", "dictation_u02"]])
        test_items = [
            r for r in conn.execute(
                "SELECT id, test_unit_ids FROM plan_items WHERE student_id='s1' AND item_type='test' ORDER BY sort_order"
            )
        ]
        single = next(r["id"] for r in test_items if r["test_unit_ids"].count("dictation") == 1)
        submit_stage_test(conn, "s1", single, 90, threshold=80)
        submit_stage_test(conn, "s1", single, 50, threshold=80)
        conn.execute(
            "INSERT INTO test_records (student_id, module_type, module_name, score, is_passed, pass_threshold) "
            "VALUES ('s1', 'dictation', '听力1000词', 95, 1, 80)"
        )

        facts = build_route_facts(conn, "s1")
        study = [i for i in facts["plan_items"] if i["item_type"] == "study"]
        self.assertEqual([i["unit_id"] for i in study], ["dictation_u01", "dictation_u02"])
        self.assertTrue(all(i["unit_title"] for i in study))
        self.assertTrue(all(i.get("study_url") for i in study), "学习项应带 study_url 供闯关地图跳转")
        self.assertEqual(study[0].get("content_ref", {}).get("groupIndex"), 0)
        self.assertEqual(study[1].get("content_ref", {}).get("groupIndex"), 1)
        tests = [i for i in facts["plan_items"] if i["item_type"] == "test"]
        self.assertEqual(sorted(len(t["test_unit_ids"]) for t in tests), [1, 2])
        self.assertEqual(len(facts["test_attempts"]), 2, "只带阶段测，不带模块测试")
        self.assertEqual([a["passed"] for a in facts["test_attempts"]], [True, False])
        self.assertTrue(all(a["test_title"] for a in facts["test_attempts"]))
        self.assertEqual(facts["module_names"]["dictation"], "听力1000词")
        catalog_ids = [u["unit_id"] for u in facts["catalog_units"]]
        self.assertIn("dictation_u01", catalog_ids)
        self.assertIn("dictation_u03", catalog_ids, "未排进计划的单元也要出现在全部关卡里")
        planned = next(u for u in facts["catalog_units"] if u["unit_id"] == "dictation_u01")
        self.assertEqual(planned.get("content_ref", {}).get("groupIndex"), 0)

    def test_p2_material_units_follow_current_bank(self) -> None:
        conn = _connect()
        conn.execute("DELETE FROM task_units WHERE module_type='speaking_p2_material'")
        for no, mid in enumerate(["yumeng", "sun"], start=1):
            conn.execute(
                "INSERT INTO task_units (unit_id, module_type, parent_module, unit_no, title, is_active) "
                "VALUES (?, 'speaking_p2_material', 'speaking', ?, ?, 1)",
                (f"speaking_p2_mat_{mid}", no, mid),
            )
        _plan(conn, ["speaking_p2_mat_yumeng", "speaking_p2_mat_sun"], [])
        apply_draft_to_live(conn, "s1")
        seed_mvp_units(conn)

        facts = build_route_facts(conn, "s1")
        mats = [u for u in facts["catalog_units"] if u["module_type"] == "speaking_p2_material"]
        self.assertEqual(len(mats), 9)
        self.assertEqual(mats[0]["content_ref"]["materialId"], "spirit-1")
        self.assertEqual(mats[0]["title"], "喜欢、放松、还想再来")
        self.assertIn("material=spirit-1", mats[0]["study_url"])
        self.assertEqual(mats[-1]["content_ref"]["materialId"], "spirit-gain")
        planned = [i["unit_id"] for i in facts["plan_items"] if i["item_type"] == "study"]
        self.assertEqual(planned, ["speaking_p2_mat_spirit-1", "speaking_p2_mat_spirit-2"])

    def test_speaking_p1_test_keeps_unit_question_keys(self) -> None:
        conn = _connect()
        _plan(
            conn,
            ["speaking_p1_u01", "speaking_p1_u02", "speaking_p1_u03"],
            [["speaking_p1_u01"], ["speaking_p1_u01", "speaking_p1_u02", "speaking_p1_u03"]],
        )
        facts = build_route_facts(conn, "s1")
        study = next(i for i in facts["plan_items"] if i["unit_id"] == "speaking_p1_u01")
        self.assertEqual(study["content_ref"]["questionKeys"][:2], ["shishi:1", "shishi:2"])
        self.assertEqual(len(study["content_ref"]["questionKeys"]), 10)
        unit_test = next(
            i for i in facts["plan_items"]
            if i["item_type"] == "test" and i["test_unit_ids"] == ["speaking_p1_u01"]
        )
        self.assertEqual(unit_test["content_ref"]["questionKeys"], study["content_ref"]["questionKeys"])
        self.assertEqual(unit_test["content_ref"]["scope_total"], 10)
        stage = next(
            i for i in facts["plan_items"]
            if i["item_type"] == "test" and len(i["test_unit_ids"]) == 3
        )
        self.assertEqual(len(stage["content_ref"]["questionKeys"]), 30)
        self.assertEqual(stage["content_ref"]["questionKeys"][0], "shishi:1")
        self.assertEqual(stage["content_ref"]["questionKeys"][-1], "shishi:30")

    def test_attempts_survive_plan_reapply(self) -> None:
        conn = _connect()
        _plan(conn, ["dictation_u01"], [["dictation_u01"]])
        tid = conn.execute("SELECT id FROM plan_items WHERE item_type='test'").fetchone()["id"]
        submit_stage_test(conn, "s1", tid, 90, threshold=80)
        _plan(conn, ["dictation_u01", "dictation_u02"], [["dictation_u01"]])
        apply_draft_to_live(conn, "s1")
        facts = build_route_facts(conn, "s1")
        test_item = next(i for i in facts["plan_items"] if i["item_type"] == "test")
        self.assertFalse(test_item["test_passed"], "重新应用清单会清零计划里的过关标记")
        self.assertEqual(len(facts["test_attempts"]), 1)
        self.assertEqual(facts["test_attempts"][0]["test_title"], test_item["test_title"] or "阶段测")


class WrongBookUnitScopeTest(unittest.TestCase):
    def test_wrong_items_tag_and_filter_by_unit(self) -> None:
        from student_api import apply_wrong_item_results, load_wrong_book_items

        conn = sqlite3.connect(":memory:")
        conn.row_factory = sqlite3.Row
        conn.executescript(
            """
            CREATE TABLE students (
                student_id TEXT PRIMARY KEY, name TEXT NOT NULL, password TEXT NOT NULL DEFAULT 'x'
            );
            INSERT INTO students (student_id, name) VALUES ('s1', '测');
            CREATE TABLE wrong_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL,
                module_type TEXT NOT NULL,
                item_key TEXT NOT NULL,
                title TEXT NOT NULL DEFAULT '',
                payload TEXT NOT NULL DEFAULT '{}',
                wrong_count INTEGER DEFAULT 1,
                correct_streak INTEGER DEFAULT 0,
                last_tested TEXT,
                is_mastered INTEGER DEFAULT 0,
                source_unit_id TEXT NOT NULL DEFAULT '',
                UNIQUE(student_id, module_type, item_key)
            );
            """
        )
        apply_wrong_item_results(
            conn,
            "s1",
            "writing_phrase",
            [{"item_key": "a1", "title": "A1", "is_correct": False}],
            source_unit_id="writing_phrase_u01",
        )
        apply_wrong_item_results(
            conn,
            "s1",
            "writing_phrase",
            [{"item_key": "b1", "title": "B1", "is_correct": False}],
            source_unit_id="writing_phrase_u02",
        )
        u1 = load_wrong_book_items(
            conn, "s1", "writing_phrase", source_unit_id="writing_phrase_u01"
        )
        self.assertEqual([i["item_key"] for i in u1], ["a1"])
        all_items = load_wrong_book_items(conn, "s1", "writing_phrase")
        self.assertEqual(sorted(i["item_key"] for i in all_items), ["a1", "b1"])

    def test_route_facts_include_account_wrong_books(self) -> None:
        from student_api import apply_wrong_word_results

        conn = _connect()
        conn.execute(
            """
            CREATE TABLE wrong_words (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL,
                module_type TEXT NOT NULL DEFAULT 'dictation',
                word TEXT NOT NULL,
                wrong_count INTEGER DEFAULT 1,
                correct_streak INTEGER DEFAULT 0,
                last_tested TEXT,
                is_mastered INTEGER DEFAULT 0,
                source_unit_id TEXT NOT NULL DEFAULT '',
                UNIQUE(student_id, module_type, word)
            )
            """
        )
        conn.execute("INSERT INTO students (student_id, name) VALUES ('s2', '另一人')")
        apply_wrong_word_results(
            conn, "s1", "dictation", [{"word": "apple", "is_correct": False}],
            source_unit_id="dictation_u01",
        )
        apply_wrong_word_results(
            conn, "s1", "dictation", [{"word": "banana", "is_correct": False}],
            source_unit_id="dictation_u02",
        )
        apply_wrong_word_results(
            conn, "s2", "dictation", [{"word": "secret", "is_correct": False}],
            source_unit_id="dictation_u01",
        )
        facts = build_route_facts(conn, "s1")
        self.assertEqual(facts["student"]["id"], "s1")
        books = facts["wrong_books"]
        self.assertEqual(books["student_id"], "s1")
        self.assertEqual(books["modules"]["dictation"]["count"], 2)
        self.assertEqual(books["modules"]["dictation"]["units"]["dictation_u01"], 1)
        self.assertEqual(books["modules"]["dictation"]["units"]["dictation_u02"], 1)
        other = build_route_facts(conn, "s2")
        self.assertEqual(other["wrong_books"]["student_id"], "s2")
        self.assertEqual(other["wrong_books"]["modules"]["dictation"]["count"], 1)
        self.assertNotIn("dictation_u02", other["wrong_books"]["modules"]["dictation"]["units"])


if __name__ == "__main__":
    unittest.main()
