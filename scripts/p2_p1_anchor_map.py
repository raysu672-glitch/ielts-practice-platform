# -*- coding: utf-8 -*-
"""P2 ← 可复用方向表（真源）

用法：每个 P2 题先定 1 个具体方向（可复用），小问按 P1 思路拆成三步；
最后从 FEEL_ABILITY 挂精神层面 1–2 条。不依赖旧短核。

跑：python scripts/p2_p1_anchor_map.py
"""
from __future__ import annotations

# 收尾短库：感受 / 能力（少量背诵，盖多数题）
FEEL_ABILITY = [
    {"id": "calmer", "zh": "觉得更踏实/冷静", "en": "I feel calmer / steadier around this."},
    {"id": "clearer", "zh": "脑子更清楚，好学习", "en": "My head feels clearer for study afterwards."},
    {"id": "less_scroll", "zh": "少刷手机、更能专注", "en": "I scroll less and focus a bit longer."},
    {"id": "small_rules", "zh": "更敢坚持小规则", "en": "I become braver about keeping small rules."},
    {"id": "start_not_plan", "zh": "更愿意先开始，不只计划", "en": "I'm more willing to start, not only plan."},
    {"id": "less_anxious", "zh": "事情堆起来时没那么慌", "en": "I feel less anxious when things pile up."},
    {"id": "protect_quiet", "zh": "更珍惜安静/干净的环境", "en": "I care more about keeping a quiet, clean place."},
    {"id": "patient_help", "zh": "更有耐心、更敢帮一点忙", "en": "I become more patient and a bit braver about helping."},
]

# 6–8 个生活锚点（具体方向）；p1_ids 对应 p1_material_bank 条目
ANCHORS: dict[str, dict] = {
    "roommate_park": {
        "name": "室友 + 晚饭后公园散步",
        "p1_ids": ["nearby_park_walk", "dorm_apartment_life", "light_sports_walk", "tidy_desk_habit"],
        "who": "roommate",
        "where": "park ~10 min from dorm",
        "feel": ["calmer", "clearer", "less_scroll", "small_rules"],
        "note": "人物/习惯/夜晚/自然地主锚",
    },
    "mum_tidy_fruit": {
        "name": "妈妈 + 收拾/水果少外卖",
        "p1_ids": ["parents_tidy_home", "fruit_groceries", "canteen_and_takeaways", "tidy_desk_habit"],
        "who": "mum / parents",
        "where": "home / convenience store",
        "feel": ["calmer", "small_rules", "less_anxious", "patient_help"],
        "note": "年长者、条理、健康、家",
    },
    "yellow_bike": {
        "name": "黄色小自行车",
        "p1_ids": ["yellow_bike_gift", "nearby_park_walk", "light_sports_walk"],
        "who": "mum/sister gifted; self rides",
        "where": "school commute / park weekends",
        "feel": ["clearer", "start_not_plan", "calmer"],
        "note": "童年技能、早起、改变、运动感",
    },
    "scroll_phone": {
        "name": "短视频/手机习惯",
        "p1_ids": ["douyin_scroll_habit", "phone_xiaohongshu_wechat", "phone_time_check"],
        "who": "self (+ roommate introduced)",
        "where": "dorm evening",
        "feel": ["less_scroll", "clearer", "small_rules"],
        "note": "浪费时间、有趣视频、科技使用",
    },
    "mall_market": {
        "name": "商场/街市购物",
        "p1_ids": ["mall_street_market", "fruit_groceries", "subway_bus_commute"],
        "who": "shop staff / classmates",
        "where": "mall / street market",
        "feel": ["calmer", "patient_help"],
        "note": "购物服务、短途（退货/逛街）、食物场合",
    },
    "subway_crowd": {
        "name": "地铁通勤 + 屏广告",
        "p1_ids": ["subway_bus_commute", "subway_screen_ads", "campus_opportunity_notice"],
        "who": "commuters / public figures on screen",
        "where": "subway / station screens",
        "feel": ["less_anxious", "clearer", "protect_quiet"],
        "note": "拥挤嘈杂、广告、地方新闻触点、公众人物",
    },
    "study_library": {
        "name": "图书馆学习 + 手写笔记/老师",
        "p1_ids": ["study_library_classes", "handwritten_notes_paper", "patient_teacher_help", "business_major_path"],
        "who": "teacher / study partner / self",
        "where": "library / classroom",
        "feel": ["clearer", "start_not_plan", "less_anxious", "small_rules"],
        "note": "无聊地、技能、决定/目标、语言学习感",
    },
    "tech_focus": {
        "name": "耳机/手机工具（科技）",
        "p1_ids": ["wireless_earbuds_music", "focus_wired_headphones", "daily_tech_science", "weather_search_tools"],
        "who": "self",
        "where": "dorm / commute",
        "feel": ["clearer", "less_scroll", "start_not_plan"],
        "note": "不会用的科技、科技问题、攒钱买耳机等",
    },
}

