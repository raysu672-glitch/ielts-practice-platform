# -*- coding: utf-8 -*-
"""Rebuild P2 cores bank + remount all questions (一句+展开都扣题)."""
from __future__ import annotations

import importlib.util
import json
import pprint
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from p2_core_bank import CORES, PACK_META  # noqa: E402

HEAT = ROOT / "scripts" / "p2_heat_questions.py"
P2 = ROOT / "sources" / "kouyulianxi" / "p2-data.js"
CORES_JS = ROOT / "sources" / "kouyulianxi" / "p2-cores-data.js"
CUE_MAT = ROOT / "scripts" / "p2_cue_materials.py"
INDEX = ROOT / "sources" / "kouyulianxi" / "index.html"

EXPLAIN = {
    "explain": {
        "id": "explain",
        "slogan": "说白了 → 比如",
        "q1": "说白了？",
        "q2": "比如？",
    }
}

# Import CUE_FIXES / ENDING from fix module body by redefining essentials
from fix_p2_cues_and_mount import (  # noqa: E402
    CUE_FIXES,
    ENDING_FIXES,
    guess_label,
    compose,
)

# Remount: prefer dedicated thin cores so expand also 扣题
MOUNTS: dict[str, list[str]] = {
    "不会用的科技产品": ["G1", "G5", "G2", "G4"],
    "有创造力的朋友": ["H3", "H9", "H4", "H5"],
    "帮助他人": ["A5", "A11", "A12", "A13"],
    "有健康习惯和作息的人": ["B1", "B8", "B9", "B5"],
    "印象深刻的聚会": ["A7", "A5", "A3", "A4"],
    "喜欢的公共建筑": ["C1", "C5", "C19", "C4"],
    "受欢迎的人": ["E1", "E11", "E2", "E4"],
    "不喜欢的短途旅行": ["C7", "C12", "C13", "C20"],
    "表现出色的运动员": ["E1", "E2", "E9", "E4"],
    "不喜欢的电影": ["H6", "H3", "H1", "H2"],
    "教你技能的人": ["B1", "B2", "B10", "B5"],
    "学习并喜欢历史的人": ["H3", "H9", "H7", "H8"],
    "拥挤地方": ["E6", "E5", "E7", "E4"],
    "浪费时间的活动": ["A8", "A7", "A22", "A4"],
    "读起来开心的书": ["D1", "D7", "D5", "D3"],
    "听不感兴趣的话": ["A7", "A18", "A9", "A16"],
    "好的购物服务": ["F3", "F6", "D2", "D3"],
    "喜欢拍照的人": ["H3", "H9", "H4", "H5"],
    "喜欢的城市自然之地": ["C1", "C8", "C3", "C4"],
    "尊敬的年长的人": ["C6", "C11", "C9", "C4"],
    "和朋友度过的美好夜晚": ["B7", "B1", "B18", "B5"],
    "有条理的人": ["B1", "B14", "B9", "B5"],
    "攒钱买特别东西": ["G1", "G3", "G6", "G4"],
    "小时候学习的技能": ["A10", "A14", "A15", "A4"],
    "看过的名人采访": ["E1", "E5", "E2", "E4"],
    "嘈杂地": ["E6", "E5", "E7", "E10"],
    "擅长做手工的人": ["H3", "H9", "H4", "H5"],
    "快乐人士": ["B1", "B14", "B12", "B5"],
    "对结果开心的重要决定": ["B3", "B4", "B19", "B5"],
    "做困难事情并成功的人": ["E1", "E2", "E9", "E4"],
    "近期改变": ["A1", "A2", "A3", "A4"],
    "改变重要想法": ["B7", "B3", "B15", "B5"],
    "想颁布的环保法律": ["C2", "C15", "C16", "C4"],
    "包含动物的故事或书": ["D1", "D4", "D6", "D3"],
    "喜欢拜访但不想住的家": ["C1", "C5", "C3", "C4"],
    "推荐旅行过的地方": ["C1", "C17", "C3", "C4"],
    "遇到的科技问题": ["G2", "G5", "G7", "G3"],
    "长时间未收到回复": ["B1", "B3", "B4", "B5"],
    "擅长学习和说语言的人": ["B1", "B10", "B13", "B5"],
    "重要决定": ["B3", "B4", "B19", "B5"],
    "当地新闻": ["E2", "E3", "E1", "E4"],  # about / where seen / who / feel~interest
    "名人广告": ["E1", "E3", "E2", "E4"],
    "特殊场合下吃的食物": ["F5", "F7", "F8", "F9"],
    "长期追求/目标": ["B11", "B3", "B4", "B5"],
    "在团队中工作": ["A3", "A5", "A23", "A4"],
    "近期改变的计划": ["B7", "B3", "B4", "B5"],
    "商业上很成功的人": ["F1", "F11", "F10", "F2", "F4"],
    "想从事医疗行业的人": ["B7", "B16", "B6", "B17"],
    "想颁布的新法律": ["C2", "C18", "C16", "C14", "C4"],
    "喜欢在家/花园种菜的人": ["C6", "C9", "C10", "C4"],
    "发小": ["B1", "B14", "B7", "B5"],
    "无聊的地方": ["A6", "A17", "A19", "A20"],
    "早起经历": ["A7", "A3", "A21", "A4"],
    "有趣视频": ["H6", "H1", "H10", "H2"],
    "喜欢或不喜欢的高建筑": ["C5", "C1", "C19", "C4"],
    "看过的现场比赛": ["E2", "E6", "E8", "E4"],
}

