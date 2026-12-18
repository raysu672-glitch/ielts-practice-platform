# -*- coding: utf-8 -*-
"""Compress P2 material bank to ~32 short cores; remount questions; prefer local hooks."""
from __future__ import annotations

import json
import pprint
import re
import sys
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

CORES_PATH = ROOT / "sources/kouyulianxi/p2-cores-data.js"
P2_PATH = ROOT / "sources/kouyulianxi/p2-data.js"
CUE_PATH = ROOT / "scripts/p2_cue_materials.py"
HEAT_PATH = ROOT / "scripts/p2_heat_questions.py"
INDEX_PATH = ROOT / "sources/kouyulianxi/index.html"

EXPLAIN = {
    "explain": {
        "id": "explain",
        "slogan": "说白了 → 比如",
        "q1": "说白了？",
        "q2": "比如？",
    }
}


def core(cid, label, zh_h, zh1, zh2, en_h, en1, en2):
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


# --- Slim bank: 8 packs × ~4 = 32 ---
SLIM_PACKS = [
    {
        "id": "pack-badminton",
        "name": "羽毛球减压",
        "type": "事件·运动",
        "summary": "约场打球、室友、减压（约4核）",
        "steps": [
            core("A1", "是什么", "我想说的改变很简单：我开始固定打羽毛球", "不是突然成为运动员", "就是把运动写进周计划",
                 "The simple change is that I started playing badminton on a fixed schedule", "I did not suddenly become an athlete", "I just put sport into my weekly plan"),
            core("A3", "怎样", "我约好固定场地，逼自己到场，也常和不太熟的人一组", "不想去的日子也去", "周末慢慢认识爱运动的朋友",
                 "I booked a regular court, forced myself to show up, and often teamed up with people I barely knew", "I went even on low days", "on weekends I slowly made friends who like sport"),
            core("A5", "谁", "我常说的是室友：一开始很害羞，不太敢主动约人", "备考时状态也不好", "后来一起打球才慢慢开朗",
                 "I often talk about my roommate, who used to be shy and slow to make plans", "exam weeks made things worse", "playing together helped that person open up"),
            core("A4", "感受", "打的时候我只管眼前的球，压力会先放一边", "耳朵里差不多只有球拍和风声", "打完再学脑子会清一点",
                 "When I play I only watch the shuttle, so pressure is put aside for a while", "I mostly hear the racket and the wind", "afterwards my head feels clearer for study"),
            core("A6", "何地·反衬", "相对的，闷在图书馆或书桌前特别无聊", "空气闷、人也闷", "一对比球场就清醒多了",
                 "By contrast, sitting in the library or at a desk feels really boring", "the air and the mood both feel heavy", "the court feels clearer by comparison"),
        ],
        "endingTip": "",
        "optional": False,
    },
    {
        "id": "pack-yumeng",
        "name": "雨萌",
        "type": "事件·人物",
        "summary": "发小、口语、读硕、作息（约4核）",
        "steps": [
            core("B1", "谁", "我想说的人是雨萌，我们同街区长大、同校读书", "算发小", "到现在还常一起散步聊天",
                 "The person is Yumeng—we grew up in the same neighbourhood and went to the same school", "we are childhood friends", "we still walk and talk often"),
            core("B2", "怎样学", "学英语她靠听、跟读、敢开口", "不硬背单词表", "散步时逼我把想法说完整",
                 "She learns English by listening, shadowing, and speaking up", "not by drilling word lists only", "on walks she pushes me to finish my thoughts"),
            core("B3", "改变·读硕", "大三时她劝我先想清楚一生想做什么，再决定读硕", "别急着随便上班", "把方向写进长期计划",
                 "In year three she told me to think what I want for life before choosing a master's", "do not rush into any job", "put the direction into a long-term plan"),
            core("B8", "习惯·作息", "她的健康习惯很朴素：少熬夜、晚饭后散步、把事写进日历", "忙也不轻易挪", "像工程师盯进度一样",
                 "Her healthy habits are simple: less late nights, evening walks, and a calendar for tasks", "she rarely moves the blocks", "like an engineer watching a schedule"),
            core("B5", "感受", "我觉得她可靠，也更敢把自己的想法说出来", "跟她学作息后更踏实", "说话也不绕弯",
                 "I find her reliable, and I feel braver saying what I think", "copying her routine made me steadier", "I also speak more directly"),
        ],
        "endingTip": "",
        "optional": False,
    },
    {
        "id": "pack-tianchi",
        "name": "天池保护区",
        "type": "事件·地点",
        "summary": "天池、规矩/新法、叔叔、短途（约5核）",
        "steps": [
            core("C1", "何地", "地方是长白山天池一带，偏远但自然很干净", "要爬很长的阶梯", "湖面清得像玉",
                 "The place is around Tianchi on Changbai Mountain—remote but clean nature", "you climb a very long staircase", "the lake looks like jade"),
            core("C2", "规矩·新法", "我想立的规矩很直接：保护区限流，乱扔垃圾就罚款", "进山人数要封顶", "步道少塑料、也养清扫队",
                 "The rule I want is direct: visitor limits in reserves, and fines for littering", "daily entry should be capped", "fewer plastics on trails and clean-up teams"),
            core("C4", "感受", "那种安静和干净让我安心，也更想护住自然", "和城市吵闹完全相反", "美景得留给后面的人",
                 "That quiet cleanliness calms me and makes me want to protect nature", "it is the opposite of city noise", "beauty should stay for people after us"),
            core("C6", "谁·叔叔", "叔叔年纪更大，阳台坚持种菜，也仍爱稳步登山", "青菜香草慢慢养", "从天池回来后更当日常",
                 "My uncle is older; he grows vegetables on the balcony and still hikes steadily", "he slowly grows greens and herbs", "after Tianchi he treats planting as daily habit"),
            core("C7", "何地·短途", "我不喜欢却常坐的短途，是去偏远商场退货的巴士路", "堵车排队没风景", "差不多每周都可能跑一趟",
                 "The short trip I dislike but often take is the bus to a distant mall for returns", "traffic, queues, and no scenery", "it can happen almost every week"),
        ],
        "endingTip": "",
        "optional": False,
    },
    {
        "id": "pack-bear",
        "name": "小熊礼",
        "type": "事件·物品",
        "summary": "小熊礼物、安慰、考季（约3核）",
        "steps": [
            core("D1", "是什么", "我想说的是一本泰迪熊图画书，和一只软软的小熊礼物成套", "熊不大，有红丝带", "故事也简单温暖",
                 "I mean a teddy-bear picture book that came with a soft bear gift", "the bear is small with a red ribbon", "the story is simple and warm"),
            core("D2", "怎样", "压力大时我会翻几页，或去店里被店员耐心带着挑礼物", "不催单", "还会讲清洗和寓意",
                 "When stressed I read a few pages, or in the shop staff patiently help me choose a gift", "no rushing", "they explain cleaning and the meaning"),
            core("D3", "感受", "读完或抱着会觉得心里稳一点", "像有人轻轻说没事", "考季特别用得上",
                 "After reading or holding it I feel steadier", "as if someone quietly says it is okay", "exam weeks need that most"),
        ],
        "endingTip": "",
        "optional": False,
    },
    {
        "id": "pack-sun",
        "name": "孙颖莎",
        "type": "事件·人物",
        "summary": "运动员、大屏现场、感受（约4核）",
        "steps": [
            core("E1", "谁", "人物是乒乓球运动员孙颖莎", "国内知名度很高", "同学聊天也常提到",
                 "The person is table tennis player Sun Yingsha", "she is widely known", "classmates mention her often"),
            core("E2", "是什么", "我记得她巴黎奥运混双夺金，也看过运动饮料广告和赛后采访", "重压下仍稳", "采访里会谈训练和休息",
                 "I remember her Olympic mixed-doubles gold, sports-drink ads, and post-match interviews", "steady under pressure", "interviews talk about training and rest"),
            core("E3", "何地", "决赛夜体育酒吧或见面会最热闹，大屏和口号叠在一起", "人挤人", "地铁屏和短视频平时也能刷到",
                 "Finals-night sports bars or fan meets are loudest, with big screens and chants", "people stand shoulder to shoulder", "subway screens and clips show her on normal days too"),
            core("E4", "感受", "我觉得她亲切又专业，成绩硬所以也更受欢迎", "不是只会摆拍", "看完更想认真做事",
                 "I find her approachable and professional, and solid results make her popular", "not only posing", "afterwards I feel more focused"),
        ],
        "endingTip": "",
        "optional": False,
    },
    {
        "id": "pack-aunt",
        "name": "姨妈礼品店",
        "type": "事件·商业",
        "summary": "姨妈小店、礼物、节日小吃（约4核）",
        "steps": [
            core("F1", "谁", "我想说的是姨妈，她开着一家不大的精品礼品店", "亲戚里最早做小生意的", "假期我常去店里帮忙",
                 "I mean my aunt, who runs a small gift boutique", "one of the first small businesses in the family", "I often help in holidays"),
            core("F2", "是什么", "店里主打安慰型小礼物，考试季软熊特别好卖", "先问场合和预算再推荐", "店员不催单、还会讲寓意",
                 "The shop focuses on comforting little gifts; soft bears sell well in exam season", "staff ask about occasion and budget first", "they never rush and explain the meaning"),
            core("F4", "感受", "我觉得小店也算成功：靠耐心和回头客", "不是靠吵促销", "被认真对待时礼物更有温度",
                 "I think the small shop counts as success: patience and regulars", "not loud discounts", "feeling taken seriously makes the gift warmer"),
            core("F5", "食物", "节日店庆或家里过节时，桌上常有一道简单应景小吃", "不是大餐，热一热就能分", "大家边吃边聊再去挑礼物",
                 "At festival shop days or family holidays there is often a simple seasonal snack", "not a huge feast—just warm and share", "people eat, chat, then choose gifts"),
        ],
        "endingTip": "",
        "optional": False,
    },
    {
        "id": "pack-robot",
        "name": "扫地机",
        "type": "事件·科技",
        "summary": "扫地机、不会用、攒钱（约3核）",
        "steps": [
            core("G1", "是什么", "我想说的是家里的扫地机器人", "猫毛多时特别依赖它", "基本清扫会，复杂设置容易懵",
                 "I mean our robot vacuum at home", "we rely on it when there is lots of cat hair", "basic cleaning is fine, advanced settings confuse me"),
            core("G3", "怎样", "我一边搜教程一边试，也少喝奶茶攒几个月才升级", "建图禁区慢慢摸", "看到优惠才下手",
                 "I searched tutorials while trying, and cut milk tea for months to upgrade", "mapping and no-go zones took time", "I bought only when a discount appeared"),
            core("G4", "感受", "学会一点就觉得值得，终于把扫地时间还给学习", "过程挺费劲", "每次开机都有一点成就感",
                 "Learning a bit felt worth it—cleaning time went back to study", "the process was tiring", "each start-up still feels like a small win"),
        ],
        "endingTip": "",
        "optional": False,
    },
    {
        "id": "pack-movie-linlin",
        "name": "电影与琳琳",
        "type": "事件·影视",
        "summary": "电影、琳琳手工创意（约4核）",
        "steps": [
            core("H1", "是什么·电影", "正片我想说《夏洛特烦恼》；也看过一部吵闹的仿作", "原作笑完还记得爱最珍贵", "仿作假热闹",
                 "For a real film I mean Xialuotefannao; I also saw a noisy copy", "the original leaves the idea that love matters most", "the copy only feels fake-lively"),
            core("H3", "谁", "表妹琳琳从小一起聚会，动手特别强", "爱做手工也爱拍照", "过节常把作品带来分享",
                 "My cousin Linlin has gathered with us since childhood and is very hands-on", "she loves crafts and photos", "at festivals she brings work to share"),
            core("H4", "做了什么", "她做贴纸徽章、手绘标签，也爱拍照、读历史做时间线", "材料不贵但很用心", "看完电影也常画一张",
                 "She makes sticker badges and hand-drawn tags, and also photos and history timelines", "materials are cheap but careful", "after films she often draws one more piece"),
            core("H5", "感受", "我觉得她的创造力很温暖，不是为了表演", "认真又开心", "画完还主动送人一张",
                 "I think her creativity feels warm, not for show", "serious and happy at once", "she even gives a piece away afterwards"),
        ],
        "endingTip": "",
        "optional": False,
    },
]

