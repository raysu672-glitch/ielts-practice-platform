# -*- coding: utf-8 -*-
"""P2 cue↔core align gate. Exit 1 on high-priority failures."""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from p2_core_bank import CORES  # noqa: E402

HEAT = ROOT / "scripts" / "p2_heat_questions.py"
CORES_JS = ROOT / "sources" / "kouyulianxi" / "p2-cores-data.js"


def cue_role(cue: str) -> str:
    c = (cue or "").lower().strip()
    if "how you got to know" in c or "how you knew" in c or "how you know" in c or "how/when you knew" in c or "where and how you met" in c:
        return "know"  # 认识方式：允许挂 who 核 + 改写
    if c.startswith("who") or "who you" in c or "who he" in c or "who she" in c or "who this" in c or "who the" in c or "who was" in c:
        return "who"
    if "how often" in c or "how long" in c:
        return "freq"
    if "when and where" in c:
        return "when"
    if c.startswith("when") or "when you" in c:
        return "when"
    if c.startswith("where") or "where it" in c or "where you" in c:
        return "where"
    if "how he/she keeps" in c or "how he/she stays" in c or "how you practised" in c or "how you made" in c or "how he/she succeeded" in c or "how he/she taught" in c or "how he/she studies" in c or "how he/she grows" in c or "how you will" in c or "how you came" in c or c.startswith("how "):
        return "how"
    if "why " in c or "explain why" in c or c.startswith("and explain why"):
        return "why"
    if "explain how you feel" in c or "how you feel" in c or "how you felt" in c:
        return "feel"
    if "what caused" in c:
        return "why"
    if "difficult" in c or "problem" in c or "trouble" in c or "challenge" in c:
        return "how"
    if c.startswith("what ") or "what the" in c or "what you" in c or "what he" in c or "what she" in c or "what changes" in c or "what it was" in c or "what it is" in c:
        return "what"
    return "other"


# core.role → allowed cue roles（含常见复用）
ROLE_OK = {
    "who": {"who", "know"},
    "what": {"what", "other", "why"},
    "when": {"when", "freq", "what"},
    "where": {"where", "what", "other", "when"},
    "how": {"how", "other", "what", "why", "know"},
    "why": {"why", "feel", "what", "other"},
    "feel": {"feel", "why", "what", "other"},
    "freq": {"freq", "when"},
    "other": {"other", "what", "how", "why", "where", "feel"},
}

TITLE_BLACKLIST: list[tuple[str, list[str], str]] = [
    ("健康习惯", ["学英语", "跟读", "敢开口"], "健康作息不得主挂口语学习核"),
    ("帮助他人", ["只管眼前的球"], "帮助感受不得只剩打球减压句（无帮助改写）"),
]


def load_questions():
    spec = importlib.util.spec_from_file_location("p2h", HEAT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return list(mod.QUESTIONS)


def bank_ids() -> set[str]:
    t = CORES_JS.read_text(encoding="utf-8")
    return set(re.findall(r'"id":\s*"([A-H]\d+)"', t))


def main() -> int:
    questions = load_questions()
    bank = bank_ids()
    high: list[str] = []
    warn: list[str] = []

    for q in questions:
        title = q["title"]
        cues = q.get("cuePoints") or []
        steps = q.get("cueSteps") or []
        if len(steps) != len(cues):
            high.append(f"{title}: cueSteps {len(steps)} != cues {len(cues)}")
        lines = []
        for i, cue in enumerate(cues):
            st = steps[i] if i < len(steps) else {}
            cid = st.get("coreId") or ""
            line = st.get("lineZh") or ""
            lines.append(line)
            if not cid:
                high.append(f"{title}[{i}] missing coreId · {cue}")
                continue
            if cid not in bank:
                high.append(f"{title}[{i}] core {cid} not in bank · {cue}")
            if cid not in CORES:
                high.append(f"{title}[{i}] core {cid} not in CORES · {cue}")
                continue
            core = CORES[cid]
            cr = cue_role(cue)
            role = core.get("role") or ""
            allowed = ROLE_OK.get(role, set())
            if cr != "other" and allowed and cr not in allowed:
                # soft: how/what sometimes overlap
                if not (cr == "what" and role == "how") and not (cr == "how" and role == "what"):
                    high.append(f"{title}[{i}] role mismatch cue={cr} core={role}/{cid} · {cue} → {line}")
            # expand must exist
            if not (core.get("zh1") and core.get("zh2")):
                high.append(f"{title}[{i}] core {cid} missing expand s1/s2")
            if i > 0 and line and line == lines[i - 1] and cue_role(cues[i - 1]) != cr:
                high.append(f"{title}[{i}] identical lineZh as previous with different role")
            # 同题内重复挂同一核 → 展开必撞车（含非相邻）
            if cid:
                for j in range(i):
                    prev_cid = (steps[j] or {}).get("coreId") or ""
                    if prev_cid == cid:
                        high.append(
                            f"{title}[{i}] reuses core {cid} also used at [{j}] — expand will duplicate"
                        )
                        break
        all_lines = "｜".join(lines)
        for tsub, markers, reason in TITLE_BLACKLIST:
            if tsub in title:
                hit = [m for m in markers if m in all_lines]
                if hit:
                    high.append(f"{title}: blacklist {hit} · {reason}")
        ending = q.get("endingTip") or ""
        if "挥拍" in ending and not any(k in title for k in ("改变", "早起", "浪费", "帮助", "运动员", "比赛", "技能", "团队", "无聊", "聚会", "听不感兴趣", "嘈杂")):
            warn.append(f"{title}: ending looks badminton-only")

    print(f"questions={len(questions)} bank={len(bank)} cores_def={len(CORES)}")
    print(f"HIGH={len(high)} WARN={len(warn)}")
    for x in high:
        print("HIGH:", x)
    for x in warn[:20]:
        print("WARN:", x)
    out = ROOT / "_p2_align_audit_live.md"
    lines_out = [f"# P2 align audit\n\nHIGH={len(high)} WARN={len(warn)}\n\n"]
    for x in high:
        lines_out.append(f"- {x}\n")
    out.write_text("".join(lines_out), encoding="utf-8")
    print("wrote", out)
    return 1 if high else 0


if __name__ == "__main__":
    raise SystemExit(main())
