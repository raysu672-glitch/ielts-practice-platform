# -*- coding: utf-8 -*-
"""Fix worst P2 mismatches: same-core-all-cues + role/bank drift on flagged titles."""
from __future__ import annotations

import json
import re
import sys
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from merge_p2_cue_materials import merge_question, write_heat  # noqa: E402
from p2_cue_materials import CUE_MATERIALS  # noqa: E402

CORES_PATH = ROOT / "sources" / "kouyulianxi" / "p2-cores-data.js"
P2_PATH = ROOT / "sources" / "kouyulianxi" / "p2-data.js"
CUE_MAT_PATH = ROOT / "scripts" / "p2_cue_materials.py"
INDEX_PATH = ROOT / "sources" / "kouyulianxi" / "index.html"

EXPLAIN = {
    "explain": {
        "id": "explain",
        "slogan": "说白了 → 比如",
        "q1": "说白了？",
        "q2": "比如？",
    }
}

PACK_BY_LETTER = {
    "A": "pack-badminton",
    "B": "pack-yumeng",
    "C": "pack-tianchi",
    "D": "pack-bear",
    "E": "pack-sun",
    "F": "pack-aunt",
    "G": "pack-robot",
    "H": "pack-movie-linlin",
}

# New / updated short cores: id -> (label, zh_h, zh1, zh2, en_h, en1, en2)
NEW_CORES: dict[str, tuple[str, str, str, str, str, str, str]] = {
    # 短途旅行拆核
    "C9": (
        "何时·退货短途",
        "这种退货短途差不多每周都有",
        "订单一出错就得跑一趟",
        "忙也躲不掉那一小时车程",
        "I take this returns trip almost every week",
        "once an order goes wrong I have to go",
        "even busy weeks I cannot skip that hour on the bus",
    ),
    "C10": (
        "做了什么·退货路上",
        "路上就干等、看进度，到了还要排队退货",
        "没有风景可看",
        "服务台前还要再耗半小时",
        "On the way I just wait and check the progress, then queue for returns",
        "there is no scenery",
        "the service desk often takes another half hour",
    ),
    "C11": (
        "为何·讨厌短途",
        "我不喜欢是因为堵车排队又没风景",
        "柴油味和手机外放叠在一起",
        "一对比去天池的短途更难受",
        "I dislike it because of traffic, queues, and zero scenery",
        "diesel smell mixes with loud phone calls",
        "compared with a Tianchi trip it feels worse",
    ),
    # 叔叔种菜拆核
    "C12": (
        "种什么",
        "阳台多种的是青菜和一点香草",
        "偶尔也有小番茄",
        "不追求名贵花",
        "On the balcony he mostly grows greens and a few herbs",
        "sometimes a few cherry tomatoes",
        "he does not chase fancy flowers",
    ),
    "C13": (
        "怎样种菜",
        "他按浇水修剪的节奏慢慢养，不赶工",
        "自己配土，少用化学喷剂",
        "从天池回来后更把种植当日常",
        "He grows them slowly with a watering and pruning rhythm, never rushing",
        "he mixes soil himself and avoids chemical sprays",
        "after Tianchi he treats planting as daily habit",
    ),
    "C14": (
        "为何种菜",
        "他爱种菜，因为慢工让人踏实，也像把自然带回家",
        "城市空气闷，种一点就安心",
        "苗绿起来时他会笑",
        "He loves growing plants because slow care feels steady, like bringing nature home",
        "city air feels heavy, so a little green calms him",
        "he smiles when seedlings turn green",
    ),
    # 节日食物拆核
    "F7": (
        "场合·节日",
        "多半是店庆、过节或亲戚聚会",
        "姨妈店也常在这种日子备一点",
        "不是天天都有",
        "Mostly shop festival days, holidays, or family gatherings",
        "my aunt's shop often prepares some then",
        "it is not an everyday thing",
    ),
    "F8": (
        "怎样·小吃",
        "做法不复杂，家里热一热就能一起分",
        "不是大餐",
        "重点是大家围着吃",
        "It is simple to prepare—warm it up at home and share",
        "not a huge feast",
        "the point is sharing around the table",
    ),
    "F9": (
        "为何·过节吃",
        "大家边吃边聊，气氛才像过节",
        "吃完再去挑礼物或拆货",
        "仪式感比味道更重要",
        "People eat and chat, and that is what makes it feel like a festival",
        "afterwards they pick gifts or unpack stock",
        "the ritual matters more than fancy taste",
    ),
    "F10": (
        "何地·礼品店",
        "店在小区旁，主打安慰型小礼物和软熊",
        "面积不大但摆得很整齐",
        "考试季特别好找",
        "The shop is by our neighbourhood and sells comforting gifts and soft bears",
        "it is small but neatly arranged",
        "exam weeks make it easy to find",
    ),
    "F11": (
        "服务·耐心挑礼",
        "店员不催单，耐心带着挑礼物并讲清洗和寓意",
        "还会帮写字卡包装",
        "忙时也先问场合和预算",
        "Staff never rush me; they patiently help choose gifts and explain cleaning and meaning",
        "they also wrap boxes with handwritten notes",
        "even when busy they ask about occasion and budget first",
    ),
    "F12": (
        "感受·购物服务",
        "那种耐心服务让我觉得被认真对待，礼物也更有温度",
        "不是硬推销",
        "朋友后来也说这只熊像老朋友",
        "That patient service made me feel taken seriously, and the gift felt warmer",
        "it was not hard selling",
        "my friend later said the bear felt like an old friend",
    ),
    # 孙颖莎场合：拥挤/嘈杂专用
    "E6": (
        "何地·体育酒吧",
        "地方是决赛夜的体育酒吧，大屏全是比赛",
        "桌子几乎都对着屏幕",
        "门口还能排到街上",
        "It was a sports bar on finals night, with matches on every big screen",
        "almost every table faced the screen",
        "the queue even spilled onto the street",
    ),
    "E7": (
        "为何·拥挤",
        "决赛夜人人想看转播，酒吧里肩挨肩",
        "真赛场票根本抢不到",
        "啤酒托盘从背后挤过来",
        "On finals night everyone wanted the broadcast, so the bar was shoulder to shoulder",
        "real arena tickets were impossible",
        "beer trays brushed past your back",
    ),
    "E8": (
        "感受·拥挤现场",
        "又热又挤却难忘，出来后更珍惜安静",
        "一起喊的瞬间很燃",
        "也让我想起天池那种空旷",
        "It was hot and packed yet unforgettable, and afterwards I valued quiet more",
        "the shared shouting felt electric",
        "it also reminded me of empty Tianchi later",
    ),
    "E9": (
        "为何·嘈杂",
        "人挤人，口号和音乐叠在一起特别吵",
        "音响和哨声一层层叠上来",
        "几分钟热闹，耳朵就开始响",
        "It was packed, and chants mixed with music made it really noisy",
        "speakers and whistles layered on top",
        "exciting for minutes, then my ears rang",
    ),
    "E10": (
        "感受·太吵",
        "我觉得太吵了，更想要球场那种清爽放松",
        "硬嗨几分钟就累",
        "打球时耳朵里差不多只有球拍和风声",
        "I found it too loud and preferred the clearer release of the court",
        "forced hype tires me fast",
        "on court I mostly hear the racket and the wind",
    ),
    "E11": (
        "何地·看新闻",
        "我是在社区公众号和本地电视上看到这条新闻的",
        "群聊很快转发",
        "同学也跟着刷屏",
        "I saw the news on a community WeChat account and local TV",
        "group chats forwarded it fast",
        "classmates kept refreshing too",
    ),
    "E12": (
        "为何·新闻热",
        "大家感兴趣是因为世界级选手很少来本地，形象又亲切",
        "金牌和可爱贴纸一起刷屏",
        "连不看球的人也在聊",
        "People cared because a world-class player rarely visits, and her image feels warm",
        "gold medals and cute stickers flooded feeds together",
        "even non-sports fans kept talking",
    ),
    # 受欢迎：why popular 专用
    "E13": (
        "为何·受欢迎",
        "她受欢迎，是因为成绩硬、形象也亲切",
        "酒窝贴纸到处传",
        "同学聊天三句不离她",
        "She is popular because results are solid and her image feels approachable",
        "dimple stickers spread everywhere",
        "classmates mention her within three sentences",
    ),
    "E14": (
        "要点·本地新闻",
        "本地新闻说她将来我市打乒乓球表演赛",
        "社区号和电视一起报",
        "票很快就抢空了",
        "The local news said she would play an exhibition table-tennis match in our city",
        "community accounts and TV reported it together",
        "tickets sold out fast",
    ),
    # 帮助室友
    "A11": (
        "做了什么·帮室友",
        "我帮室友约好球场，拉他一起打一小时",
        "不想去的日子也拉他出门",
        "周末慢慢认识爱运动的朋友",
        "I booked a court for my roommate and pulled that person along for one hour",
        "I dragged him out even on low days",
        "on weekends we slowly met sporty friends",
    ),
    "A12": (
        "反应·室友",
        "他先推托，后来上场还笑了出来",
        "备考时状态也不好",
        "打完才承认其实挺爽",
        "He made excuses at first, then laughed once on court",
        "exam weeks made him worse",
        "afterwards he admitted it felt good",
    ),
    "A13": (
        "感受·帮忙",
        "我觉得这次真帮到他了，自己也轻松一点",
        "不是说教，是一起出汗",
        "回去学习脑子也清一点",
        "I felt the help was real, and I felt lighter too",
        "not a lecture, just sweating together",
        "study afterwards felt clearer",
    ),
    "A14": (
        "为何·无聊",
        "我觉得无聊是因为空气闷、人更闷，一对比球场就更明显",
        "盯着同一页书走神",
        "一出门打球就清醒",
        "I find it boring because the air and mood feel heavy, clearer next to the court",
        "I stare at the same page and drift",
        "once I go play I wake up",
    ),
    "A15": (
        "谁教·父亲投篮",
        "教我的是父亲，每晚在楼下一点点示范",
        "他不急着纠正术语",
        "先让我把动作做顺",
        "My father taught me, demonstrating a little each night downstairs",
        "he did not rush jargon",
        "he first made the motion smooth",
    ),
    "A16": (
        "怎样练·投篮",
        "我练到路灯亮，把投篮动作反复做顺",
        "手凉也继续投",
        "后来压力大时还会下去投几球",
        "I practised until the streetlights came on and repeated the shot until smooth",
        "I kept shooting even with cold hands",
        "later under stress I still go down for a few shots",
    ),
    "G6": (
        "多久·攒钱",
        "大概攒了两三个月，少喝奶茶才凑够升级款",
        "每周把零花钱先存起来",
        "看到优惠才下手",
        "It took about two or three months of saving, cutting milk tea to afford the upgrade",
        "each week I saved pocket money first",
        "I bought only when a discount appeared",
    ),
    "G7": (
        "怎样·攒钱",
        "我少外卖、少奶茶，把零花钱先存进手机账户",
        "看到想买的也先忍住",
        "目标明确就不乱花",
        "I cut takeout and milk tea, and saved pocket money in my phone wallet first",
        "I held back even when I wanted something",
        "a clear goal stopped random spending",
    ),
    "G8": (
        "为何·特别",
        "它特别，是因为终于把扫地时间还给学习，也证明自己攒得下来",
        "不是冲动购物",
        "每次开机都有一点成就感",
        "It was special because it gave cleaning time back to study and proved I could save",
        "not an impulse buy",
        "each start-up still feels like a small win",
    ),
    "A17": (
        "做了什么·图书馆",
        "在那儿多半是盯着同一页书、偷偷看手机",
        "空气闷、人也闷",
        "效率其实很低",
        "There I mostly stared at the same page and secretly checked my phone",
        "the air and mood both felt heavy",
        "efficiency was actually low",
    ),
    # 新法 / 环保法
    "C15": (
        "是什么·新法",
        "我想立的法很简单：山地保护区要限流，乱扔垃圾就罚款",
        "不是口号，是能开罚单的规矩",
        "禁私搭、禁抄近道也写进去",
        "The law I want is simple: visitor limits in mountain reserves, and fines for littering",
        "not a slogan, but rules that can issue tickets",
        "no illegal building or short-cutting trails either",
    ),
    "C16": (
        "变化·新法",
        "一立法，每天进山人数会封顶，步道禁一次性塑料，还要养清扫队",
        "入口查票更严",
        "乱扔的人当场吃罚单",
        "Once passed, daily entry would be capped, single-use plastics banned on trails, and clean-up teams funded",
        "gate checks would get stricter",
        "litters would get fined on the spot",
    ),
    "C17": (
        "是否受欢迎",
        "年轻人多半会支持，旅行社开头可能嫌麻烦",
        "爱爬山的同学觉得值得",
        "跟团的人要提前约名额",
        "Most young people would support it; tour companies might complain at first",
        "hiking classmates think it is worth it",
        "group tourists would need to book slots earlier",
    ),
    "C18": (
        "灵感·天池",
        "这想法是爬天池时冒出来的：景美，路边却还有纸巾瓶子",
        "阶梯很长，越往上越安静",
        "湖像玉一样干净，更觉得该立法护住",
        "I got the idea climbing to Tianchi: the view was stunning, yet tissues and bottles still lay by the path",
        "the staircase is long and it gets quieter higher up",
        "the lake looked like jade, so I felt it needs legal protection",
    ),
    "C19": (
        "感受·新法",
        "我觉得这法该推，也怕执行拖；美景得留给后面的人",
        "登顶那一下特别值",
        "别等景致坏了再补救",
        "I think this law should go ahead, though I fear slow enforcement; beauty should stay for people after us",
        "reaching the top felt completely worth it",
        "do not wait until the scenery is ruined to fix it",
    ),
    "C20": (
        "为何遵守",
        "大家得遵守，不然未开发的地方很快被垃圾和抄近道毁掉",
        "海报管不住手",
        "真罚款才有人在意",
        "People should follow it, or untouched places get ruined fast by trash and short-cut trails",
        "posters alone cannot stop hands",
        "real fines make people care",
    ),
}