# Old / extra ids → slim ids
ALIAS = {
    "A2": "A1", "A7": "A3", "A8": "A1", "A9": "A5", "A10": "A3", "A11": "A3", "A12": "A5", "A13": "A4",
    "A14": "A6", "A15": "A5", "A16": "A3", "A17": "A6",
    "B4": "B2", "B6": "B5", "B7": "B1", "B9": "B8",
    "C3": "C1", "C5": "C1", "C8": "C1", "C9": "C7", "C10": "C7", "C11": "C7",
    "C12": "C6", "C13": "C6", "C14": "C6",
    "C15": "C2", "C16": "C2", "C17": "C2", "C18": "C1", "C19": "C4", "C20": "C2",
    "D4": "D1", "D5": "D2",
    "E5": "E3", "E6": "E3", "E7": "E3", "E8": "E4", "E9": "E3", "E10": "E4",
    "E11": "E3", "E12": "E4", "E13": "E4", "E14": "E2",
    "F3": "F2", "F6": "F1", "F7": "F5", "F8": "F5", "F9": "F5", "F10": "F2", "F11": "F2", "F12": "F4",
    "G2": "G1", "G5": "G1", "G6": "G3", "G7": "G3", "G8": "G4",
    "H2": "H1", "H6": "H4",
}

