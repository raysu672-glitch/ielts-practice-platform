"""口语复合句过关测试：本单元随机抽 5 句，看中文说英文，通过 4 句算过关。"""
from __future__ import annotations

import difflib
import json
import random
import re
import sqlite3
from functools import lru_cache
from typing import Any

from p2_material_test import DEFAULT_THRESHOLD, _CONTRACTIONS, _STOP, _stem, record_unit_attempt
from student_api import threshold_for_module
from task_api import ensure_task_tables, load_complex_bank, seed_mvp_units

MODULE_TYPE = "speaking_complex"
SENTENCES_PER_ROUND = 5
PASS_COUNT = 4
CONTENT_MIN = 0.65
SLOT_MIN = 0.4

_SPELLING = {
    "travelling": "traveling", "travelled": "traveled", "practising": "practicing", "practise": "practice",
    "labour": "labor", "favourite": "favorite", "favourites": "favorites", "colour": "color",
    "diaries": "diary", "im": "i am", "its": "it is",
}
_MISHEAR = {
    "besties": ("bies", "bees", "beasties", "bestys", "bestis", "bessies", "bestie", "bc", "bcs", "bestest"),
    "starbucks": ("starbuck", "starbuks"),
    "enjoyable": ("injoyable", "enjoyble"),
    "cheerful": ("cheerfull", "cheerfal"),
    "hustle": ("hustel", "hassle"),
    "bustle": ("bustel",),
    "takeaways": ("takeaway",),
    "jogging": ("joging", "joggingg"),
    "browsing": ("browing",),
}
_SKELETON_ALIKE = {
    "to": {"too", "two"},
    "for": {"four", "fore"},
    "seen": {"scene"},
}


@lru_cache(maxsize=1)
def _bank() -> dict[str, dict[str, Any]]:
    return load_complex_bank()


def _words(text: str) -> list[str]:
    t = str(text or "").lower().replace("’", "'").replace("‘", "'")
    for k, v in _CONTRACTIONS.items():
        t = re.sub(rf"\b{re.escape(k)}\b", v, t)
    t = t.replace("'s", "").replace("'", "")
    t = re.sub(r"\bwhen ever\b", "whenever", t)
    t = re.sub(r"\bde[\s-]stress", "destress", t)
    t = re.sub(r"\btake aways?\b", "takeaways", t)
    t = re.sub(r"\bstar bucks\b", "starbucks", t)
    out: list[str] = []
    for w in re.findall(r"[a-z]+", t):
        out.extend(_SPELLING.get(w, w).split())
    return out


def time_limit(sentence: str) -> int:
    return max(12, min(30, round(8 + 0.8 * len(_words(sentence)))))


def _skeleton_parts(skeleton: str) -> list[tuple[str, Any]]:
    parts: list[tuple[str, Any]] = []
    for seg in re.split(r"(\[\d+\])", skeleton):
        m = re.fullmatch(r"\[(\d+)\]", seg)
        if m:
            if parts and parts[-1][0] == "slot":
                parts[-1][1].append(int(m.group(1)))
            else:
                parts.append(("slot", [int(m.group(1))]))
        else:
            ws = _words(seg)
            if ws:
                parts.append(("fix", ws))
    return parts


def skeleton_label(skeleton: str) -> str:
    label = re.sub(r"\[\d+\]", "…", skeleton)
    return re.sub(r"\s+([.,!?])", r"\1", label).strip().rstrip(".")


def _same(exp: str, got: str) -> bool:
    if exp == got or got in _MISHEAR.get(exp, ()):
        return True
    if _stem(exp) == _stem(got):
        return True
    if exp in ("he", "him", "his") and got in ("he", "him", "his"):
        return True
    if exp in ("she", "her") and got in ("she", "her"):
        return True
    return min(len(exp), len(got)) >= 5 and difflib.SequenceMatcher(None, exp, got).ratio() >= 0.8


def _weight(w: str) -> float:
    return 0.4 if w in _STOP else 1.0


