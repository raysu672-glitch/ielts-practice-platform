"""新版学习路线（试验）：给学生端进度图提供原始事实。

只读、不改任何旧系统数据。三层进度（单元 → 科目阶段 → 总路线）和掌握度
都在前端 ``sources/v2-progress/progress_model.js`` 里由同一套规则推导，
服务端只负责把「全部关卡 + 计划清单 + 阶段测尝试记录 + 该生错题本计数」原样交出去，
避免两处口径漂移。错题本只返回当前会话学生自己的数据。

口径约束（见 ``docs/v2-pass-system-rules.md``）：
- 总路线 = 单元库里全部启用中的训练单元（``task_units.is_active=1``）。
- 计划清单仍原样带出，供标记该生已排单元、学习打勾和单测回写。
- 过关证据只来自测试；``study_completed``（学完打勾）原样带出，前端只作「已学」标记。
- ``plan_items.test_passed`` 会在助教重新应用清单时被清零，所以过关证据以
  ``test_records`` 为准；它没有 plan_item_id，只能按（科目, 阶段测标题）对上。
"""
from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone
from typing import Any

from student_api import load_wrong_book_scope
from task_api import GENDU_MODULE, GENDU_PASS_SCORE, _parse_json_list, ensure_task_tables


def _test_content_ref(conn: sqlite3.Connection, module_type: str, unit_ids: list[Any]) -> dict[str, Any]:
    """测试条目带上覆盖单元的题目范围，口语阶段测也不要退回整库。"""
    ids = [str(uid) for uid in (unit_ids or []) if uid]
    if not ids:
        return {}
    refs: list[dict[str, Any]] = []
    for uid in ids:
        row = conn.execute(
            "SELECT content_ref, module_type FROM task_units WHERE unit_id=?",
            (uid,),
        ).fetchone()
        if row:
            refs.append(_parse_content_ref(row["content_ref"]))
    mt = str(module_type or "")
    if mt == "speaking_p1" or (ids and all(uid.startswith("speaking_p1_") for uid in ids)):
        keys: list[str] = []
        seen: set[str] = set()
        for ref in refs:
            for key in ref.get("questionKeys") or []:
                text = str(key)
                if text and text not in seen:
                    seen.add(text)
                    keys.append(text)
        if keys:
            return {"questionKeys": keys, "scope_total": len(keys)}
    if len(refs) == 1:
        return refs[0]
    return {}


def _parse_content_ref(raw: Any) -> dict[str, Any]:
    if isinstance(raw, dict):
        return raw
    if isinstance(raw, str) and raw.strip():
        try:
            parsed = json.loads(raw)
            return parsed if isinstance(parsed, dict) else {}
        except json.JSONDecodeError:
            return {}
    return {}

FALLBACK_MODULE_NAMES = {
    "dictation": "听力1000词",
    "listening_basic": "听力基础词汇",
    "reading_synonym": "阅读同义替换",
    "listening_synonym": "听力同义替换",
    "sentence": "长难句分析",
    "writing_phrase": "写作词伙",
    "writing_translate": "写作句子翻译",
    "writing_correction": "作文批改",
    "speaking_p1": "口语P1",
    "speaking_complex": "口语复合句",
    "speaking_p2_material": "口语P2素材",
    "speaking_p2_apply": "口语P2套题",
    "listening_p4_speed": "听力跟读",
    "speaking": "口语练习",
}

# 与 tinglidanciceshi/js/modules.js 的 test_url 对齐，供闯关地图直达真实测试页
MODULE_TEST_URLS = {
    "dictation": "",  # 学生端内置听写测
    "listening_basic": "",
    "reading_synonym": "/tongyitihuanceshi/index.html?v=20261223synset",
    "listening_synonym": "/daanjutingxieceshi/index.html?v=20261215wb",
    "sentence": "/changnanjuceshi/index.html?v=20261215wb",
    "writing_phrase": "/xiezuocihuoceshi/index.html?v=20260920phrasealt",
    "writing_translate": "/juzifanyixinceshi/index.html?v=20260920grade",
    "listening_p4_speed": "/P4genduceshi/index.html",
    "speaking_p1": "/kouyulianxi/index.html?build=20261228p1test&part=p1&p1test=1",
    "speaking_complex": "/kouyulianxi/complex-sentences.html?complextest=1&cv=20261228complex",
    "speaking_p2_material": "/kouyulianxi/index.html?part=p2&mode=memorize&p2test=1",
    "speaking_p2_apply": "/kouyulianxi/index.html?part=p2&mode=apply&p2applytest=1",
    "speaking": "/kouyulianxi/index.html?build=20260827d",
}


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def _module_names(conn: sqlite3.Connection) -> dict[str, str]:
    names = dict(FALLBACK_MODULE_NAMES)
    try:
        for row in conn.execute("SELECT module_type, module_name FROM pass_standards"):
            if row["module_type"] and row["module_name"]:
                names[str(row["module_type"])] = str(row["module_name"])
    except sqlite3.OperationalError:
        pass
    return names


