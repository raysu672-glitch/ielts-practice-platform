"""闯关地图单元测试成绩回写：不依赖计划里有没有单测条目。"""
from __future__ import annotations

import json
import math
import sqlite3
from typing import Any

from p2_material_test import DEFAULT_THRESHOLD, record_unit_attempt
from student_api import apply_wrong_item_results, threshold_for_module
from task_api import GENDU_MODULE, GENDU_PASS_SCORE, ensure_task_tables, seed_mvp_units

UNIT_TEST_MODULES = frozenset({
    "dictation",
    "listening_basic",
    "reading_synonym",
    "listening_synonym",
    "sentence",
    "writing_phrase",
    "writing_translate",
    GENDU_MODULE,
})
WRONG_ITEM_MODULES = frozenset({
    "reading_synonym", "listening_synonym", "sentence", "writing_phrase", "writing_translate",
})


def _num(value: Any, default: float | None = None) -> float:
    try:
        n = float(value)
    except (TypeError, ValueError):
        n = math.nan
    if math.isfinite(n):
        return n
    if default is None:
        raise ValueError("参数无效")
    return default


def _ref(raw: Any) -> dict[str, Any]:
    try:
        ref = json.loads(raw or "{}")
    except (TypeError, ValueError):
        return {}
    return ref if isinstance(ref, dict) else {}


def _find_unit(conn: sqlite3.Connection, payload: dict[str, Any]) -> sqlite3.Row:
    ensure_task_tables(conn)
    seed_mvp_units(conn)
    unit_id = str(payload.get("unit_id") or "").strip()
    lesson_id = str(payload.get("lesson_id") or "").strip()
    sql = "SELECT unit_id, module_type, title, content_ref FROM task_units WHERE is_active=1 AND "
    if unit_id:
        row = conn.execute(sql + "unit_id=?", (unit_id,)).fetchone()
    elif lesson_id:
        row = next((r for r in conn.execute(sql + "module_type=?", (GENDU_MODULE,))
                    if str(_ref(r["content_ref"]).get("lessonId") or "") == lesson_id), None)
    else:
        row = None
    if not row:
        raise ValueError("未知的闯关单元")
    if row["module_type"] not in UNIT_TEST_MODULES:
        raise ValueError("该单元不支持这种方式提交成绩")
    return row


def handle(conn: sqlite3.Connection, student_id: str, payload: dict[str, Any]) -> dict[str, Any]:
    unit = _find_unit(conn, payload)
    unit_id, module_type = str(unit["unit_id"]), str(unit["module_type"])
    score = _num(payload.get("score"))
    if not 0 <= score <= 100:
        raise ValueError("分数须在 0–100")
    total = max(0, int(_num(payload.get("total_count"), 0)))
    correct = min(total, max(0, int(_num(payload.get("correct_count"), 0))))
    duration = max(0, int(_num(payload.get("duration_seconds"), 0)))
    if total <= 0:
        raise ValueError("没有作答内容")

    details: dict[str, Any] = {"v2_unit_id": unit_id}
    if module_type == GENDU_MODULE:
        lesson_id = str(_ref(unit["content_ref"]).get("lessonId") or "")
        if str(payload.get("lesson_id") or "") != lesson_id:
            raise ValueError("跟读课文与本单元不一致")
        speed = _num(payload.get("speed"), 0)
        threshold = float(GENDU_PASS_SCORE)
        passed = score >= threshold and speed >= 1
        out = {"unit_id": unit_id, "score": score, "threshold": threshold, "passed": passed, "recorded": passed}
        # 跟读是反复练习，只把达标的那次记成过关
        if not passed:
            return out
        details.update(lesson_id=lesson_id, speed=speed)
        title = f"{unit['title']} 跟读"
    else:
        t = threshold_for_module(conn, student_id, module_type)
        threshold = float(t) if t is not None else float(DEFAULT_THRESHOLD)
        passed = score >= threshold
        out = {"unit_id": unit_id, "score": score, "threshold": threshold, "passed": passed, "recorded": True}
        items = payload.get("details")
        if isinstance(items, list):
            details["items"] = items[:200]
        title = f"{unit['title']} 测试"

    record_unit_attempt(
        conn, student_id, unit_id, module_type, title,
        {"score": score, "threshold": threshold, "passed": passed, "correct_count": correct, "total_count": total},
        details, duration,
    )
    wrong = payload.get("wrong_items")
    if module_type in WRONG_ITEM_MODULES and isinstance(wrong, list) and wrong:
        apply_wrong_item_results(
            conn, student_id, module_type, [w for w in wrong[:500] if isinstance(w, dict)],
            source_unit_id=unit_id,
        )
    return out