def _match_sentence(parts: list[tuple[str, Any]], slots: list[list[str]], got: list[str]) -> list[float] | None:
    """整句对齐：骨架词必须按顺序全部出现，返回各空的命中权重；骨架不完整时返回 None。"""
    exp: list[tuple[str, int]] = []
    chunk_of: list[int] = []
    for c, (kind, val) in enumerate(parts):
        if kind == "fix":
            exp.extend((w, -1) for w in val)
            chunk_of.extend([c] * len(val))
        else:
            for v in val:
                exp.extend((w, v) for w in slots[v])
                chunk_of.extend([-1] * len(slots[v]))
    n, m = len(exp), len(got)
    neg = float("-inf")
    # dp[i][j]：处理完 exp[i:] 与 got[j:] 的最高得分，骨架词不能跳过
    dp = [[neg] * (m + 1) for _ in range(n + 1)]
    dp[n] = [0.0] * (m + 1)
    move = [[0] * (m + 1) for _ in range(n)]
    for i in range(n - 1, -1, -1):
        w, owner = exp[i]
        gain = 1.0 if owner < 0 else _weight(w)
        for j in range(m, -1, -1):
            best, how = neg, 0
            if owner >= 0:
                best, how = dp[i + 1][j], 1
            if j < m:
                if dp[i][j + 1] > best:
                    best, how = dp[i][j + 1], 2
                hit = (got[j] == w or got[j] in _SKELETON_ALIKE.get(w, ())) if owner < 0 else _same(w, got[j])
                if hit and dp[i + 1][j + 1] + gain > best:
                    best, how = dp[i + 1][j + 1] + gain, 3
            dp[i][j], move[i][j] = best, how
    if dp[0][0] == neg:
        return None
    hits = [0.0] * len(slots)
    i = j = 0
    prev = (-1, -1)
    while i < n:
        how = move[i][j]
        if how == 3:
            w, owner = exp[i]
            if owner >= 0:
                hits[owner] += _weight(w)
            else:
                c = chunk_of[i]
                if prev[0] == c and j - prev[1] > 2:
                    return None
                prev = (c, j)
            i += 1
            j += 1
        elif how == 1:
            i += 1
        else:
            j += 1
    # 相邻填空里也有同一个词时（如 went to Hainan to spend），不能拿内容里的那个词顶替骨架
    for c, (kind, val) in enumerate(parts):
        if kind != "fix" or len(val) != 1:
            continue
        near: list[str] = []
        if c > 0 and parts[c - 1][0] == "slot":
            near += slots[parts[c - 1][1][-1]][-4:]
        if c + 1 < len(parts) and parts[c + 1][0] == "slot":
            near += slots[parts[c + 1][1][0]][:4]
        for w in set(val) & set(near):
            need = sum(1 for x, _ in exp if x == w)
            have = sum(1 for g in got if g == w or g in _SKELETON_ALIKE.get(w, ()))
            if have < need:
                return None
    return hits


