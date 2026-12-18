# -*- coding: utf-8 -*-
"""Remount / rewrite P2 questions with weak material fit, then rebuild p2-data.js.

串题硬规则（控制在约 9 套核心素材 + 一素材多角度）：
- 优先复用核心套的多角度步骤撑满两分钟，禁止为单题再拆薄素材。
- 答题必须能展开该套里对应角度的钩子（不是只蹭名字）；角度要写进素材步骤里供背诵。
- 判据：中间段只能出现素材名、或一展开就完全跑题 → 挂载/角度设计有问题。
完整约定见 .cursor/skills/ielts-p2-material-mount/SKILL.md（改挂时同步更新踩坑表）。
"""
from __future__ import annotations

import pprint
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from p2_heat_questions import QUESTIONS  # noqa: E402
from p2_same_type_patches import PATCHES as SAME_TYPE_PATCHES  # noqa: E402

HEAT_PATH = ROOT / "scripts" / "p2_heat_questions.py"

# title -> patch fields
PATCHES: dict[str, dict] = {}
PATCHES.update(SAME_TYPE_PATCHES)
_BASE_PATCHES: dict[str, dict] = {
    "喜欢的城市自然之地": {
        "materialId": "yumeng",
        "openingEn": "The natural place in the city I enjoy most is the lakeside path on our university campus.",
        "openingZh": "我最喜欢的城市自然之地，是大学校园里的湖边小路。",
        "materialHint": "整段用地点素材 hupan：城里校园湖岸→宿舍近路发现→课后慢走看水→城里也能喘气。",
        "endingTip": "城里也能喘气，走完心里就静一点",
        "sampleEn": (
            "The natural place in the city I enjoy most is the lakeside path on our university campus. "
            "It is not a countryside resort but a small natural shoreline inside the urban campus—trees, benches, and quiet water between the teaching buildings and the dorms. "
            "I really noticed it after I moved into halls: it was the shortest calm route to class, only a few minutes from my door, and the noisy road outside disappears once you turn in. "
            "I still go about once or twice a week, usually after lectures or when city noise feels too sharp. "
            "What I do there is simple—I walk slowly along the lake without racing or filming, sometimes sit on a bench and watch ducks or the light on the water for about ten minutes. "
            "In plain words, I am not chasing a scenic trip; I just slow my steps until my shoulders drop. "
            "I like this place because it proves you can still meet real greenery and water inside the city, far more natural than a shopping-mall hall. "
            "Whenever I walk back to the dorm afterwards, my mind is quieter, which is why I keep returning to that path."
        ),
        "sampleZh": "校园湖边小路：城里岸线有树有椅；住宿舍后发现是最近最静的路；课后慢走、坐看水面；城里也能喘气，走完心里静一点。",
        "applyOutline": [
            {"label": "在哪", "line": "大学校园湖边小路（教学楼与宿舍之间）"},
            {"label": "怎么知道 / 多久去", "line": "住宿舍后抄近路发现；现在一周一两回"},
            {"label": "做什么", "line": "沿湖慢走、坐凳看水/鸭子，不跑步不拍照"},
            {"label": "感受", "line": "城里也能喘气，走完肩膀松、心里静"},
        ],
    },
    "受欢迎的人": {
        "materialId": "yumeng",
        "openingEn": "The most popular person I know is my friend Yumeng, who somehow gets along with everyone on campus.",
        "openingZh": "我认识的人里最受欢迎的是朋友雨萌，校园里跟谁都能聊得来。",
        "materialHint": "雨萌人缘好：耐心倾听、乐观助人；同学有事都找她，不是追星名人。",
        "endingTip": "真正受欢迎的人，靠可靠和善意，不是热搜",
        "sampleEn": (
            "The most popular person I know is my friend Yumeng, who somehow gets along with everyone on campus. "
            "We grew up in the same neighborhood and later studied at the same university, so I have watched her friendships grow for years. "
            "People like her because she listens first and rarely judges; when classmates feel stuck about exams or relationships, she is the one they message. "
            "She also remembers small details—who needs notes, who hates spicy food—and that makes groups warmer. "
            "At weekend gatherings she is not the loudest, yet people sit near her and leave happier. "
            "Teachers trust her with group tasks because she includes quieter students instead of only her close circle. "
            "I feel proud to know her: popularity here means reliability and kindness, not chasing fame. "
            "Watching Yumeng taught me that being welcomed is a daily habit of attention, not a performance."
        ),
        "sampleZh": "雨萌是我认识里最受欢迎的人：耐心倾听、记得小事、同学有事找她；受欢迎来自可靠与善意。",
        "applyOutline": [
            {"label": "是谁 / 怎么认识", "line": "朋友雨萌；同街区长大又同校"},
            {"label": "为何受欢迎", "line": "先听后说、记得细节、照顾安静同学"},
            {"label": "日常表现", "line": "聚会不喧哗却有人围坐；老师也放心把任务交给她"},
            {"label": "感受", "line": "真正受欢迎是靠可靠与善意"},
        ],
    },
    "做困难事情并成功的人": {
        "materialId": "linlin",
        "openingEn": "The person I know who did something difficult and succeeded is my cousin Linlin, who chose nursing after tough volunteer work.",
        "openingZh": "我认识的、做成难事的人是表妹琳琳：医院志愿后坚持走护理路。",
        "materialHint": "琳琳高中医院志愿→决心读护理；家人犹豫、功课压力大，她仍查专业并考上相关方向。",
        "endingTip": "难在坚持与说服家人，成功在真正走进护理专业",
        "sampleEn": (
            "The person I know who did something difficult and succeeded is my cousin Linlin, who chose nursing after tough volunteer work. "
            "We have known each other since childhood family gatherings, and she is a few years younger than me. "
            "The hard part was not a single exam: during high-school hospital volunteering she saw how exhausting night shifts could be, and her parents worried nursing was too hard. "
            "She still researched programmes, practised basic care skills, and calmly explained why she wanted a job close to patients. "
            "Success for her meant getting into a nursing-related course and starting ward placements with real responsibility. "
            "She stayed patient with elderly patients and never treated the work as a sudden whim. "
            "I admire her because she turned a difficult path into steady progress instead of giving up when relatives doubted her. "
            "Whenever I face a hard decision, I remember how Linlin prepared step by step until the result finally matched her plan."
        ),
        "sampleZh": "琳琳在医院志愿后坚持护理方向，说服家人、扛住辛苦并考上相关专业；难在坚持，成在落地。",
        "applyOutline": [
            {"label": "是谁 / 难事", "line": "表妹琳琳；选择辛苦的护理路并说服家人"},
            {"label": "如何克服", "line": "医院志愿、查专业、练基本功、耐心沟通"},
            {"label": "成功点", "line": "进入护理相关专业并开始病房实践"},
            {"label": "感受", "line": "敬佩把难事拆成一步步准备"},
        ],
    },
    "不喜欢的短途旅行": {
        "materialId": "robot",
        "openingEn": "The short trip I dislike is the weekly bus ride to a distant mall where I queue to fix robot-vacuum problems.",
        "openingZh": "我不喜欢却常坐的短途，是每周去远商场处理扫地机售后的那段巴士。",
        "materialHint": "扫地机零件/售后在远商场；堵车排队、无风景；对比真正想去的短途放松。",
        "endingTip": "又堵又琐碎，每次都提不起劲",
        "sampleEn": (
            "The short trip I dislike is the weekly bus ride to a distant mall where I queue to fix robot-vacuum problems. "
            "I take it often because the machine I bought for cat fur keeps needing parts, firmware help, or a return desk buried deep in that shopping center. "
            "The ride is only about forty minutes, but traffic jams, diesel smell, and loud phone calls drain me before I even arrive. "
            "Inside I walk identical corridors with no fresh air, holding a broken brush or cable, and wait under fluorescent lights. "
            "Last month I went twice for one accessory and lost half a weekend I could have spent resting. "
            "Friends joke that any ride counts as mini travel, yet this one gives receipts instead of scenery. "
            "I dislike it because it is short in distance but long in stress, and it never leaves me refreshed. "
            "I still go when the vacuum fails, but I am trying to solve more issues online so I can skip that bus."
        ),
        "sampleZh": "常去远商场处理扫地机售后的巴士最讨厌：堵车排队没风景，短途却很耗神。",
        "applyOutline": [
            {"label": "去哪 / 多频", "line": "每周坐公交去远商场办扫地机售后"},
            {"label": "做什么", "line": "堵车、拿零件、排队；商场走廊无新鲜空气"},
            {"label": "为何不喜欢", "line": "琐碎消耗，不像真正放松的短途"},
            {"label": "感受", "line": "能网购解决就尽量不去"},
        ],
    },
    "喜欢的公共建筑": {
        "materialId": "linlin",
        "openingEn": "The public building I enjoy visiting is the city history museum my cousin Linlin first took me to.",
        "openingZh": "我喜欢去的公共建筑，是表妹琳琳带我去的那座城市历史博物馆。",
        "materialHint": "市区历史博物馆：对公众开放、展厅安静；琳琳爱看时间线，我去歇脚也长知识。",
        "endingTip": "公共空间安静好逛，人人能进，所以我常愿意去",
        "sampleEn": (
            "The public building I enjoy visiting is the city history museum my cousin Linlin first took me to. "
            "It sits near the metro in the old town, with a wide stone entrance and tall glass windows that look calm rather than flashy. "
            "The building is open to the public: students, families, and elders share the same halls without buying a luxury ticket. "
            "Inside, quiet galleries show timelines, old maps, and small objects, and Linlin often sketches or explains stories she has read. "
            "I go once or twice a month after study, sometimes alone to think, sometimes with her for a short weekend visit. "
            "What I like is the function—learning and resting in one place—plus free benches and clear signs that make it easy for everyone. "
            "Unlike crowded malls, this public building feels orderly and respectful. "
            "Leaving there, I always feel clearer, which is why I keep returning."
        ),
        "sampleZh": "爱去市区历史博物馆：公众可进、展厅安静；琳琳爱讲历史，我去既能歇脚又能学一点。",
        "applyOutline": [
            {"label": "在哪 / 外观", "line": "老城地铁旁历史博物馆，石材入口+玻璃窗"},
            {"label": "功能", "line": "对公众开放，看展、休息、听讲解"},
            {"label": "为何喜欢", "line": "安静有序，人人可用，不像商场喧闹"},
            {"label": "感受", "line": "学完或逛完更清醒，所以常去"},
        ],
    },
    "喜欢或不喜欢的高建筑": {
        "materialId": "robot",
        "openingEn": "The tall building I dislike is the glass shopping mall where I keep going for robot-vacuum after-sales.",
        "openingZh": "我不喜欢的高建筑，是那座总去办扫地机售后的玻璃商场。",
        "materialHint": "远郊玻璃商场高楼：电梯挤、回声大；功能是购物售后，不是观景；解释为何不喜欢。",
        "endingTip": "又高又吵又累，我能不去就不去",
        "sampleEn": (
            "The tall building I dislike is the glass shopping mall where I keep going for robot-vacuum after-sales. "
            "It stands at the edge of the city and is used for retail, food courts, and customer-service desks rather than culture or study. "
            "From outside it looks modern—shiny glass and several floors—but inside the atriums echo with ads and rolling suitcases. "
            "Elevators are packed, air conditioning feels dry, and the service floor for electronics sits near the top, so every visit means a long vertical trip. "
            "I dislike it because height here only means more walking and waiting, not a better view. "
            "When my vacuum needs a cable or a reset, I have no choice but to go, yet I never feel impressed by the architecture. "
            "Compared with quiet public places, this tall building drains energy. "
            "That is why I would rather solve problems online than spend another afternoon inside it."
        ),
        "sampleZh": "不喜欢办扫地机售后的玻璃商场高楼：电梯挤、回声大，高度只带来奔波，不带来好视野。",
        "applyOutline": [
            {"label": "是什么 / 在哪", "line": "城边玻璃商场高楼，购物与售后"},
            {"label": "外观用途", "line": "多层中庭、电梯、顶层电子客服"},
            {"label": "为何不喜欢", "line": "又高又吵，高度=多走路多排队"},
            {"label": "感受", "line": "能网购解决就绝不爱去"},
        ],
    },
    "读起来开心的书": {
        "materialId": "bear",
        "openingEn": "The book that always makes me smile is a short teddy-bear picture story I reread when stress piles up.",
        "openingZh": "一读就开心的书，是那本短短的泰迪熊图画故事，压力大时会重读。",
        "materialHint": "主线是图画书情节与语言；小熊玩偶只作伴读背景，不抢书本身。",
        "endingTip": "几页温柔故事就能把心情托住",
        "sampleEn": (
            "The book that always makes me smile is a short teddy-bear picture story I reread when stress piles up. "
            "It follows a small brown bear who wanders through a quiet forest to cheer up a lonely child, with simple sentences and funny drawings on every page. "
            "I first read it on a rainy weekend, and later I kept it on my desk during exam weeks because ten minutes of reading felt lighter than scrolling my phone. "
            "What I enjoy is the gentle pace: no loud jokes, just soft dialogue and warm colours that make me breathe slower. "
            "Sometimes I read a chapter aloud with cousins and we laugh at the same clumsy adventure. "
            "A stuffed bear gift sits nearby, but the happiness really comes from the story itself, not only from the toy. "
            "It is not high literature, yet it reliably lifts my mood after long study days. "
            "That is why I still call it my happy book."
        ),
        "sampleZh": "开心书是泰迪熊短篇图画故事：句子温柔、画面好笑；重读能放松，玩偶只是伴读，不抢戏。",
        "applyOutline": [
            {"label": "什么书", "line": "短篇泰迪熊图画故事"},
            {"label": "讲什么", "line": "小熊安慰孤独孩子，文字简单画面暖"},
            {"label": "何时读", "line": "备考压力大或雨天周末翻几页"},
            {"label": "为何开心", "line": "节奏温柔，比刷手机更能把心情托住"},
        ],
    },
}
PATCHES = {**_BASE_PATCHES, **SAME_TYPE_PATCHES}


