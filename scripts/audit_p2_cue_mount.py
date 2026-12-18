# -*- coding: utf-8 -*-
"""Audit P2 questions: cue coverage, mount fit, angle gaps (skill ielts-p2-material-mount)."""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P2 = ROOT / "sources/kouyulianxi/p2-data.js"
OUT = ROOT / "_p2_cue_mount_audit.md"

# question title keywords -> expected eye
# 题眼粗分：避免单字「家/人」误伤（如「为家人骄傲」「对家庭重要的东西」）
PLACE = (
    "地方",
    "之地",
    "建筑",
    "旅行",
    "嘈杂",
    "拥挤",
    "拜访但不想住的家",
    "无聊地方",
    "无聊的地方",
    "公园",
    "天池",
    "安静的地方",
    "城市",
    "商店",
)
PERSON = (
    "之人",
    "的人",
    "家人",
    "朋友",
    "发小",
    "名人",
    "运动员",
    "采访",
    "广告",
    "年长",
    "叔叔",
    "阿姨",
    "孩子",
    "室友",
)
OBJECT = ("东西", "产品", "书", "电影", "视频", "食物", "科技", "玩具", "球", "物品", "App", "程序")
EVENT = (
    "活动",
    "经历",
    "技能",
    "比赛",
    "赛事",
    "工作",
    "帮助",
    "聚会",
    "早起",
    "目标",
    "抱负",
    "决定",
    "计划",
    "习惯",
    "改变",
    "浪费",
    "服务",
    "新闻",
    "回复",
    "鼓励",
    "自学",
    "想象",
    "微笑",
    "骄傲",
)

MAT_TYPE = {
    "yumeng": "人物",
    "sun": "人物",
    "linlin": "人物",
    "movie": "影视",
    "badminton": "事件",
    "bear": "物品",
    "basketball": "物品",
    "tianchi": "地点",
    "robot": "物品",
}


def extract_json_array(text: str, key: str) -> list | dict:
    i = text.find(key)
    if i < 0:
        raise SystemExit(f"missing {key}")
    j = text.find("[", i) if key.endswith("s") or key == "questions:" else text.find("{", i)
    # materials starts with [, questions with [
    j = text.find("[", i)
    if j < 0:
        raise SystemExit("no [")
    depth = 0
    for k in range(j, len(text)):
        if text[k] == "[":
            depth += 1
        elif text[k] == "]":
            depth -= 1
            if depth == 0:
                return json.loads(text[j : k + 1])
    raise SystemExit("unclosed")


def parse_materials_loose(text: str) -> dict[str, dict]:
    """Parse materials from JS object array (not pure JSON)."""
    known = set(MAT_TYPE)
    mats: dict[str, dict] = {}
    for mid in known:
        m = re.search(rf'id:\s*"{mid}"', text)
        if not m:
            continue
        start = m.start()
        nxt = len(text)
        for other in known:
            if other == mid:
                continue
            o = text.find(f'id: "{other}"', start + 10)
            if 0 <= o < nxt:
                nxt = o
        qpos = text.find("\n  questions:", start)
        if 0 <= qpos < nxt:
            nxt = qpos
        block = text[start:nxt]
        t = re.search(r'type:\s*"([^"]+)"', block)
        labels = re.findall(r'label:\s*"([^"]+)"', block)
        outlines = []
        for o in re.findall(r"zhOutline:\s*\[(.*?)\]", block, re.S):
            outlines.extend(re.findall(r'"([^"]+)"', o))
        zh_bits = re.findall(r'zh:\s*"((?:\\.|[^"\\])*)"', block)
        mats[mid] = {
            "type": (t.group(1) if t else MAT_TYPE.get(mid, "?")),
            "step_labels": labels,
            "outlines": outlines,
            "zh_joined": "\n".join(zh_bits),
        }
    return mats


def q_eye(title: str) -> str:
    if any(k in title for k in PLACE):
        return "地点"
    if any(k in title for k in PERSON):
        return "人物"
    if any(k in title for k in OBJECT):
        return "物品"
    if any(k in title for k in EVENT):
        return "经历"
    return "其他"


def cross_type(eye: str, mat_type: str) -> bool:
    if eye == "地点" and mat_type != "地点":
        return True
    if eye == "人物" and mat_type != "人物":
        return True
    if eye == "物品" and mat_type not in ("物品", "影视"):
        return True
    # 经历 can borrow 事件/人物/物品 with angle — flag soft
    return False


def cue_coverage(q: dict) -> tuple[str, list[str]]:
    cues = q.get("cuePoints") or []
    outline = q.get("applyOutline") or []
    if not cues:
        return "无cue", []
    if not outline:
        return "缺答题线", list(cues)
    # heuristic: enough outline rows vs cues (ending often merged)
    if len(outline) + 1 < len(cues):
        return "答题线偏少", [f"cue={len(cues)} outline={len(outline)}"]
    return "ok", []


def zh_logic_flags(mat: dict) -> list[str]:
    flags = []
    zh = mat.get("zh_joined") or ""
    # very rough: long paragraphs without 说白了/比如 may be harder
    chunks = [c for c in zh.split("\\n") if c.strip()] or zh.split("\n")
    plain = zh.replace("\\n", "")
    if plain and "说白了" not in plain and "比如" not in plain:
        flags.append("少说白了/比如链")
    # density of commas / length
    if len(plain) > 800 and plain.count("。") < 6:
        flags.append("中文段可能过密")
    return flags


