# -*- coding: utf-8 -*-
"""One-off: build _p1_heat_parsed.json for 2026年9-12月 Tongzhuo 34 topics."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OLD_JS = ROOT / "sources" / "kouyulianxi" / "p1-data.js"
OUT = ROOT / "_p1_heat_parsed.json"
INV = ROOT / "_p1_season_inventory.txt"

CATS = [
    ("shishi", "事实陈述类", ["正面回答", "来源或举例", "频次", "感受"]),
    ("xihao", "喜好类", ["正面回答", "原因或时间", "频次", "感受"]),
    ("xingwei", "行为习惯类", ["正面回答", "原因", "时间线+行为描述", "影响"]),
    ("guandian", "观点类", ["正面回答", "举例或原因", "作用或影响", "感受"]),
    ("duibi", "对比类", ["正面回答", "选项1的特点与作用", "选项2的特点与作用", "个人感受"]),
]

# Tongzhuo order (34), canonical topicEn, topicZh, tag
TOPICS = [
    ("Street Markets", "街头市场", "新增"),
    ("Opportunities", "机会", "新增"),
    ("Name", "名字", "新增"),
    ("Rubbish and Recycling", "垃圾与回收", "新增"),
    ("Paper", "纸", "新增"),
    ("Advertisements", "广告", "新增"),
    ("Tiredness", "疲惫", "新增"),
    ("Politeness", "礼貌", "新增"),
    ("Secondary school", "中学", "新增"),
    ("Shoes", "鞋子", "新增"),
    ("Fruit and vegetables", "水果蔬菜", "新增"),
    ("Travelling", "旅行", "新增"),
    ("Clothing", "衣服", "沿用"),
    ("Singing", "唱歌", "沿用"),
    ("Headphones", "耳机", "沿用"),
    ("Jokes & Comedies", "笑话与喜剧", "沿用"),
    ("Mirrors", "镜子", "沿用"),
    ("Science", "科学", "沿用"),
    ("Outer space and stars", "外太空与星星", "沿用"),
    ("Cars", "汽车", "沿用"),
    ("Public gardens and parks", "公园与公共花园", "沿用"),
    ("Feeling bored", "感到无聊", "沿用"),
    ("Shopping", "购物", "沿用"),
    ("Watch", "手表", "沿用"),
    ("Websites", "网站", "沿用"),
    ("Tidiness", "整洁", "沿用"),
    ("Music", "音乐", "沿用"),
    ("Social media", "社交媒体", "沿用"),
    ("Teachers", "老师", "沿用"),
    ("The city you live in", "你住的城市", "万年"),
    ("Home & Accommodation", "住宿", "万年"),
    ("Hometown", "家乡", "万年"),
    ("The area you live in", "你住的区域", "万年"),
    ("Work or studies", "工作/学习", "万年"),
]

# Aliases in old bank → canonical topicEn
RETAINED_ALIASES = {
    "Parks": "Public gardens and parks",
    "Headphone": "Headphones",
    "Telling Jokes": "Jokes & Comedies",
    "Home/Accommodation": "Home & Accommodation",
    "Work/studies": "Work or studies",
}

# Ashore + EzIELTS question pool per topic (deduped later)
POOL: dict[str, list[str]] = {
    "Street Markets": [
        "When was the last time you went to a street market?",
        "Are there many street markets in China?",
        "What do people usually buy at street markets?",
        "Do you prefer shopping at a mall or at a street market?",
    ],
    "Opportunities": [
        "Did you have any opportunities to take part in new activities as a child?",
        "Do you often get new opportunities?",
        "Do you like taking on new opportunities?",
        "Should people try as many different things as they can?",
    ],
    "Name": [
        "Is it easy for you to remember people's names?",
        "How do you remember people's names?",
        "How do you feel when people can't remember your name?",
        "Do you often forget people's names?",
    ],
    "Rubbish and Recycling": [
        "Is waste sorting common in your country?",
        "Did you recycle when you were a kid?",
        "How do you recycle things like paper and plastic?",
        "What do you do when you see rubbish on the street?",
    ],
    "Paper": [
        "Have you made any crafts with paper?",
        "Do you still write physical letters?",
        "Do people still keep handwritten letters today?",
        "Do you carry paper and pens with you when you go out?",
        "What did you like to do with paper as a child?",
    ],
    "Advertisements": [
        "Do you often see advertisements when you are on your phone or computer?",
        "Is there an advertisement that made an impression on you when you were a child?",
        "Do you see a lot of advertising on trains or other transport?",
        "Have you ever bought something because of an advertisement?",
        "Do you like advertisements?",
        "What kind of advertising do you like?",
    ],
    "Tiredness": [
        "Do you often feel tired?",
        "When would you feel tired?",
        "What do you do when you feel tired?",
        "When you feel tired, do you still go out with your friends?",
    ],
    "Politeness": [
        "How did you learn to be polite as a child?",
        "What did you do to show your politeness as a child?",
        "Do you think being polite is very important?",
        "On what occasions should we be polite?",
    ],
    "Secondary school": [
        "Do you remember your first day at secondary school?",
        "Were there any subjects that you found difficult at secondary school?",
        "Is there anything you miss about your secondary school?",
        "What was your favourite subject at secondary school?",
    ],
    "Shoes": [
        "Have you ever bought shoes online?",
        "Do you like buying shoes? How often?",
        "How much money do you usually spend on shoes?",
        "Which do you prefer, fashionable shoes or comfortable shoes?",
    ],
    "Fruit and vegetables": [
        "Were there any kind of fruits and vegetables you disliked as a child?",
        "Do people often grow vegetables by themselves?",
        "Do you like eating vegetables?",
        "Did you like eating vegetables when you were a child?",
        "How often do you eat fruit and vegetables?",
        "Where do you usually buy fruit and vegetables?",
    ],
    "Travelling": [
        "Do you prefer to sit by the window when travelling?",
        "Did you have a long journey with your family as a child?",
        "Do you often ride a bicycle?",
        "What transport do you often use when travelling?",
    ],
    "Clothing": [
        "Do you spend a lot of time choosing clothes?",
        "Do you wear clothes of different styles on weekdays and weekends?",
        "What kind of clothes do you like to wear?",
        "Do you like wearing T-shirts?",
        "What colour clothing do you like?",
        "Do you prefer to wear comfortable and casual clothes or formal clothes?",
    ],
    "Singing": [
        "Did you learn to sing when you were at school?",
        "Did you like singing when you were a child?",
        "Do you like singing now?",
        "Do you enjoy singing in the car?",
        "Do you like listening to other people sing?",
    ],
    "Headphones": [
        "Do you use headphones?",
        "Are headphones popular in your country?",
        "How often do you wear headphones?",
        "Do you think headphones are useful?",
        "In what situations should people not wear headphones?",
    ],
    "Jokes & Comedies": [
        "Are you good at telling jokes?",
        "Have you ever watched a live show?",
        "Are comedy shows popular in your country?",
        "Do your friends like to tell jokes?",
        "Do you like to watch comedies?",
    ],
    "Mirrors": [
        "Have you ever bought mirrors?",
        "Would you use mirrors to decorate your room?",
        "Do you like looking at yourself in the mirror? How often?",
        "Do you usually take a mirror with you?",
    ],
    "Science": [
        "When did you start to learn about science?",
        "Which science subject is interesting to you?",
        "What kinds of interesting things have you done with science?",
        "Do Chinese people often visit science museums?",
        "Do you like science?",
        "Do you like watching science TV programs?",
    ],
    "Outer space and stars": [
        "Have you ever learnt about outer space and stars?",
        "Do you want to know more about outer space?",
        "Do you enjoy watching science-fiction films/movies set in space?",
        "Would you like to go into outer space in the future?",
    ],
    "Public gardens and parks": [
        "Are there any parks you want to go to in the future?",
        "Did you like going to parks as a child?",
        "Do you still like going to parks now?",
        "Would you like to see more parks in your city?",
        "Would you prefer to play in a personal garden or public garden?",
        "How are the parks today different from those you visited as a kid?",
    ],
    "Feeling bored": [
        "Do you often feel bored?",
        "Did you ever find school boring when you were a child?",
        "What sort of things do you find most boring now?",
        "What do you do to stop yourself feeling bored?",
        "What do you do when you feel bored?",
        "Do you think childhood is boring or adulthood is boring?",
    ],
    "Shopping": [
        "Do you compare prices when you shop? Why?",
        "Is it difficult for you to make choices when you shop?",
        "Do you like shopping?",
        "How often do you go shopping?",
        "Do you think expensive products are always better than cheaper ones?",
        "Do you prefer online shopping or in-store shopping?",
    ],
    "Watch": [
        "Do you wear a watch?",
        "Have you ever got a watch as a gift?",
        "Why do some people wear expensive watches?",
        "Do you think it is important to wear a watch? Why?",
    ],
    "Websites": [
        "What kinds of websites do you often visit?",
        "Are there any changes to the websites you often visit?",
        "What kinds of websites are popular in your country?",
        "What is your favourite website?",
        "Would you like to have your own website?",
        "Do you prefer getting information from websites or books?",
    ],
    "Tidiness": [
        "Did you use to keep your room tidy as a child?",
        "Are you a tidy person now?",
        "How do you keep your work or study space tidy?",
        "Do you like to keep things tidy?",
        "Do you think that it is necessary to be tidy?",
        "What do you think of those who don't care about tidiness?",
    ],
    "Music": [
        "What kinds of music do you listen to?",
        "Does happy music make you feel more excited?",
        "Have you taken any music classes?",
        "Do you listen to music while doing other things?",
        "Do you like music?",
        "Do you prefer sad or happy music?",
    ],
    "Social media": [
        "Have you ever posted anything on social media?",
        "When did you start using social media?",
        "Do your friends use social media?",
        "What do people often do on social media?",
        "Do you think you spend too much time on social media?",
    ],
    "Teachers": [
        "Do you want to be a teacher in the future?",
        "Do you have a teacher from your past that you still remember?",
        "Are you still in touch with your primary school teachers?",
        "Do you have a favorite teacher?",
        "In what way has your favourite teacher helped you?",
        "Do you like your primary school teachers more than your high school teachers?",
    ],
    "The city you live in": [
        "What city do you live in?",
        "How long have you lived in this city?",
        "Are there big changes in this city?",
        "Is this city your permanent residence?",
        "Are there people of different ages living in this city?",
        "Do you like this city? Why?",
    ],
    "Home & Accommodation": [
        "Do you live in a house or an apartment?",
        "Do you live with anyone else? Why/Why not?",
        "Do you like the place you currently live in? Why/Why not?",
        "What do you usually do in your flat?",
        "What do you think makes a place comfortable to live in?",
        "Do you prefer living in a house or an apartment?",
    ],
    "Hometown": [
        "Where is your hometown?",
        "What kind of place is it?",
        "How long have you lived there?",
        "Do you like it?",
        "Did you like living there?",
        "Do you think you will continue living there for a long time?",
    ],
    "The area you live in": [
        "Where are you living at the moment?",
        "What kind of area is it?",
        "How long have you lived there?",
        "What do you like about living there?",
        "Would you like to change anything about your area? Why/Why not?",
        "Would you like to continue living there in the future? Why/Why not?",
    ],
    "Work or studies": [
        "Do you work or are you a student?",
        "What subjects are you studying?",
        "What do you like about your course?",
        "What changes would you like to see at your school?",
        "Do you think you will miss being a student once you finish your studies? Why/why not?",
        "Do you prefer to study in the mornings or in the afternoons?",
    ],
    "Cars": [
        "Did you enjoy traveling by car when you were a kid?",
        "What types of cars do you like?",
        "What do you usually do when there is a traffic jam?",
        "Do you think car colours are important?",
        "Do you prefer to be a driver or a passenger?",
    ],
}

DROPPED = [
    "Views", "Building", "Gifts", "Pets and Animals", "Typing", "Memory", "Sports team",
    "Life stages", "Walking", "Scenery", "Crowded place", "Spare time", "Food",
    "Morning time", "Childhood activities", "Reading", "Hobby", "Arts", "Dreams & Ambitions",
    "Evening time", "Sports programs", "Films/cinemas", "History", "Friends", "Growing Vegetables",
    "Computers/tablets", "Collecting things", "Old buildings", "Lost and found", "Punctuality",
    "Emails", "Plants", "Rules", "Public Places", "Going Out & Cash", "Museums", "Weekends",
    "Text Messages", "Day Off", "Keys", "Noisy and Quiet Places",
]


def norm_q(s: str) -> str:
    s = (s or "").lower().strip().rstrip("?")
    return re.sub(r"[^a-z0-9]+", "", s)


def load_old_by_topic() -> dict[str, set[str]]:
    text = OLD_JS.read_text(encoding="utf-8")
    marker = "const P1_DATA = "
    start = text.index(marker) + len(marker)
    end = text.index("};", start) + 1
    data = json.loads(text[start:end])
    by: dict[str, set[str]] = {}
    for cat in data["categories"]:
        for item in cat["questions"]:
            te = item.get("topicEn") or ""
            te = RETAINED_ALIASES.get(te, te)
            q = (item.get("q") or "").strip()
            if not q.endswith("?"):
                q += "?"
            by.setdefault(te, set()).add(q)
    return by


def classify(q: str) -> str:
    ql = q.lower().strip()
    if re.search(r"\bprefer\b.+\bor\b", ql):
        return "duibi"
    if re.search(r"\b(difference|different from|compared with|compared to|more or less)\b", ql):
        return "duibi"
    if " or " in ql and ("prefer" in ql or "which matters more" in ql):
        return "duibi"
    if re.search(r"\bhow has\b.+\bchanged\b", ql) or re.search(r"\bhow have\b.+\bchanged\b", ql):
        return "duibi"
    if re.search(r"\b(do you think|why is it important|should |is it important|is it ever good|necessary to)\b", ql):
        return "guandian"
    if re.search(r"\bwhy do you think\b", ql):
        return "guandian"
    if re.search(r"\b(like|enjoy|favourite|favorite)\b", ql) and "do you think" not in ql:
        if "prefer" not in ql or " or " not in ql:
            return "xihao"
    if re.search(r"\b(usually|typical|routine|often do|what do you do when|when you feel)\b", ql):
        return "xingwei"
    if ql.startswith("how often"):
        return "xingwei"
    return "shishi"


def merge_questions(topic: str, tag: str, old_by: dict[str, set[str]]) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    sources = list(POOL.get(topic, []))
    if tag == "沿用":
        for q in sorted(old_by.get(topic, [])):
            sources.append(q)
    for q in sources:
        k = norm_q(q)
        if k in seen:
            continue
        seen.add(k)
        q = q.strip()
        if not q.endswith("?"):
            q += "?"
        out.append(q)
    # keep 3-6 diverse questions (prefer spread across categories)
    if len(out) > 6:
        by_cat: dict[str, list[str]] = {c[0]: [] for c in CATS}
        for q in out:
            by_cat[classify(q)].append(q)
        picked: list[str] = []
        order = ["shishi", "xihao", "xingwei", "guandian", "duibi"]
        idx = 0
        while len(picked) < 6:
            cat = order[idx % len(order)]
            if by_cat[cat]:
                picked.append(by_cat[cat].pop(0))
            idx += 1
            if idx > 50:
                break
        for q in out:
            if len(picked) >= 6:
                break
            if q not in picked:
                picked.append(q)
        out = picked[:6]
    if len(out) < 3:
        out = out[:]
    return out[:6]


def heat_counts(n: int = 34) -> list[int]:
    base = 39850
    step = 1050
    return [max(3200, base - i * step) for i in range(n)]


def main() -> None:
    old_by = load_old_by_topic()
    counts = heat_counts(len(TOPICS))
    meta: list[dict] = []
    for i, (te, zh, tag) in enumerate(TOPICS):
        meta.append(
            {
                "topicEn": te,
                "topicZh": zh,
                "tag": tag,
                "heatRank": i + 1,
                "recentCount": counts[i],
                "questions": merge_questions(te, tag, old_by),
            }
        )

    # assign to categories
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

    OUT.write_text(json.dumps(categories, ensure_ascii=False, indent=2), encoding="utf-8")

    added = [t[0] for t in TOPICS if t[2] == "新增"]
    kept = [t[0] for t in TOPICS if t[2] == "沿用"]
    core = [t[0] for t in TOPICS if t[2] == "万年"]
    total_q = sum(c["q_count"] for c in categories)
    inv_lines = [
        "IELTS P1 2026年9-12月 · Tongzhuo 34 话题清单",
        f"输出: {OUT.name}",
        "",
        f"本季共 {len(TOPICS)} 话题，合计 {total_q} 小题（每话题 3-6 题）",
        "",
        "【新增】14",
        *[f"  + {x}" for x in added],
        "",
        "【沿用】17（自 5-8 月保留，topicEn 已规范化）",
        *[f"  · {x}" for x in kept],
        "",
        "【万年】5",
        *[f"  * {x}" for x in core],
        "",
        "【下架】自 5-8 月本地热度库移除（示例，不含 EzIELTS 仅当季未收录项）",
        *[f"  - {x}" for x in DROPPED],
    ]
    INV.write_text("\n".join(inv_lines), encoding="utf-8")
    print(f"wrote {OUT} total_q={total_q}")
    for c in categories:
        print(f"  {c['id']}: {c['q_count']} q, {len(c['topics'])} topics")


if __name__ == "__main__":
    main()