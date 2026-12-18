# -*- coding: utf-8 -*-
"""
Re-rank P1/P2/P3 heatRank using shuaifulaoshi.com exam-recall heat order
(2026-11-24 snapshot). Does not add/remove topics — only reorders heat fields.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KOUYU = ROOT / "sources" / "kouyulianxi"
HEAT_JSON = ROOT / "_speaking_heat_shuaifu_20261124.json"
SUMMARY = ROOT / "_speaking_heat_rerank_summary.txt"

# Snapshot from https://shuaifulaoshi.com/speaking/ (exam recall heat order)
HEAT = [
    {"en": "Work or study", "zh": "工作 / 学习", "isP2": False},
    {"en": "Shoes", "zh": "鞋子", "isP2": False},
    {"en": "Websites", "zh": "网站", "isP2": False},
    {"en": "Headphones", "zh": "耳机", "isP2": False},
    {"en": "Neatness", "zh": "整洁", "isP2": False},
    {"en": "Singing", "zh": "唱歌", "isP2": False},
    {"en": "Science", "zh": "科学", "isP2": False},
    {"en": "Remembering names", "zh": "记名字", "isP2": False},
    {"en": "Rubbish and recycling", "zh": "垃圾回收", "isP2": False},
    {"en": "Feeling bored", "zh": "无聊", "isP2": False},
    {"en": "Home (accommodation)", "zh": "住所", "isP2": False},
    {"en": "Vegetables", "zh": "蔬菜", "isP2": False},
    {"en": "Watch", "zh": "手表", "isP2": False},
    {"en": "Parks", "zh": "公共公园与花园", "isP2": False},
    {"en": "Clothing", "zh": "衣服", "isP2": False},
    {"en": "Shopping", "zh": "购物", "isP2": False},
    {"en": "Outer space and stars", "zh": "外太空与星星", "isP2": False},
    {"en": "Advertisement", "zh": "广告", "isP2": False},
    {"en": "Teachers", "zh": "老师", "isP2": False},
    {"en": "New opportunities", "zh": "新的机会", "isP2": False},
    {"en": "Travelling", "zh": "旅行", "isP2": False},
    {"en": "The area you live in", "zh": "居住区", "isP2": False},
    {"en": "Social media", "zh": "社交媒体", "isP2": False},
    {"en": "Music", "zh": "音乐", "isP2": False},
    {"en": "Cars and driving", "zh": "汽车与驾驶", "isP2": False},
    {"en": "Paper", "zh": "纸质信件", "isP2": False},
    {"en": "Politeness", "zh": "礼貌", "isP2": False},
    {"en": "Secondary school", "zh": "中学", "isP2": False},
    {"en": "Tiredness", "zh": "疲惫", "isP2": False},
    {"en": "Jokes & Comedies", "zh": "笑话", "isP2": False},
    {"en": "Hometown", "zh": "家乡", "isP2": False},
    {"en": "Street market", "zh": "街市", "isP2": False},
    # P2
    {"en": "Describe an enjoyable evening you spent with your friends", "zh": "和朋友开心的晚上", "isP2": True},
    {"en": "Describe an interview with a famous person that you watched", "zh": "名人的采访", "isP2": True},
    {"en": "Describe an activity you routinely do but that is a waste of time", "zh": "浪费时间的日常活动", "isP2": True},
    {"en": "Describe a natural place that you enjoy spending time in", "zh": "自然之地", "isP2": True},
    {"en": "Describe a person you know who has a successful business", "zh": "经营成功生意的人", "isP2": True},
    {"en": "Describe a movie that disappointed you", "zh": "让你失望的电影", "isP2": True},
    {"en": "Describe a noisy place you have been to", "zh": "吵闹的地方", "isP2": True},
    {"en": "Describe a time when you saved money to buy something special", "zh": "攒钱买想要的东西", "isP2": True},
    {"en": "Describe a boring place", "zh": "无聊的地方", "isP2": True},
    {"en": "Describe a person who is very good at learning languages", "zh": "擅长学语言的人", "isP2": True},
    {"en": "Describe a person you know who is good at making things", "zh": "擅长做手工的人", "isP2": True},
    {"en": "Describe a person in your life who really likes taking photos", "zh": "喜欢拍照的人", "isP2": True},
    {"en": "Describe an exciting book you have read", "zh": "一本让你兴奋的书", "isP2": True},
    {"en": "Describe a person you know who you think is very happy", "zh": "你觉得很开心的人", "isP2": True},
    {"en": "Describe an advertisement with a famous person in it", "zh": "名人出演的广告", "isP2": True},
    {"en": "Describe a person you know who is well organized", "zh": "有条理的人", "isP2": True},
    {"en": "Describe a challenging technological problem you faced", "zh": "遇到的挑战性科技问题", "isP2": True},
    {"en": "Describe a time when you changed your opinion about an important thing", "zh": "改变重要看法", "isP2": True},
    {"en": "Describe a sportsperson from your country who did well in a sports event", "zh": "成功的运动员", "isP2": True},
    {"en": "Describe a person who did something difficult and succeeded", "zh": "做困难事情并成功的人", "isP2": True},
    {"en": "Describe a time when your friend did not reply to your message for a long time", "zh": "朋友很久不回信息的经历", "isP2": True},
    {"en": "Describe a time when you received good service in a shop/store", "zh": "不错的购物经历", "isP2": True},
    {"en": "Describe a plan that you had to change recently", "zh": "近期改变的计划", "isP2": True},
    {"en": "Describe a tall building you like/dislike", "zh": "喜欢/不喜欢的高楼", "isP2": True},
    {"en": "Describe a person who taught you a new skill when you were a child", "zh": "小时候教你新技能的人", "isP2": True},
    {"en": "Describe an interesting video", "zh": "有趣的视频", "isP2": True},
    {"en": "Describe a time when you got up early", "zh": "早起的经历", "isP2": True},
    {"en": "Describe an animal character in a story/film", "zh": "故事/电影里的动物角色", "isP2": True},
    {"en": "Describe a person who likes to grow plants", "zh": "喜欢种植物的人", "isP2": True},
    {"en": "Describe a live sports event you watched and liked", "zh": "喜欢的现场体育赛事", "isP2": True},
    {"en": "Describe a place you have travelled to that you would like to recommend to others", "zh": "去过并想推荐的地方", "isP2": True},
    {"en": "Describe a type of food eaten on special occasions", "zh": "特殊场合吃的食物", "isP2": True},
    {"en": "Describe a time when you worked in a team", "zh": "团队合作的经历", "isP2": True},
    {"en": "Describe an ambition you have / a dream you have", "zh": "志向 / 梦想", "isP2": True},
    {"en": "Describe a friend from childhood whom you remember very well", "zh": "发小（童年好友）", "isP2": True},
    {"en": "Describe a person who has worked hard to improve their fitness", "zh": "努力提升健身的人", "isP2": True},
    {"en": "Describe a crowded place you have visited", "zh": "拥挤的地方", "isP2": True},
    {"en": "Describe a person you know who likes learning history", "zh": "喜欢学习历史的人", "isP2": True},
    {"en": "Describe a time when you helped someone to solve a problem", "zh": "帮助别人解决问题", "isP2": True},
    {"en": "Describe a popular person in your country", "zh": "你认为受欢迎的人", "isP2": True},
    {"en": "Describe a short trip you often take but you do not like", "zh": "常做但不喜欢的短途旅行", "isP2": True},
    {"en": "Describe an older person you admire", "zh": "让你佩服的年长者", "isP2": True},
    {"en": "Describe a piece of local news that was interesting to you", "zh": "当地新闻", "isP2": True},
    {"en": "Describe a home you like to visit but do not want to live in", "zh": "喜欢拜访但不想住的家", "isP2": True},
    {"en": "Describe someone you know who wants to work in the medical field", "zh": "想在医学领域工作的人", "isP2": True},
    {"en": "Describe a difficult decision you made that achieved good results", "zh": "取得好结果的艰难决定", "isP2": True},
]

P1_ALIAS = {
    "work or study": "Work or studies",
    "work or studies": "Work or studies",
    "shoes": "Shoes",
    "websites": "Websites",
    "headphones": "Headphones",
    "neatness": "Tidiness",
    "tidiness": "Tidiness",
    "singing": "Singing",
    "science": "Science",
    "remembering names": "Name",
    "name": "Name",
    "rubbish and recycling": "Rubbish and Recycling",
    "feeling bored": "Feeling bored",
    "home (accommodation)": "Home & Accommodation",
    "home & accommodation": "Home & Accommodation",
    "vegetables": "Fruit and vegetables",
    "fruit and vegetables": "Fruit and vegetables",
    "watch": "Watch",
    "parks": "Public gardens and parks",
    "public gardens and parks": "Public gardens and parks",
    "clothing": "Clothing",
    "shopping": "Shopping",
    "outer space and stars": "Outer space and stars",
    "advertisement": "Advertisements",
    "advertisements": "Advertisements",
    "teachers": "Teachers",
    "new opportunities": "Opportunities",
    "opportunities": "Opportunities",
    "travelling": "Travelling",
    "the area you live in": "The area you live in",
    "social media": "Social media",
    "music": "Music",
    "cars and driving": "Cars",
    "cars": "Cars",
    "paper": "Paper",
    "politeness": "Politeness",
    "secondary school": "Secondary school",
    "tiredness": "Tiredness",
    "jokes & comedies": "Jokes & Comedies",
    "hometown": "Hometown",
    "street market": "Street Markets",
    "street markets": "Street Markets",
}

# local Chinese title -> index into P2 heat list (0-based among isP2 entries)
# Heat order from shuaifulaoshi; topics not on that list get None → sorted to end.
P2_TITLE_TO_HEAT_IDX = {
    "和朋友度过的美好夜晚": 0,
    "看过的名人采访": 1,
    "浪费时间的活动": 2,
    "喜欢的城市自然之地": 3,
    "商业上很成功的人": 4,
    "不喜欢的电影": 5,
    "嘈杂地": 6,
    "攒钱买特别东西": 7,
    "无聊的地方": 8,
    "擅长学习和说语言的人": 9,
    "擅长做手工的人": 10,
    "喜欢拍照的人": 11,
    "读起来开心的书": 12,
    "快乐人士": 13,
    "名人广告": 14,
    "有条理的人": 15,
    "遇到的科技问题": 16,
    "改变重要想法": 17,
    "表现出色的运动员": 18,
    "做困难事情并成功的人": 19,
    "长时间未收到回复": 20,
    "好的购物服务": 21,
    "近期改变的计划": 22,
    "喜欢或不喜欢的高建筑": 23,
    "小时候学习的技能": 24,  # also overlaps 教你技能的人
    "教你技能的人": 24,
    "有趣视频": 25,
    "早起经历": 26,
    "包含动物的故事或书": 27,
    "喜欢在家/花园种菜的人": 28,
    "看过的现场比赛": 29,
    "推荐旅行过的地方": 30,
    "特殊场合下吃的食物": 31,
    "在团队中工作": 32,
    "长期追求/目标": 33,
    "发小": 34,
    "有健康习惯和作息的人": 35,
    "拥挤地方": 36,
    "学习并喜欢历史的人": 37,
    "帮助他人": 38,
    "受欢迎的人": 39,
    "不喜欢的短途旅行": 40,
    "尊敬的年长的人": 41,
    "当地新闻": 42,
    "喜欢拜访但不想住的家": 43,
    "想从事医疗行业的人": 44,
    "对结果开心的重要决定": 45,
    # Not on shuaifu Sep–Dec heat card list → None (tail)
    "重要决定": None,
    "近期改变": None,
    "想颁布的环保法律": None,
    "想颁布的新法律": None,
    "不会用的科技产品": None,
    "有创造力的朋友": None,
    "印象深刻的聚会": None,
    "喜欢的公共建筑": None,
    "听不感兴趣的话": None,
}


def load_js_object(path: Path, const_name: str) -> tuple[str, dict, str]:
    text = path.read_text(encoding="utf-8")
    start = text.find(f"const {const_name} =")
    brace = text.find("{", start)
    depth = 0
    end = -1
    for i, ch in enumerate(text[brace:], brace):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                end = i + 1
                break
    data = json.loads(text[brace:end])
    prefix = text[:brace]
    suffix = text[end:]
    return prefix, data, suffix


def heat_level(rank: int, total: int) -> str:
    if rank <= max(3, total // 8):
        return "star3"
    if rank <= max(8, total // 3):
        return "star2"
    if rank <= max(16, total * 2 // 3):
        return "star1"
    return "star0"


def recent_from_rank(rank: int, total: int, base: int = 40000) -> int:
    # Linear-ish decline
    return max(800, int(base - (base - 900) * (rank - 1) / max(1, total - 1)))


def match_p2(title: str, q: str = "") -> int | None:
    """Return heat index (0-based among P2 heat list) or None."""
    if title in P2_TITLE_TO_HEAT_IDX:
        return P2_TITLE_TO_HEAT_IDX[title]
    # fallback: English cue overlap
    qq = (q or "").lower()
    p2_heat = [h for h in HEAT if h["isP2"]]
    best = None
    best_score = 0
    for i, h in enumerate(p2_heat):
        en = h["en"].lower()
        tokens = [w for w in re.findall(r"[a-z]+", en) if len(w) > 3]
        score = sum(1 for w in tokens if w in qq)
        if score > best_score and score >= 3:
            best_score = score
            best = i
    return best


def rerank_p1(data: dict) -> list[str]:
    lines = []
    # build topic -> rank from heat
    topic_rank: dict[str, int] = {}
    rank = 0
    for h in HEAT:
        if h["isP2"]:
            continue
        key = P1_ALIAS.get(h["en"].lower().strip())
        if not key:
            continue
        if key in topic_rank:
            continue
        rank += 1
        topic_rank[key] = rank
    # append unmatched local topics at end
    local_topics = sorted(
        {
            q["topicEn"]
            for c in data["categories"]
            for q in c["questions"]
        }
    )
    for t in local_topics:
        if t not in topic_rank:
            rank += 1
            topic_rank[t] = rank
            lines.append(f"P1 unmatched→tail: {t} #{rank}")

    total = len(topic_rank)
    for c in data["categories"]:
        for q in c["questions"]:
            r = topic_rank[q["topicEn"]]
            q["heatRank"] = r
            q["recentCount"] = recent_from_rank(r, total)
            # refresh tip heat fragment if present
            tip = q.get("tip") or ""
            tip = re.sub(r"热度#\d+", f"热度#{r}", tip)
            tip = re.sub(r"近\d+人", f"近{q['recentCount']}人", tip)
            q["tip"] = tip
        c["questions"].sort(key=lambda x: (x["heatRank"], -(x.get("recentCount") or 0), x.get("id", 0)))
        # re-id within category
        for i, q in enumerate(c["questions"], 1):
            q["id"] = i

    data["meta"]["heatSource"] = "帅付老师考场回忆热度 2026-11-24"
    data["meta"]["note"] = "当季话题删旧补新；热度按考场回忆排序（帅付老师题库）"
    lines.append(f"P1 topics ranked: {total}")
    top = sorted(topic_rank.items(), key=lambda x: x[1])[:10]
    lines.append("P1 top10: " + ", ".join(f"#{r} {t}" for t, r in top))
    return lines


def rerank_p2(questions: list[dict]) -> list[str]:
    lines = []
    p2_heat = [h for h in HEAT if h["isP2"]]
    scored = []
    unmatched = []
    for q in questions:
        idx = match_p2(q.get("title") or "", q.get("q") or "")
        if idx is None:
            unmatched.append(q.get("title"))
            scored.append((10_000, q))
        else:
            scored.append((idx + 1, q))
    scored.sort(key=lambda x: (x[0], q_title_key(x[1])))
    total = len(scored)
    # densify ranks 1..n
    new_qs = []
    for i, (raw, q) in enumerate(scored, 1):
        q = dict(q)
        q["heatRank"] = i
        q["recentCount"] = recent_from_rank(i, total, base=9000)
        q["heatLevel"] = heat_level(i, total)
        q["id"] = i
        new_qs.append(q)
    questions[:] = new_qs
    lines.append(f"P2 ranked: {total}; unmatched→tail: {unmatched}")
    lines.append("P2 top10: " + ", ".join(f"#{q['heatRank']} {q['title']}" for q in new_qs[:10]))
    return lines


def q_title_key(q: dict) -> str:
    return q.get("title") or ""


def rewrite_p2_file(questions: list[dict]) -> None:
    # Keep materials via gen_p2 path: update p2_heat_questions then regenerate
    path = ROOT / "scripts" / "p2_heat_questions.py"
    # dump as python literal via json for safety then wrap
    body = json.dumps(questions, ensure_ascii=False, indent=2)
    # convert json to python: true/false/null not present; ok as we use json.loads in gen? 
    # gen imports QUESTIONS list — need valid Python. json is almost python with true→True
    py = body.replace("true", "True").replace("false", "False").replace("null", "None")
    path.write_text(
        "# -*- coding: utf-8 -*-\n"
        '"""Embedded P2 heat-list question definitions (56) — 2026年9-12月，按考场热度排序。"""\n\n'
        f"QUESTIONS = {py}\n",
        encoding="utf-8",
    )


def rerank_p3(text: str, p2_title_rank: dict[str, int]) -> str:
    # Update heatRank numbers next to relatedP2Title blocks roughly
    def repl_topic(m: re.Match) -> str:
        block = m.group(0)
        tm = re.search(r"relatedP2Title:\s*'([^']+)'", block)
        if not tm:
            return block
        title = tm.group(1)
        rank = p2_title_rank.get(title, 99)
        block2 = re.sub(r"heatRank:\s*\d+", f"heatRank: {rank}", block, count=1)
        return block2

    return re.sub(
        r"\{\s*id:\s*'[^']+'[\s\S]*?questions:\s*\[[\s\S]*?\]\s*\}",
        repl_topic,
        text,
    )


def main() -> None:
    HEAT_JSON.write_text(json.dumps(HEAT, ensure_ascii=False, indent=2), encoding="utf-8")

    # P1
    p1_path = KOUYU / "p1-data.js"
    prefix, p1, suffix = load_js_object(p1_path, "P1_DATA")
    lines = rerank_p1(p1)
    js = (
        "// P1 data - 2026年9-12月在考题（五类按热度）+ 逐题词块\n"
        "const P1_DATA = "
        + json.dumps(p1, ensure_ascii=False, indent=2)
        + ";\n\n"
        "if (typeof window !== 'undefined') {\n"
        "  window.P1_DATA = P1_DATA;\n"
        "}\n"
    )
    p1_path.write_text(js, encoding="utf-8")

    # P2: materials block is not JSON — extract questions array only
    p2_path = KOUYU / "p2-data.js"
    p2_text = p2_path.read_text(encoding="utf-8")
    m = re.search(r"questions:\s*(\[[\s\S]*\])\s*\}\s*;", p2_text)
    if not m:
        raise SystemExit("P2 questions array not found")
    questions = json.loads(m.group(1))
    lines += rerank_p2(questions)
    rewrite_p2_file(questions)

    import subprocess
    import sys

    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "gen_p2_from_heat.py")], cwd=ROOT)
    if r.returncode != 0:
        raise SystemExit("gen_p2_from_heat failed")

    # P3
    p3_path = KOUYU / "p3-data.js"
    p3_text = p3_path.read_text(encoding="utf-8")
    p2_title_rank = {q["title"]: q["heatRank"] for q in questions}
    p3_new = rerank_p3(p3_text, p2_title_rank)
    p3_path.write_text(p3_new, encoding="utf-8")
    lines.append(f"P3 heatRank synced for {len(p2_title_rank)} P2 titles")

    SUMMARY.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"wrote {SUMMARY}")


if __name__ == "__main__":
    main()