# 每题：主锚点 + 可选辅锚 + 收尾感受 id
# gap=True 表示锚点需轻微改写口吻，或覆盖偏弱，需抽查
QUESTION_ANCHORS: dict[str, dict] = {
    "不会用的科技产品": {"primary": "tech_focus", "secondary": "scroll_phone", "feel": ["less_scroll", "start_not_plan"]},
    "有创造力的朋友": {"primary": "roommate_park", "secondary": "study_library", "feel": ["start_not_plan", "patient_help"], "gap": True, "hint": "室友手写卡片/拍公园照作创造"},
    "帮助他人": {"primary": "roommate_park", "secondary": "study_library", "feel": ["patient_help", "calmer"], "hint": "拉室友去散步 / 笔记互助"},
    "有健康习惯和作息的人": {"primary": "roommate_park", "secondary": "mum_tidy_fruit", "feel": ["clearer", "small_rules", "less_scroll"]},
    "印象深刻的聚会": {"primary": "roommate_park", "secondary": "mall_market", "feel": ["calmer", "patient_help"], "hint": "宿舍小聚或街市小吃局"},
    "喜欢的公共建筑": {"primary": "study_library", "secondary": "mall_market", "feel": ["calmer", "clearer"], "hint": "图书馆/商场中庭"},
    "受欢迎的人": {"primary": "subway_crowd", "secondary": "study_library", "feel": ["calmer"], "gap": True, "hint": "地铁屏/通知里的公众人物或受欢迎老师"},
    "不喜欢的短途旅行": {"primary": "mall_market", "secondary": "subway_crowd", "feel": ["less_anxious", "protect_quiet"], "hint": "去远商场退货/办事巴士"},
    "表现出色的运动员": {"primary": "subway_crowd", "secondary": "yellow_bike", "feel": ["start_not_plan", "clearer"], "gap": True, "hint": "地铁屏比赛片段；能力收尾迁到自己运动"},
    "不喜欢的电影": {"primary": "scroll_phone", "secondary": "roommate_park", "feel": ["less_scroll", "clearer"], "hint": "宿舍刷到的无聊片/跟风看"},
    "教你技能的人": {"primary": "study_library", "secondary": "mum_tidy_fruit", "feel": ["start_not_plan", "small_rules"]},
    "学习并喜欢历史的人": {"primary": "study_library", "secondary": "roommate_park", "feel": ["clearer", "patient_help"], "gap": True, "hint": "爱做时间线/手写笔记的同学"},
    "拥挤地方": {"primary": "subway_crowd", "secondary": "mall_market", "feel": ["protect_quiet", "less_anxious"]},
    "浪费时间的活动": {"primary": "scroll_phone", "secondary": "yellow_bike", "feel": ["less_scroll", "clearer", "small_rules"]},
    "读起来开心的书": {"primary": "study_library", "secondary": "mum_tidy_fruit", "feel": ["calmer", "clearer"], "hint": "轻松读物/手写摘抄那本"},
    "听不感兴趣的话": {"primary": "subway_crowd", "secondary": "study_library", "feel": ["patient_help", "calmer"], "hint": "车里/场边礼貌听完"},
    "好的购物服务": {"primary": "mall_market", "secondary": "mum_tidy_fruit", "feel": ["calmer", "patient_help"]},
    "喜欢拍照的人": {"primary": "roommate_park", "secondary": "yellow_bike", "feel": ["calmer", "protect_quiet"], "hint": "室友公园随手拍"},
    "喜欢的城市自然之地": {"primary": "roommate_park", "secondary": "yellow_bike", "feel": ["clearer", "protect_quiet", "calmer"]},
    "尊敬的年长的人": {"primary": "mum_tidy_fruit", "secondary": "roommate_park", "feel": ["patient_help", "small_rules"]},
    "和朋友度过的美好夜晚": {"primary": "roommate_park", "secondary": "mall_market", "feel": ["calmer", "clearer"]},
    "有条理的人": {"primary": "mum_tidy_fruit", "secondary": "roommate_park", "feel": ["small_rules", "less_anxious", "clearer"]},
    "攒钱买特别东西": {"primary": "tech_focus", "secondary": "scroll_phone", "feel": ["small_rules", "start_not_plan"], "hint": "少奶茶攒耳机"},
    "小时候学习的技能": {"primary": "yellow_bike", "secondary": "mum_tidy_fruit", "feel": ["start_not_plan", "clearer"]},
    "看过的名人采访": {"primary": "subway_crowd", "secondary": "scroll_phone", "feel": ["start_not_plan", "clearer"], "gap": True},
    "嘈杂地": {"primary": "subway_crowd", "secondary": "mall_market", "feel": ["protect_quiet", "less_anxious"]},
    "擅长做手工的人": {"primary": "study_library", "secondary": "roommate_park", "feel": ["patient_help", "start_not_plan"], "gap": True, "hint": "手写卡片/简单手工的室友"},
    "快乐人士": {"primary": "roommate_park", "secondary": "mum_tidy_fruit", "feel": ["calmer", "clearer"]},
    "对结果开心的重要决定": {"primary": "roommate_park", "secondary": "study_library", "feel": ["small_rules", "clearer", "less_anxious"], "hint": "决定坚持散步/少外卖"},
    "做困难事情并成功的人": {"primary": "subway_crowd", "secondary": "yellow_bike", "feel": ["start_not_plan", "less_anxious"], "gap": True, "hint": "公众人物抗压或自己骑车坚持"},
    "近期改变": {"primary": "roommate_park", "secondary": "scroll_phone", "feel": ["less_scroll", "clearer", "small_rules"]},
    "改变重要想法": {"primary": "study_library", "secondary": "roommate_park", "feel": ["clearer", "start_not_plan"], "hint": "老师/室友劝你先动起来"},
    "想颁布的环保法律": {"primary": "roommate_park", "secondary": "mall_market", "feel": ["protect_quiet", "patient_help"], "hint": "公园脏乱触点→少乱扔"},
    "包含动物的故事或书": {"primary": "study_library", "secondary": "mum_tidy_fruit", "feel": ["calmer"], "gap": True, "hint": "轻读物/童年图画书；弱覆盖"},
    "喜欢拜访但不想住的家": {"primary": "mum_tidy_fruit", "secondary": "roommate_park", "feel": ["calmer", "protect_quiet"], "hint": "爸妈家干净但离学校远"},
    "推荐旅行过的地方": {"primary": "roommate_park", "secondary": "yellow_bike", "feel": ["clearer", "protect_quiet"], "hint": "城市公园半日；远途弱则只荐本地"},
    "遇到的科技问题": {"primary": "tech_focus", "secondary": "scroll_phone", "feel": ["start_not_plan", "less_anxious"]},
    "长时间未收到回复": {"primary": "scroll_phone", "secondary": "study_library", "feel": ["less_anxious", "calmer"], "hint": "微信/作业群已读不回"},
    "擅长学习和说语言的人": {"primary": "study_library", "secondary": "roommate_park", "feel": ["start_not_plan", "patient_help"], "gap": True},
    "重要决定": {"primary": "study_library", "secondary": "roommate_park", "feel": ["small_rules", "clearer", "less_anxious"]},
    "当地新闻": {"primary": "subway_crowd", "secondary": "study_library", "feel": ["calmer"], "gap": True, "hint": "地铁屏/校园通知当本地新闻触点"},
    "名人广告": {"primary": "subway_crowd", "secondary": "scroll_phone", "feel": ["less_scroll", "clearer"]},
    "看过的现场比赛": {"primary": "subway_crowd", "secondary": "yellow_bike", "feel": ["clearer", "start_not_plan"], "gap": True, "hint": "大屏/转播当‘现场感’；真现场需另补"},
    "特殊场合下吃的食物": {"primary": "mall_market", "secondary": "mum_tidy_fruit", "feel": ["calmer", "patient_help"], "hint": "节庆/聚餐小吃"},
    "长期追求/目标": {"primary": "study_library", "secondary": "yellow_bike", "feel": ["start_not_plan", "small_rules", "clearer"]},
    "在团队中工作": {"primary": "study_library", "secondary": "roommate_park", "feel": ["patient_help", "less_anxious"], "hint": "小组作业/约伴散步也算协作"},
    "近期改变的计划": {"primary": "scroll_phone", "secondary": "roommate_park", "feel": ["less_scroll", "small_rules"]},
    "商业上很成功的人": {"primary": "mall_market", "secondary": "mum_tidy_fruit", "feel": ["patient_help", "start_not_plan"], "gap": True, "hint": "街市摊主/亲戚小生意；弱则改口吻"},
    "想从事医疗行业的人": {"primary": "study_library", "secondary": "mum_tidy_fruit", "feel": ["patient_help", "calmer"], "gap": True, "hint": "耐心助人的老师/同学志向；覆盖偏弱"},
    "想颁布的新法律": {"primary": "roommate_park", "secondary": "subway_crowd", "feel": ["protect_quiet", "patient_help"], "hint": "同环保：公园/车厢文明"},
    "喜欢在家/花园种菜的人": {"primary": "mum_tidy_fruit", "secondary": "roommate_park", "feel": ["calmer", "protect_quiet"], "gap": True, "hint": "爸妈阳台绿植；弱覆盖"},
    "发小": {"primary": "yellow_bike", "secondary": "mum_tidy_fruit", "feel": ["calmer", "patient_help"], "hint": "同街区长大、一起骑车"},
    "无聊的地方": {"primary": "study_library", "secondary": "scroll_phone", "feel": ["clearer", "less_scroll"], "hint": "图书馆闷坐 vs 公园"},
    "早起经历": {"primary": "yellow_bike", "secondary": "roommate_park", "feel": ["clearer", "start_not_plan"]},
    "有趣视频": {"primary": "scroll_phone", "secondary": "subway_crowd", "feel": ["clearer", "start_not_plan"]},
    "喜欢或不喜欢的高建筑": {"primary": "mall_market", "secondary": "study_library", "feel": ["calmer", "protect_quiet"], "hint": "商场塔楼/图书馆大楼"},
}