KEEP = {s["id"] for p in SLIM_PACKS for s in p["steps"]}


def resolve(cid: str) -> str:
    if not cid:
        return cid
    seen = set()
    while cid not in KEEP and cid in ALIAS:
        if cid in seen:
            break
        seen.add(cid)
        cid = ALIAS[cid]
    return cid if cid in KEEP else cid


def load_js_questions(text: str) -> list:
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
    raise SystemExit("materials missing")


def bank_map():
    m = {}
    for p in SLIM_PACKS:
        for s in p["steps"]:
            m[s["id"]] = s
    return m


def step_from_bank(cue, label, cid, line_zh=None, line_en=None, s1=None, s2=None):
    b = bank_map()[cid]
    hook = (b.get("hooks") or [{}])[0]
    line = line_zh or (b.get("zhOutline") or [""])[0]
    en = line_en or (b.get("en") or "").split(" In plain words")[0].rstrip(".")
    hs1 = s1 if s1 is not None else hook.get("s1")
    hs2 = s2 if s2 is not None else hook.get("s2")
    return {
        "cue": cue,
        "label": label,
        "zhOutline": [line],
        "hooks": [{"hook": line, "pattern": "explain", "s1": hs1, "s2": hs2}],
        "zh": f"{line}。说白了，{hs1}，比如{hs2}。",
        "en": b.get("en") or en,
        "expandPatterns": deepcopy(EXPLAIN),
        "coreId": cid,
        "lineZh": line,
        "lineEn": en,
    }