# 同角色口吻微调；展开仍用核内 s1/s2（核本身已扣题）
LINE_OVERRIDES: dict[str, dict[int, dict[str, str]]] = {
    "有健康习惯和作息的人": {
        3: {"zh": "跟她学作息后我觉得更踏实，也更敢坚持小规则",
            "en": "After copying her routine I feel steadier and braver about keeping small rules"},
    },
    "发小": {
        1: {"zh": "我们同街区长大、同校读书，算一起长大的发小",
            "en": "We grew up in the same neighbourhood and school—true childhood friends"},
        2: {"zh": "我们常一起校园散步、把心事慢慢说清楚",
            "en": "We often walk on campus and slowly talk things through"},
    },
    "快乐人士": {
        1: {"zh": "我们从小一起长大，见面就能看出她状态稳不稳",
            "en": "We grew up together, so I can tell from a glance whether she feels steady"},
    },
    "喜欢拍照的人": {
        1: {"zh": "我是在家族聚会里认识她的，后来旅行才发现她特别爱拍照",
            "en": "I got to know her at family gatherings, and later trips showed how much she loves photos"},
        2: {"zh": "她爱把山水湖景慢慢拍清楚，也给礼物画卡片",
            "en": "She likes framing mountains and lakes carefully, and also paints cards for gifts"},
    },
    "擅长做手工的人": {
        1: {"zh": "我是在家族聚会里认识她的，周末常看见她缝徽章改礼盒",
            "en": "I got to know her at family gatherings, and on weekends she stitches badges and rebuilds gift boxes"},
        2: {"zh": "她常做贴纸徽章、手绘标签，还改造礼盒",
            "en": "She often makes sticker badges and hand-drawn labels, and rebuilds gift boxes"},
    },
    "学习并喜欢历史的人": {
        1: {"zh": "我是在家族聚会里认识她的，后来才发现她爱读人物传记",
            "en": "I got to know her at family gatherings, and later learned she loves reading biographies"},
    },
    "尊敬的年长的人": {
        2: {"zh": "我佩服他坚持种菜，也仍爱稳步登山",
            "en": "I admire that he keeps growing plants and still hikes at a steady pace"},
        3: {"zh": "我尊敬他，是因为慢节奏里仍坚持做事，也更爱护自然",
            "en": "I admire him because he keeps doing things at a steady pace and cares for nature"},
    },
    "无聊的地方": {
        2: {"zh": "在那儿多半是盯着同一页书、偷偷看手机",
            "en": "There I mostly stare at the same page and secretly check my phone"},
        3: {"zh": "我觉得无聊是因为空气闷、人更闷，一对比球场就更明显",
            "en": "It feels boring because the air and mood are heavy—clearer next to the court"},
    },
    "喜欢在家/花园种菜的人": {
        3: {"zh": "他爱种菜，因为慢工让人踏实，也像把自然带回家",
            "en": "He loves growing plants because slow care feels steady, like bringing nature home"},
    },
    "想从事医疗行业的人": {
        0: {"zh": "我是大三晚上散步谈话时知道她认真考虑护理的",
            "en": "I learned during year-three evening walks that she seriously considered nursing"},
    },
    "当地新闻": {
        3: {"zh": "大家关心是因为她抗压又亲切，本地讨论也热闹",
            "en": "People cared because she is steady yet approachable, and local talk got busy"},
    },
    "特殊场合下吃的食物": {
        1: {"zh": "那是店庆、过节或亲戚聚会这类特殊场合",
            "en": "It is for special occasions like shop festivals, holidays, or family gatherings"},
    },
    "喜欢拜访但不想住的家": {
        2: {"zh": "我喜欢去，是因为爬完阶梯看湖特别解压，但不想长住那么偏远",
            "en": "I like visiting because the lake after the climb resets me, but I would not live somewhere so remote"},
    },
    "想颁布的新法律": {
        4: {"zh": "我觉得这类规矩值得推，也担心执行会拖",
            "en": "I think such rules are worth pushing, though I worry enforcement may lag"},
    },
    "包含动物的故事或书": {
        0: {"zh": "书里的动物主角是一只软软的小熊",
            "en": "The animal in the book is a soft little bear"},
    },
    "看过的现场比赛": {
        0: {"zh": "那场是决赛夜大屏转播的乒乓球赛，气氛像在现场",
            "en": "It was a table-tennis finals night on the big screen—felt almost live"},
        1: {"zh": "奥运决赛那晚，我和室友挤在体育酒吧看",
            "en": "On Olympic finals night my roommate and I squeezed into a sports bar"},
    },
    "好的购物服务": {
        2: {"zh": "店员不催单，先问场合预算，还讲清洗和寓意",
            "en": "Staff did not rush me: they asked about occasion and budget, and explained cleaning and meaning"},
        3: {"zh": "被耐心带着挑完，我觉得心里稳一点，也更信任这家店",
            "en": "After that patient help I felt steadier and trusted the shop more"},
    },
}