def _pass_thresholds(conn: sqlite3.Connection, target_score: float | None) -> dict[str, float]:
    """按学生目标分取该科过关线（score_6 / 6.5 / 7）。"""
    band = "score_6_5"
    if target_score is not None:
        if float(target_score) >= 7:
            band = "score_7"
        elif float(target_score) >= 6.5:
            band = "score_6_5"
        else:
            band = "score_6"
    out: dict[str, float] = {}
    try:
        for row in conn.execute(
            f"SELECT module_type, {band} AS thr FROM pass_standards WHERE is_active=1"
        ):
            if row["module_type"] is not None and row["thr"] is not None:
                out[str(row["module_type"])] = float(row["thr"])
    except sqlite3.OperationalError:
        pass
    if out.get("speaking_p1", 0.0) <= 9:
        out["speaking_p1"] = 80.0
    out[GENDU_MODULE] = float(GENDU_PASS_SCORE)
    out.setdefault("speaking_complex", 80.0)
    out.setdefault("speaking_p2_material", 80.0)
    out.setdefault("speaking_p2_apply", 80.0)
    return out


def build_route_facts(conn: sqlite3.Connection, student_id: str) -> dict[str, Any]:
    ensure_task_tables(conn)
    sid = str(student_id or "").strip()
    student = conn.execute(
        "SELECT student_id, name, target_score FROM students WHERE student_id=?",
        (sid,),
    ).fetchone()
    target_score = (
        float(student["target_score"])
        if student and student["target_score"] is not None
        else None
    )

    plan_rows = conn.execute(
        """
        SELECT p.id, p.sort_order, p.item_type, p.unit_id, p.module_type,
               p.test_unit_ids, p.test_title, p.status, p.study_completed,
               p.test_passed, p.created_at, u.title AS unit_title, u.unit_no,
               u.study_url AS unit_study_url, u.content_ref AS unit_content_ref
        FROM plan_items p
        LEFT JOIN task_units u ON u.unit_id = p.unit_id
        WHERE p.student_id=? AND p.status!='removed'
        ORDER BY p.sort_order, p.id
        """,
        (sid,),
    ).fetchall()
    plan_items = []
    applied_at = None
    for r in plan_rows:
        created = r["created_at"]
        if created and (applied_at is None or created > applied_at):
            applied_at = created
        if r["item_type"] == "study":
            content_ref = _parse_content_ref(r["unit_content_ref"])
        else:
            content_ref = _test_content_ref(conn, r["module_type"] or "", _parse_json_list(r["test_unit_ids"]))
        plan_items.append(
            {
                "id": int(r["id"]),
                "sort_order": int(r["sort_order"] or 0),
                "item_type": r["item_type"],
                "unit_id": r["unit_id"],
                "unit_title": r["unit_title"],
                "unit_no": r["unit_no"],
                "module_type": r["module_type"] or "",
                "test_unit_ids": _parse_json_list(r["test_unit_ids"]),
                "test_title": r["test_title"] or "",
                "status": r["status"],
                "study_completed": bool(r["study_completed"]),
                "test_passed": bool(r["test_passed"]),
                "study_url": (r["unit_study_url"] or "") if r["item_type"] == "study" else "",
                "content_ref": content_ref,
            }
        )

    attempts = []
    for r in conn.execute(
        """
        SELECT id, module_type, module_name, score, is_passed, pass_threshold, created_at,
               CASE WHEN details LIKE '%"v2_unit_id"%' THEN details ELSE NULL END AS unit_details
        FROM test_records
        WHERE student_id=? AND test_type='stage_test'
        ORDER BY created_at, id
        """,
        (sid,),
    ).fetchall():
        attempt = {
            "id": int(r["id"]),
            "module_type": r["module_type"] or "",
            "test_title": r["module_name"] or "",
            "score": float(r["score"]),
            "threshold": float(r["pass_threshold"]),
            "passed": bool(r["is_passed"]),
            "at": r["created_at"],
        }
        unit_id = _parse_content_ref(r["unit_details"]).get("v2_unit_id")
        if unit_id:
            attempt["unit_id"] = str(unit_id)
        attempts.append(attempt)

    catalog_units = [
        {
            "unit_id": r["unit_id"],
            "module_type": r["module_type"] or "",
            "unit_no": r["unit_no"],
            "title": r["title"] or r["unit_id"],
            "study_url": r["study_url"] or "",
            "content_ref": _parse_content_ref(r["content_ref"]),
            "test_url": r["test_url"] or "",
        }
        for r in conn.execute(
            """
            SELECT unit_id, module_type, unit_no, title, study_url, content_ref, test_url
            FROM task_units
            WHERE is_active=1
            ORDER BY module_type, unit_no, unit_id
            """
        ).fetchall()
    ]

    meta = conn.execute(
        "SELECT saved_ymd, effective_from FROM plan_draft_meta WHERE student_id=?",
        (sid,),
    ).fetchone()
    draft_n = conn.execute(
        "SELECT COUNT(*) AS c FROM plan_items_draft WHERE student_id=? AND status!='removed'",
        (sid,),
    ).fetchone()["c"]

    return {
        "source": "platform_db",
        "server_time": _utc_now_iso(),
        "student": {
            "id": sid,
            "name": student["name"] if student else "",
            "target_score": target_score,
        },
        "module_names": _module_names(conn),
        "module_test_urls": dict(MODULE_TEST_URLS),
        "pass_thresholds": _pass_thresholds(conn, target_score),
        "catalog_units": catalog_units,
        "plan_items": plan_items,
        "test_attempts": attempts,
        "wrong_books": load_wrong_book_scope(conn, sid),
        "plan_meta": {
            "applied_at": applied_at,
            "draft_pending": bool(draft_n),
            "draft_saved_ymd": meta["saved_ymd"] if meta and draft_n else None,
            "draft_effective_from": meta["effective_from"] if meta and draft_n else None,
        },
    }
