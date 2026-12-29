# -*- coding: utf-8 -*-
"""Rebuild P2 from 小问分步示范 + 精神层面补充.

真源：
  scripts/p2_demo_bank.py（由 parse_p2_demo_mds.py 从 md 解析）
  scripts/p2_spirit_bank.py
产出：p2-anchors-data.js（精神库）+ p2_heat_questions.py + p2-data.js + p2_cue_materials.py
"""
from __future__ import annotations

import importlib.util
import json
import pprint
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from p2_demo_bank import DEMO_BANK  # noqa: E402
from p2_direction_slim import slim_direction, slim_group  # noqa: E402
from p2_spirit_bank import SPIRIT_BANK  # noqa: E402

HEAT = ROOT / "scripts" / "p2_heat_questions.py"
P2 = ROOT / "sources" / "kouyulianxi" / "p2-data.js"
ANCHORS_JS = ROOT / "sources" / "kouyulianxi" / "p2-anchors-data.js"
CUE_MAT = ROOT / "scripts" / "p2_cue_materials.py"
INDEX = ROOT / "sources" / "kouyulianxi" / "index.html"

TITLE_MAP = DEMO_BANK["titleMap"]
BY_TITLE = DEMO_BANK["byTitle"]
SPIRIT_CATS = {c["num"]: c for c in SPIRIT_BANK["categories"] if c.get("num")}
GAIN = next(c for c in SPIRIT_BANK["categories"] if c["id"] == "spirit-gain")