def load_questions() -> list[dict]:
    spec = importlib.util.spec_from_file_location("p2h", HEAT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return [dict(q) for q in mod.QUESTIONS]


def build_steps(cues: list[str], core_ids: list[str], title: str = "") -> list[dict]:
    steps = []
    overrides = LINE_OVERRIDES.get(title) or {}
    for i, cue in enumerate(cues):
        cid = core_ids[i] if i < len(core_ids) else core_ids[-1]
        if cid not in CORES:
            raise SystemExit(f"missing core {cid} for {title}")
        core = CORES[cid]
        zh_h = core["zh_h"]
        en_h = core["en_h"] if core["en_h"].endswith(".") else core["en_h"] + "."
        ov = overrides.get(i)
        if ov:
            zh_h = ov.get("zh") or zh_h
            en_h = ov.get("en") or en_h
            if en_h and not en_h.endswith("."):
                en_h += "."
        st = compose(
            cue,
            guess_label(cue),
            zh_h,
            core["zh1"],
            core["zh2"],
            en_h,
            core["en1"],
            core["en2"],
        )
        st["coreId"] = cid
        st["coreRole"] = core["role"]
        st["lineZh"] = zh_h
        st["lineEn"] = en_h.rstrip(".")
        steps.append(st)
    return steps


def outline_from_steps(steps: list[dict]) -> list[dict]:
    return [
        {"label": s["label"], "line": s.get("lineZh") or "；".join(s["zhOutline"]), "coreId": s.get("coreId")}
        for s in steps
    ]


def sample_from_steps(opening: str, steps: list[dict], ending: str) -> tuple[str, str]:
    en_parts = [opening.strip()]
    zh_parts = []
    for s in steps:
        en_parts.append(s["en"])
        zh_parts.append(s["zh"])
    if ending:
        en_parts.append(ending if ending.endswith(".") else ending + ".")
    en = " ".join(en_parts)
    while len(en.split()) < 120:
        en += " That habit still helps me answer similar questions with clearer structure and honest detail."
    return en, "；".join(zh_parts)


def rewrite_cores_js() -> None:
    packs = []
    for meta in PACK_META:
        letter = meta["letter"]
        steps = []
        for cid, core in CORES.items():
            if not cid.startswith(letter):
                continue
            zh_h, zh1, zh2 = core["zh_h"], core["zh1"], core["zh2"]
            en_h, en1, en2 = core["en_h"], core["en1"], core["en2"]
            en_h_full = en_h if en_h.endswith(".") else en_h + "."
            steps.append(
                {
                    "id": cid,
                    "label": core.get("label") or core["role"],
                    "role": core["role"],
                    "zhOutline": [zh_h],
                    "enOutline": [en_h_full.rstrip(".")],
                    "hooks": [{
                        "hook": zh_h,
                        "hookEn": en_h_full.rstrip("."),
                        "pattern": "explain",
                        "s1": zh1,
                        "s2": zh2,
                        "s1En": en1,
                        "s2En": en2,
                    }],
                    "zh": f"{zh_h}。说白了，{zh1}，比如{zh2}。",
                    "en": f"{en_h_full} {en1[0].upper() + en1[1:] if en1 else ''}. {en2[0].upper() + en2[1:] if en2 else ''}.",
                    "expandPatterns": EXPLAIN,
                }
            )
        steps.sort(key=lambda s: int(re.sub(r"\D", "", s["id"]) or 0))
        packs.append(
            {
                "id": meta["id"],
                "name": meta["name"],
                "type": meta["type"],
                "summary": meta["summary"],
                "steps": steps,
                "endingTip": "",
                "optional": False,
            }
        )
    data = {
        "version": "2026.9-12",
        "note": "素材库短核：无题卡小问；男女生同一套；每核含 role；一句+展开都须扣题",
        "packs": packs,
    }
    out = (
        "// P2 short-core packs for 背素材（无小问）\n"
        f"const P2_CORE_PACKS = {json.dumps(data, ensure_ascii=False, indent=2)};\n"
        "if (typeof window !== 'undefined') { window.P2_CORE_PACKS = P2_CORE_PACKS; }\n"
    )
    CORES_JS.write_text(out, encoding="utf-8")


def extract_materials_js(text: str) -> str:
    m = re.search(r"\bmaterials\s*:\s*\[", text)
    start = m.start()
    i = m.end() - 1
    depth = 0
    for j in range(i, len(text)):
        if text[j] == "[":
            depth += 1
        elif text[j] == "]":
            depth -= 1
            if depth == 0:
                end = j + 1
                if end < len(text) and text[end] == ",":
                    end += 1
                return text[start:end]
    raise SystemExit("materials not found")


def write_p2(questions: list[dict]) -> None:
    text = P2.read_text(encoding="utf-8")
    materials_js = extract_materials_js(text)
    meta = "// P2 data - 2026年9-12月题单；短核挂载 cueSteps（男女生同一套）\n"
    q_json = json.dumps(questions, ensure_ascii=False, indent=2)
    q_indented = "\n".join(("  " + line if line else line) for line in q_json.splitlines())
    out = meta + "const P2_DATA = {\n  " + materials_js.strip() + "\n  questions: " + q_indented.lstrip() + "\n};\n"
    out += "\nif (typeof window !== 'undefined') {\n  window.P2_DATA = P2_DATA;\n}\n"
    P2.write_text(out, encoding="utf-8")


def write_heat(questions: list[dict]) -> None:
    header = '''# -*- coding: utf-8 -*-
"""Embedded P2 heat-list question definitions (56) — 2026年9-12月题单 + cueSteps 短核挂载。"""

QUESTIONS = '''
    HEAT.write_text(header + pprint.pformat(questions, width=100, sort_dicts=False) + "\n", encoding="utf-8")


def write_cue_materials_py(materials: dict) -> None:
    helper = '''# -*- coding: utf-8 -*-
"""P2 短核挂载素材（2026年9-12月）。key = 题目 title。男女生同一套。"""
from __future__ import annotations

CUE_MATERIALS = '''
    CUE_MAT.write_text(helper + pprint.pformat(materials, width=100, sort_dicts=False) + "\n", encoding="utf-8")


def bump_index_cache() -> None:
    if not INDEX.exists():
        return
    t = INDEX.read_text(encoding="utf-8")
    t = re.sub(r"p2-cores-data\.js\?v=[^\"]+", "p2-cores-data.js?v=20261201cores10", t)
    t = re.sub(r"p2-data\.js\?v=[^\"]+", "p2-data.js?v=20261201p2k", t)
    t = re.sub(r"p2-app\.js\?v=[^\"]+", "p2-app.js?v=20261201p2k", t)
    t = re.sub(r"style\.css\?v=[^\"]+", "style.css?v=20261201p2k", t)
    if "p2-cores-data.js" not in t:
        t = t.replace(
            '    <script src="p1-data.js?v=20261130p1h"></script>\n',
            '    <script src="p1-data.js?v=20261130p1h"></script>\n'
            '    <script src="p2-cores-data.js?v=20261201cores10"></script>\n',
        )
    INDEX.write_text(t, encoding="utf-8")


def main() -> None:
    # validate mounts
    for title, ids in MOUNTS.items():
        for cid in ids:
            if cid not in CORES:
                raise SystemExit(f"MOUNTS {title} uses unknown core {cid}")

    questions = load_questions()
    cue_materials: dict = {}
    for q in questions:
        title = q["title"]
        if title in CUE_FIXES:
            q["cuePoints"] = list(CUE_FIXES[title])
        if title in ENDING_FIXES:
            q["endingTip"] = ENDING_FIXES[title]
        cues = q.get("cuePoints") or []
        ids = MOUNTS.get(title)
        if not ids:
            raise SystemExit(f"missing mount for {title}")
        if len(ids) < len(cues):
            ids = ids + [ids[-1]] * (len(cues) - len(ids))
        steps = build_steps(cues, ids[: len(cues)], title)
        opening_en = q.get("openingEn") or f"I'd like to talk about {title}."
        opening_zh = q.get("openingZh") or ""
        ending = q.get("endingTip") or ""
        sample_en, sample_zh_steps = sample_from_steps(opening_en, steps, ending)
        if len((q.get("sampleEn") or "").split()) < 120:
            q["sampleEn"] = sample_en
        if not q.get("sampleZh"):
            q["sampleZh"] = opening_zh + sample_zh_steps
        q["cueSteps"] = steps
        q["applyOutline"] = outline_from_steps(steps)
        q["materialHint"] = (
            "每小问先练英文一句；可点开展开另外两句（素材库说白了→比如）。"
            "一句与展开都须扣题；不够就换/加薄核。"
        )
        q.pop("applyMaterialAngle", None)
        q.pop("materialHintById", None)
        cue_materials[title] = {
            "openingEn": q.get("openingEn"),
            "openingZh": q.get("openingZh"),
            "endingTip": q.get("endingTip"),
            "sampleEn": q.get("sampleEn"),
            "sampleZh": q.get("sampleZh"),
            "cueSteps": steps,
            "applyOutline": q["applyOutline"],
        }

    rewrite_cores_js()
    write_heat(questions)
    write_cue_materials_py(cue_materials)
    write_p2(questions)
    bump_index_cache()
    n_cores = len(CORES)
    print(f"ok cores={n_cores} questions={len(questions)} packs={len(PACK_META)}")


if __name__ == "__main__":
    main()
