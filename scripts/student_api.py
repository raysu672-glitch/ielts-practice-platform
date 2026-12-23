"""Student-scoped API helpers (session identity is enforced by the caller)."""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from typing import Any, Optional  # noqa: F401 — Optional used below

from password_utils import hash_password

def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def as_bool(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value != 0
    if isinstance(value, str):
        return value.strip().lower() in {"1", "true", "yes", "on"}
    return bool(value)


def dumps_details(value: Any) -> str:
    if isinstance(value, str):
        return value
    return json.dumps(value if value is not None else [], ensure_ascii=False)


COUNT_MODULE_RE = re.compile(r"^(reading|listening)_p[1-4]$")
COUNT_MODULE_TARGETS = {
    "reading_p1": (9, 11, 12),
    "reading_p2": (8, 10, 10),
    "reading_p3": (6, 6, 8),
    "listening_p1": (8, 9, 9),
    "listening_p2": (7, 8, 9),
    "listening_p3": (4, 4, 5),
    "listening_p4": (4, 6, 7),
}


def is_count_score_module(module_type: str) -> bool:
    return bool(COUNT_MODULE_RE.match(str(module_type or "")))


def _student_target_band(conn: Any, student_id: str) -> float:
    try:
        row = conn.execute(
            "SELECT target_score FROM students WHERE student_id = ?",
            (student_id,),
        ).fetchone()
    except Exception:
        return 6.5
    if not row:
        return 6.5
    try:
        score = float(row["target_score"] if hasattr(row, "keys") else row[0] or 6.5)
    except (TypeError, ValueError):
        return 6.5
    if score in (6, 7):
        return score
    return 6.5


def threshold_for_module(conn: Any, student_id: str, module_type: str) -> Optional[float]:
    band = _student_target_band(conn, student_id)
    column = "score_7" if band == 7 else "score_6" if band == 6 else "score_6_5"
    try:
        row = conn.execute(
            f"SELECT {column} FROM pass_standards WHERE module_type = ?",
            (module_type,),
        ).fetchone()
    except Exception:
        row = None
    if row is not None:
        try:
            return float(row[column] if hasattr(row, "keys") else row[0])
        except (TypeError, ValueError, KeyError, IndexError):
            pass
    defaults = COUNT_MODULE_TARGETS.get(module_type)
    if not defaults:
        return None
    if band == 7:
        return float(defaults[2])
    if band == 6:
        return float(defaults[0])
    return float(defaults[1])


def norm_speaking_question_key(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(text or "").lower())


def upsert_speaking_best_score(
    conn: Any,
    student_id: str,
    question_text: str,
    score: float,
    *,
    part: str = "p1",
) -> dict[str, Any]:
    """Keep the highest Band for a student+question. Returns the stored row dict."""
    qtext = str(question_text or "").strip()
    key = norm_speaking_question_key(qtext)
    band = float(score)
    if not student_id or not key or band <= 0:
        raise ValueError("student_id / question / score 无效")
    part = str(part or "p1").strip() or "p1"
    now = utc_now()
    existing = conn.execute(
        """
        SELECT best_score, question_text FROM speaking_best_scores
        WHERE student_id = ? AND question_key = ?
        """,
        (student_id, key),
    ).fetchone()
    if existing is None:
        conn.execute(
            """
            INSERT INTO speaking_best_scores
                (student_id, question_key, question_text, part, best_score, updated_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (student_id, key, qtext, part, band, now),
        )
        best = band
    else:
        prev = float(existing["best_score"] if hasattr(existing, "keys") else existing[0])
        best = max(prev, band)
        stored_text = existing["question_text"] if hasattr(existing, "keys") else existing[1]
        final_text = qtext or (stored_text or "")
        conn.execute(
            """
            UPDATE speaking_best_scores
            SET best_score = ?, question_text = ?, part = ?, updated_at = ?
            WHERE student_id = ? AND question_key = ?
            """,
            (best, final_text, part, now, student_id, key),
        )
    conn.commit()
    return {
        "student_id": student_id,
        "question_key": key,
        "question_text": qtext,
        "part": part,
        "best_score": best,
    }


def _ingest_speaking_details(
    conn: Any,
    student_id: str,
    details: Any,
    fallback_score: Optional[float] = None,
) -> None:
    items = details
    if isinstance(items, str):
        try:
            items = json.loads(items)
        except json.JSONDecodeError:
            items = []
    if not isinstance(items, list):
        return
    for item in items:
        if not isinstance(item, dict):
            continue
        qtext = item.get("question") or item.get("q") or item.get("title") or ""
        overall = item.get("overall")
        if overall is None:
            overall = item.get("score")
        if overall is None:
            overall = fallback_score
        try:
            band = float(overall)
        except (TypeError, ValueError):
            continue
        if not qtext or band <= 0:
            continue
        try:
            upsert_speaking_best_score(conn, student_id, str(qtext), band, part="p1")
        except ValueError:
            continue


def backfill_speaking_best_from_test_records(conn: Any, student_id: str) -> None:
    rows = conn.execute(
        """
        SELECT score, details FROM test_records
        WHERE student_id = ? AND module_type = 'speaking'
        ORDER BY created_at ASC
        """,
        (student_id,),
    ).fetchall()
    for row in rows:
        details = row["details"] if hasattr(row, "keys") else row[1]
        score = row["score"] if hasattr(row, "keys") else row[0]
        try:
            fallback = float(score) if score is not None else None
        except (TypeError, ValueError):
            fallback = None
        _ingest_speaking_details(conn, student_id, details, fallback)


def load_speaking_best_scores(conn: Any, student_id: str) -> dict[str, float]:
    """Return {question_key: best_score}. Backfills from historical speaking test_records."""
    backfill_speaking_best_from_test_records(conn, student_id)
    rows = conn.execute(
        """
        SELECT question_key, best_score FROM speaking_best_scores
        WHERE student_id = ?
        """,
        (student_id,),
    ).fetchall()
    out: dict[str, float] = {}
    for row in rows:
        key = row["question_key"] if hasattr(row, "keys") else row[0]
        val = row["best_score"] if hasattr(row, "keys") else row[1]
        try:
            out[str(key)] = float(val)
        except (TypeError, ValueError):
            continue
    return out


def load_progress(conn: Any, student_id: str) -> dict[str, Any]:
    records = [
        dict(row)
        for row in conn.execute(
            "SELECT * FROM test_records WHERE student_id = ? ORDER BY created_at DESC",
            (student_id,),
        ).fetchall()
    ]
    sessions = [
        dict(row)
        for row in conn.execute(
            "SELECT * FROM study_sessions WHERE student_id = ? ORDER BY created_at DESC",
            (student_id,),
        ).fetchall()
    ]
    wrong_words = [
        dict(row)
        for row in conn.execute(
            """
            SELECT * FROM wrong_words
            WHERE student_id = ? AND is_mastered = 0
            ORDER BY last_tested DESC
            """,
            (student_id,),
        ).fetchall()
    ]
    for item in records + sessions:
        details = item.get("details")
        if isinstance(details, str):
            try:
                item["details"] = json.loads(details)
            except json.JSONDecodeError:
                pass
    for item in records:
        if "is_passed" in item:
            item["is_passed"] = bool(item["is_passed"])
    for item in wrong_words:
        item["is_mastered"] = bool(item.get("is_mastered"))
    return {
        "test_records": records,
        "study_sessions": sessions,
        "wrong_words": wrong_words,
        "wrong_book_counts": load_wrong_book_counts(conn, student_id),
    }


def load_test_records(conn: Any, student_id: str) -> list[dict[str, Any]]:
    rows = [
        dict(row)
        for row in conn.execute(
            "SELECT * FROM test_records WHERE student_id = ? ORDER BY created_at DESC",
            (student_id,),
        ).fetchall()
    ]
    for item in rows:
        if isinstance(item.get("details"), str):
            try:
                item["details"] = json.loads(item["details"])
            except json.JSONDecodeError:
                pass
        item["is_passed"] = bool(item.get("is_passed"))
    return rows


def load_standards(conn: Any) -> list[dict[str, Any]]:
    rows = [
        dict(row)
        for row in conn.execute(
            "SELECT * FROM pass_standards WHERE is_active = 1 ORDER BY module_type"
        ).fetchall()
    ]
    for item in rows:
        item["is_active"] = bool(item.get("is_active"))
    return rows


def change_password(conn: Any, student_id: str, new_password: str) -> Optional[str]:
    password = str(new_password or "").strip()
    if len(password) < 4:
        return "密码至少4位"
    conn.execute(
        """
        UPDATE students
        SET password = ?,
            is_password_changed = 1,
            updated_at = ?
        WHERE student_id = ?
        """,
        (hash_password(password), utc_now(), student_id),
    )
    conn.commit()
    return None


def insert_study_session(conn: Any, student_id: str, payload: dict[str, Any]) -> dict[str, Any]:
    now = utc_now()
    record = {
        "student_id": student_id,
        "module_type": str(payload.get("module_type") or payload.get("moduleType") or "dictation"),
        "module_name": payload.get("module_name") or payload.get("moduleName"),
        "session_kind": payload.get("session_kind") or payload.get("sessionKind") or "study",
        "words_tested": int(payload.get("words_tested") or payload.get("wordsTested") or 0),
        "initial_correct": int(payload.get("initial_correct") or payload.get("initialCorrect") or 0),
        "initial_wrong": int(payload.get("initial_wrong") or payload.get("initialWrong") or 0),
        "groups_completed": int(payload.get("groups_completed") or payload.get("groupsCompleted") or 0),
        "score_percent": payload.get("score_percent", payload.get("scorePercent")),
        "duration_seconds": max(0, int(round(float(payload.get("duration_seconds") or payload.get("durationSeconds") or 0)))),
        "details": dumps_details(payload.get("details")),
        "started_at": payload.get("started_at") or payload.get("startedAt"),
        "ended_at": payload.get("ended_at") or payload.get("endedAt") or now,
        "created_at": now,
    }
    if record["session_kind"] not in ("study", "test"):
        record["session_kind"] = "study"
    plan_item_id = payload.get("plan_item_id", payload.get("planItemId"))
    unit_id = payload.get("unit_id", payload.get("unitId"))
    cols = {r[1] for r in conn.execute("PRAGMA table_info(study_sessions)").fetchall()}
    has_plan_item = "plan_item_id" in cols
    has_unit_id = "unit_id" in cols
    if has_plan_item and has_unit_id:
        cur = conn.execute(
            """
            INSERT INTO study_sessions (
                student_id, module_type, module_name, session_kind,
                words_tested, initial_correct, initial_wrong, groups_completed,
                plan_item_id, unit_id,
                score_percent, duration_seconds, details, started_at, ended_at, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                record["student_id"],
                record["module_type"],
                record["module_name"],
                record["session_kind"],
                record["words_tested"],
                record["initial_correct"],
                record["initial_wrong"],
                record["groups_completed"],
                int(plan_item_id) if plan_item_id not in (None, "") else None,
                str(unit_id) if unit_id not in (None, "") else None,
                record["score_percent"],
                record["duration_seconds"],
                record["details"],
                record["started_at"],
                record["ended_at"],
                record["created_at"],
            ),
        )
    else:
        cur = conn.execute(
            """
            INSERT INTO study_sessions (
                student_id, module_type, module_name, session_kind,
                words_tested, initial_correct, initial_wrong, groups_completed,
                score_percent, duration_seconds, details, started_at, ended_at, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                record["student_id"],
                record["module_type"],
                record["module_name"],
                record["session_kind"],
                record["words_tested"],
                record["initial_correct"],
                record["initial_wrong"],
                record["groups_completed"],
                record["score_percent"],
                record["duration_seconds"],
                record["details"],
                record["started_at"],
                record["ended_at"],
                record["created_at"],
            ),
        )
    conn.commit()
    record["id"] = cur.lastrowid
    record["details"] = payload.get("details") or []
    return record


def insert_test_record(conn: Any, student_id: str, payload: dict[str, Any]) -> dict[str, Any]:
    now = utc_now()
    total_count = int(payload.get("total_count") or payload.get("totalCount") or 0)
    correct_count = int(payload.get("correct_count") or payload.get("correctCount") or 0)
    module_type = str(payload.get("module_type") or payload.get("moduleType") or "dictation")
    count_module = is_count_score_module(module_type)
    score = payload.get("score")
    if score is None:
        score = payload.get("score_percent", payload.get("scorePercent"))
    if count_module:
        score = float(correct_count)
    elif score is None:
        score = round(correct_count / total_count * 100, 2) if total_count > 0 else 0
        score = float(score)
    else:
        score = float(score)
    if "pass_threshold" in payload or "passThreshold" in payload:
        threshold = float(payload.get("pass_threshold") or payload.get("passThreshold") or 80)
    else:
        looked_up = threshold_for_module(conn, student_id, module_type)
        threshold = float(looked_up if looked_up is not None else 80)
    is_passed = payload.get("is_passed", payload.get("isPassed"))
    if is_passed is None:
        is_passed = (correct_count >= threshold) if count_module else (score >= threshold)
    record = {
        "student_id": student_id,
        "module_type": module_type,
        "module_name": payload.get("module_name") or payload.get("moduleName") or "听力1000词",
        "test_type": payload.get("test_type") or payload.get("testType") or "module_test",
        "score": score,
        "correct_count": correct_count,
        "total_count": total_count,
        "is_passed": 1 if as_bool(is_passed) else 0,
        "pass_threshold": threshold,
        "duration_seconds": max(0, int(round(float(payload.get("duration_seconds") or payload.get("durationSeconds") or 0)))),
        "details": dumps_details(payload.get("details")),
        "started_at": payload.get("started_at") or payload.get("startedAt"),
        "ended_at": payload.get("ended_at") or payload.get("endedAt") or now,
        "created_at": now,
    }
    cur = conn.execute(
        """
        INSERT INTO test_records (
            student_id, module_type, module_name, test_type, score,
            correct_count, total_count, is_passed, pass_threshold,
            duration_seconds, details, started_at, ended_at, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            record["student_id"],
            record["module_type"],
            record["module_name"],
            record["test_type"],
            record["score"],
            record["correct_count"],
            record["total_count"],
            record["is_passed"],
            record["pass_threshold"],
            record["duration_seconds"],
            record["details"],
            record["started_at"],
            record["ended_at"],
            record["created_at"],
        ),
    )
    conn.commit()
    record["id"] = cur.lastrowid
    record["is_passed"] = bool(record["is_passed"])
    record["details"] = payload.get("details") or []
    if record["module_type"] == "speaking":
        _ingest_speaking_details(conn, student_id, record["details"], record["score"])
    return record


def load_wrong_words(
    conn: Any,
    student_id: str,
    *,
    module_type: Optional[str] = None,
    unmastered_only: bool = False,
    source_unit_id: Optional[str] = None,
) -> list[dict[str, Any]]:
    sql = "SELECT * FROM wrong_words WHERE student_id = ?"
    params: list[Any] = [student_id]
    if module_type:
        sql += " AND module_type = ?"
        params.append(module_type)
    if unmastered_only:
        sql += " AND is_mastered = 0"
    unit = str(source_unit_id or "").strip()
    if unit:
        _ensure_source_unit_id_column(conn, "wrong_words")
        sql += " AND source_unit_id = ?"
        params.append(unit)
    sql += " ORDER BY last_tested DESC"
    rows = [dict(row) for row in conn.execute(sql, params).fetchall()]
    for item in rows:
        item["is_mastered"] = bool(item.get("is_mastered"))
    return rows


WRONG_STREAK_TO_MASTER = 3
DICTATION_WRONG_MODULES = {"dictation", "listening_basic"}


def _ensure_source_unit_id_column(conn: Any, table: str) -> None:
    """错题表补 source_unit_id，兼容旧库与单测内存表。"""
    try:
        cols = {str(row[1]) for row in conn.execute(f"PRAGMA table_info({table})")}
    except Exception:
        return
    if "source_unit_id" not in cols:
        conn.execute(
            f"ALTER TABLE {table} ADD COLUMN source_unit_id TEXT NOT NULL DEFAULT ''"
        )


def _dumps_payload(value: Any) -> str:
    if isinstance(value, str):
        return value
    return json.dumps(value if value is not None else {}, ensure_ascii=False)


def _parse_payload(value: Any) -> Any:
    if isinstance(value, (dict, list)):
        return value
    if not value:
        return {}
    try:
        return json.loads(value)
    except (TypeError, json.JSONDecodeError):
        return {}


def apply_wrong_word_results(
    conn: Any,
    student_id: str,
    module_type: str,
    results: list[dict[str, Any]],
    *,
    source_unit_id: str = "",
) -> dict[str, Any]:
    _ensure_source_unit_id_column(conn, "wrong_words")
    now = utc_now()
    unit_id = str(source_unit_id or "").strip()
    new_wrong_count = 0
    for item in results or []:
        word = str(item.get("word") or "").strip()
        if not word:
            continue
        skipped = as_bool(item.get("skipped"))
        is_correct = as_bool(item.get("is_correct", item.get("isCorrect")))
        row = conn.execute(
            """
            SELECT * FROM wrong_words
            WHERE student_id = ? AND module_type = ? AND word = ?
            """,
            (student_id, module_type, word),
        ).fetchone()
        # 听写：跳过/超时与答错同等对待——入本、清零连对、已掌握则重新打开
        # （超时未作答若不算入本，错题本会长期空白，与结果页「错误/跳过」展示不一致）
        if skipped or not is_correct:
            if row:
                conn.execute(
                    """
                    UPDATE wrong_words
                    SET wrong_count = ?, correct_streak = 0, last_tested = ?, is_mastered = 0,
                        source_unit_id = CASE WHEN ? != '' THEN ? ELSE source_unit_id END
                    WHERE id = ?
                    """,
                    (int(row["wrong_count"] or 0) + 1, now, unit_id, unit_id, row["id"]),
                )
            else:
                conn.execute(
                    """
                    INSERT INTO wrong_words (
                        student_id, module_type, word, wrong_count, correct_streak,
                        last_tested, is_mastered, source_unit_id
                    ) VALUES (?, ?, ?, 1, 0, ?, 0, ?)
                    """,
                    (student_id, module_type, word, now, unit_id),
                )
                new_wrong_count += 1
        elif is_correct and row and not bool(row["is_mastered"]):
            new_streak = int(row["correct_streak"] or 0) + 1
            conn.execute(
                """
                UPDATE wrong_words
                SET correct_streak = ?, is_mastered = ?, last_tested = ?
                WHERE id = ?
                """,
                (
                    new_streak,
                    1 if new_streak >= WRONG_STREAK_TO_MASTER else 0,
                    now,
                    row["id"],
                ),
            )
    conn.commit()
    return {"new_wrong_count": new_wrong_count}


def _word_row_to_item(row: dict[str, Any]) -> dict[str, Any]:
    word = str(row.get("word") or "")
    return {
        "id": row.get("id"),
        "student_id": row.get("student_id"),
        "module_type": row.get("module_type"),
        "item_key": word,
        "title": word,
        "payload": {"word": word},
        "wrong_count": int(row.get("wrong_count") or 0),
        "correct_streak": int(row.get("correct_streak") or 0),
        "last_tested": row.get("last_tested"),
        "is_mastered": bool(row.get("is_mastered")),
        "source_unit_id": str(row.get("source_unit_id") or ""),
    }


def _item_row_to_dict(row: dict[str, Any]) -> dict[str, Any]:
    item = dict(row)
    item["is_mastered"] = bool(item.get("is_mastered"))
    item["payload"] = _parse_payload(item.get("payload"))
    item["wrong_count"] = int(item.get("wrong_count") or 0)
    item["correct_streak"] = int(item.get("correct_streak") or 0)
    return item


def load_wrong_items(
    conn: Any,
    student_id: str,
    *,
    module_type: Optional[str] = None,
    unmastered_only: bool = False,
    source_unit_id: Optional[str] = None,
) -> list[dict[str, Any]]:
    sql = "SELECT * FROM wrong_items WHERE student_id = ?"
    params: list[Any] = [student_id]
    if module_type:
        sql += " AND module_type = ?"
        params.append(module_type)
    if unmastered_only:
        sql += " AND is_mastered = 0"
    unit = str(source_unit_id or "").strip()
    if unit:
        _ensure_source_unit_id_column(conn, "wrong_items")
        sql += " AND source_unit_id = ?"
        params.append(unit)
    sql += " ORDER BY last_tested DESC"
    rows = [dict(row) for row in conn.execute(sql, params).fetchall()]
    return [_item_row_to_dict(item) for item in rows]


def attach_wrong_book_unit_titles(conn: Any, items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """给错题补上来源小关标题，训练项错题本按关汇总时用来标明出处。"""
    ids = sorted(
        {
            str(item.get("source_unit_id") or "").strip()
            for item in items
            if str(item.get("source_unit_id") or "").strip()
        }
    )
    titles: dict[str, str] = {}
    if ids:
        try:
            placeholders = ",".join("?" for _ in ids)
            for row in conn.execute(
                f"SELECT unit_id, title FROM task_units WHERE unit_id IN ({placeholders})",
                ids,
            ):
                titles[str(row["unit_id"])] = str(row["title"] or "")
        except Exception:
            titles = {}
    for item in items:
        unit_id = str(item.get("source_unit_id") or "").strip()
        item["source_unit_id"] = unit_id
        item["source_unit_title"] = titles.get(unit_id, "")
    return items


def load_wrong_book_items(
    conn: Any,
    student_id: str,
    module_type: str,
    *,
    unmastered_only: bool = True,
    source_unit_id: Optional[str] = None,
) -> list[dict[str, Any]]:
    if module_type in DICTATION_WRONG_MODULES:
        rows = load_wrong_words(
            conn,
            student_id,
            module_type=module_type,
            unmastered_only=unmastered_only,
            source_unit_id=source_unit_id,
        )
        items = [_word_row_to_item(row) for row in rows]
    else:
        items = load_wrong_items(
            conn,
            student_id,
            module_type=module_type,
            unmastered_only=unmastered_only,
            source_unit_id=source_unit_id,
        )
    return attach_wrong_book_unit_titles(conn, items)


def load_wrong_book_scope(conn: Any, student_id: str) -> dict[str, Any]:
    """当前账号未掌握错题：按训练项汇总，并拆到每个小关。

    小关错题本只计带 source_unit_id 的条目；训练项错题本计入该科全部未掌握错题，
    因此等于各小关错题本的并集，再加上尚未标记小关的旧错题。
    """
    sid = str(student_id or "").strip()
    modules: dict[str, dict[str, Any]] = {}

    def bump(module_type: str, unit_id: str) -> None:
        key = str(module_type or "").strip()
        if not key:
            return
        bucket = modules.setdefault(key, {"count": 0, "untagged": 0, "units": {}})
        bucket["count"] += 1
        unit = str(unit_id or "").strip()
        if unit:
            units = bucket["units"]
            units[unit] = int(units.get(unit) or 0) + 1
        else:
            bucket["untagged"] += 1

    try:
        _ensure_source_unit_id_column(conn, "wrong_words")
        for row in conn.execute(
            """
            SELECT module_type, source_unit_id FROM wrong_words
            WHERE student_id = ? AND is_mastered = 0
            """,
            (sid,),
        ):
            bump(str(row["module_type"] or ""), str(row["source_unit_id"] or ""))
    except Exception:
        pass
    try:
        _ensure_source_unit_id_column(conn, "wrong_items")
        for row in conn.execute(
            """
            SELECT module_type, source_unit_id FROM wrong_items
            WHERE student_id = ? AND is_mastered = 0
            """,
            (sid,),
        ):
            bump(str(row["module_type"] or ""), str(row["source_unit_id"] or ""))
    except Exception:
        pass
    return {"student_id": sid, "modules": modules}


def load_wrong_book_counts(conn: Any, student_id: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for row in conn.execute(
        """
        SELECT module_type, COUNT(*) AS c FROM wrong_words
        WHERE student_id = ? AND is_mastered = 0
        GROUP BY module_type
        """,
        (student_id,),
    ).fetchall():
        counts[str(row["module_type"])] = int(row["c"] or 0)
    try:
        item_rows = conn.execute(
            """
            SELECT module_type, COUNT(*) AS c FROM wrong_items
            WHERE student_id = ? AND is_mastered = 0
            GROUP BY module_type
            """,
            (student_id,),
        ).fetchall()
    except Exception:
        item_rows = []
    for row in item_rows:
        key = str(row["module_type"])
        counts[key] = counts.get(key, 0) + int(row["c"] or 0)
    return counts


def apply_wrong_item_results(
    conn: Any,
    student_id: str,
    module_type: str,
    results: list[dict[str, Any]],
    *,
    source_unit_id: str = "",
) -> dict[str, Any]:
    _ensure_source_unit_id_column(conn, "wrong_items")
    unit_id = str(source_unit_id or "").strip()
    if module_type in DICTATION_WRONG_MODULES:
        mapped = []
        for item in results or []:
            word = str(item.get("word") or item.get("item_key") or item.get("title") or "").strip()
            if not word:
                continue
            mapped.append(
                {
                    "word": word,
                    "is_correct": item.get("is_correct", item.get("isCorrect")),
                    "skipped": item.get("skipped"),
                }
            )
        return apply_wrong_word_results(
            conn, student_id, module_type, mapped, source_unit_id=unit_id
        )

    now = utc_now()
    new_wrong_count = 0
    for item in results or []:
        item_key = str(item.get("item_key") or item.get("itemKey") or "").strip()
        if not item_key:
            continue
        skipped = as_bool(item.get("skipped"))
        is_correct = as_bool(item.get("is_correct", item.get("isCorrect")))
        title = str(item.get("title") or item_key)
        payload = _dumps_payload(item.get("payload") if item.get("payload") is not None else {})
        row = conn.execute(
            """
            SELECT * FROM wrong_items
            WHERE student_id = ? AND module_type = ? AND item_key = ?
            """,
            (student_id, module_type, item_key),
        ).fetchone()
        if skipped:
            if row and not bool(row["is_mastered"]):
                conn.execute(
                    """
                    UPDATE wrong_items
                    SET correct_streak = 0, last_tested = ?
                    WHERE id = ?
                    """,
                    (now, row["id"]),
                )
            continue
        if not is_correct:
            if row:
                conn.execute(
                    """
                    UPDATE wrong_items
                    SET title = ?, payload = ?, wrong_count = ?, correct_streak = 0,
                        last_tested = ?, is_mastered = 0,
                        source_unit_id = CASE WHEN ? != '' THEN ? ELSE source_unit_id END
                    WHERE id = ?
                    """,
                    (
                        title or row["title"],
                        payload or row["payload"],
                        int(row["wrong_count"] or 0) + 1,
                        now,
                        unit_id,
                        unit_id,
                        row["id"],
                    ),
                )
            else:
                conn.execute(
                    """
                    INSERT INTO wrong_items (
                        student_id, module_type, item_key, title, payload,
                        wrong_count, correct_streak, last_tested, is_mastered, source_unit_id
                    ) VALUES (?, ?, ?, ?, ?, 1, 0, ?, 0, ?)
                    """,
                    (student_id, module_type, item_key, title, payload, now, unit_id),
                )
                new_wrong_count += 1
        elif is_correct and row and not bool(row["is_mastered"]):
            new_streak = int(row["correct_streak"] or 0) + 1
            conn.execute(
                """
                UPDATE wrong_items
                SET correct_streak = ?, is_mastered = ?, last_tested = ?
                WHERE id = ?
                """,
                (
                    new_streak,
                    1 if new_streak >= WRONG_STREAK_TO_MASTER else 0,
                    now,
                    row["id"],
                ),
            )
    conn.commit()
    return {"new_wrong_count": new_wrong_count}


def load_word_mastery(conn: Any, student_id: str) -> list[dict[str, Any]]:
    rows = [
        dict(row)
        for row in conn.execute(
            "SELECT * FROM word_mastery WHERE student_id = ?",
            (student_id,),
        ).fetchall()
    ]
    for item in rows:
        item["is_initial_correct"] = bool(item.get("is_initial_correct"))
        if item.get("last_result") is not None:
            item["last_result"] = bool(item["last_result"])
    return rows


def upsert_word_mastery(conn: Any, student_id: str, payload: dict[str, Any]) -> dict[str, Any]:
    word = str(payload.get("word") or "").strip()
    if not word:
        raise ValueError("缺少单词")
    is_correct = as_bool(payload.get("is_correct", payload.get("isCorrect")))
    is_initial = as_bool(payload.get("is_initial", payload.get("isInitial")))
    now = utc_now()
    row = conn.execute(
        "SELECT * FROM word_mastery WHERE student_id = ? AND word = ?",
        (student_id, word),
    ).fetchone()
    if row:
        correct_count = int(row["correct_count"] or 0) + (1 if is_correct else 0)
        wrong_count = int(row["wrong_count"] or 0) + (0 if is_correct else 1)
        is_initial_correct = bool(row["is_initial_correct"]) or (is_initial and is_correct)
        conn.execute(
            """
            UPDATE word_mastery
            SET correct_count = ?,
                wrong_count = ?,
                is_initial_correct = ?,
                last_result = ?,
                last_practiced_at = ?,
                updated_at = ?
            WHERE id = ?
            """,
            (
                correct_count,
                wrong_count,
                1 if is_initial_correct else 0,
                1 if is_correct else 0,
                now,
                now,
                row["id"],
            ),
        )
        conn.commit()
        return {
            "id": row["id"],
            "student_id": student_id,
            "word": word,
            "correct_count": correct_count,
            "wrong_count": wrong_count,
            "is_initial_correct": is_initial_correct,
            "last_result": is_correct,
            "last_practiced_at": now,
        }
    cur = conn.execute(
        """
        INSERT INTO word_mastery (
            student_id, word, status, correct_count, wrong_count,
            is_initial_correct, last_result, last_practiced_at, created_at, updated_at
        ) VALUES (?, ?, 'learning', ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            student_id,
            word,
            1 if is_correct else 0,
            0 if is_correct else 1,
            1 if (is_initial and is_correct) else 0,
            1 if is_correct else 0,
            now,
            now,
            now,
        ),
    )
    conn.commit()
    return {
        "id": cur.lastrowid,
        "student_id": student_id,
        "word": word,
        "correct_count": 1 if is_correct else 0,
        "wrong_count": 0 if is_correct else 1,
        "is_initial_correct": bool(is_initial and is_correct),
        "last_result": is_correct,
        "last_practiced_at": now,
    }
