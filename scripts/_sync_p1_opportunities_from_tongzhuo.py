# -*- coding: utf-8 -*-
"""Replace local Opportunities questions with Tongzhuo 2026.9-12 set."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from _build_p1_heat_2026_9_12 import classify  # noqa: E402

P1 = ROOT / "sources" / "kouyulianxi" / "p1-data.js"
INV = ROOT / "_tongzhuo_p1_inventory_2026_9_12.json"

CAT_STEPS = {
    "shishi": ["正面回答", "来源或举例", "频次", "感受"],
    "xihao": ["正面回答", "原因或时间", "频次", "感受"],
    "xingwei": ["正面回答", "原因", "时间线+行为描述", "影响"],
    "guandian": ["正面回答", "举例或原因", "作用或影响", "感受"],
    "duibi": ["正面回答", "选项1的特点与作用", "选项2的特点与作用", "个人感受"],
}
CAT_NAME = {
    "shishi": "事实陈述类",
    "xihao": "喜好类",
    "xingwei": "行为习惯类",
    "guandian": "观点类",
    "duibi": "对比类",
}


def load_p1() -> tuple[dict, int, int]:
    text = P1.read_text(encoding="utf-8")
    brace = text.find("{", text.find("const P1_DATA ="))
    depth = 0
    end = brace
    for i, ch in enumerate(text[brace:], brace):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                end = i + 1
                break
    return json.loads(text[brace:end]), brace, end


def short_title(q: str) -> str:
    t = q.strip().rstrip("?")
    return t[:69] + "..." if len(t) > 72 else t


def main() -> None:
    inv = json.loads(INV.read_text(encoding="utf-8"))
    qs = inv["topics"]["Opportunities"]["questions"]
    data, brace, end = load_p1()

    # Keep heat meta from any existing Opportunities item
    heat_rank = 2
    recent = 38800
    topic_zh = "机会"
    tag = "新增"
    for cat in data["categories"]:
        for q in cat["questions"]:
            if q.get("topicEn") == "Opportunities":
                heat_rank = q.get("heatRank", heat_rank)
                recent = q.get("recentCount", recent)
                topic_zh = q.get("topicZh") or topic_zh
                tag = q.get("tag") or tag
                break

    removed = 0
    for cat in data["categories"]:
        before = len(cat["questions"])
        cat["questions"] = [q for q in cat["questions"] if q.get("topicEn") != "Opportunities"]
        removed += before - len(cat["questions"])

    by_cat: dict[str, list[str]] = {k: [] for k in CAT_STEPS}
    for q in qs:
        by_cat[classify(q)].append(q)

    added = 0
    for cat in data["categories"]:
        cid = cat["id"]
        # renumber later globally; temporary ids
        for qtext in by_cat.get(cid, []):
            cat["questions"].append(
                {
                    "id": 0,
                    "title": short_title(qtext),
                    "q": qtext,
                    "topicEn": "Opportunities",
                    "topicZh": topic_zh,
                    "tag": tag,
                    "recentCount": recent,
                    "heatRank": heat_rank,
                    "tip": f"【{tag}·热度#{heat_rank}·近{recent}人】同桌英语当季小题。",
                    "logic": "同桌英语当季小题；refresh 后按 Freestyle 填槽。",
                    "material": "",
                    "words": {s: [] for s in CAT_STEPS[cid]},
                    "frames": {},
                    "sample": "",
                    "sampleOk": False,
                    "sampleNote": "pending-refresh",
                    "sampleSource": "tongzhuo-sync",
                    "wordSource": "tongzhuo-sync",
                }
            )
            added += 1

    # Re-sort each category by heat then topic, re-id
    for cat in data["categories"]:
        cat["questions"].sort(
            key=lambda q: (-(q.get("recentCount") or 0), q.get("heatRank") or 999, q.get("topicEn") or "", q.get("q") or "")
        )
        for i, q in enumerate(cat["questions"], 1):
            q["id"] = i

    data["meta"]["totalQuestions"] = sum(len(c["questions"]) for c in data["categories"])
    data["meta"]["heatSource"] = "同桌英语 queryTopicIssuesProblem（Opportunities 已对齐）"
    out = (
        "// P1 data - 2026年9-12月在考题 + 可组合生活素材库（固定四步）\n"
        "const P1_DATA = "
        + json.dumps(data, ensure_ascii=False, indent=2)
        + ";\n\nif (typeof window !== 'undefined') {\n  window.P1_DATA = P1_DATA;\n}\n"
    )
    text = P1.read_text(encoding="utf-8")
    # rewrite whole file like refresh does
    P1.write_text(out, encoding="utf-8")
    print(f"Opportunities removed={removed} added={added} total={data['meta']['totalQuestions']}")
    for q in qs:
        print(f"  [{classify(q)}] {q}")


if __name__ == "__main__":
    main()
