# -*- coding: utf-8 -*-
"""
Align local P1 question surfaces to Tongzhuo 2026.9-12 inventory.

- Curate 4–6 qs/topic from Tongzhuo (all if ≤6; else diversify by 五大题型)
- Rebuild _p1_heat_parsed.json
- Replace p1-data.js question set (keep freestyle fields only when q matches)
- Emit _p1_pack_todo.json for missing freestyle packs
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from _build_p1_heat_2026_9_12 import CATS, TOPICS, classify, heat_counts  # noqa: E402
from p1_freestyle_packs import get_pack  # noqa: E402
from p1_material_bank import material_ids_for_question  # noqa: E402

INV = ROOT / "_tongzhuo_p1_inventory_2026_9_12.json"
HEAT = ROOT / "_p1_heat_parsed.json"
P1 = ROOT / "sources" / "kouyulianxi" / "p1-data.js"
TODO = ROOT / "_p1_pack_todo.json"
SUMMARY = ROOT / "_p1_rebuild_summary.txt"

MAX_PER_TOPIC = 6
MIN_PER_TOPIC = 3


def norm_q(s: str) -> str:
    s = (s or "").lower().strip().rstrip("?")
    return re.sub(r"[^a-z0-9]+", "", s)


def short_title(q: str) -> str:
    t = q.strip().rstrip("?")
    return t[:69] + "..." if len(t) > 72 else t


def curate(qs: list[str]) -> list[str]:
    cleaned = []
    seen = set()
    for q in qs:
        q = q.strip()
        if not q.endswith("?"):
            q += "?"
        k = norm_q(q)
        if k in seen:
            continue
        seen.add(k)
        cleaned.append(q)
    if len(cleaned) <= MAX_PER_TOPIC:
        return cleaned
    by_cat: dict[str, list[str]] = {c[0]: [] for c in CATS}
    for q in cleaned:
        by_cat[classify(q)].append(q)
    picked: list[str] = []
    order = ["shishi", "xihao", "xingwei", "guandian", "duibi"]
    idx = 0
    while len(picked) < MAX_PER_TOPIC and idx < 80:
        cat = order[idx % len(order)]
        if by_cat[cat]:
            picked.append(by_cat[cat].pop(0))
        idx += 1
    for q in cleaned:
        if len(picked) >= MAX_PER_TOPIC:
            break
        if q not in picked:
            picked.append(q)
    return picked[:MAX_PER_TOPIC]


def load_p1() -> dict:
    text = P1.read_text(encoding="utf-8")
    brace = text.find("{", text.find("const P1_DATA ="))
    depth = 0
    for i, ch in enumerate(text[brace:], brace):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return json.loads(text[brace : i + 1])
    raise SystemExit("P1_DATA not found")


def old_index(data: dict) -> dict[str, dict]:
    idx: dict[str, dict] = {}
    for cat in data["categories"]:
        for q in cat["questions"]:
            k = norm_q(q.get("q") or "")
            if k and k not in idx:
                idx[k] = q
    return idx


def build_heat(curated: dict[str, list[str]]) -> list[dict]:
    counts = heat_counts(len(TOPICS))
    meta = []
    for i, (te, zh, tag) in enumerate(TOPICS):
        qs = curated.get(te) or []
        if len(qs) < MIN_PER_TOPIC:
            raise SystemExit(f"{te}: only {len(qs)} questions after curate")
        meta.append(
            {
                "topicEn": te,
                "topicZh": zh,
                "tag": tip_tag(tag),
                "heatRank": i + 1,
                "recentCount": counts[i],
                "questions": qs,
            }
        )
    buckets: dict[str, list[dict]] = {c[0]: [] for c in CATS}
    for t in meta:
        by_cat: dict[str, list[str]] = {c[0]: [] for c in CATS}
        for q in t["questions"]:
            by_cat[classify(q)].append(q)
        for cid in buckets:
            qs = by_cat[cid]
            if not qs:
                continue
            buckets[cid].append(
                {
                    "topicEn": t["topicEn"],
                    "topicZh": t["topicZh"],
                    "tag": t["tag"],
                    "recentCount": t["recentCount"],
                    "heatRank": t["heatRank"],
                    "questions": qs,
                }
            )
    categories = []
    for cid, cname, steps in CATS:
        topics = buckets[cid]
        topics.sort(key=lambda x: (-x["recentCount"], x["heatRank"]))
        for ri, tp in enumerate(topics, 1):
            tp["rankInCat"] = ri
        categories.append(
            {
                "id": cid,
                "name": cname,
                "steps": steps,
                "topics": topics,
                "q_count": sum(len(t["questions"]) for t in topics),
            }
        )
    return categories


def tip_tag(tag: str) -> str:
    return tag  # 新增/沿用/万年


def stub_item(cat_id: str, steps: list[str], topic: dict, qtext: str, old: dict | None) -> dict:
    tip_prefix = f"【{topic['tag']}·热度#{topic['heatRank']}·近{topic['recentCount']}人】"
    item = {
        "id": 0,
        "title": short_title(qtext),
        "q": qtext,
        "topicEn": topic["topicEn"],
        "topicZh": topic["topicZh"],
        "tag": topic["tag"],
        "recentCount": topic["recentCount"],
        "heatRank": topic["heatRank"],
        "tip": tip_prefix + "同桌当季小题；refresh 后按 Freestyle 填槽。",
        "logic": "同桌当季小题；待 Freestyle 对齐。",
        "material": "",
        "words": {s: [] for s in steps},
        "frames": {},
        "sample": "",
        "sampleOk": False,
        "sampleNote": "pending-refresh",
        "sampleSource": "tongzhuo-align",
        "wordSource": "tongzhuo-align",
    }
    if old:
        for k in ("clueId",):
            if old.get(k):
                item[k] = old[k]
    return item


def main() -> None:
    inv = json.loads(INV.read_text(encoding="utf-8"))
    by_canonical: dict[str, list[str]] = {}
    for _name, meta in inv["topics"].items():
        can = meta["canonical"]
        by_canonical[can] = curate(meta["questions"])

    # Ensure TOPICS coverage
    missing_topics = [t[0] for t in TOPICS if t[0] not in by_canonical]
    if missing_topics:
        raise SystemExit(f"inventory missing topics: {missing_topics}")

    heat = build_heat(by_canonical)
    HEAT.write_text(json.dumps(heat, ensure_ascii=False, indent=2), encoding="utf-8")

    old_data = load_p1()
    old_idx = old_index(old_data)

    # Flatten topic meta for stubs
    topic_meta = {
        t[0]: {
            "topicEn": t[0],
            "topicZh": t[1],
            "tag": t[2],
            "heatRank": i + 1,
            "recentCount": heat_counts(len(TOPICS))[i],
        }
        for i, t in enumerate(TOPICS)
    }

    categories = []
    pack_todo: list[dict] = []
    total = 0
    for cat in heat:
        questions = []
        qid = 1
        for topic in cat["topics"]:
            tm = topic_meta[topic["topicEn"]]
            for qtext in topic["questions"]:
                old = old_idx.get(norm_q(qtext))
                item = stub_item(cat["id"], cat["steps"], {**tm, **topic}, qtext, old)
                item["id"] = qid
                questions.append(item)
                qid += 1
                total += 1
                kits = material_ids_for_question(topic["topicEn"], qtext)
                has_pack = bool(kits) and all(get_pack(qtext, kid) for kid in kits[:2])
                if len(kits) < 2 or not has_pack:
                    pack_todo.append(
                        {
                            "topicEn": topic["topicEn"],
                            "topicZh": topic["topicZh"],
                            "cat": cat["id"],
                            "q": qtext,
                            "kits": kits,
                            "needPack": not has_pack,
                            "needKits": len(kits) < 2,
                        }
                    )
        categories.append(
            {
                "id": cat["id"],
                "name": cat["name"],
                "steps": cat["steps"],
                "questions": questions,
            }
        )

    data = {
        "meta": {
            "season": "2026年9-12月",
            "heatSource": "同桌英语 queryTopicIssuesProblem（全量对齐）",
            "note": "题面以同桌当季为准；每话题精选最多6题；Freestyle 素材按题扣题",
            "totalQuestions": total,
            "sampleLogicFail": total,
            "coreKits": old_data.get("meta", {}).get("coreKits"),
            "materialBank": old_data.get("meta", {}).get("materialBank"),
        },
        "categories": categories,
    }
    out = (
        "// P1 data - 2026年9-12月在考题 + 可组合生活素材库（固定四步）\n"
        "const P1_DATA = "
        + json.dumps(data, ensure_ascii=False, indent=2)
        + ";\n\nif (typeof window !== 'undefined') {\n  window.P1_DATA = P1_DATA;\n}\n"
    )
    P1.write_text(out, encoding="utf-8")

    TODO.write_text(json.dumps(pack_todo, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        f"aligned from Tongzhuo → {P1}",
        f"total_q={total} heat={HEAT.name}",
        f"pack_todo={len(pack_todo)} (needKits or needPack)",
    ]
    for c in categories:
        lines.append(f"  {c['id']}: {len(c['questions'])}")
    SUMMARY.write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    # per-topic curated sizes
    for te, zh, tag in TOPICS:
        print(f"  [{tag}] {te}: {len(by_canonical[te])}")


if __name__ == "__main__":
    main()