def load_questions() -> list[dict]:
    spec = importlib.util.spec_from_file_location("p2h", HEAT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return [dict(q) for q in mod.QUESTIONS]


def demo_for(title: str) -> dict:
    key = TITLE_MAP.get(title, title)
    if key not in BY_TITLE:
        raise KeyError(f"no demo for {title} (-> {key})")
    return BY_TITLE[key]


def make_steps(demo: dict) -> list[dict]:
    steps = []
    for cue in demo.get("cues") or []:
        p1 = []
        for p in cue.get("p1Steps") or []:
            p1.append(
                {
                    "k": p.get("k") or "正面",
                    "en": (p.get("en") or "").rstrip("."),
                    "zh": p.get("zh") or "",
                }
            )
        line_en = p1[0]["en"] if p1 else ""
        line_zh = p1[0]["zh"] if p1 else ""
        steps.append(
            {
                "cue": cue.get("cue") or "",
                "label": cue.get("qtype") or "",
                "role": "",
                "lineEn": line_en,
                "lineZh": line_zh or (p1[0]["k"] if p1 else ""),
                "p1Steps": p1,
                "zhOutline": [f"{p['k']}：{p['en']}" for p in p1],
                "hooks": [],
                "zh": " → ".join(f"{p['k']}：{p['en']}" for p in p1),
                "en": " ".join(
                    (p["en"] if p["en"].endswith(".") else p["en"] + ".") for p in p1 if p["en"]
                ),
                "expandPatterns": None,
            }
        )
    return steps


def _norm(s: str) -> str:
    return " ".join((s or "").lower().replace(".", " ").split())


def sample_en(opening: str, steps: list[dict], spirit_en: str, gain_en: str) -> str:
    parts: list[str] = []
    seen: set[str] = set()

    def add(t: str) -> None:
        t = (t or "").strip()
        if not t:
            return
        key = _norm(t)
        if key in seen:
            return
        seen.add(key)
        parts.append(t if t.endswith((".", "!", "?")) else t + ".")

    add(opening)
    for s in steps:
        for p in s.get("p1Steps") or []:
            add(p.get("en") or "")
    add(spirit_en)
    add(gain_en)
    return " ".join(parts)


def sample_zh(opening_zh: str, steps: list[dict], spirit_zh: list[str], gain: bool) -> str:
    bits = []
    if opening_zh:
        bits.append(opening_zh)
    for i, s in enumerate(steps, 1):
        cue = s.get("cue") or f"小问{i}"
        line = " → ".join(f"{p['k']}" for p in (s.get("p1Steps") or []))
        bits.append(f"{cue}（{line}）" if line else cue)
    if spirit_zh:
        bits.append("精神：" + "；".join(spirit_zh))
    if gain:
        bits.append("可选收获一句")
    return "；".join(bits)


def _spirit_pair_steps(cat_id: str, zh_steps: list, en_steps: list, frame: list) -> list[dict]:
    """四步：共用框标签 + 中文记忆 + 对应英文小句。"""
    out = []
    n = max(len(zh_steps), len(en_steps), 1)
    for i in range(n):
        z = zh_steps[i] if i < len(zh_steps) else ""
        e = en_steps[i] if i < len(en_steps) else ""
        frame_lab = frame[i] if i < len(frame) else f"第 {i+1} 步"
        out.append(
            {
                "id": f"{cat_id}-s{i+1}",
                "label": frame_lab,
                "zhOutline": [z] if z else [],
                "enOutline": [e] if e else [],
                "hooks": [],
                "zh": z,
                "en": e,
                "expandPatterns": None,
            }
        )
    return out


# 每个素材按各自英文内容给的简短步骤提示
SPIRIT_CUES = {
    "spirit-1": ["直接说喜欢", "在那里的放松感", "离开后还想去，想起也开心", "总结为什么喜欢"],
    "spirit-2": ["佩服和感激", "庆幸认识他，他待人好", "至今敬重他，也想学他", "收住对他的感觉"],
    "spirit-3": ["对结果满意", "以前担心，甚至想放弃", "现在踏实了，享受结果", "回头看做对了"],
    "spirit-4": ["当时的烦躁", "处理不了，越试越紧张", "只盼结束，无心做别的", "后来仍记得那种卡住"],
    "spirit-4-v1": ["不想住的原因", "长住放松不了，会想平时的生活", "越住越不对劲", "愿意去但不想住"],
    "spirit-5": ["觉得无聊", "时间难熬，注意力跑掉", "想去做别的，换个地方", "事后觉得不值"],
    "spirit-6": ["肯定这条法律", "有不便但重要，能改习惯", "改善有限，但能慢慢积累", "仍然需要这条规定"],
    "spirit-7": ["他平时就这样", "做事和日常都很自然", "长期如此，别人也会这么说", "所以这样看他"],
    "spirit-7-v1": ["吵的原因", "人声车声，说话要提高嗓门", "一直静不下来，待久了累", "所以觉得这里吵"],
    "spirit-8": ["适合又实用", "长远价值，多年后还在", "和其他选择比较，这个最合适", "所以选这个"],
    "spirit-8-8B": ["对他们有意义", "不是随便选的，背后有原因", "这样看很自然，换谁都会有同感", "所以人们在意"],
    "spirit-gain": ["更能应付了", "学会了怎么做", "收住这份收获"],
}


def rewrite_spirit_js() -> None:
    packs = []
    frame = SPIRIT_BANK.get("frame") or [
        "先亮态度或判断",
        "把心里的、或平时能看见的说清楚",
        "说这不是一下子的事",
        "用一句扣回本题",
    ]
    gain_frame = ["收获·结果", "收获·做法", "收获·收束"]
    for cat in SPIRIT_BANK["categories"]:
        zh_steps = cat.get("zhSteps") or []
        en_steps = cat.get("enSteps") or []
        if not en_steps and cat.get("en"):
            # fallback: keep full paragraph on last step only (should not happen after fix)
            en_steps = [""] * max(0, len(zh_steps) - 1) + [cat["en"]]
        use_frame = gain_frame if cat["id"] == "spirit-gain" else frame
        steps = _spirit_pair_steps(cat["id"], zh_steps, en_steps, SPIRIT_CUES.get(cat["id"], use_frame))

        pack_variants = []
        for vi, var in enumerate(cat.get("variants") or []):
            if var.get("id") == "8A":
                continue  # main already 8A
            vid = var.get("id") or f"v{vi+1}"
            vlabel = var.get("title") or f"换词{vi+1}"
            vzh = var.get("zhSteps") or zh_steps
            ven = var.get("enSteps") or []
            if not ven and var.get("en"):
                ven = [""] * max(0, len(vzh) - 1) + [var["en"]]
            pack_variants.append(
                {
                    "id": vid,
                    "label": vlabel,
                    "steps": _spirit_pair_steps(
                        f"{cat['id']}-{vid}", vzh, ven, SPIRIT_CUES.get(f"{cat['id']}-{vid}", use_frame)
                    ),
                }
            )

        packs.append(
            {
                "id": cat["id"],
                "name": cat["name"] if cat["id"] != "spirit-8" else "为什么这样选 / 为什么这样做（理由）",
                "type": "精神·可复用" if cat["id"] != "spirit-gain" else "可选收获",
                "summary": (cat.get("name") or ""),
                "spiritNum": cat.get("num"),
                "steps": steps,
                "variants": pack_variants,
                "spiritEn": cat.get("en") or " ".join(en_steps),
                "zhSteps": zh_steps,
                "enSteps": en_steps,
                "isSpirit": True,
            }
        )

    payload = {
        "version": "2026.9-12-spirit",
        "note": "背素材=精神层面补充（约8类+可选收获）。套题小问按分步示范；事实说完再挂精神段。",
        "frame": frame,
        "feelAbility": [
            {
                "id": c["id"],
                "zh": c["name"],
                "en": (c.get("en") or "")[:80],
                "num": c.get("num"),
            }
            for c in SPIRIT_BANK["categories"]
            if c.get("num")
        ],
        "packs": packs,
    }
    text = (
        "// P2 spirit bank (精神层面补充) + packs for memorize\n"
        "const P2_ANCHOR_BANK = "
        + json.dumps(payload, ensure_ascii=False, indent=2)
        + ";\n\n"
        "if (typeof window !== 'undefined') {\n"
        "  window.P2_ANCHOR_BANK = P2_ANCHOR_BANK;\n"
        "  window.P2_CORE_PACKS = P2_ANCHOR_BANK;\n"
        "  window.P2_SPIRIT_BANK = P2_ANCHOR_BANK;\n"
        "}\n"
    )
    ANCHORS_JS.write_text(text, encoding="utf-8")


def extract_materials_literal() -> str:
    t = P2.read_text(encoding="utf-8")
    m = re.search(r"materials:\s*\[", t)
    if not m:
        raise SystemExit("materials array not found in p2-data.js")
    start = m.start()
    i = m.end() - 1
    depth = 0
    for j in range(i, len(t)):
        if t[j] == "[":
            depth += 1
        elif t[j] == "]":
            depth -= 1
            if depth == 0:
                return t[start : j + 1]
    raise SystemExit("failed to slice materials")


def write_p2(questions: list[dict]) -> None:
    materials_js = extract_materials_literal()
    q_js = json.dumps(questions, ensure_ascii=False, indent=2)
    q_indented = "\n".join(("  " + line if line else line) for line in q_js.splitlines())
    meta = (
        "// P2 data - 方向组+小问分步示范+精神层面补充\n"
        "// Generated by scripts/rebuild_p2_p1_system.py\n"
    )
    mat = materials_js.strip()
    if not mat.endswith(","):
        mat += ","
    out = meta + "const P2_DATA = {\n  " + mat + "\n  questions: " + q_indented.lstrip() + "\n};\n"
    out += "\nif (typeof window !== 'undefined') {\n  window.P2_DATA = P2_DATA;\n}\n"
    P2.write_text(out, encoding="utf-8")


def write_heat(questions: list[dict]) -> None:
    header = '''# -*- coding: utf-8 -*-
"""Embedded P2 heat-list question definitions — demo cues + spirit."""

QUESTIONS = '''
    HEAT.write_text(header + pprint.pformat(questions, width=100, sort_dicts=False) + "\n", encoding="utf-8")


def write_cue_materials_py(materials: dict) -> None:
    helper = '''# -*- coding: utf-8 -*-
"""P2 套题素材（小问分步示范）。key = 题目 title。"""
from __future__ import annotations

CUE_MATERIALS = '''
    CUE_MAT.write_text(helper + pprint.pformat(materials, width=100, sort_dicts=False) + "\n", encoding="utf-8")


def bump_index_cache() -> None:
    ver = "20261228spirit30b"
    t = INDEX.read_text(encoding="utf-8")
    t = re.sub(r"p2-anchors-data\.js\?v=[^\"]+", f"p2-anchors-data.js?v={ver}", t)
    t = re.sub(r"p2-data\.js\?v=[^\"]+", f"p2-data.js?v={ver}", t)
    INDEX.write_text(t, encoding="utf-8")


def split_spirit_en(cat: dict | None, spirit_en: str) -> tuple[list[str], str]:
    """按素材库把本题精神段拆成四步，保留本题自己的收尾句；返回 (步骤, 换词版 id)。"""
    if not cat or not spirit_en:
        return [], ""
    options = [("", cat.get("enSteps") or [])]
    for vi, var in enumerate(cat.get("variants") or []):
        if var.get("id") != "8A":
            options.append((var.get("id") or f"v{vi + 1}", var.get("enSteps") or []))
    for vid, steps in options:
        head = " ".join(steps[:-1])
        if steps and spirit_en.startswith(head + " "):
            return list(steps[:-1]) + [spirit_en[len(head) + 1 :]], vid
    raise ValueError(f"spiritEn 与素材库不一致：{spirit_en[:60]}")


def main() -> None:
    questions = load_questions()
    cue_materials: dict = {}
    for q in questions:
        title = q["title"]
        demo = demo_for(title)
        steps = make_steps(demo)
        spirit_num = demo.get("spiritNum")
        spirit_cat = SPIRIT_CATS.get(spirit_num) if spirit_num else None
        spirit_zh = demo.get("spiritZhSteps") or (spirit_cat.get("zhSteps") if spirit_cat else [])
        spirit_en = demo.get("spiritEn") or (spirit_cat.get("en") if spirit_cat else "")
        gain_en = demo.get("gainEn") or ""

        # 示范题卡为准；方向对学生只留短事实，不塞教学元说明
        demo_title = TITLE_MAP.get(title, title)
        short_dir = slim_direction(demo_title, demo.get("direction") or "")
        q["cuePoints"] = [c.get("cue") or "" for c in (demo.get("cues") or [])]
        q["openingEn"] = demo.get("openingEn") or ""
        q["openingZh"] = short_dir
        q["directionId"] = f"group-{(demo.get('group') or 'x')[:1]}"
        q["directionName"] = short_dir
        q["directionGroup"] = slim_group(demo.get("group") or "")
        q["directionReuse"] = ""  # 不在学生端展示「也用在/挂组」
        q["studentTip"] = ""  # 教学备注不进页面
        q["anchorId"] = q["directionId"]
        q["spiritNum"] = spirit_num
        q["spiritName"] = spirit_cat["name"] if spirit_cat else (f"第{spirit_num}类" if spirit_num else "")
        note = demo.get("spiritNote") or ""
        # 只留「第 N 类 / 8A」一类短标签
        mnote = re.search(r"(第\s*\d+\s*类|8[AB])", note)
        q["spiritNote"] = (mnote.group(1).replace(" ", "") if mnote else "")
        q["spiritZhSteps"] = spirit_zh
        q["spiritEn"] = spirit_en
        q["spiritEnSteps"], q["spiritVariant"] = split_spirit_en(spirit_cat, spirit_en)
        if q["spiritVariant"] == "8B":
            q["spiritName"] = q["spiritName"].replace("我自己的理由", "别人的理由")
        q["spiritZh"] = "；".join(spirit_zh) if spirit_zh else ""
        q["spiritItems"] = [
            {"id": f"spirit-{spirit_num}", "zh": z, "en": ""} for z in spirit_zh
        ]
        if spirit_en:
            q["spiritItems"].append({"id": f"spirit-{spirit_num}-en", "zh": "口说英文", "en": spirit_en})
        q["gainEn"] = gain_en
        q["endingTip"] = q["spiritZh"] or ""
        q["feelIds"] = [f"spirit-{spirit_num}"] if spirit_num else []
        q["cueSteps"] = steps
        q["applyOutline"] = [
            {"label": s["label"], "line": s["zh"], "cue": s["cue"]} for s in steps
        ]
        q["sampleEn"] = sample_en(q["openingEn"], steps, spirit_en, gain_en)
        q["sampleZh"] = sample_zh(q["openingZh"], steps, spirit_zh, bool(gain_en))
        q["materialHint"] = ""
        q.pop("materialHintById", None)
        q.pop("applyMaterialAngle", None)
        q.pop("openingById", None)
        q.pop("sampleEnById", None)
        q.pop("sampleZhById", None)

        cue_materials[title] = {
            "openingEn": q["openingEn"],
            "openingZh": q["openingZh"],
            "directionName": q["directionName"],
            "directionGroup": q["directionGroup"],
            "spiritNum": spirit_num,
            "spiritEn": spirit_en,
            "spiritZhSteps": spirit_zh,
            "gainEn": gain_en,
            "cueSteps": steps,
            "cuePoints": q["cuePoints"],
        }

    rewrite_spirit_js()
    write_heat(questions)
    write_cue_materials_py(cue_materials)
    write_p2(questions)
    bump_index_cache()
    print(
        f"ok questions={len(questions)} spirit_packs={len(SPIRIT_BANK['categories'])} "
        f"demo={len(BY_TITLE)}"
    )


if __name__ == "__main__":
    main()