def make_step(cid: str) -> dict:
    label, zh_h, zh1, zh2, en_h, en1, en2 = NEW_CORES[cid]
    en_full = en_h if en_h.endswith(".") else en_h + "."
    return {
        "id": cid,
        "label": label,
        "zhOutline": [zh_h],
        "hooks": [{"hook": zh_h, "pattern": "explain", "s1": zh1, "s2": zh2}],
        "zh": f"{zh_h}。说白了，{zh1}，比如{zh2}。",
        "en": f"{en_full} In plain words, {en1}—for example, {en2}.",
        "expandPatterns": deepcopy(EXPLAIN),
    }


def load_cores() -> dict:
    text = CORES_PATH.read_text(encoding="utf-8")
    m = re.search(r"const P2_CORE_PACKS\s*=\s*", text)
    start = m.end()
    depth = 0
    end = None
    for i, ch in enumerate(text[start:], start):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                end = i + 1
                break
    return json.loads(text[start:end])


def save_cores(data: dict) -> None:
    out = (
        "// P2 short-core packs for 背素材（无小问）\n"
        f"const P2_CORE_PACKS = {json.dumps(data, ensure_ascii=False, indent=2)};\n"
        "if (typeof window !== 'undefined') { window.P2_CORE_PACKS = P2_CORE_PACKS; }\n"
    )
    CORES_PATH.write_text(out, encoding="utf-8")


