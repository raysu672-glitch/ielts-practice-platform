# -*- coding: utf-8 -*-
"""Generate QUESTION_KIT_ALLOW entries for Tongzhuo-curated P1 questions."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CURATED = json.loads((ROOT / "_p1_curated_questions.json").read_text(encoding="utf-8"))

# Default 2 kits per topic (topic-level). Overrides below win.
TOPIC_DEFAULTS: dict[str, tuple[str, str]] = {
    "Street Markets": ("mall_street_market", "hometown_local_food"),
    "Opportunities": ("campus_opportunity_notice", "business_major_path"),
    "Name": ("name_nickname_school", "polite_thank_you"),
    "Rubbish and Recycling": ("recycle_bins_floor", "handwritten_notes_paper"),
    "Paper": ("handwritten_notes_paper", "recycle_bins_floor"),
    "Advertisements": ("subway_screen_ads", "phone_xiaohongshu_wechat"),
    "Tiredness": ("light_sports_walk", "nearby_park_walk"),
    "Politeness": ("polite_thank_you", "patient_teacher_help"),
    "Secondary school": ("study_library_classes", "patient_teacher_help"),
    "Shoes": ("campus_sneakers", "style_shoes_weekend"),
    "Fruit and vegetables": ("fruit_groceries", "mall_street_market"),
    "Travelling": ("subway_bus_commute", "family_car_passenger"),
    "Clothing": ("campus_tee_coat", "campus_sweatshirt"),
    "Singing": ("school_choir_songs", "singing_ktv_songs"),
    "Headphones": ("wireless_earbuds_music", "focus_wired_headphones"),
    "Jokes & Comedies": ("comedy_hang_out", "douyin_scroll_habit"),
    "Mirrors": ("hallway_mirror_routine", "dressing_mirror_home"),
    "Science": ("daily_tech_science", "school_science_lab"),
    "Outer space and stars": ("space_docs_night", "school_science_lab"),
    "Cars": ("family_car_passenger", "subway_bus_commute"),
    "Public gardens and parks": ("nearby_park_walk", "yellow_bike_gift"),
    "Feeling bored": ("nearby_park_walk", "douyin_scroll_habit"),
    "Shopping": ("mall_street_market", "phone_xiaohongshu_wechat"),
    "Watch": ("simple_watch_gift", "phone_time_check"),
    "Websites": ("study_websites_search", "phone_xiaohongshu_wechat"),
    "Tidiness": ("tidy_desk_habit", "parents_tidy_home"),
    "Music": ("wireless_earbuds_music", "singing_ktv_songs"),
    "Social media": ("phone_xiaohongshu_wechat", "douyin_scroll_habit"),
    "Teachers": ("patient_teacher_help", "study_library_classes"),
    "The city you live in": ("subway_bus_commute", "nearby_park_walk"),
    "Home & Accommodation": ("dorm_apartment_life", "parents_tidy_home"),
    "Hometown": ("hometown_local_food", "family_car_passenger"),
    "The area you live in": ("dorm_apartment_life", "subway_bus_commute"),
    "Work or studies": ("study_library_classes", "business_major_path"),
}


def norm(s: str) -> str:
    s = (s or "").lower().strip().rstrip("?")
    return re.sub(r"[^a-z0-9]+", "", s)


def pick(te: str, q: str) -> tuple[str, str]:
    ql = q.lower()
    d0, d1 = TOPIC_DEFAULTS[te]

    # —— hard overrides (anti 答非所问) ——
    if te == "Opportunities":
        if "as a child" in ql or "new activities" in ql:
            return ("yellow_bike_gift", "campus_opportunity_notice")
        if "should people try" in ql:
            return ("campus_opportunity_notice", "business_major_path")
        if "like taking" in ql:
            return ("campus_opportunity_notice", "business_major_path")
        if "often get" in ql:
            return ("campus_opportunity_notice", "phone_xiaohongshu_wechat")
    if te == "Name":
        # 当季是记名字，不是取名含义
        if "remember" in ql or "forget" in ql:
            return ("name_nickname_school", "polite_thank_you")
    if te == "Travelling":
        if "bicycle" in ql or "bike" in ql:
            return ("yellow_bike_gift", "light_sports_walk")
        if "window" in ql:
            return ("subway_bus_commute", "family_car_passenger")
        if "as a child" in ql or "journey with your family" in ql:
            return ("family_car_passenger", "hometown_local_food")
    if te == "Feeling bored":
        if "as a child" in ql or "school boring" in ql or "childhood" in ql:
            return ("yellow_bike_gift", "nearby_park_walk")
        if "stop yourself" in ql or "what do you do when you feel bored" in ql:
            return ("nearby_park_walk", "douyin_scroll_habit")
        if "childhood is boring or adulthood" in ql:
            return ("yellow_bike_gift", "douyin_scroll_habit")
    if te == "Tiredness":
        if "go out with your friends" in ql:
            return ("comedy_hang_out", "nearby_park_walk")
        if "what do you do when you feel tired" in ql:
            return ("light_sports_walk", "wireless_earbuds_music")
    if te == "Cars":
        if "as a kid" in ql or "as a child" in ql:
            return ("family_car_passenger", "hometown_local_food")
        if "driver or a passenger" in ql:
            return ("family_car_passenger", "subway_bus_commute")
        if "traffic" in ql:
            return ("subway_bus_commute", "family_car_passenger")
    if te == "Science":
        if "daily life" in ql or "affect" in ql:
            return ("daily_tech_science", "weather_search_tools")
        if "museum" in ql:
            return ("school_science_lab", "space_docs_night")
        if "tv" in ql or "program" in ql:
            return ("space_docs_night", "daily_tech_science")
    if te == "Secondary school":
        if "first day" in ql:
            return ("yellow_bike_gift", "study_library_classes")
        if "favourite subject" in ql or "favorite subject" in ql or "difficult" in ql:
            return ("study_library_classes", "patient_teacher_help")
    if te == "Paper":
        if "craft" in ql or "as a child" in ql:
            return ("handwritten_notes_paper", "fruit_groceries")  # weak 2nd — use recycle instead
            # fix below
    if te == "Paper":
        if "craft" in ql or "as a child" in ql:
            return ("handwritten_notes_paper", "recycle_bins_floor")
        if "letter" in ql:
            return ("handwritten_notes_paper", "phone_xiaohongshu_wechat")
    if te == "Advertisements":
        if "as a child" in ql or "child" in ql:
            return ("subway_screen_ads", "phone_xiaohongshu_wechat")
        if "bought" in ql:
            return ("phone_xiaohongshu_wechat", "subway_screen_ads")
    if te == "Public gardens and parks":
        if "as a child" in ql or "as a kid" in ql:
            return ("nearby_park_walk", "yellow_bike_gift")
        if "personal garden or public" in ql or "prefer to play" in ql:
            return ("nearby_park_walk", "parents_tidy_home")
    if te == "Work or studies":
        if "work or are you a student" in ql:
            return ("study_library_classes", "business_major_path")
        if "why did you choose" in ql:
            return ("business_major_path", "study_library_classes")
        if "after you finish" in ql or "next five years" in ql or "plans for your studies" in ql:
            return ("business_major_path", "campus_opportunity_notice")
        if "prefer to study in the mornings" in ql:
            return ("study_library_classes", "business_major_path")
    if te == "Home & Accommodation":
        if "house or an apartment" in ql or "house or a flat" in ql:
            return ("dorm_apartment_life", "parents_tidy_home")
        if "who do you live with" in ql or "live with anyone" in ql:
            return ("dorm_apartment_life", "parents_tidy_home")
        if "favourite room" in ql or "favorite room" in ql:
            return ("dorm_apartment_life", "tidy_desk_habit")
    if te == "Teachers":
        if "want to be a teacher" in ql:
            return ("patient_teacher_help", "study_library_classes")
        if "primary school" in ql:
            return ("patient_teacher_help", "polite_thank_you")
    if te == "Shoes":
        if "online" in ql:
            return ("campus_sneakers", "phone_xiaohongshu_wechat")
        if "fashionable" in ql or "comfortable" in ql:
            return ("campus_sneakers", "style_shoes_weekend")
    if te == "Clothing":
        if "mirror" in ql or "choosing clothes" in ql or "spend a lot of time" in ql:
            return ("hallway_mirror_routine", "campus_tee_coat")
        if "t-shirt" in ql or "tshirt" in ql:
            return ("campus_tee_coat", "campus_sweatshirt")
        if "weekdays and weekends" in ql:
            return ("campus_tee_coat", "campus_sweatshirt")
    if te == "Mirrors":
        return ("hallway_mirror_routine", "dressing_mirror_home")
    if te == "Singing":
        if "as a child" in ql or "at school" in ql:
            return ("school_choir_songs", "singing_ktv_songs")
        if "in the car" in ql:
            return ("singing_ktv_songs", "family_car_passenger")
    if te == "Social media":
        if "posted" in ql:
            return ("phone_xiaohongshu_wechat", "douyin_scroll_habit")
        if "too much time" in ql:
            return ("douyin_scroll_habit", "phone_xiaohongshu_wechat")
    if te == "The city you live in":
        if "like this city" in ql:
            return ("nearby_park_walk", "subway_bus_commute")
        if "changes" in ql:
            return ("subway_bus_commute", "subway_screen_ads")
    if te == "Hometown":
        if "dislike" in ql:
            return ("hometown_local_food", "subway_bus_commute")
        if "go back" in ql or "relatives" in ql:
            return ("family_car_passenger", "hometown_local_food")
    if te == "The area you live in":
        if "neighbours" in ql or "neighbors" in ql:
            return ("dorm_apartment_life", "polite_thank_you")
        if "changes" in ql:
            return ("subway_bus_commute", "nearby_park_walk")
        if "facilities" in ql or "like about living" in ql:
            return ("nearby_park_walk", "subway_bus_commute")
    if te == "Shopping":
        if "online" in ql or "returned" in ql:
            return ("phone_xiaohongshu_wechat", "mall_street_market")
        if "compare prices" in ql or "expensive" in ql:
            return ("mall_street_market", "phone_xiaohongshu_wechat")
    if te == "Fruit and vegetables":
        if "as a child" in ql or "disliked" in ql:
            return ("fruit_groceries", "canteen_and_takeaways")
        if "grow" in ql:
            return ("fruit_groceries", "nearby_park_walk")
    if te == "Politeness":
        if "as a child" in ql:
            return ("polite_thank_you", "patient_teacher_help")
        if "important" in ql or "occasions" in ql:
            return ("polite_thank_you", "patient_teacher_help")
    if te == "Music":
        if "sad or happy" in ql or "excited" in ql:
            return ("wireless_earbuds_music", "singing_ktv_songs")
        if "classes" in ql:
            return ("school_choir_songs", "wireless_earbuds_music")
    if te == "Outer space and stars":
        if "science-fiction" in ql or "films" in ql or "movies" in ql:
            return ("space_docs_night", "douyin_scroll_habit")
        if "go into outer space" in ql:
            return ("space_docs_night", "school_science_lab")
    if te == "Jokes & Comedies":
        if "live show" in ql:
            return ("comedy_hang_out", "singing_ktv_songs")
        if "popular" in ql:
            return ("comedy_hang_out", "douyin_scroll_habit")
    if te == "Tidiness":
        if "as a child" in ql:
            return ("parents_tidy_home", "tidy_desk_habit")
        if "necessary" in ql or "don't care" in ql or "overly" in ql:
            return ("tidy_desk_habit", "parents_tidy_home")
    if te == "Websites":
        if "books" in ql:
            return ("study_websites_search", "handwritten_notes_paper")
        if "own website" in ql:
            return ("study_websites_search", "phone_xiaohongshu_wechat")
    if te == "Headphones":
        if "should people not" in ql:
            return ("focus_wired_headphones", "wireless_earbuds_music")
        if "useful" in ql or "popular" in ql:
            return ("wireless_earbuds_music", "focus_wired_headphones")
    if te == "Street Markets":
        if "mall or" in ql or "prefer shopping" in ql:
            return ("mall_street_market", "hometown_local_food")
    if te == "Rubbish and Recycling":
        if "as a kid" in ql or "child" in ql:
            return ("recycle_bins_floor", "handwritten_notes_paper")
        if "street" in ql:
            return ("recycle_bins_floor", "nearby_park_walk")

    return (d0, d1)


def main() -> None:
    lines = [
        "    # ===== AUTO: Tongzhuo 2026.9-12 curated QUESTION_KIT_ALLOW =====",
        "    # Generated by scripts/_write_tongzhuo_kit_allow.py — 题级优先，禁答非所问",
    ]
    mapping = {}
    for te, meta in CURATED.items():
        for q in meta["qs"]:
            a, b = pick(te, q)
            mapping[norm(q)] = (q, te, a, b)
            q_esc = q.replace("\\", "\\\\").replace('"', '\\"')
            lines.append(f'    _norm_q("{q_esc}"): (')
            lines.append(f'        "{a}",')
            lines.append(f'        "{b}",')
            lines.append("    ),")
    out = ROOT / "_p1_kit_allow_tongzhuo_snippet.py"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    (ROOT / "_p1_kit_allow_map.json").write_text(
        json.dumps({k: {"q": v[0], "topic": v[1], "kits": [v[2], v[3]]} for k, v in mapping.items()}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"wrote {out} entries={len(mapping)}")


if __name__ == "__main__":
    main()