def _fix_secondary(sec: str | None) -> str | None:
    if not sec:
        return None
    if sec in ANCHORS:
        return sec
    # 允许写错成叙述；当地新闻那条修正
    if sec == "campus_notice_via_subway":
        return "subway_crowd"
    return sec


def validate() -> list[str]:
    errs: list[str] = []
    for title, row in QUESTION_ANCHORS.items():
        p = row.get("primary")
        if p not in ANCHORS:
            errs.append(f"{title}: bad primary {p}")
        s = _fix_secondary(row.get("secondary"))
        if row.get("secondary") and s not in ANCHORS and row.get("secondary") != "campus_notice_via_subway":
            errs.append(f"{title}: bad secondary {row.get('secondary')}")
        for fid in row.get("feel") or []:
            if fid not in {x["id"] for x in FEEL_ABILITY}:
                errs.append(f"{title}: bad feel {fid}")
    return errs


def coverage_report() -> str:
    from collections import Counter

    # patch soft secondary
    for title, row in QUESTION_ANCHORS.items():
        if row.get("secondary") == "campus_notice_via_subway":
            row["secondary"] = "subway_crowd"

    c = Counter(row["primary"] for row in QUESTION_ANCHORS.values())
    gaps = [t for t, r in QUESTION_ANCHORS.items() if r.get("gap")]
    lines = [
        f"anchors={len(ANCHORS)} questions={len(QUESTION_ANCHORS)} feel_ability={len(FEEL_ABILITY)}",
        "primary_load:",
    ]
    for k, n in c.most_common():
        lines.append(f"  {k}: {n}  ({ANCHORS[k]['name']})")
    lines.append(f"gap_marked={len(gaps)}")
    for t in gaps:
        lines.append(f"  - {t}: {QUESTION_ANCHORS[t].get('hint', '')}")
    return "\n".join(lines)


def main() -> int:
    for title, row in list(QUESTION_ANCHORS.items()):
        if row.get("secondary") == "campus_notice_via_subway":
            row["secondary"] = "subway_crowd"
    errs = validate()
    print(coverage_report())
    if errs:
        print("ERRORS:")
        for e in errs:
            print(" ", e)
        return 1
    print("ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