# Question-specific remounts that need 扣题句 (local line/hooks) on slim cores
SPECIAL = {
    "想颁布的新法律": [
        ("What law it is", "是什么", "C2", None, None, None, None),
        ("What changes this law brings", "变化", "C2",
         "一立法，进山人数封顶，步道少塑料，还要养清扫队",
         "Once passed, entry is capped, plastics drop on trails, and clean-up teams are funded",
         "入口查票更严", "乱扔的人当场吃罚单"),
        ("Whether this new law will be popular", "是否受欢迎", "C2",
         "年轻人多半支持，旅行社开头可能嫌麻烦",
         "Young people mostly support it; tour companies may complain at first",
         "爱爬山的同学觉得值得", "跟团的人要提前约名额"),
        ("How you came up with the new law", "灵感", "C1",
         "这想法是爬天池时冒出来的：景美，路边却还有纸巾瓶子",
         "I got the idea at Tianchi: stunning views, yet tissues still on the path",
         "阶梯很长，越往上越安静", "湖像玉一样干净，更觉得该立法"),
        ("And explain how you feel about this new law", "感受", "C4",
         "我觉得这法该推，也怕执行拖；美景得留给后面的人",
         "I think it should go ahead, though I fear slow enforcement",
         "登顶那一下特别值", "别等景致坏了再补救"),
    ],
    "想颁布的环保法律": [
        ("What law it should be", "是什么", "C2", None, None, None, None),
        ("Why people should follow the law", "为何遵守", "C2",
         "大家得遵守，不然未开发的地方很快被垃圾和抄近道毁掉",
         "People should follow it, or untouched places get ruined by trash and short-cuts",
         "海报管不住手", "真罚款才有人在意"),
        ("Whether the law will be popular", "是否受欢迎", "C2",
         "年轻人多半支持，旅行社开头可能嫌麻烦",
         "Young people mostly support it; tour companies may complain at first",
         "爱爬山的同学觉得值得", "跟团的人要提前约名额"),
        ("And explain how you feel about this law", "感受", "C4", None, None, None, None),
    ],
    "不喜欢的短途旅行": [
        ("Where you go", "何地", "C7", None, None, None, None),
        ("How often you take this trip", "何时", "C7",
         "这种退货短途差不多每周都有", "It happens almost every week",
         "订单一出错就得跑", "忙也躲不掉那一小时"),
        ("What you do on the way / there", "要点", "C7",
         "路上就干等、看进度，到了还要排队退货", "I wait on the bus, then queue for returns",
         "没有风景可看", "服务台再耗半小时"),
        ("And explain why you do not like it", "为何", "C7",
         "我不喜欢是因为堵车排队又没风景", "I dislike the traffic, queues, and zero scenery",
         "柴油味和手机外放叠在一起", "一对比去天池更难受"),
    ],
    "特殊场合下吃的食物": [
        ("What it is", "是什么", "F5", None, None, None, None),
        ("What the special event/occasion is", "场合", "F5",
         "多半是店庆、过节或亲戚聚会", "Mostly shop festivals, holidays, or family gatherings",
         "不是天天都有", "姨妈店也常备一点"),
        ("How it is cooked/made", "怎样", "F5",
         "做法不复杂，家里热一热就能一起分", "It is simple—warm it up and share",
         "不是大餐", "重点是大家围着吃"),
        ("And explain why people eat it on that special occasion/event", "为何", "F5",
         "大家边吃边聊，气氛才像过节", "Eating and chatting makes it feel like a festival",
         "吃完再去挑礼物", "仪式感比味道更重要"),
    ],
    "喜欢在家/花园种菜的人": [
        ("Who this person is", "是谁", "C6", None, None, None, None),
        ("What plants he/she grows", "要点", "C6",
         "阳台多种的是青菜和一点香草", "Mostly greens and a few herbs on the balcony",
         "偶尔也有小番茄", "不追求名贵花"),
        ("How he/she grows the plants", "怎样", "C6",
         "他按浇水修剪的节奏慢慢养，不赶工", "He grows them slowly with a watering rhythm",
         "自己配土", "少用化学喷剂"),
        ("And explain why he/she loves growing plants", "为何", "C6",
         "他爱种菜，因为慢工让人踏实，也像把自然带回家", "Slow care feels steady, like bringing nature home",
         "城市空气闷", "苗绿起来时他会笑"),
    ],
    "帮助他人": [
        ("Who you helped", "是谁", "A5", None, None, None, None),
        ("What help you gave", "要点", "A3",
         "我帮室友约好球场，拉他一起打一小时", "I booked a court and pulled my roommate along for an hour",
         "不想去的日子也拉他出门", "周末慢慢认识球友"),
        ("How he/she reacted", "怎样", "A5",
         "他先推托，后来上场还笑了出来", "He made excuses first, then laughed on court",
         "备考时状态也不好", "打完才承认挺爽"),
        ("And explain how you felt about helping", "感受", "A4",
         "我觉得这次真帮到他了，自己也轻松一点", "I felt the help was real, and I felt lighter too",
         "不是说教，是一起出汗", "回去学习脑子也清一点"),
    ],
}


