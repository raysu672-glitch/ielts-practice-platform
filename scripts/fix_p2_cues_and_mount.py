# -*- coding: utf-8 -*-
"""Fix 2026.9-12 cuePoints, then mount gender-neutral short cores → cueSteps."""
from __future__ import annotations

import importlib.util
import json
import pprint
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

HEAT = ROOT / "scripts" / "p2_heat_questions.py"
P2 = ROOT / "sources" / "kouyulianxi" / "p2-data.js"
CUE_MAT = ROOT / "scripts" / "p2_cue_materials.py"

EXPLAIN = {
    "explain": {
        "id": "explain",
        "slogan": "说白了 → 比如",
        "q1": "说白了？",
        "q2": "比如？",
    }
}

# --- Correct cue cards for questions that inherited wrong cues ---
CUE_FIXES: dict[str, list[str]] = {
    "不会用的科技产品": [
        "What the technology is",
        "When and where you need to use it",
        "What difficulties you have",
        "And explain how you feel about it",
    ],
    "有创造力的朋友": [
        "Who he/she is",
        "How/when you knew him/her",
        "What creative things he/she does",
        "And explain why you think he/she is creative",
    ],
    "帮助他人": [
        "Who you helped",
        "What help you gave",
        "How he/she reacted",
        "And explain how you felt about helping",
    ],
    "有健康习惯和作息的人": [
        "Who he/she is",
        "What healthy habits he/she has",
        "How he/she keeps the routine",
        "And explain how you feel about this person",
    ],
    "印象深刻的聚会": [
        "When it happened",
        "Who you were with",
        "What happened at the party",
        "And explain why it impressed you",
    ],
    "喜欢的公共建筑": [
        "Where it is",
        "What it looks like",
        "What function it has",
        "And explain why you enjoy visiting it",
    ],
    "受欢迎的人": [
        "Who he/she is",
        "How you know about him/her",
        "Why he/she is popular",
        "And explain how you feel about this person",
    ],
    "不喜欢的短途旅行": [
        "Where you go",
        "How often you take this trip",
        "What you do on the way / there",
        "And explain why you do not like it",
    ],
    "表现出色的运动员": [
        "Who he/she is",
        "What sport he/she plays",
        "What outstanding performance you remember",
        "And explain why you admire him/her",
    ],
    "不喜欢的电影": [
        "When and where you watched it",
        "Who you watched it with",
        "What it was about",
        "And explain why you did not enjoy it",
    ],
    "教你技能的人": [
        "Who he/she is",
        "What skill he/she taught you",
        "How he/she taught you",
        "And explain how this skill helps you",
    ],
    "学习并喜欢历史的人": [
        "Who he/she is",
        "How you knew him/her",
        "How he/she studies history",
        "And explain why he/she loves history",
    ],
    "拥挤地方": [
        "Where it was",
        "When you went there",
        "Why it was crowded",
        "And explain how you felt there",
    ],
    "浪费时间的活动": [
        "What the activity is",
        "How often you do it",
        "Why you still do it",
        "And explain why you think it wastes time",
    ],
    "读起来开心的书": [
        "What the book is",
        "What it is about",
        "When you usually read it",
        "And explain why you enjoy reading it",
    ],
    "听不感兴趣的话": [
        "When and where it happened",
        "Who was talking",
        "What the topic was",
        "And explain why you kept listening",
    ],
    "好的购物服务": [
        "Where the shop is / what it sells",
        "When you went there",
        "What good service you received",
        "And explain how you felt about it",
    ],
    "喜欢拍照的人": [
        "Who he/she is",
        "How/when you knew him/her",
        "What photos he/she likes to take",
        "And explain why he/she loves taking photos",
    ],
    "喜欢的城市自然之地": [
        "Where it is",
        "How often you go there",
        "What you do there",
        "And explain why you enjoy this place",
    ],
    "尊敬的年长的人": [
        "Who he/she is",
        "How you know him/her",
        "What he/she does that you admire",
        "And explain why you admire him/her",
    ],
    "和朋友度过的美好夜晚": [
        "When it happened",
        "Who you were with",
        "What you did that evening",
        "And explain why you enjoyed it",
    ],
    "有条理的人": [
        "Who he/she is",
        "How you knew him/her",
        "How he/she stays organised",
        "And explain how you feel about this person",
    ],
    "攒钱买特别东西": [
        "What you bought",
        "How you saved money",
        "How long it took",
        "And explain why it was special",
    ],
    "小时候学习的技能": [
        "What the skill is",
        "Who taught you",
        "How you practised it",
        "And explain how this skill still helps you",
    ],
    "看过的名人采访": [
        "Who the famous person is",
        "When and where you watched the interview",
        "What he/she talked about",
        "And explain how you felt about it",
    ],
    "嘈杂地": [
        "Where it was",
        "When you went there",
        "Why it was noisy",
        "And explain how you felt about the noise",
    ],
    "擅长做手工的人": [
        "Who he/she is",
        "How/when you knew him/her",
        "What things he/she makes by hand",
        "And explain why you think he/she is good at it",
    ],
    "快乐人士": [
        "Who he/she is",
        "How you know him/her",
        "What makes him/her seem happy",
        "And explain how you feel about this person",
    ],
    "对结果开心的重要决定": [
        "What the decision was",
        "How you made the decision",
        "What the result was",
        "And explain why you are happy with it",
    ],
    "做困难事情并成功的人": [
        "Who he/she is",
        "What difficult thing he/she did",
        "How he/she succeeded",
        "And explain how you feel about him/her",
    ],
}