def upsert_cores(data: dict) -> None:
    id_map = {p["id"]: p for p in data["packs"]}
    for cid, meta in NEW_CORES.items():
        pack = id_map[PACK_BY_LETTER[cid[0]]]
        step = make_step(cid)
        steps = pack.setdefault("steps", [])
        for i, s in enumerate(steps):
            if s.get("id") == cid:
                steps[i] = step
                break
        else:
            steps.append(step)


def bank_line(cid: str, cores: dict) -> tuple[str, str, dict]:
    for p in cores["packs"]:
        for s in p["steps"]:
            if s["id"] == cid:
                line = (s.get("zhOutline") or [""])[0]
                en = ""
                # rough EN from en field first sentence
                en_full = s.get("en") or ""
                en = en_full.split(" In plain words")[0].rstrip(".")
                return line, en, s
    raise KeyError(cid)


def build_cue_step(cue: str, label: str, cid: str, cores: dict) -> dict:
    line, line_en, step = bank_line(cid, cores)
    hook = (step.get("hooks") or [{}])[0]
    return {
        "cue": cue,
        "label": label,
        "zhOutline": [line],
        "hooks": [
            {
                "hook": line,
                "pattern": hook.get("pattern") or "explain",
                "s1": hook.get("s1") or "",
                "s2": hook.get("s2") or "",
            }
        ],
        "zh": step.get("zh") or f"{line}。",
        "en": step.get("en") or line_en,
        "expandPatterns": deepcopy(EXPLAIN),
        "coreId": cid,
        "lineZh": line,
        "lineEn": line_en,
    }