def remount_question(q: dict) -> dict:
    title = q.get("title") or ""
    out = dict(q)
    if title in SPECIAL:
        steps = []
        for cue, label, cid, lz, le, s1, s2 in SPECIAL[title]:
            steps.append(step_from_bank(cue, label, cid, lz, le, s1, s2))
        out["cueSteps"] = steps
        out["applyOutline"] = [{"label": s["label"], "line": s["lineZh"], "coreId": s["coreId"]} for s in steps]
        return out

    steps = []
    cues = out.get("cuePoints") or []
    for i, s in enumerate(out.get("cueSteps") or []):
        cid = resolve(s.get("coreId") or "")
        if cid not in KEEP:
            # fallback by cue role
            cue = s.get("cue") or (cues[i] if i < len(cues) else "")
            cl = cue.lower()
            if cl.startswith("who"):
                cid = "B1"
            elif "where" in cl:
                cid = "C1"
            elif cl.startswith("when") or "how often" in cl or "how long" in cl:
                cid = "A3"
            elif "feel" in cl or cl.startswith("why") or cl.startswith("and explain"):
                cid = "A4"
            else:
                cid = "A1"
        cue = s.get("cue") or (cues[i] if i < len(cues) else "")
        label = s.get("label") or cue
        # Keep question line if it already answers the cue; else bank line
        bank = bank_map()[cid]
        bank_line = (bank.get("zhOutline") or [""])[0]
        line = s.get("lineZh") or bank_line
        # If old line belonged to dropped core and diverges a lot, prefer bank for memorize consistency
        old = s.get("coreId")
        if old and resolve(old) == cid and line and line != bank_line:
            # keep as 扣题句 with local expand if hooks exist
            hk = (s.get("hooks") or [{}])[0]
            steps.append(step_from_bank(cue, label, cid, line, s.get("lineEn"), hk.get("s1"), hk.get("s2")))
        else:
            steps.append(step_from_bank(cue, label, cid))
    if steps:
        out["cueSteps"] = steps
        out["applyOutline"] = [{"label": s["label"], "line": s["lineZh"], "coreId": s["coreId"]} for s in steps]
    return out