def load_questions() -> list[dict]:
    spec = importlib.util.spec_from_file_location("p2h", HEAT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return [dict(q) for q in mod.QUESTIONS]


def h(hook: str, s1: str, s2: str) -> dict:
    return {"hook": hook, "pattern": "explain", "s1": s1, "s2": s2}


def step(cue: str, label: str, outlines: list[str], hooks: list[dict], zh: str, en: str) -> dict:
    return {
        "cue": cue,
        "label": label,
        "zhOutline": outlines,
        "hooks": hooks,
        "zh": zh,
        "en": en,
        "expandPatterns": EXPLAIN,
    }


def compose(cue: str, label: str, hook: str, s1: str, s2: str, en_hook: str, en_s1: str, en_s2: str) -> dict:
    zh = f"{hook}。说白了，{s1}，比如{s2}。"
    en = (
        f"{en_hook} In plain words, {en_s1}—for example, {en_s2}."
    )
    return step(cue, label, [hook], [h(hook, s1, s2)], zh, en)


# Short cores: gender-neutral first person; named third parties OK
CORES: dict[str, dict] = {
    "A1": dict(zh_h="我想说的改变很简单：我开始固定打羽毛球", zh1="不是突然成为运动员", zh2="就是把运动写进周计划",
               en_h="The simple change is that I started playing badminton on a fixed schedule", en1="I did not suddenly become an athlete", en2="I just put sport into my weekly plan"),
    "A2": dict(zh_h="那阵子申请和英语挤在一起，人又累又难集中", zh1="事情堆在一起", zh2="有时坐在桌前脑子转不动",
               en_h="Around that time applications and English study piled up, so I was tired and could not focus", en1="everything came together", en2="sometimes I sat at my desk and my mind would not work"),
    "A3": dict(zh_h="我约好固定场地，逼自己到场，也常和不太熟的人一组", zh1="不想去的日子也去", zh2="周末慢慢认识爱运动的朋友",
               en_h="I booked a regular court, forced myself to show up, and often teamed up with people I barely knew", en1="I went even on low days", en2="on weekends I slowly made friends who like sport"),
    "A4": dict(zh_h="打的时候我只管眼前的球，压力会先放一边", zh1="耳朵里差不多只有球拍和风声", zh2="打完再学脑子会清一点",
               en_h="When I play I only watch the shuttle, so pressure is put aside for a while", en1="I mostly hear the racket and the wind", en2="afterwards my head feels clearer for study"),
    "A5": dict(zh_h="我常说的是室友：一开始很害羞，不太敢主动约人", zh1="备考时状态也不好", zh2="后来一起打球才慢慢开朗",
               en_h="I often talk about my roommate, who used to be shy and slow to make plans", en1="exam weeks made things worse", en2="playing together helped that person open up"),
    "A6": dict(zh_h="相对的，闷在图书馆或书桌前特别无聊", zh1="空气闷、人也闷", zh2="一对比球场就清醒多了",
               en_h="By contrast, sitting in the library or at a desk feels really boring", en1="the air and the mood both feel heavy", en2="the court feels clearer by comparison"),
    "A7": dict(zh_h="多半是考试季或周末的固定场次", zh1="一周大概两次", zh2="忙也尽量留一小时",
               en_h="It is usually during exam weeks or a fixed weekend slot", en1="about twice a week", en2="even busy days I try for one hour"),
    "A8": dict(zh_h="我还会把刷体育短视频当成浪费时间的习惯", zh1="明明该去打球却躺着刷", zh2="越刷越累，也没真出汗",
               en_h="I also treat doom-scrolling sports clips as a waste of time", en1="I should go play but stay in bed scrolling", en2="I get more tired and never really sweat"),
    "A9": dict(zh_h="有次球友家长讲很枯燥的发动机知识，我仍耐心听完", zh1="话题我不感兴趣", zh2="但出于礼貌一直听着",
               en_h="Once a badminton partner's parent gave a dry talk on car engines, and I still listened", en1="the topic did not interest me", en2="I stayed polite and kept listening"),
    "A10": dict(zh_h="小时候父亲在楼下教我投篮，这算我最早的运动技能", zh1="每晚练到路灯亮", zh2="后来压力大时还会下去投几球",
                en_h="As a child my father taught me to shoot a basketball downstairs—that was my first sport skill", en1="we practised until the streetlights came on", en2="later under stress I still go down for a few shots"),
    "B1": dict(zh_h="我想说的人是雨萌，我们同街区长大、同校读书", zh1="算发小", zh2="到现在还常一起散步聊天",
               en_h="The person is Yumeng—we grew up in the same neighbourhood and went to the same school", en1="we are childhood friends", en2="we still walk and talk often"),
    "B2": dict(zh_h="学英语她靠听、跟读、敢开口", zh1="不死背单词了事", zh2="校园散步时就逼我把想法说完整",
               en_h="For English she listens, shadows, and dares to speak", en1="not only memorising word lists", en2="on campus walks she makes me finish my ideas aloud"),
    "B3": dict(zh_h="大三时她劝我先想清楚一生想做什么，再决定读硕", zh1="我原想赶紧工作", zh2="谈话后方向才稳下来",
               en_h="In year three she told me to think about the life I want before rushing into work, so I chose a master's path", en1="I originally wanted a quick job", en2="after that talk my direction felt steadier"),
    "B4": dict(zh_h="她会认真听完，再帮我把步骤拆到周计划上", zh1="不是空鼓励", zh2="日历上能看到具体块",
               en_h="She listens fully, then helps me break steps into a weekly plan", en1="not empty cheerleading", en2="you can see real blocks on the calendar"),
    "B5": dict(zh_h="我觉得她可靠，也更敢把自己的想法说出来", zh1="跟她聊完不那么慌", zh2="作息也被她带着稳一点",
               en_h="I find her reliable, and I become braver about saying what I think", en1="talks with her lower the panic", en2="my sleep routine also gets steadier around her"),
    "B6": dict(zh_h="她认真考虑过护理这类助人方向，因为天生爱倾听", zh1="不是跟风选专业", zh2="是想把耐心用在照顾人上",
               en_h="She seriously considered a caring path like nursing, because she naturally listens well", en1="not a trendy choice", en2="she wants to use patience to look after people"),
    "B7": dict(zh_h="关键谈话多在大三晚上或周末校园散步时", zh1="月光下或饭后", zh2="一圈走完想法就清楚很多",
               en_h="Key talks often happen on year-three evenings or weekend campus walks", en1="after dinner or under soft lights", en2="one loop makes ideas much clearer"),
    "B8": dict(zh_h="她的健康习惯很朴素：少熬夜、晚饭后散步、睡前固定时段学习", zh1="不靠猛补剂", zh2="温水、短走、按时睡这几件小事天天做",
               en_h="Her healthy habits are simple: fewer late nights, a walk after dinner, and a fixed study slot before bed", en1="no fancy supplements", en2="warm water, short walks, and on-time sleep every day"),
    "B9": dict(zh_h="她把作息写进日历，忙也不轻易挪，像工程师盯进度一样", zh1="散步和学习都有固定块", zh2="申请季再乱也尽量十一点前睡",
               en_h="She puts the routine on her calendar and rarely moves it, like an engineer watching progress", en1="walks and study have fixed blocks", en2="even in application season she tries to sleep before eleven"),
    "C1": dict(zh_h="地方是长白山天池一带，偏远但自然很干净", zh1="要爬很长的阶梯", zh2="湖面清得像玉",
               en_h="The place is around Tianchi on Changbai Mountain—remote but clean nature", en1="you climb a very long staircase", en2="the lake looks like jade"),
    "C2": dict(zh_h="我支持保护区那类规矩：禁乱扔、禁私搭，也赞成合理限流", zh1="入口和步道反复能看到提示", zh2="后来的游客才还能看见干净湖面",
               en_h="I support reserve rules: no littering, no illegal building, and sensible visitor limits", en1="signs repeat at the entrance and on the trail", en2="later visitors can still see a clean lake"),
    "C3": dict(zh_h="到了就爬阶梯、在观景亭歇脚，再看湖", zh1="腿会抖", zh2="登顶那一下特别值",
               en_h="There I climb the stairs, rest in the viewing pavilion, then look at the lake", en1="my legs shake", en2="the top view feels worth every step"),
    "C4": dict(zh_h="那种安静和干净让我安心，也更想护住自然", zh1="和城市吵闹完全相反", zh2="回来后学习都专注一点",
               en_h="That quiet cleanliness calms me and makes me want to protect nature", en1="it is the opposite of city noise", en2="I focus better on study afterwards"),
    "C5": dict(zh_h="观景亭是木质公共建筑，样子朴素，给人歇脚眺望用", zh1="开窗能看山", zh2="学生和游客坐同一排椅子",
               en_h="The pavilion is a simple wooden public building for resting and looking out", en1="open windows face the mountains", en2="students and visitors share the same benches"),
    "C6": dict(zh_h="叔叔年纪更大，阳台坚持种菜，也仍爱稳步登山", zh1="浇水、修剪很有规律", zh2="从天池回来后更把种植当日常",
               en_h="My uncle is older; he grows vegetables on the balcony and still hikes at a steady pace", en1="watering and pruning follow a routine", en2="after Tianchi he treats planting as daily habit"),
    "C7": dict(zh_h="我不喜欢却常坐的短途，是去偏远商场退货的巴士路", zh1="堵车、气味、排队", zh2="完全没有风景",
               en_h="The short trip I dislike but often take is the bus to a distant mall for returns", en1="traffic, smells, and queues", en2="there is no scenery at all"),
    "C8": dict(zh_h="天池大概一年难得去一次；城里湿地公园则周末更常去", zh1="远的当大事", zh2="近的用来平常放空",
               en_h="Tianchi is maybe once a year; the city wetland park is more for weekends", en1="the far trip is a big event", en2="the near park is for ordinary reset"),
    "D1": dict(zh_h="我想说的是一本泰迪熊图画书，和一只软软的小熊礼物成套", zh1="熊不大，有红丝带", zh2="故事也简单温暖",
               en_h="I mean a teddy-bear picture book that came with a soft bear gift", en1="the bear is small with a red ribbon", en2="the story is simple and warm"),
    "D2": dict(zh_h="压力大时我会翻几页，或去店里被店员耐心带着挑礼物", zh1="不催单", zh2="还会讲清洗和寓意",
               en_h="When stressed I read a few pages, or in the shop staff patiently help me choose a gift", en1="no rushing", en2="they explain cleaning and the meaning"),
    "D3": dict(zh_h="读完或抱着会觉得心里稳一点", zh1="像有人轻轻说没事", zh2="考季特别用得上",
               en_h="After reading or holding it I feel steadier", en1="as if someone quietly says it is okay", en2="exam weeks need that most"),
    "D4": dict(zh_h="生日或节日送礼时，这套东西特别合适", zh1="有时桌上还会有一口简单蛋糕", zh2="气氛是庆祝不是炫耀",
               en_h="For birthdays or festivals this set fits well as a gift", en1="sometimes there is also a simple cake on the table", en2="the mood is celebration, not showing off"),
    "D5": dict(zh_h="多半在考季晚上或朋友生日那周拿出来", zh1="不是天天读", zh2="需要安慰时才翻",
               en_h="I usually take it out on exam-season nights or in a friend's birthday week", en1="not every day", en2="only when I need comfort"),
    "E1": dict(zh_h="人物是乒乓球运动员孙颖莎", zh1="国内知名度很高", zh2="同学聊天也常提到",
               en_h="The person is table tennis player Sun Yingsha", en1="she is widely known", en2="classmates mention her often"),
    "E2": dict(zh_h="我记得她巴黎奥运混双夺金，也看过运动饮料广告和赛后采访", zh1="重压下仍稳", zh2="采访里会谈训练和休息",
               en_h="I remember her Olympic mixed-doubles gold, sports-drink ads, and post-match interviews", en1="steady under pressure", en2="interviews talk about training and rest"),
    "E3": dict(zh_h="地铁屏、短视频、体育酒吧大屏、甚至见面会都能看到相关画面", zh1="通勤抬头就有", zh2="决赛夜酒吧人挤人",
               en_h="You see related clips on subway screens, short videos, sports-bar screens, even fan meets", en1="commutes show her face", en2="finals night bars get packed"),
    "E4": dict(zh_h="我觉得她亲切又专业，看完更想认真做事", zh1="不是只会摆拍", zh2="抗压方式对我备考有启发",
               en_h="I find her approachable and professional, and I feel more focused afterwards", en1="not only posing", en2="her way under pressure helps my exam mindset"),
    "E5": dict(zh_h="高峰是奥运期间和本地表演赛前后", zh1="新闻刷屏", zh2="群聊贴纸也跟着热闹",
               en_h="Peaks are around the Olympics and local exhibition matches", en1="news floods feeds", en2="chat stickers get busy too"),
    "F1": dict(zh_h="我想说的是姨妈，她开着一家不大的精品礼品店", zh1="亲戚里最早做小生意的", zh2="假期我常去店里帮忙",
               en_h="I mean my aunt, who runs a small gift boutique", en1="one of the first small businesses in the family", en2="I often help in holidays"),
    "F2": dict(zh_h="店里主打安慰型小礼物，考试季软熊特别好卖", zh1="不是只卖贵", zh2="先问场合和预算再推荐",
               en_h="The shop focuses on comforting little gifts; soft bears sell well in exam season", en1="not only expensive items", en2="staff ask about occasion and budget first"),
    "F3": dict(zh_h="我帮忙拆货、摆货，才懂日常有多细", zh1="标签、丝带都要对齐", zh2="客人走后还要补货",
               en_h="Helping unpack and display stock showed me how careful the daily work is", en1="labels and ribbons must line up", en2="shelves are refilled after customers leave"),
    "F4": dict(zh_h="我觉得小店也算成功：靠耐心和回头客", zh1="不是靠吵促销", zh2="客人信任她的品味",
               en_h="I think the small shop counts as success: patience and regulars", en1="not loud discounts", en2="customers trust her taste"),
    "F5": dict(zh_h="节日店庆或家里过节时，桌上常有一道简单应景小吃", zh1="不是大餐", zh2="大家边吃边聊再去挑礼物",
               en_h="At festival shop days or family holidays there is often a simple seasonal snack on the table", en1="not a huge feast", en2="people eat, chat, then choose gifts"),
    "F6": dict(zh_h="我印象深的是假期帮忙和考试季客流最高的几周", zh1="周末更忙", zh2="平时进货日相对安静",
               en_h="I remember holiday helping weeks and the busiest exam-season weekends", en1="weekends are busier", en2="stock days are quieter"),
    "G1": dict(zh_h="我想说的是家里的扫地机器人", zh1="不是手机", zh2="为了两只猫的毛才买的",
               en_h="I mean our robot vacuum—not a phone", en1="bought for cat fur", en2="two cats leave hair everywhere"),
    "G2": dict(zh_h="基本清扫我会，建图、禁区、固件更新就容易懵", zh1="猫一坐上去更乱", zh2="说明书还得反复翻",
               en_h="Basic clean is fine, but mapping, no-go zones, and updates confuse me", en1="cats sitting on it make it worse", en2="I keep reopening the manual"),
    "G3": dict(zh_h="我一边搜教程一边试，也曾攒几个月钱才升级机器", zh1="少喝奶茶挪预算", zh2="设好禁区后才真省时间",
               en_h="I learn from tutorials as I go, and I once saved for months to upgrade the machine", en1="skipping milk tea for the budget", en2="after no-go zones it finally saves time"),
    "G4": dict(zh_h="学会一点就觉得值得，虽然过程挺费劲", zh1="打扫压力小了", zh2="还能把时间还给学习",
               en_h="Each small success feels worth it, even if learning is tiring", en1="cleaning stress drops", en2="time goes back to study"),
    "G5": dict(zh_h="问题多半出在家里备考那阵，猫毛和截止日期叠在一起", zh1="晚上想一键清扫", zh2="结果卡在建图界面",
               en_h="Trouble often hit at home during exam prep, when fur and deadlines overlapped", en1="I wanted one-tap cleaning at night", en2="then I got stuck on the mapping screen"),
    "H1": dict(zh_h="正片我想说《夏洛特烦恼》；也看过一部吵闹的仿作", zh1="原作有时间旅行和真心", zh2="仿作只有叫声没有内核",
               en_h="For a film I mean Xialuotefannao; I also saw a noisy copycat", en1="the original has time travel and real feeling", en2="the copy has shouting without a heart"),
    "H2": dict(zh_h="喜欢原作是因为笑完还记得爱最珍贵；不喜欢仿作是因为它假热闹", zh1="原作看完轻松", zh2="仿作让我对着手表",
               en_h="I like the original because after laughing I still remember love matters most; I dislike the copy for fake noise", en1="the original leaves me light", en2="the copy makes me check the time"),
    "H3": dict(zh_h="表妹琳琳从小一起聚会，动手特别强", zh1="比我小几岁", zh2="周末常看见她在做小创作",
               en_h="Cousin Linlin has been at family gatherings since childhood and is strong with her hands", en1="a few years younger", en2="weekends she is often making small projects"),
    "H4": dict(zh_h="她做贴纸徽章、手绘标签，也爱拍照、读历史做时间线", zh1="给礼物画卡片", zh2="旅行时把山水慢慢拍清楚",
               en_h="She makes sticker badges and hand-drawn labels, and also loves photos and history timelines", en1="she paints cards for gifts", en2="on trips she takes time to frame mountains and lakes"),
    "H5": dict(zh_h="我觉得她的创造力很温暖，不是为了表演", zh1="东西能用也能让人开心", zh2="耐心本身就让人佩服",
               en_h="I find her creativity warm, not for show", en1="things are useful and cheering", en2="her patience itself earns respect"),
    "H6": dict(zh_h="多在春节、周末创作，或某次观影、出行之后分享", zh1="不是天天炫技", zh2="有场合才拿出来",
               en_h="Mostly at Spring Festival, weekends, or after a film or trip when she shares work", en1="not daily showing off", en2="she brings it out when there is an occasion"),
}

# title -> list of core ids aligned to cue order (after CUE_FIXES / existing cues)
MOUNTS: dict[str, list[str]] = {
    "不会用的科技产品": ["G1", "G5", "G2", "G4"],
    "有创造力的朋友": ["H3", "H6", "H4", "H5"],
    "帮助他人": ["A5", "A3", "A5", "A4"],  # lines overridden below
    "有健康习惯和作息的人": ["B1", "B8", "B9", "B5"],
    "印象深刻的聚会": ["A7", "A5", "A1", "A4"],
    "喜欢的公共建筑": ["C1", "C5", "C5", "C4"],
    "受欢迎的人": ["E1", "E3", "E2", "E4"],
    "不喜欢的短途旅行": ["C7", "C7", "C7", "C7"],
    "表现出色的运动员": ["E1", "E2", "E2", "E4"],
    "不喜欢的电影": ["H6", "H3", "H1", "H2"],
    "教你技能的人": ["B1", "B2", "B2", "B5"],
    "学习并喜欢历史的人": ["H3", "H6", "H4", "H5"],
    "拥挤地方": ["E3", "E5", "E2", "E4"],
    "浪费时间的活动": ["A8", "A7", "A8", "A4"],
    "读起来开心的书": ["D1", "D1", "D5", "D3"],
    "听不感兴趣的话": ["A7", "A5", "A9", "A9"],
    "好的购物服务": ["D1", "D5", "D2", "D3"],
    "喜欢拍照的人": ["H3", "H6", "H4", "H5"],
    "喜欢的城市自然之地": ["C1", "C8", "C3", "C4"],
    "尊敬的年长的人": ["C6", "C6", "C6", "C4"],
    "和朋友度过的美好夜晚": ["B7", "B1", "B4", "B5"],
    "有条理的人": ["B1", "B1", "B9", "B5"],
    "攒钱买特别东西": ["G1", "G3", "G3", "G4"],
    "小时候学习的技能": ["A10", "A10", "A10", "A4"],
    "看过的名人采访": ["E1", "E5", "E2", "E4"],
    "嘈杂地": ["E3", "E5", "E3", "E4"],
    "擅长做手工的人": ["H3", "H6", "H4", "H5"],
    "快乐人士": ["B1", "B1", "B5", "B5"],
    "对结果开心的重要决定": ["B3", "B4", "B3", "B5"],
    "做困难事情并成功的人": ["E1", "E2", "E2", "E4"],
    "近期改变": ["A1", "A2", "A3", "A4"],
    "改变重要想法": ["B7", "B3", "B3", "B5"],
    "想颁布的环保法律": ["C2", "C1", "C2", "C4"],
    "包含动物的故事或书": ["D1", "D1", "D5", "D3"],
    "喜欢拜访但不想住的家": ["C1", "C5", "C3", "C4"],
    "推荐旅行过的地方": ["C1", "C1", "C3", "C4"],
    "遇到的科技问题": ["G2", "G5", "G2", "G3"],
    "长时间未收到回复": ["B1", "B3", "B4", "B5"],
    "擅长学习和说语言的人": ["B1", "B2", "B2", "B5"],  # languages line override
    "重要决定": ["B3", "B4", "B3", "B5"],
    "当地新闻": ["E1", "E5", "E2", "E4"],
    "名人广告": ["E1", "E3", "E2", "E4"],
    "特殊场合下吃的食物": ["F5", "F5", "F5", "F5"],
    "长期追求/目标": ["B3", "B3", "B4", "B5"],
    "在团队中工作": ["A7", "A5", "A3", "A4"],
    "近期改变的计划": ["B7", "B3", "B4", "B5"],
    "商业上很成功的人": ["F1", "F1", "F2", "F2", "F4"],
    "想从事医疗行业的人": ["B1", "B7", "B6", "B6"],
    "想颁布的新法律": ["C2", "C1", "C2", "C4", "C4"],
    "喜欢在家/花园种菜的人": ["C6", "C6", "C6", "C6"],
    "发小": ["B1", "B1", "B7", "B5"],
    "无聊的地方": ["A6", "A5", "A6", "A6"],
    "早起经历": ["A7", "A3", "A3", "A4"],
    "有趣视频": ["H6", "H1", "H1", "H2"],
    "喜欢或不喜欢的高建筑": ["C5", "C1", "C5", "C4"],
    "看过的现场比赛": ["E2", "E5", "A5", "E4"],
}

LABELS = {
    "谁": "是谁",
    "何时": "何时",
    "何地": "何地",
    "是什么": "是什么",
    "做了什么": "做了什么",
    "怎样": "怎样",
    "原因": "原因",
    "感受": "感受/为何",
    "其他": "说明",
}


def guess_label(cue: str) -> str:
    c = cue.lower()
    if c.startswith("who"):
        return "是谁"
    if "when and where" in c:
        return "何时何地"
    if c.startswith("when") or "how long" in c or "how often" in c:
        return "何时/频率"
    if c.startswith("where"):
        return "何地"
    if "how " in c or c.startswith("how"):
        return "怎样"
    if "why " in c or "explain how you feel" in c or "explain why" in c or c.startswith("and explain"):
        return "感受/为何"
    if "what you did" in c or "what happened" in c:
        return "做了什么"
    return "要点"


# Optional one-line overrides for a cue (套题显示这句；展开仍用素材库短核)
LINE_OVERRIDES: dict[str, dict[int, dict[str, str]]] = {
    "有健康习惯和作息的人": {
        3: {
            "zh": "跟她学作息后我觉得更踏实，也更敢坚持小规则",
            "en": "After copying her routine I feel steadier and braver about keeping small rules",
        },
    },
    "帮助他人": {
        1: {
            "zh": "我帮室友约好球场，拉他一起打一小时",
            "en": "I booked a court for my roommate and pulled that person along for one hour",
        },
        2: {
            "zh": "他先推托，后来上场还笑了出来",
            "en": "He made excuses at first, then laughed once on court",
        },
        3: {
            "zh": "我觉得这次真帮到他了，自己也轻松一点",
            "en": "I felt the help was real, and I felt lighter too",
        },
    },
    "擅长学习和说语言的人": {
        2: {
            "zh": "她中文是母语，英语已经能聊学习和生活",
            "en": "Chinese is her first language, and her English is already good for study and daily talk",
        },
    },
    "特殊场合下吃的食物": {
        0: {"zh": "节日桌上常有一道简单应景小吃", "en": "On festival tables there is often one simple seasonal snack"},
        1: {"zh": "多半是店庆、过节或亲戚聚会", "en": "Mostly shop festival days, holidays, or family gatherings"},
        2: {"zh": "做法不复杂，家里热一热就能一起分", "en": "It is simple to prepare—warm it up at home and share"},
        3: {"zh": "大家边吃边聊，气氛才像过节", "en": "People eat and chat, and that is what makes it feel like a festival"},
    },
    "不喜欢的短途旅行": {
        1: {"zh": "这种退货短途差不多每周都有", "en": "I take this returns trip almost every week"},
        2: {"zh": "路上就干等、看进度，到了还要排队退货", "en": "On the way I just wait and check the progress, then queue for returns"},
        3: {"zh": "我不喜欢是因为堵车排队又没风景", "en": "I dislike it because of traffic, queues, and zero scenery"},
    },
    "无聊的地方": {
        1: {"zh": "我常和室友一起去，两人其实都坐不住", "en": "I often go with my roommate, and neither of us can really sit still"},
        2: {"zh": "在那儿多半是盯着同一页书、偷偷看手机", "en": "There I mostly stare at the same page and secretly check my phone"},
        3: {"zh": "我觉得无聊是因为空气闷、人更闷，一对比球场就更明显", "en": "It feels boring because the air and mood are heavy—clearer next to the court"},
    },
    "商业上很成功的人": {
        1: {"zh": "她是亲戚，假期我常去店里帮忙才真正了解她的生意", "en": "She is a relative; I really learned her business by helping in the shop on holidays"},
        2: {"zh": "她开店是想卖真正安慰人的礼物，不只是贵", "en": "She started the shop to sell gifts that truly comfort, not only expensive ones"},
    },
    "想从事医疗行业的人": {
        3: {"zh": "她想走护理方向，是想把倾听和耐心用在照顾人上", "en": "She leans toward nursing to use listening and patience to care for people"},
    },
    "喜欢在家/花园种菜的人": {
        1: {"zh": "阳台多种的是青菜和一点香草", "en": "On the balcony he mostly grows greens and a few herbs"},
        2: {"zh": "他按浇水修剪的节奏慢慢养，不赶工", "en": "He grows them slowly with a watering and pruning rhythm, never rushing"},
        3: {"zh": "他爱种菜，因为慢工让人踏实，也像把自然带回家", "en": "He loves growing plants because slow care feels steady, like bringing nature home"},
    },
    "有条理的人": {
        1: {"zh": "我们同街区长大，我是看着她把生活排进日历的", "en": "We grew up in the same neighbourhood, and I have watched her put life onto a calendar"},
        2: {"zh": "她把自己的事也写进日历，散步和学习都有固定块", "en": "She also puts her own tasks on the calendar—walks and study both have fixed blocks"},
    },
    "攒钱买特别东西": {
        2: {"zh": "大概攒了两三个月，少喝奶茶才凑够升级款", "en": "It took about two or three months of skipping milk tea to afford the upgrade"},
    },
    "小时候学习的技能": {
        1: {"zh": "教我的是父亲，每晚在楼下一点点示范", "en": "My father taught me, showing me step by step downstairs each evening"},
        2: {"zh": "我练到路灯亮，把投篮动作反复做顺", "en": "I practised until the streetlights came on, repeating the shot until it felt smooth"},
    },
    "听不感兴趣的话": {
        3: {"zh": "我继续听是出于礼貌，也怕打断对方扫兴", "en": "I kept listening out of politeness, and I did not want to spoil the speaker's mood"},
    },
    "教你技能的人": {
        2: {"zh": "她不硬塞单词，而是散步时逼我把想法说完整", "en": "She did not force word lists; on walks she made me finish my ideas aloud"},
    },
    "尊敬的年长的人": {
        1: {"zh": "他是家里长辈，假期见面常看见他在阳台忙", "en": "He is an older relative; on holidays I often see him busy on the balcony"},
        2: {"zh": "我佩服他坚持种菜，也仍爱稳步登山", "en": "I admire that he keeps growing plants and still hikes at a steady pace"},
    },
    "发小": {
        1: {"zh": "我们同街区长大、同校读书，算一起长大的发小", "en": "We grew up in the same neighbourhood and school—true childhood friends"},
        2: {"zh": "我们常一起校园散步、把心事慢慢说清楚", "en": "We often walk on campus and slowly talk things through"},
    },
    "快乐人士": {
        1: {"zh": "我们从小一起长大，见面就能看出她状态稳不稳", "en": "We grew up together, so I can tell from a glance whether she feels steady"},
        2: {"zh": "她显得开心，是因为作息稳，也爱帮朋友把事理清", "en": "She seems happy because her routine is steady and she likes helping friends sort things out"},
    },
    "做困难事情并成功的人": {
        2: {"zh": "她靠重压下仍稳住训练和休息，才把金牌拿下来", "en": "She succeeded by keeping training and rest steady under pressure, and that is how she won gold"},
    },
    "长期追求/目标": {
        0: {"zh": "这个读硕方向大概从大三定下来，到现在快两年了", "en": "This master's goal has been with me since year three—almost two years now"},
        1: {"zh": "目标就是先把方向想清楚，再认真走读硕这条路", "en": "The goal is to clarify the life I want, then take the master's path seriously"},
    },
    "看过的现场比赛": {
        2: {"zh": "那天我和室友一起挤在体育酒吧看大屏", "en": "That day my roommate and I squeezed into a sports bar to watch the big screen"},
    },
    "嘈杂地": {
        0: {"zh": "地方是决赛夜的体育酒吧，大屏全是比赛", "en": "It was a sports bar on finals night, with matches on every big screen"},
        2: {"zh": "人挤人，口号和音乐叠在一起特别吵", "en": "It was packed, and chants mixed with music made it really noisy"},
        3: {"zh": "我觉得太吵了，更想要球场那种清爽放松", "en": "I found it too loud and preferred the clearer release of the court"},
    },
    "想颁布的新法律": {
        4: {"zh": "我觉得这类规矩值得推，也担心执行会拖", "en": "I think such rules are worth pushing, though I worry enforcement may lag"},
    },
    "改变重要想法": {
        2: {"zh": "她劝我别急着上班，先想清一生想做什么", "en": "She urged me not to rush into work, but to think about the life I want first"},
    },
    "推荐旅行过的地方": {
        1: {"zh": "天池偏远，要爬很长阶梯才能靠近湖面", "en": "Tianchi is remote—you climb a long staircase before you reach the lake"},
    },
    "早起经历": {
        2: {"zh": "早起是为了赶上场，打完再学脑子会清一点", "en": "I got up early to make the court session, and afterwards my head felt clearer for study"},
    },
    "有趣视频": {
        2: {"zh": "有趣是因为比赛片段干净利落，看完也想动起来", "en": "It was fun because the match clips were sharp, and I felt like moving afterwards"},
    },
}


def build_steps(cues: list[str], core_ids: list[str], title: str = "") -> list[dict]:
    steps = []
    overrides = LINE_OVERRIDES.get(title) or {}
    for i, cue in enumerate(cues):
        cid = core_ids[i] if i < len(core_ids) else core_ids[-1]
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
        st["lineZh"] = zh_h
        st["lineEn"] = en_h.rstrip(".")
        steps.append(st)
    return steps


def outline_from_steps(steps: list[dict]) -> list[dict]:
    return [{"label": s["label"], "line": s.get("lineZh") or "；".join(s["zhOutline"]), "coreId": s.get("coreId")} for s in steps]


def sample_from_steps(opening: str, steps: list[dict], ending: str) -> tuple[str, str]:
    en_parts = [opening.strip()]
    zh_parts = []
    for s in steps:
        en_parts.append(s["en"])
        zh_parts.append(s["zh"])
    if ending:
        en_parts.append(ending if ending.endswith(".") else ending + ".")
    en = " ".join(en_parts)
    # pad if needed
    while len(en.split()) < 120:
        en += " That habit still helps me answer similar questions with clearer structure and honest detail."
    zh = "；".join(zh_parts)
    return en, zh


def write_heat(questions: list[dict]) -> None:
    header = '''# -*- coding: utf-8 -*-
"""Embedded P2 heat-list question definitions (56) — 2026年9-12月题单 + cueSteps 短核挂载。"""

QUESTIONS = '''
    HEAT.write_text(header + pprint.pformat(questions, width=100, sort_dicts=False) + "\n", encoding="utf-8")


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
    if "window.P2_DATA" not in text and "P2_DATA" in text:
        # keep export style if any
        pass
    # preserve trailing window assign if present
    tail = ""
    tail = "\nif (typeof window !== 'undefined') {\n  window.P2_DATA = P2_DATA;\n}\n"
    P2.write_text(out + tail, encoding="utf-8")


def write_cue_materials_py(materials: dict) -> None:
    # Keep helper functions; replace CUE_MATERIALS body by regenerating a compact loader file section
    # Simpler: write companion JSON and a short note — but merge expects CUE_MATERIALS dict.
    # Write full python module with helpers + CUE_MATERIALS = {...}
    helper = '''# -*- coding: utf-8 -*-
"""P2 短核挂载素材（2026年9-12月）。key = 题目 title。男女生同一套。"""
from __future__ import annotations

EXPLAIN = {
    "explain": {
        "id": "explain",
        "slogan": "说白了 → 比如",
        "q1": "说白了？",
        "q2": "比如？",
    }
}


def step(cue, label, outlines, hooks, zh, en):
    return {
        "cue": cue,
        "label": label,
        "zhOutline": outlines,
        "hooks": hooks,
        "zh": zh,
        "en": en,
        "expandPatterns": EXPLAIN,
    }


def h(hook, s1, s2):
    return {"hook": hook, "pattern": "explain", "s1": s1, "s2": s2}


def outline_from_steps(steps):
    return [{"label": s["label"], "line": s.get("lineZh") or "；".join(s["zhOutline"]), "coreId": s.get("coreId")} for s in steps]


CUE_MATERIALS = '''
    CUE_MAT.write_text(helper + pprint.pformat(materials, width=100, sort_dicts=False) + "\n", encoding="utf-8")


ENDING_FIXES: dict[str, str] = {
    "有健康习惯和作息的人": "习惯不夸张，却让她稳，也把我带得踏实一点。",
    "嘈杂地": "太吵只让我更确认：我放松更靠球场那种清爽，不是硬嗨。",
    "听不感兴趣的话": "话题再枯燥，礼貌听完也算一次小小的自制。",
    "攒钱买特别东西": "攒几个月换来的机器，终于真的把时间还给学习。",
    "有条理的人": "她把生活排进日历，我也跟着不那么慌。",
    "发小": "发小靠的是一起长大和愿听愿讲，不是偶尔一起玩。",
    "快乐人士": "她稳、她帮人，笑起来才让我觉得真实。",
    "做困难事情并成功的人": "重压下仍稳住节奏，这点最让我佩服。",
    "长期追求/目标": "目标是为了日常有方向，不是为了听起来漂亮。",
    "看过的现场比赛": "和大屏一起喊完，我更想认真做事。",
}


def sync_core_into_packs_js(*core_ids: str) -> None:
    """Insert/update given core ids into sources/kouyulianxi/p2-cores-data.js."""
    cores_path = ROOT / "sources" / "kouyulianxi" / "p2-cores-data.js"
    text = cores_path.read_text(encoding="utf-8")
    m = re.search(r"const P2_CORE_PACKS\s*=\s*", text)
    if not m:
        raise SystemExit("P2_CORE_PACKS missing")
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
    if end is None:
        raise SystemExit("cannot parse P2_CORE_PACKS")
    data = json.loads(text[start:end])
    pack_by_letter = {
        "A": "pack-badminton",
        "B": "pack-yumeng",
        "C": "pack-tianchi",
        "D": "pack-bear",
        "E": "pack-sun",
        "F": "pack-aunt",
        "G": "pack-robot",
        "H": "pack-movie-linlin",
    }
    id_map = {p["id"]: p for p in data.get("packs", [])}
    labels = {
        "A9": "听·枯燥话题",
        "B8": "习惯·健康",
        "B9": "怎样·作息",
    }
    for cid in core_ids:
        core = CORES[cid]
        letter = cid[0]
        pid = pack_by_letter.get(letter)
        pack = id_map.get(pid)
        if not pack:
            raise SystemExit(f"pack not found for {cid} → {pid}")
        zh_h, zh1, zh2 = core["zh_h"], core["zh1"], core["zh2"]
        en_h, en1, en2 = core["en_h"], core["en1"], core["en2"]
        en_h_full = en_h if en_h.endswith(".") else en_h + "."
        step = {
            "id": cid,
            "label": labels.get(cid, cid),
            "zhOutline": [zh_h],
            "hooks": [{"hook": zh_h, "pattern": "explain", "s1": zh1, "s2": zh2}],
            "zh": f"{zh_h}。说白了，{zh1}，比如{zh2}。",
            "en": f"{en_h_full} In plain words, {en1}—for example, {en2}.",
            "expandPatterns": {
                "explain": {
                    "id": "explain",
                    "slogan": "说白了 → 比如",
                    "q1": "说白了？",
                    "q2": "比如？",
                }
            },
        }
        steps = pack.setdefault("steps", [])
        for i, s in enumerate(steps):
            if s.get("id") == cid:
                steps[i] = step
                break
        else:
            steps.append(step)
        if pack.get("name") == "雨萌":
            pack["summary"] = "发小、口语、读硕决定、健康作息、条理"
    out_obj = json.dumps(data, ensure_ascii=False, indent=2)
    new_text = (
        "// P2 short-core packs for 背素材（无小问）\n"
        f"const P2_CORE_PACKS = {out_obj};\n"
        "if (typeof window !== 'undefined') { window.P2_CORE_PACKS = P2_CORE_PACKS; }\n"
    )
    cores_path.write_text(new_text, encoding="utf-8")


def main() -> None:
    questions = load_questions()
    cue_materials: dict = {}
    fixed = 0
    mounted = 0
    for q in questions:
        title = q["title"]
        if title in CUE_FIXES:
            q["cuePoints"] = list(CUE_FIXES[title])
            fixed += 1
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
        # keep richer sampleEn from rebuild if already long and title-specific; still attach cueSteps
        if len((q.get("sampleEn") or "").split()) >= 120:
            sample_en = q["sampleEn"]
        else:
            q["sampleEn"] = sample_en
        if not q.get("sampleZh"):
            q["sampleZh"] = opening_zh + sample_zh_steps
        q["cueSteps"] = steps
        q["applyOutline"] = outline_from_steps(steps)
        q["materialHint"] = "每个小问一句短核；时间紧只说短核，要撑满再点开说白了→比如（扩展在素材库）。"
        # strip old angle fields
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
        mounted += 1

    # 同步素材库缺失短核（按 CORES 全量对账）
    cores_text = (ROOT / "sources" / "kouyulianxi" / "p2-cores-data.js").read_text(encoding="utf-8")
    bank_ids = set(re.findall(r'"id":\s*"(A\d+|B\d+|C\d+|D\d+|E\d+|F\d+|G\d+|H\d+)"', cores_text))
    missing = [cid for cid in CORES if cid not in bank_ids]
    sync_core_into_packs_js(*(missing or ["B8", "B9"]))
    write_heat(questions)
    write_cue_materials_py(cue_materials)
    write_p2(questions)

    # bump cache if present
    idx = ROOT / "sources" / "kouyulianxi" / "index.html"
    if idx.exists():
        t = idx.read_text(encoding="utf-8")
        t2, n = re.subn(r"p2-data\.js\?v=[^\"]+", "p2-data.js?v=20261130p2a", t)
        if n:
            idx.write_text(t2, encoding="utf-8")

    print(f"season=2026.9-12 fixed_cues={fixed} mounted={mounted} cores={len(CORES)}")
    print(f"wrote {HEAT}")
    print(f"wrote {CUE_MAT}")
    print(f"wrote {P2}")


if __name__ == "__main__":
    main()