def angle_needed_and_missing(q: dict, mat: dict, eye: str) -> bool:
    """Cross-eye mount without applyMaterialAngle or without angle-like step label."""
    mid = q.get("materialId") or ""
    mt = mat.get("type") or MAT_TYPE.get(mid, "?")
    if not cross_type(eye, mt):
        return False
    if q.get("applyMaterialAngle"):
        key = str(q["applyMaterialAngle"])
        labels = " ".join(mat.get("step_labels") or [])
        if key and key in labels:
            return False  # has angle
        # angle key set but no matching label
        return True
    # cross type, no angle field
    return True


def classify(q: dict, mats: dict) -> tuple[str, list[str]]:
    notes: list[str] = []
    mid = q.get("materialId") or (q.get("materialIds") or ["?"])[0]
    mat = mats.get(mid, {"type": "?", "step_labels": [], "zh_joined": ""})
    eye = q_eye(q.get("title") or "")
    mt = mat.get("type") or MAT_TYPE.get(mid, "?")

    cov, cov_notes = cue_coverage(q)
    if cov != "ok":
        notes.append(cov)
        notes.extend(cov_notes)

    missing_angle = angle_needed_and_missing(q, mat, eye)
    if missing_angle:
        notes.append(f"跨型缺角度({eye}←{mt}/{mid})")

    # name-only soft: outline empty and cross
    if cross_type(eye, mt) and not (q.get("applyOutline") or []):
        notes.append("跨型且无答题线，易蹭名")

    zh_flags = zh_logic_flags(mat)
    if zh_flags:
        notes.append("素材中文:" + ",".join(zh_flags))

    # verdict priority
    if missing_angle or "跨型且无答题线" in ";".join(notes):
        # if only zh flags and has outline+angle, not 文不对题
        if missing_angle:
            verdict = "缺角度"
        else:
            verdict = "文不对题"
    elif cov != "ok":
        verdict = "缺答题线"
    elif zh_flags:
        verdict = "中文待顺"
    else:
        # still soft-check: cross with outline but no angle field — already missing_angle
        verdict = "合格"

    # refine: cross + outline but no angle → 缺角度
    # cross + no outline → 文不对题
    if cross_type(eye, mt) and not (q.get("applyOutline") or []):
        verdict = "文不对题"
    elif missing_angle:
        verdict = "缺角度"

    if verdict == "合格" and zh_flags:
        verdict = "中文待顺"

    return verdict, notes


def main() -> None:
    text = P2.read_text(encoding="utf-8")
    qs = extract_json_array(text, "questions:")
    mats = parse_materials_loose(text)

    rows = []
    for q in qs:
        mid = q.get("materialId") or "+".join(q.get("materialIds") or [])
        eye = q_eye(q.get("title") or "")
        verdict, notes = classify(q, mats)
        rows.append(
            {
                "heat": q.get("heatRank") or 99,
                "title": q.get("title"),
                "eye": eye,
                "mid": mid,
                "mtype": mats.get(mid.split("+")[0], {}).get("type")
                or MAT_TYPE.get(mid.split("+")[0], "?"),
                "verdict": verdict,
                "notes": notes,
                "cues": len(q.get("cuePoints") or []),
                "outline": len(q.get("applyOutline") or []),
                "angle": q.get("applyMaterialAngle") or "",
            }
        )

    rows.sort(key=lambda r: (r["heat"], r["title"] or ""))

    by_v = defaultdict(list)
    for r in rows:
        by_v[r["verdict"]].append(r)

    lines = [
        "# P2 题卡挂载审计（第 1 步）",
        "",
        "依据：`.cursor/skills/ielts-p2-material-mount/SKILL.md`",
        "",
        f"题目数：**{len(rows)}**",
        "",
        "## 汇总",
        "",
    ]
    for v in ("合格", "缺答题线", "缺角度", "文不对题", "中文待顺"):
        lines.append(f"- **{v}**：{len(by_v.get(v, []))}")
    lines.extend(["", "## 按热度明细", "", "| 热度 | 题 | 题眼 | 素材 | 判定 | 备注 |", "|---:|---|---|---|---|---|"])

    for r in rows:
        note = "；".join(r["notes"]) if r["notes"] else "—"
        note = note.replace("|", "/")
        angle = f" angle=`{r['angle']}`" if r["angle"] else ""
        lines.append(
            f"| {r['heat']} | {r['title']} | {r['eye']} | {r['mid']}({r['mtype']}) | **{r['verdict']}** | cue{r['cues']}/线{r['outline']}{angle} {note} |"
        )

    lines.extend(
        [
            "",
            "## 建议下一改的题（热度优先，非合格）",
            "",
        ]
    )
    todo = [r for r in rows if r["verdict"] != "合格"]
    for i, r in enumerate(todo[:15], 1):
        lines.append(f"{i}. #{r['heat']} {r['title']} → {r['verdict']}（{r['mid']}）")

    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(OUT)
    for v in ("合格", "缺答题线", "缺角度", "文不对题", "中文待顺"):
        print(f"{v}: {len(by_v.get(v, []))}")
    print("top todo:")
    for r in todo[:10]:
        print(f"  #{r['heat']} {r['title']} [{r['verdict']}]")


if __name__ == "__main__":
    main()