def write_cores():
    data = {
        "version": "2026.9-12-slim",
        "note": "素材库短核精简版：每包约3–5核，共约32；男女生同一套；套题扣题句可另写",
        "packs": SLIM_PACKS,
    }
    text = (
        "// P2 short-core packs for 背素材（精简≈32核）\n"
        f"const P2_CORE_PACKS = {json.dumps(data, ensure_ascii=False, indent=2)};\n"
        "if (typeof window !== 'undefined') { window.P2_CORE_PACKS = P2_CORE_PACKS; }\n"
    )
    CORES_PATH.write_text(text, encoding="utf-8")


def write_files(questions: list):
    # cue materials
    mats = {}
    for q in questions:
        title = q["title"]
        mats[title] = {
            "openingEn": q.get("openingEn"),
            "openingZh": q.get("openingZh"),
            "endingTip": q.get("endingTip"),
            "sampleEn": q.get("sampleEn"),
            "sampleZh": q.get("sampleZh"),
            "cueSteps": q.get("cueSteps"),
            "applyOutline": q.get("applyOutline"),
        }
    CUE_PATH.write_text(
        "# -*- coding: utf-8 -*-\n"
        '"""P2 cue-first materials (slim-bank remount)."""\n'
        "from __future__ import annotations\n\n"
        f"CUE_MATERIALS = {pprint.pformat(mats, width=100, sort_dicts=False)}\n",
        encoding="utf-8",
    )
    header = (
        "# -*- coding: utf-8 -*-\n"
        '"""Embedded P2 heat-list question definitions (56) — slim-bank remount."""\n\n'
        "QUESTIONS = "
    )
    tmp = HEAT_PATH.with_suffix(".py.tmp")
    tmp.write_text(header + pprint.pformat(questions, width=100, sort_dicts=False) + "\n", encoding="utf-8")
    tmp.replace(HEAT_PATH)

    old = P2_PATH.read_text(encoding="utf-8")
    materials_js = extract_materials_js(old)
    q_json = json.dumps(questions, ensure_ascii=False, indent=2)
    q_indented = "\n".join(("  " + line if line else line) for line in q_json.splitlines())
    out = (
        "// P2 data - slim bank (~32 cores) + 56 题\n"
        "const P2_DATA = {\n  "
        + materials_js.strip()
        + "\n  questions: "
        + q_indented.lstrip()
        + "\n};\n"
    )
    tmp2 = P2_PATH.with_suffix(".js.tmp")
    tmp2.write_text(out, encoding="utf-8")
    tmp2.replace(P2_PATH)

    t = INDEX_PATH.read_text(encoding="utf-8")
    t = re.sub(r"p2-cores-data\.js\?v=[^\"]+", "p2-cores-data.js?v=20261201slim32", t)
    t = re.sub(r"p2-data\.js\?v=[^\"]+", "p2-data.js?v=20261201slim32q", t)
    INDEX_PATH.write_text(t, encoding="utf-8")