def outline_from_steps(steps: list[dict]) -> list[dict]:
    return [{"label": s["label"], "line": s["lineZh"], "coreId": s["coreId"]} for s in steps]


# title -> list of (cue, label, coreId) — must match cuePoints order in data
REMOUNTS: dict[str, list[tuple[str, str, str]]] = {
    "不喜欢的短途旅行": [
        ("Where you go", "何地", "C7"),
        ("How often you take this trip", "何时/频率", "C9"),
        ("What you do on the way / there", "要点", "C10"),
        ("And explain why you do not like it", "感受/为何", "C11"),
    ],
    "特殊场合下吃的食物": [
        ("What it is", "要点", "F5"),
        ("What the special event/occasion is", "场合", "F7"),
        ("How it is cooked/made", "怎样", "F8"),
        ("And explain why people eat it on that special occasion/event", "感受/为何", "F9"),
    ],
    "喜欢在家/花园种菜的人": [
        ("Who this person is", "是谁", "C6"),
        ("What plants he/she grows", "要点", "C12"),
        ("How he/she grows the plants", "怎样", "C13"),
        ("And explain why he/she loves growing plants", "感受/为何", "C14"),
    ],
    "拥挤地方": [
        ("Where it was", "何地", "E6"),
        ("When you went there", "何时/频率", "E5"),
        ("Why it was crowded", "为何", "E7"),
        ("And explain how you felt there", "感受", "E8"),
    ],
    "嘈杂地": [
        ("Where it was", "何地", "E6"),
        ("When you went there", "何时/频率", "E5"),
        ("Why it was noisy", "为何", "E9"),
        ("And explain how you felt about the noise", "感受", "E10"),
    ],
    "好的购物服务": [
        ("Where the shop is / what it sells", "何地", "F10"),
        ("When you went there", "何时/频率", "F6"),
        ("What good service you received", "要点", "F11"),
        ("And explain how you felt about it", "感受", "F12"),
    ],
    "当地新闻": [
        ("What it was about", "要点", "E14"),
        ("Where you saw/heard it", "何地", "E11"),
        ("Who was involved", "是谁", "E1"),
        ("And explain why people were interested in it", "感受/为何", "E12"),
    ],
    "受欢迎的人": [
        ("Who he/she is", "是谁", "E1"),
        ("How you know about him/her", "怎样", "E3"),
        ("Why he/she is popular", "为何", "E13"),
        ("And explain how you feel about this person", "感受", "E4"),
    ],
    "帮助他人": [
        ("Who you helped", "是谁", "A5"),
        ("What help you gave", "要点", "A11"),
        ("How he/she reacted", "怎样", "A12"),
        ("And explain how you felt about helping", "感受", "A13"),
    ],
    "无聊的地方": [
        ("Where it is", "何地", "A6"),
        ("Who you went there with", "是谁", "A5"),
        ("What you did there", "要点", "A17"),
        ("And explain why you think it is a boring place", "感受/为何", "A14"),
    ],
    "小时候学习的技能": [
        ("What the skill is", "是什么", "A10"),
        ("Who taught you", "谁教", "A15"),
        ("How you practised it", "怎样", "A16"),
        ("And explain how this skill still helps you", "感受", "A4"),
    ],
    "攒钱买特别东西": [
        ("What you bought", "是什么", "G1"),
        ("How you saved money", "怎样", "G7"),
        ("How long it took", "多久", "G6"),
        ("And explain why it was special", "感受/为何", "G8"),
    ],
    "想颁布的新法律": [
        ("What law it is", "是什么", "C15"),
        ("What changes this law brings", "变化", "C16"),
        ("Whether this new law will be popular", "是否受欢迎", "C17"),
        ("How you came up with the new law", "灵感", "C18"),
        ("And explain how you feel about this new law", "感受", "C19"),
    ],
    "想颁布的环保法律": [
        ("What law it should be", "是什么", "C15"),
        ("Why people should follow the law", "为何遵守", "C20"),
        ("Whether the law will be popular", "是否受欢迎", "C17"),
        ("And explain how you feel about this law", "感受", "C19"),
    ],
}