def grade_sentence(unit: dict[str, Any], index: int, transcript: str) -> dict[str, Any]:
    item = unit["items"][index]
    got = _words(transcript)
    label = skeleton_label(unit["skeleton"])
    slots = [_words(a) for a in item["ans"]]
    base = {"en": item["en"], "skeleton": label, "transcript": transcript}
    if not got:
        return {**base, "passed": False, "coverage": 0.0, "note": "没有听到英文内容。"}
    hits = _match_sentence(_skeleton_parts(unit["skeleton"]), slots, got)
    if hits is None:
        return {**base, "passed": False, "coverage": 0.0, "note": f"骨架没有说对，应该用 {label}"}
    totals = [sum(_weight(w) for w in s) or 1.0 for s in slots]
    coverage = sum(hits) / sum(totals)
    weak = [i for i, (h, t) in enumerate(zip(hits, totals)) if h / t < SLOT_MIN]
    ref_len = len(_words(item["en"]))
    too_long = len(got) > ref_len + max(4, ref_len // 3)
    if too_long:
        note = "多说了太多内容，请只说这一句。"
    elif coverage < CONTENT_MIN or weak:
        note = "骨架对了，但其余内容和原句差得较多。"
    else:
        note = ""
    return {**base, "passed": not note, "coverage": round(coverage, 3), "note": note}


def _ensure(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS complex_test_rounds (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            unit_id TEXT NOT NULL,
            items TEXT NOT NULL,
            done INTEGER NOT NULL DEFAULT 0,
            created_at TEXT DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
        )
        """
    )
    conn.execute("CREATE INDEX IF NOT EXISTS idx_complex_test_rounds ON complex_test_rounds(student_id, unit_id, done)")


def _unit(conn: sqlite3.Connection, unit_id: str) -> tuple[str, dict[str, Any]]:
    ensure_task_tables(conn)
    seed_mvp_units(conn)
    row = conn.execute(
        "SELECT title, content_ref FROM task_units WHERE unit_id=? AND module_type=? AND is_active=1",
        (unit_id, MODULE_TYPE),
    ).fetchone()
    if not row:
        raise ValueError("未知的复合句单元")
    ref = json.loads(row["content_ref"] or "{}")
    unit = _bank().get(str(ref.get("id") or ""))
    if not unit:
        raise ValueError("这个单元没有句子")
    return row["title"], unit


def _open_round(conn: sqlite3.Connection, student_id: str, unit_id: str, unit: dict[str, Any]) -> tuple[int, list[dict]]:
    _ensure(conn)
    row = conn.execute(
        "SELECT id, items FROM complex_test_rounds WHERE student_id=? AND unit_id=? AND done=0 ORDER BY id DESC LIMIT 1",
        (student_id, unit_id),
    ).fetchone()
    n = len(unit["items"])
    if row:
        items = json.loads(row["items"])
        if all(0 <= it["index"] < n for it in items):
            return int(row["id"]), items
        conn.execute("UPDATE complex_test_rounds SET done=2 WHERE id=?", (row["id"],))
    picked = random.sample(range(n), min(SENTENCES_PER_ROUND, n))
    items = [{"index": i, "answered": False, "passed": False, "seconds": 0} for i in picked]
    cur = conn.execute(
        "INSERT INTO complex_test_rounds (student_id, unit_id, items) VALUES (?, ?, ?)",
        (student_id, unit_id, json.dumps(items)),
    )
    conn.commit()
    return int(cur.lastrowid), items


def _pass_count(total: int) -> int:
    return min(PASS_COUNT, total)


def _view(round_id: int, unit: dict[str, Any], items: list[dict], done: bool = False) -> dict[str, Any]:
    rows = []
    for it in items:
        src = unit["items"][it["index"]]
        row = {"index": it["index"], "cn": src["cn"], "limit": time_limit(src["en"]),
               "answered": it["answered"], "passed": it["passed"]}
        if done:
            row.update(en=src["en"], transcript=it.get("transcript", ""), note=it.get("note", ""))
        rows.append(row)
    view = {"round_id": round_id, "done": done, "pass_count": _pass_count(len(items)), "items": rows}
    if done:
        view["name"] = unit["name"]
        view["skeleton"] = skeleton_label(unit["skeleton"])
    return view


def start_round(conn: sqlite3.Connection, student_id: str, unit_id: str) -> dict[str, Any]:
    _, unit = _unit(conn, unit_id)
    rid, items = _open_round(conn, student_id, unit_id, unit)
    return _view(rid, unit, items)


def submit_answer(conn: sqlite3.Connection, student_id: str, payload: dict[str, Any]) -> dict[str, Any]:
    unit_id = str(payload.get("unit_id") or "")
    title, unit = _unit(conn, unit_id)
    try:
        round_id = int(payload.get("round_id"))
        index = int(payload.get("index"))
        seconds = max(0.0, float(payload.get("duration_seconds") or 0))
    except (TypeError, ValueError):
        raise ValueError("参数无效") from None
    _ensure(conn)
    row = conn.execute(
        "SELECT items FROM complex_test_rounds WHERE id=? AND student_id=? AND unit_id=? AND done=0",
        (round_id, student_id, unit_id),
    ).fetchone()
    if not row:
        raise ValueError("这一轮测试已结束，请刷新页面")
    items = json.loads(row["items"])
    item = next((it for it in items if not it["answered"]), None)
    if item is None or item["index"] != index:
        raise ValueError("这句已经答过，请刷新页面")

    transcript = str(payload.get("transcript") or "").strip()[:1000]
    result = grade_sentence(unit, index, transcript)
    limit = time_limit(unit["items"][index]["en"])
    if seconds > limit + 5 and result["passed"]:
        result.update(passed=False, note="超时了，请在限定时间内说完。")
    item.update(answered=True, passed=result["passed"], seconds=int(round(min(seconds, limit + 10))),
                transcript=transcript, note=result["note"])
    done = all(it["answered"] for it in items)
    conn.execute("UPDATE complex_test_rounds SET items=?, done=? WHERE id=?",
                 (json.dumps(items, ensure_ascii=False), 1 if done else 0, round_id))
    conn.commit()

    out: dict[str, Any] = {"passed": result["passed"], "round": _view(round_id, unit, items, done)}
    if done:
        t = threshold_for_module(conn, student_id, MODULE_TYPE)
        threshold = float(t) if t is not None else DEFAULT_THRESHOLD
        total = len(items)
        need = _pass_count(total)
        ok = sum(1 for it in items if it["passed"])
        passed = ok >= need
        if passed:
            score = threshold + (100 - threshold) * ((ok - need) / (total - need) if total > need else 1)
        else:
            score = min(100 * ok / total, max(0.0, threshold - 1))
        score = round(float(score), 1)
        record_unit_attempt(
            conn, student_id, unit_id, MODULE_TYPE, f"{title} 测试",
            {"score": score, "threshold": threshold, "passed": passed, "correct_count": ok, "total_count": total},
            {"v2_unit_id": unit_id, "round_id": round_id,
             "sentences": [{"index": it["index"], "passed": it["passed"], "transcript": it["transcript"]} for it in items]},
            sum(it["seconds"] for it in items),
        )
        out.update(unit_passed=passed, unit_score=score, correct_count=ok)
    return out


def handle(conn: sqlite3.Connection, student_id: str, payload: dict[str, Any]) -> dict[str, Any]:
    if payload.get("action") == "start":
        return start_round(conn, student_id, str(payload.get("unit_id") or ""))
    return submit_answer(conn, student_id, payload)