def patch_app():
    path = ROOT / "sources/kouyulianxi/p2-app.js"
    text = path.read_text(encoding="utf-8")
    old = """                // 短核可用本题改写句；说白了→比如一律来自素材库
                const hooks = bankHook
                    ? [{
                        hook: lineZh || bankHook.hook,
                        pattern: bankHook.pattern || 'explain',
                        s1: bankHook.s1,
                        s2: bankHook.s2
                    }]
                    : (s.hooks || []);"""
    new = """                // 素材库少背；套题可有扣题句。展开优先本题 hooks，否则用库
                const localHook = Array.isArray(s.hooks) && s.hooks[0] && (s.hooks[0].s1 || s.hooks[0].s2)
                    ? s.hooks[0]
                    : null;
                const srcHook = localHook || bankHook;
                const hooks = srcHook
                    ? [{
                        hook: lineZh || srcHook.hook || '',
                        pattern: srcHook.pattern || 'explain',
                        s1: srcHook.s1,
                        s2: srcHook.s2
                    }]
                    : [];"""
    if old not in text:
        raise SystemExit("p2-app.js hooks block not found")
    path.write_text(text.replace(old, new), encoding="utf-8")
    # bump app cache if referenced
    idx = INDEX_PATH.read_text(encoding="utf-8")
    idx2 = re.sub(r"p2-app\.js\?v=[^\"]+", "p2-app.js?v=20261201slim32", idx)
    if idx2 != idx:
        INDEX_PATH.write_text(idx2, encoding="utf-8")


def main():
    write_cores()
    n = sum(len(p["steps"]) for p in SLIM_PACKS)
    print(f"slim cores: {n}")

    text = P2_PATH.read_text(encoding="utf-8")
    questions = [remount_question(q) for q in load_js_questions(text)]
    # validate
    bad = []
    for q in questions:
        for s in q.get("cueSteps") or []:
            if s.get("coreId") not in KEEP:
                bad.append((q["title"], s.get("coreId"), s.get("cue")))
    if bad:
        print("BAD", bad[:20])
        raise SystemExit("remount left unknown cores")
    write_files(questions)
    patch_app()
    # show law question
    law = next(q for q in questions if q["title"] == "想颁布的新法律")
    print("想颁布的新法律:")
    for s in law["cueSteps"]:
        print(f"  {s['cue']} -> {s['coreId']} | {s['lineZh']}")
    print("done cache=20261201slim32")


if __name__ == "__main__":
    main()
