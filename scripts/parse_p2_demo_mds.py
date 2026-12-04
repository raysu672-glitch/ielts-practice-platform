# -*- coding: utf-8 -*-
"""Parse G:\\口语\\雅思P2-*.md into scripts/p2_demo_bank.py + p2_spirit_bank.py."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPIRIT_MD = Path(r"G:\口语\雅思P2-精神层面补充.md")
DEMO_MD = Path(r"G:\口语\雅思P2-小问分步示范.md")
OUT_SPIRIT = ROOT / "scripts" / "p2_spirit_bank.py"
OUT_DEMO = ROOT / "scripts" / "p2_demo_bank.py"

# platform title -> demo title
TITLE_MAP = {
    "表现出色的运动员": "钦佩的运动员",
    "教你技能的人": "教你新技能的人",
    "尊敬的年长的人": "尊敬的比你年长的人",
    "和朋友度过的美好夜晚": "和朋友度过的愉快夜晚",
    "攒钱买特别东西": "攒钱买特别物品",
    "小时候学习的技能": "小时候学到的新技能",
    "长时间未收到回复": "很久没收到回复的信息",
    "名人广告": "名人出演的广告",
    "看过的现场比赛": "喜欢的现场体育赛事",
    "特殊场合下吃的食物": "特别场合的食物",
    "长期追求/目标": "长久目标/抱负",
    "商业上很成功的人": "拥有成功商业的人",
    "喜欢在家/花园种菜的人": "喜欢在家/花园种植物的人",
    "无聊的地方": "去过的无聊地方",
    "想颁布的环保法律": "想要颁布的环保法律",
}


def _clean(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip())


def parse_spirit(md: str) -> list[dict]:
    """8 categories + optional gain."""
    cats: list[dict] = []
    # split by ## N. title
    parts = re.split(r"\n## (?=\d+\. )", md)
    header = parts[0]
    # shared frame
    frame = []
    m = re.search(r"## 先记这个框[\s\S]*?(?=\n## \d+\.)", md)
    if m:
        for line in m.group(0).splitlines():
            mm = re.match(r"^(\d+)\.\s*(.+)$", line.strip())
            if mm:
                frame.append(mm.group(2).strip())

    for block in parts[1:]:
        first = block.splitlines()[0].strip()
        hm = re.match(r"(\d+)\.\s*(.+)$", first)
        if not hm:
            continue
        cid = int(hm.group(1))
        name = hm.group(2).strip()
        if cid > 8:
            continue
        use = ""
        um = re.search(r"\*\*用在：\*\*\s*(.+)", block)
        if um:
            use = um.group(1).strip()
        mem = []
        mm = re.search(r"\*\*中文记忆\*\*\s*\n\n((?:\d+\..+\n?)+)", block)
        if mm:
            for line in mm.group(1).splitlines():
                lm = re.match(r"^(\d+)\.\s*(.+)$", line.strip())
                if lm:
                    mem.append(lm.group(2).strip())
        en = ""
        em = re.search(r"\*\*口说[^*]*\*\*\s*\n\n>\s*(.+)", block)
        if em:
            en = em.group(1).strip()
        # variants
        variants = []
        for vm in re.finditer(
            r"### 换词：([^\n]+)\n([\s\S]*?)(?=\n### |\n## |\Z)", block
        ):
            vtitle = vm.group(1).strip()
            vbody = vm.group(2)
            vmem = []
            vmm = re.search(r"\*\*中文记忆\*\*\s*\n\n((?:\d+\..+\n?)+)", vbody)
            if vmm:
                for line in vmm.group(1).splitlines():
                    lm = re.match(r"^(\d+)\.\s*(.+)$", line.strip())
                    if lm:
                        vmem.append(lm.group(2).strip())
            ven = ""
            vem = re.search(r"\*\*口说[^*]*\*\*\s*\n\n>\s*(.+)", vbody)
            if vem:
                ven = vem.group(1).strip()
            variants.append({"title": vtitle, "zhSteps": vmem, "en": ven})
        # 8A / 8B as variants of 8
        if cid == 8:
            for sub in re.finditer(
                r"### (8[AB])\.\s*([^\n]+)\n([\s\S]*?)(?=\n### |\n## |\Z)", block
            ):
                sid, stitle, sbody = sub.group(1), sub.group(2).strip(), sub.group(3)
                smem = []
                smm = re.search(r"\*\*中文记忆\*\*\s*\n\n((?:\d+\..+\n?)+)", sbody)
                if smm:
                    for line in smm.group(1).splitlines():
                        lm = re.match(r"^(\d+)\.\s*(.+)$", line.strip())
                        if lm:
                            smem.append(lm.group(2).strip())
                sen = ""
                sem = re.search(r"\*\*口说[^*]*\*\*\s*\n\n>\s*(.+)", sbody)
                if sem:
                    sen = sem.group(1).strip()
                suse = ""
                sum_ = re.search(r"\*\*用在：\*\*\s*(.+)", sbody)
                if sum_:
                    suse = sum_.group(1).strip()
                variants.append(
                    {
                        "id": sid,
                        "title": stitle,
                        "use": suse,
                        "zhSteps": smem,
                        "en": sen,
                    }
                )
            # prefer 8A as main if present
            a = next((v for v in variants if v.get("id") == "8A"), None)
            if a:
                mem = a["zhSteps"] or mem
                en = a["en"] or en
                use = a.get("use") or use
                name = f"{name} · {a['title']}"

        cats.append(
            {
                "id": f"spirit-{cid}",
                "num": cid,
                "name": name,
                "use": use,
                "zhSteps": mem or frame,
                "en": en,
                "variants": variants,
            }
        )

    gain = {
        "id": "spirit-gain",
        "num": 0,
        "name": "可选：一句能力收获",
        "use": "只在对得上时短补一句，不要说成 30 秒",
        "zhSteps": ["对得上时短补", "不要硬挂法律/无聊/不喜欢类", "接在精神段之后", "一句即可"],
        "en": (
            "After that, I felt I could handle this kind of thing a bit better. "
            "I became more careful, and I also learned to deal with it instead of just getting stuck. "
            "That's what I got from this experience."
        ),
        "variants": [],
    }
    cats.append(gain)
    return cats, frame


def parse_demo(md: str) -> dict[str, dict]:
    items: dict[str, dict] = {}
    # sections start with ## N. title
    for m in re.finditer(
        r"\n## (\d+)\.\s*([^\n]+?)\s*（(?:新|保留)）\s*\n([\s\S]*?)(?=\n## \d+\. |\n# 方向组 |\Z)",
        "\n" + md,
    ):
        num = int(m.group(1))
        title = m.group(2).strip()
        body = m.group(3)
        group = ""
        gm = re.search(r"\*\*方向组：\*\*\s*(.+)", body)
        if gm:
            group = gm.group(1).strip()
        direction = ""
        dm = re.search(r"\*\*方向：\*\*\s*(.+)", body)
        if dm:
            direction = dm.group(1).strip()
        student = ""
        sm = re.search(r"\*\*学生换成：\*\*\s*(.+)", body)
        if sm:
            student = sm.group(1).strip()
        also = ""
        am = re.search(r"\*\*也用在：\*\*\s*(.+)", body)
        if am:
            also = am.group(1).strip()
        opening = ""
        om = re.search(r"\*\*开头：\*\*\s*(.+)", body)
        if om:
            opening = om.group(1).strip()

        cues = []
        for cm in re.finditer(
            r"\*\*小问\s*(\d+)：([^*]+?)\*\*（中文题型：([^）]+)）\s*\n((?:- .+\n?)+)",
            body,
        ):
            cue_en = cm.group(2).strip()
            qtype = cm.group(3).strip()
            steps_raw = cm.group(4)
            p1 = []
            for line in steps_raw.splitlines():
                line = line.strip()
                if not line.startswith("- "):
                    continue
                line = line[2:]
                if "：" in line:
                    k, v = line.split("：", 1)
                elif ":" in line:
                    k, v = line.split(":", 1)
                else:
                    k, v = "要点", line
                p1.append({"k": k.strip(), "en": v.strip(), "zh": ""})
            cues.append({"cue": cue_en, "qtype": qtype, "p1Steps": p1})

        spirit_num = None
        spirit_sub = ""
        spirit_note = ""
        spirit_zh = []
        spirit_en = ""
        spm = re.search(
            r"\*\*精神层面补充（([^）]+)）\*\*\s*\n((?:- .+\n?)+)",
            body,
        )
        if spm:
            tag = spm.group(1).strip()
            # 第 3 类 / 第 4 类／换词版 / 8A／换词版 / 8B
            nm = re.search(r"第\s*(\d+)\s*类", tag)
            sm = re.search(r"\b(8[AB])\b", tag)
            if nm:
                spirit_num = int(nm.group(1))
            elif sm:
                spirit_num = 8
                spirit_sub = sm.group(1)
            else:
                spirit_note = tag
            spirit_note = (spirit_note + " " + tag).strip() if spirit_note else tag
            for line in spm.group(2).splitlines():
                line = line.strip()
                if line.startswith("- 中文记忆："):
                    mem = line[len("- 中文记忆：") :].strip()
                    parts = re.split(r"(?=\d+\.)", mem)
                    for p in parts:
                        p = p.strip()
                        if not p:
                            continue
                        pm = re.match(r"^\d+\.\s*(.+)$", p.rstrip("；;"))
                        spirit_zh.append(pm.group(1).strip() if pm else p)
                elif line.startswith("- 英文："):
                    spirit_en = line[len("- 英文：") :].strip()

        gain = ""
        gam = re.search(r"\*\*可选收获：\*\*\s*(.+)", body)
        if gam:
            g = gam.group(1).strip()
            gain = "" if g in {"无", "无。", "—", "-"} else g

        items[title] = {
            "num": num,
            "title": title,
            "group": group,
            "direction": direction,
            "studentTip": student,
            "alsoUsed": also,
            "openingEn": opening,
            "openingZh": "",
            "cues": cues,
            "spiritNum": spirit_num,
            "spiritSub": spirit_sub,
            "spiritNote": spirit_note,
            "spiritZhSteps": spirit_zh,
            "spiritEn": spirit_en,
            "gainEn": gain,
        }
    return items


def write_py(path: Path, name: str, obj, header: str) -> None:
    import pprint

    text = (
        f"# -*- coding: utf-8 -*-\n"
        f'"""{header}"""\n'
        f"from __future__ import annotations\n\n"
        f"{name} = "
        + pprint.pformat(obj, width=110, sort_dicts=False)
        + "\n"
    )
    path.write_text(text, encoding="utf-8")


def main() -> None:
    spirit_md = SPIRIT_MD.read_text(encoding="utf-8")
    demo_md = DEMO_MD.read_text(encoding="utf-8")
    cats, frame = parse_spirit(spirit_md)
    demos = parse_demo(demo_md)
    write_py(
        OUT_SPIRIT,
        "SPIRIT_BANK",
        {"frame": frame, "categories": cats},
        "P2 精神层面补充（从 雅思P2-精神层面补充.md 解析）",
    )
    write_py(
        OUT_DEMO,
        "DEMO_BANK",
        {"titleMap": TITLE_MAP, "byTitle": demos},
        "P2 小问分步示范（从 雅思P2-小问分步示范.md 解析）",
    )
    print(f"spirit_cats={len(cats)} demo_titles={len(demos)}")
    # coverage vs heat
    import importlib.util

    spec = importlib.util.spec_from_file_location("h", ROOT / "scripts" / "p2_heat_questions.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    miss = []
    for q in mod.QUESTIONS:
        t = q["title"]
        key = TITLE_MAP.get(t, t)
        if key not in demos:
            miss.append(f"{t} -> {key}")
    print(f"heat={len(mod.QUESTIONS)} miss={len(miss)}")
    for x in miss:
        print("MISS", x)


if __name__ == "__main__":
    main()