def patch_materials(cores: dict) -> dict:
    out = dict(CUE_MATERIALS)
    for title, mounts in REMOUNTS.items():
        if title not in out:
            raise SystemExit(f"missing materials: {title}")
        patch = dict(out[title])
        steps = [build_cue_step(cue, label, cid, cores) for cue, label, cid in mounts]
        patch["cueSteps"] = steps
        patch["applyOutline"] = outline_from_steps(steps)
        out[title] = patch
    return out


def write_cue_materials_py(materials: dict) -> None:
    body = pprint_materials(materials)
    text = (
        "# -*- coding: utf-8 -*-\n"
        '"""P2 cue-first materials (merged into p2-data / heat). Auto-maintained in parts."""\n'
        "from __future__ import annotations\n\n"
        f"CUE_MATERIALS = {body}\n"
    )
    CUE_MAT_PATH.write_text(text, encoding="utf-8")


def pprint_materials(materials: dict) -> str:
    import pprint

    return pprint.pformat(materials, width=100, sort_dicts=False)


def extract_questions(text: str) -> list[dict]:
    i = text.find("questions:")
    j = text.find("[", i)
    depth = 0
    for k in range(j, len(text)):
        if text[k] == "[":
            depth += 1
        elif text[k] == "]":
            depth -= 1
            if depth == 0:
                return json.loads(text[j : k + 1])
    raise SystemExit("questions not found")