def write_heat(questions: list[dict]) -> None:
    header = '''# -*- coding: utf-8 -*-
"""Embedded P2 heat-list question definitions (56) — 2026年9-12月，按考场热度排序。"""

QUESTIONS = '''
    body = pprint.pformat(questions, width=100, sort_dicts=False)
    HEAT_PATH.write_text(header + body + "\n", encoding="utf-8")


def main() -> None:
    qs = [dict(q) for q in QUESTIONS]
    changed = []
    for q in qs:
        title = q["title"]
        if title not in PATCHES:
            continue
        patch = PATCHES[title]
        # drop dual-option leftovers so materialId is single source of truth
        for k in (
            "sampleEnById",
            "sampleZhById",
            "materialIds",
            "materialOptions",
            "materialHintById",
            "openingById",
        ):
            q.pop(k, None)
        q.update(patch)
        changed.append(f"{title}->{patch['materialId']}")
        words = len(patch["sampleEn"].split())
        if words < 120:
            raise SystemExit(f"{title} sample too short: {words}")

    write_heat(qs)
    print("patched:", ", ".join(changed))
    subprocess.check_call(
        [sys.executable, str(ROOT / "scripts" / "gen_p2_from_heat.py")], cwd=ROOT
    )
    print("rebuild done")


if __name__ == "__main__":
    main()
