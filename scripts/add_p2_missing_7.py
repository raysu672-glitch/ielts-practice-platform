# -*- coding: utf-8 -*-
"""Add 7 雅思哥 P2 cards missing from heat list (→ 63), then rebuild content."""
from __future__ import annotations

import importlib.util
import pprint
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEAT = ROOT / "scripts" / "p2_heat_questions.py"
INV = ROOT / "_p2_season_inventory.txt"

# 雅思哥标题 + 官方英文题干（Describe…）
NEW_CARDS = [
    {
        "title": "节约时间的方法/改变",
        "q": "Describe a way or change that helps you save a lot of time",
        "tag": "新增",
        "materialId": "robot",
        "heatInsert": 1,  # near top among new
    },
    {
        "title": "公共场所丢物品",
        "q": "Describe an occasion that you lost something in a public place",
        "tag": "新增",
        "materialId": "badminton",
        "heatInsert": 2,
    },
    {
        "title": "一见且想继续了解的人",
        "q": "Describe a person you only met once recently and want to know more about",
        "tag": "新增",
        "materialId": "yumeng",
        "heatInsert": 3,
    },
    {
        "title": "印象深刻的课程",
        "q": "Describe a course that impressed you a lot",
        "tag": "新增",
        "materialId": "linlin",
        "heatInsert": 4,
    },
    {
        "title": "送朋友的礼物",
        "q": "Describe a gift you would like to buy for a friend",
        "tag": "新增",
        "materialId": "bear",
        "heatInsert": 5,
    },
    {
        "title": "想再去一次的城市",
        "q": "Describe a city you would like to visit again",
        "tag": "新增",
        "materialId": "tianchi",
        "heatInsert": 28,  # later in 雅思哥 new list
    },
    {
        "title": "保护环境的法律",
        "q": "Describe a law on environmental protection",
        "tag": "沿用",
        "materialId": "tianchi",
        "heatInsert": None,  # append among retained
    },
]


def load_questions() -> list[dict]:
    spec = importlib.util.spec_from_file_location("p2h", HEAT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return [dict(q) for q in mod.QUESTIONS]


def stub(card: dict, nid: int, heat_rank: int, recent: int) -> dict:
    return {
        "id": nid,
        "title": card["title"],
        "q": card["q"],
        "cuePoints": [],  # filled by rebuild from demo
        "tag": card["tag"],
        "recentCount": recent,
        "heatRank": heat_rank,
        "heatLevel": "star3" if card["tag"] == "新增" else "star2",
        "materialId": card["materialId"],
        "openingEn": "",
        "openingZh": "",
        "sampleEn": "",
        "sampleZh": "",
        "endingTip": "",
        "materialHint": "",
    }


def main() -> None:
    questions = load_questions()
    have = {q["title"] for q in questions}
    missing = [c for c in NEW_CARDS if c["title"] not in have]
    if not missing:
        print("already have all 7; skip add")
    else:
        # strip rebuild-only fields for a clean base before re-rank
        base = []
        for q in questions:
            base.append(
                {
                    k: q[k]
                    for k in (
                        "id",
                        "title",
                        "q",
                        "cuePoints",
                        "tag",
                        "recentCount",
                        "heatRank",
                        "heatLevel",
                        "materialId",
                        "openingEn",
                        "openingZh",
                        "sampleEn",
                        "sampleZh",
                        "endingTip",
                        "materialHint",
                    )
                    if k in q
                }
            )

        # insert new stubs: put 新增 inserts at given positions among 新增; 沿用 at start of 沿用
        news = [q for q in base if q.get("tag") == "新增"]
        keeps = [q for q in base if q.get("tag") != "新增"]
        new_stubs = [c for c in missing if c["tag"] == "新增"]
        keep_stubs = [c for c in missing if c["tag"] != "新增"]

        # sort inserts by heatInsert ascending and insert from back
        for card in sorted(new_stubs, key=lambda c: c["heatInsert"] or 999, reverse=True):
            pos = max(0, min(len(news), (card["heatInsert"] or 1) - 1))
            news.insert(pos, stub(card, 0, 0, 0))

        for card in keep_stubs:
            # after 改变重要想法 / near front of retained — insert at index 2 of keeps if possible
            keeps.insert(min(2, len(keeps)), stub(card, 0, 0, 0))

        merged = news + keeps
        # re-id and heat ranks
        for i, q in enumerate(merged, 1):
            q["id"] = i
            q["heatRank"] = i
            if q.get("tag") == "新增":
                q["recentCount"] = 8500 - (i - 1) * 50
                q["heatLevel"] = "star3"
            else:
                # continue descending from after news
                q["recentCount"] = max(300, 2200 - (i - len(news) - 1) * 55)
                q["heatLevel"] = q.get("heatLevel") or "star2"

        header = '''# -*- coding: utf-8 -*-
"""Embedded P2 heat-list question definitions — 雅思哥 2026.9-12（63）."""

QUESTIONS = '''
        HEAT.write_text(
            header + pprint.pformat(merged, width=100, sort_dicts=False) + "\n",
            encoding="utf-8",
        )
        print(f"wrote heat stubs n={len(merged)} added={[c['title'] for c in missing]}")

    # inventory
    qs = load_questions()
    added = [q["title"] for q in qs if q.get("tag") == "新增"]
    kept = [q["title"] for q in qs if q.get("tag") != "新增"]
    lines = [
        "P2 season 2026年9-12月 inventory（对齐雅思哥 oral_season 2026-10-22）",
        f"total: {len(qs)}",
        "",
        f"ADDED ({len(added)} 新增):",
    ]
    for t in added:
        lines.append(f"  + {t}")
    lines.append("")
    lines.append(f"KEPT ({len(kept)} 沿用):")
    for t in kept:
        lines.append(f"  = {t}")
    INV.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"inventory total={len(qs)}")


if __name__ == "__main__":
    main()