def extract_materials_js(text: str) -> str:
    m = re.search(r"\bmaterials\s*:\s*\[", text)
    if not m:
        raise SystemExit("materials array not found")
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
    raise SystemExit("unclosed materials")


def write_p2(questions: list[dict]) -> None:
    old = P2_PATH.read_text(encoding="utf-8")
    materials_js = extract_materials_js(old)
    meta = "// P2 data - cue-first materials (旧 materials 仅备份) + 56 题\n"
    q_json = json.dumps(questions, ensure_ascii=False, indent=2)
    q_indented = "\n".join(("  " + line if line else line) for line in q_json.splitlines())
    out = (
        meta
        + "const P2_DATA = {\n"
        + "  "
        + materials_js.strip()
        + "\n"
        + "  questions: "
        + q_indented.lstrip()
        + "\n};\n"
    )
    tmp = P2_PATH.with_suffix(".js.tmp")
    tmp.write_text(out, encoding="utf-8")
    tmp.replace(P2_PATH)


def bump_cache() -> None:
    if not INDEX_PATH.exists():
        return
    t = INDEX_PATH.read_text(encoding="utf-8")
    t2 = re.sub(r"p2-cores-data\.js\?v=[^\"]+", "p2-cores-data.js?v=20261201cores7", t)
    t2 = re.sub(r"p2-data\.js\?v=[^\"]+", "p2-data.js?v=20261201p2fix3", t2)
    INDEX_PATH.write_text(t2, encoding="utf-8")


def write_heat_safe(questions: list[dict]) -> None:
    import pprint as _pp

    heat = ROOT / "scripts" / "p2_heat_questions.py"
    header = (
        "# -*- coding: utf-8 -*-\n"
        '"""Embedded P2 heat-list question definitions (56) — cue-first materials where present."""\n\n'
        "QUESTIONS = "
    )
    tmp = heat.with_suffix(".py.tmp")
    tmp.write_text(header + _pp.pformat(questions, width=100, sort_dicts=False) + "\n", encoding="utf-8")
    tmp.replace(heat)


def main() -> None:
    cores = load_cores()
    upsert_cores(cores)
    save_cores(cores)
    cores = load_cores()

    materials = patch_materials(cores)
    write_cue_materials_py(materials)

    text = P2_PATH.read_text(encoding="utf-8")
    questions = extract_questions(text)
    for i, q in enumerate(questions):
        title = q.get("title")
        if title in materials:
            questions[i] = merge_question(q, materials[title])

    write_heat_safe(questions)
    write_p2(questions)
    bump_cache()
    print(f"upserted cores={len(NEW_CORES)} remounted={len(REMOUNTS)}")
    print("bumped index cache to 20261201cores7 / 20261201p2fix3")


if __name__ == "__main__":
    main()
