# -*- coding: utf-8 -*-
"""P2 按题卡小问编写的本题素材（不参考旧九套）。key = 题目 title。"""

from __future__ import annotations

EXPLAIN = {
    "explain": {
        "id": "explain",
        "slogan": "说白了 → 比如",
        "q1": "说白了？",
        "q2": "比如？",
    }
}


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


def h(hook: str, s1: str, s2: str) -> dict:
    return {"hook": hook, "pattern": "explain", "s1": s1, "s2": s2}


def outline_from_steps(steps: list[dict]) -> list[dict]:
    return [{"label": s["label"], "line": "；".join(s["zhOutline"])} for s in steps]


# ---------------------------------------------------------------------------
# 按热度逐步填充；有条目的题套题页优先用本题素材
# ---------------------------------------------------------------------------

CUE_MATERIALS: dict[str, dict] = {}

# ——— #1 近期改变 ———
_s1 = [
    step(
        "What the change was",
        "改变是什么",
        ["我想说的改变很简单：我开始固定打羽毛球", "一周大概两次，不再三天打鱼两天晒网"],
        [
            h("我想说的改变很简单：我开始固定打羽毛球", "不是突然成为运动员", "就是把运动写进周计划"),
            h("一周大概两次，不再三天打鱼两天晒网", "有课也尽量去", "忙的时候至少去一小时"),
        ],
        "我想说的改变很简单：我开始固定打羽毛球。说白了，不是突然成为运动员，比如就是把运动写进周计划。一周大概两次，不再三天打鱼两天晒网。说白了，有课也尽量去，比如忙的时候至少去一小时。",
        "The change I want to talk about is simple: I started playing badminton on a fixed schedule. In plain words, I did not suddenly become an athlete—for example, I just put sport into my weekly plan. About twice a week, not on and off. In plain words, I still go when I have classes—for example, even on busy days I try for at least one hour.",
    ),
    step(
        "What caused the change",
        "为什么改",
        ["那阵子申请硕士又学英语，人又累又难集中", "朋友看我状态差，劝我出门出出汗"],
        [
            h("那阵子申请硕士又学英语，人又累又难集中", "事情堆在一起", "有时坐在桌前脑子转不动"),
            h("朋友看我状态差，劝我出门出出汗", "他们说老闷着会更慌", "我想试试便宜又好坚持的运动"),
        ],
        "那阵子申请硕士又学英语，人又累又难集中。说白了，事情堆在一起，比如有时坐在桌前脑子转不动。朋友看我状态差，劝我出门出出汗。说白了，他们说老闷着会更慌，比如我想试试便宜又好坚持的运动。",
        "Around that time I was applying for a master's and studying English, so I was tired and could not focus. In plain words, everything piled up—for example, sometimes I sat at my desk and my mind would not work. Friends saw I looked bad and told me to go out and sweat. In plain words, they said staying inside would make me more anxious—for example, I wanted something cheap that I could keep doing.",
    ),
    step(
        "What you did for the change",
        "我具体做了什么",
        ["我先约好固定场地，逼自己到场", "羽毛球常要找搭档，我就和不太熟的人一组"],
        [
            h("我先约好固定场地，逼自己到场", "不想去的日子也去", "到了场地再想别的"),
            h("羽毛球常要找搭档，我就和不太熟的人一组", "周末也会约球", "慢慢认识了一些爱运动的朋友"),
        ],
        "我先约好固定场地，逼自己到场。说白了，不想去的日子也去，比如到了场地再想别的。羽毛球常要找搭档，我就和不太熟的人一组。说白了，周末也会约球，比如慢慢认识了一些爱运动的朋友。",
        "First I booked a regular court and forced myself to show up. In plain words, I went even on days I did not feel like it—for example, once I arrived I could think about the rest later. Badminton needs a partner, so I often teamed up with people I barely knew. In plain words, we also met on weekends—for example, I slowly made friends who like sport.",
    ),
    step(
        "And explain how you feel about the change",
        "我对这个改变的感受",
        ["打的时候我只管眼前的球，压力会先放一边", "我对这个改变很满意，人也更外向了一点"],
        [
            h("打的时候我只管眼前的球，压力会先放一边", "耳朵里差不多只有球拍和风声", "打完再学，脑子会清一点"),
            h("我对这个改变很满意，人也更外向了一点", "以前不太敢主动打招呼", "现在约球、说话都自然多了"),
        ],
        "打的时候我只管眼前的球，压力会先放一边。说白了，耳朵里差不多只有球拍和风声，比如打完再学，脑子会清一点。我对这个改变很满意，人也更外向了一点。说白了，以前不太敢主动打招呼，比如现在约球、说话都自然多了。",
        "When I play I only watch the shuttle, so pressure is put aside for a while. In plain words, I mostly hear the racket and the wind—for example, when I study afterwards my head feels clearer. I feel really positive about this change, and I became a bit more outgoing. In plain words, I used to be slow to say hi—for example, booking games and talking now feel much more natural.",
    ),
]
CUE_MATERIALS["近期改变"] = {
    "openingEn": "I'd like to talk about a recent change that looks small but helped me a lot: I started playing badminton regularly.",
    "openingZh": "我想说一个看起来很小、但对我帮助很大的近期改变：我开始固定打羽毛球。",
    "endingTip": "挥拍那一会儿压力先放一边，打完脑子会清一点。",
    "sampleEn": (
        "I'd like to talk about a recent change that looks small but helped me a lot: I started playing badminton regularly. "
        "About three months ago I was busy with master's applications and English study. I always felt tired, and sometimes I sat at my desk but my mind would not work. "
        "A friend noticed and said I should go out and sweat a little, and that was what caused the change. "
        "What I did was book a court about twice a week and force myself to show up even when I felt busy. "
        "Badminton needs a partner, so I often team up with strangers; later we started meeting on weekends, and I became more outgoing. "
        "When I swing the racket, I mostly hear its sound and the wind, so I can forget study pressure for a while. "
        "Looking back, I feel genuinely happy about this change because it rebuilt both my energy and my social life."
    ),
    "sampleZh": "近期因申请和英语太累，朋友劝我运动，于是固定打羽毛球；约场、组队、变外向，挥拍时能把压力先放一边，我对这个改变很满意。",
    "cueSteps": _s1,
    "applyOutline": outline_from_steps(_s1),
}

# ——— #2 为家人骄傲 ———
_s2 = [
    step(
        "When it happened",
        "何时",
        ["大概是去年春天，申请季最难熬的那几周", "全家都看得出来他状态不好"],
        [
            h("大概是去年春天，申请季最难熬的那几周", "他熬夜多，话也少", "家里吃饭都有点安静"),
            h("全家都看得出来他状态不好", "不是一天两天", "持续好一阵才让人担心"),
        ],
        "大概是去年春天，申请季最难熬的那几周。说白了，他熬夜多，话也少，比如家里吃饭都有点安静。全家都看得出来他状态不好。说白了，不是一天两天，比如持续好一阵才让人担心。",
        "It was around last spring, during the hardest weeks of application season. In plain words, he stayed up late and talked less—for example, family meals felt quiet. The whole family could see he was not okay. In plain words, it was not just one or two days—for example, it went on long enough to worry us.",
    ),
    step(
        "Who the person is",
        "是谁",
        ["我想说的是我表弟", "比我小两岁，平时话不多但很较真"],
        [
            h("我想说的是我表弟", "我们常一起吃饭", "他一压力大，家里人最先发现"),
            h("比我小两岁，平时话不多但很较真", "学习上不肯糊弄", "所以一卡住就容易跟自己较劲"),
        ],
        "我想说的是我表弟。说白了，我们常一起吃饭，比如他一压力大，家里人最先发现。比我小两岁，平时话不多但很较真。说白了，学习上不肯糊弄，比如所以一卡住就容易跟自己较劲。",
        "The person is my cousin. In plain words, we often eat together—for example, when he is stressed the family notices first. He is two years younger, quiet but serious. In plain words, he will not half-do his study—for example, when he gets stuck he pushes himself hard.",
    ),
    step(
        "What the person did",
        "他做了什么",
        ["朋友劝他运动后，他开始一周打两次羽毛球", "主动约场，还跟不太熟的人组队"],
        [
            h("朋友劝他运动后，他开始一周打两次羽毛球", "不想去的日子也去", "把打球当成固定安排而不是心情好才去"),
            h("主动约场，还跟不太熟的人组队", "以前他很少主动约人", "后来周末也能见到他在球馆笑"),
        ],
        "朋友劝他运动后，他开始一周打两次羽毛球。说白了，不想去的日子也去，比如把打球当成固定安排而不是心情好才去。主动约场，还跟不太熟的人组队。说白了，以前他很少主动约人，比如后来周末也能见到他在球馆笑。",
        "After a friend suggested exercise, he started playing badminton twice a week. In plain words, he went even on low days—for example, he treated it as a fixed plan, not only when he felt good. He booked courts himself and teamed up with people he barely knew. In plain words, he rarely made plans before—for example, later I saw him laughing at the sports hall on weekends.",
    ),
    step(
        "And explain why you felt proud of him/her",
        "为何骄傲",
        ["我骄傲的不是他球技变好，而是他没被压力压垮", "他选了积极的办法，整个人也开朗了"],
        [
            h("我骄傲的不是他球技变好，而是他没被压力压垮", "他没有只抱怨", "而是找一件能坚持的小事把自己拉回来"),
            h("他选了积极的办法，整个人也开朗了", "家里气氛也松了", "看着家人往好的方向走，我会真心替他高兴"),
        ],
        "我骄傲的不是他球技变好，而是他没被压力压垮。说白了，他没有只抱怨，比如而是找一件能坚持的小事把自己拉回来。他选了积极的办法，整个人也开朗了。说白了，家里气氛也松了，比如看着家人往好的方向走，我会真心替他高兴。",
        "I felt proud not because his skills got better, but because he was not crushed by pressure. In plain words, he did not only complain—for example, he found one small habit that could pull him back. He chose a positive way, and he became more open. In plain words, the family atmosphere relaxed too—for example, watching a family member move in a better direction made me genuinely happy for him.",
    ),
]
CUE_MATERIALS["为家人骄傲"] = {
    "openingEn": "I still remember how proud I felt last spring when my cousin turned heavy stress into a healthier routine.",
    "openingZh": "我仍记得去年春天，表弟把很大的压力变成更健康的习惯时，我有多骄傲。",
    "endingTip": "骄傲在于他没被压垮，还用行动把自己拉回来。",
    "sampleEn": (
        "I still remember how proud I felt last spring when my cousin turned heavy stress into a healthier routine. "
        "He is two years younger than me, quiet but serious, and during application season he looked exhausted from late nights. "
        "Family meals became quiet, and we were all worried because the pressure lasted for weeks, not just one bad day. "
        "What he did next impressed me: following a friend's advice, he started badminton twice a week, booked courts himself, and even teamed up with strangers. "
        "He went even on days he did not feel like it, and weekend by weekend he smiled more and talked more. "
        "I felt proud because he did not only complain—he chose a positive way to handle difficulty and pulled himself back. "
        "Watching a family member change like that made me respect him even more, and the whole home felt lighter."
    ),
    "sampleZh": "去年春天表弟申请压力很大；他坚持打球、约场组队，人开朗了。我骄傲的是他没被压垮，还用积极办法把自己拉回来。",
    "cueSteps": _s2,
    "applyOutline": outline_from_steps(_s2),
}

# ——— #3 擅长学习和说语言的人 ———
_s3 = [
    step(
        "How you got to know him/her",
        "怎么认识",
        ["她叫雨萌，是我从小一起长大的朋友", "以前住得近，后来又上了同一所学校"],
        [
            h("她叫雨萌，是我从小一起长大的朋友", "不是普通同学那种关系", "大事我常第一个找她"),
            h("以前住得近，后来又上了同一所学校", "一起放学、一起聊天", "所以我很清楚她怎么学东西"),
        ],
        "她叫雨萌，是我从小一起长大的朋友。说白了，不是普通同学那种关系，比如大事我常第一个找她。以前住得近，后来又上了同一所学校。说白了，一起放学、一起聊天，比如所以我很清楚她怎么学东西。",
        "Her name is Yumeng, a friend I grew up with. In plain words, we are closer than ordinary classmates—for example, I often go to her first when something big happens. We lived nearby and later went to the same school. In plain words, we walked home and talked a lot—for example, that is why I know how she learns.",
    ),
    step(
        "How he/she learns a new language",
        "怎么学语言",
        ["她学英语很实际：听、跟读、逼自己说出来", "不是只背单词表，而是用起来"],
        [
            h("她学英语很实际：听、跟读、逼自己说出来", "走路听播客", "晚上花固定时间口头复述今天学的"),
            h("不是只背单词表，而是用起来", "跟国际学生聊天也不怕错", "错了就改，第二天再试"),
        ],
        "她学英语很实际：听、跟读、逼自己说出来。说白了，走路听播客，比如晚上花固定时间口头复述今天学的。不是只背单词表，而是用起来。说白了，跟国际学生聊天也不怕错，比如错了就改，第二天再试。",
        "She learns English in a practical way: listen, shadow, and force herself to speak. In plain words, she plays podcasts while walking—for example, at night she spends fixed time retelling what she learned. She does not only memorize word lists; she uses the language. In plain words, she is not afraid of mistakes with international students—for example, she corrects them and tries again the next day.",
    ),
    step(
        "What languages he/she can speak",
        "会说什么",
        ["中文是母语，英语已经能比较顺地讨论学习和生活", "最近还出于兴趣碰一点日语入门"],
        [
            h("中文是母语，英语已经能比较顺地讨论学习和生活", "申请相关的表达她练得最多", "日常聊天也不用一句句翻译"),
            h("最近还出于兴趣碰一点日语入门", "不贪多", "先把发音和常用句拿稳"),
        ],
        "中文是母语，英语已经能比较顺地讨论学习和生活。说白了，申请相关的表达她练得最多，比如日常聊天也不用一句句翻译。最近还出于兴趣碰一点日语入门。说白了，不贪多，比如先把发音和常用句拿稳。",
        "Chinese is her mother tongue, and her English is smooth enough for study and daily life. In plain words, she practises application phrases most—for example, casual chat no longer needs word-by-word translation. Lately she also started basic Japanese for fun. In plain words, she does not rush—for example, she first steadies pronunciation and useful sentences.",
    ),
    step(
        "And explain how you feel about him/her",
        "我的感受",
        ["我佩服的不是天赋，而是她肯练也敢开口", "跟她聊天，我会更敢说英语"],
        [
            h("我佩服的不是天赋，而是她肯练也敢开口", "她不装懂", "进度慢也继续"),
            h("跟她聊天，我会更敢说英语", "她不急着打断", "这种耐心很有感染力"),
        ],
        "我佩服的不是天赋，而是她肯练也敢开口。说白了，她不装懂，比如进度慢也继续。跟她聊天，我会更敢说英语。说白了，她不急着打断，比如这种耐心很有感染力。",
        "What I admire is not talent, but that she keeps practising and dares to open her mouth. In plain words, she never pretends to know—for example, even when progress is slow she continues. When I talk with her I feel braver speaking English. In plain words, she does not cut me off—for example, that patience is contagious.",
    ),
]
CUE_MATERIALS["擅长学习和说语言的人"] = {
    "openingEn": "The person I want to talk about is Yumeng — she picks up languages really fast, especially English.",
    "openingZh": "我想说的人是雨萌：她学新语言特别快，尤其是英语。",
    "endingTip": "佩服她敢开口、肯坚持；跟她聊我会更敢说。",
    "sampleEn": (
        "The person I want to talk about is Yumeng — she picks up languages really fast, especially English. "
        "We grew up in the same neighbourhood and went to the same school, so I have watched her learning style for years. "
        "She learns in a practical way: podcasts while walking, shadowing at night, and forcing herself to explain ideas out loud. "
        "She is not afraid of mistakes when she talks with international students; she corrects herself and tries again the next day. "
        "Her mother tongue is Chinese, her English is already smooth for study and daily life, and she is starting basic Japanese for fun. "
        "What I admire is not magic talent but patience: she keeps practising and she is not afraid to open her mouth. "
        "After talking with her I always feel a bit braver speaking English myself."
    ),
    "sampleZh": "雨萌从小一起长大；学英语靠听、跟读、敢说；中文母语，英语已能讨论学习和生活。佩服她肯练敢开口。",
    "cueSteps": _s3,
    "applyOutline": outline_from_steps(_s3),
}

# ——— #4 改变重要想法 ———
_s4 = [
    step(
        "When you changed your opinion",
        "何时改变",
        ["大三那年，毕业后到底读硕还是工作，我天天纠结", "转折是和朋友雨萌的一次校园长谈"],
        [
            h("大三那年，毕业后到底读硕还是工作，我天天纠结", "两边都有人劝", "我自己越想越乱"),
            h("转折是和朋友雨萌的一次校园长谈", "我们慢慢走", "她先听完再说话"),
        ],
        "大三那年，毕业后到底读硕还是工作，我天天纠结。说白了，两边都有人劝，比如我自己越想越乱。转折是和朋友雨萌的一次校园长谈。说白了，我们慢慢走，比如她先听完再说话。",
        "In my third year I kept worrying about a master's versus a job after graduation. In plain words, people pushed both sides—for example, the more I thought, the more mixed up I felt. The turning point was a long campus walk with my friend Yumeng. In plain words, we walked slowly—for example, she listened fully before she spoke.",
    ),
    step(
        "What the original opinion was",
        "原来怎么想",
        ["我原来觉得应该赶紧工作", "想先减轻家里的经济压力"],
        [
            h("我原来觉得应该赶紧工作", "读硕又贵又不确定", "工作好像更“稳”"),
            h("想先减轻家里的经济压力", "怕自己太理想化", "所以优先想短线"),
        ],
        "我原来觉得应该赶紧工作。说白了，读硕又贵又不确定，比如工作好像更“稳”。想先减轻家里的经济压力。说白了，怕自己太理想化，比如所以优先想短线。",
        "My original opinion was that I should start working as soon as possible. In plain words, a master's felt expensive and uncertain—for example, a job looked safer. I wanted to reduce financial pressure on my family. In plain words, I was afraid of being too idealistic—for example, I put the short term first.",
    ),
    step(
        "Why you changed it",
        "为何改变",
        ["她让我先问自己想过什么样的生活", "别先被找工作的焦虑带着走"],
        [
            h("她让我先问自己想过什么样的生活", "不是给我标准答案", "是帮我把恐惧和热情分开"),
            h("别先被找工作的焦虑带着走", "如果确定想继续读，就认真准备", "听完我清楚多了"),
        ],
        "她让我先问自己想过什么样的生活。说白了，不是给我标准答案，比如是帮我把恐惧和热情分开。别先被找工作的焦虑带着走。说白了，如果确定想继续读，就认真准备，比如听完我清楚多了。",
        "She told me to ask what kind of life I really wanted. In plain words, it was not a perfect answer—for example, she helped me separate fear from passion. Do not let job anxiety lead first. In plain words, if I was sure about further study, I should prepare seriously—for example, after that talk I felt much clearer.",
    ),
    step(
        "And explain how you felt about the experience",
        "事后感受",
        ["一开始改想法其实有点怕", "后来觉得解脱，也更敢为自己的选择负责"],
        [
            h("一开始改想法其实有点怕", "等于否定自己原来的安全牌", "家里也要再沟通"),
            h("后来觉得解脱，也更敢为自己的选择负责", "我开始按步骤准备申请", "至今仍感激那次谈话"),
        ],
        "一开始改想法其实有点怕。说白了，等于否定自己原来的安全牌，比如家里也要再沟通。后来觉得解脱，也更敢为自己的选择负责。说白了，我开始按步骤准备申请，比如至今仍感激那次谈话。",
        "At first, changing my opinion felt scary. In plain words, it meant dropping my safe card—for example, I also needed to talk with my family again. Later it felt freeing, and I became braver about owning my choice. In plain words, I started preparing applications step by step—for example, I am still grateful for that conversation.",
    ),
]
CUE_MATERIALS["改变重要想法"] = {
    "openingEn": "A few years ago I changed an important opinion about what I should do after graduation.",
    "openingZh": "几年前，我改变了毕业后该做什么这个重要想法。",
    "endingTip": "先怕后松：想清楚后再行动，至今感激那次谈话。",
    "sampleEn": (
        "A few years ago I changed an important opinion about what I should do after graduation. "
        "My original plan was to start working quickly to reduce pressure on my family, because a master's felt expensive and uncertain. "
        "In my third year I felt stuck between further study and a job, so I walked around campus with Yumeng, a friend I grew up with. "
        "She listened patiently and said I should first ask what kind of life I wanted, not only what felt safest in the short term. "
        "That talk made me realize I had been choosing from fear, not from interest. "
        "I changed my mind, prepared applications step by step, and felt scared at first but freer later. "
        "I still appreciate that conversation because it helped me take responsibility for my own path instead of being pushed around."
    ),
    "sampleZh": "大三时我原想赶紧工作；雨萌让我先问自己想过什么生活。我改成准备读硕，先怕后松，至今感激。",
    "cueSteps": _s4,
    "applyOutline": outline_from_steps(_s4),
}

# ——— #5 长久目标/抱负 ———
_s5 = [
    step(
        "How long you have had this goal/ambition",
        "想了多久",
        ["这个目标我想了大概三年", "从大三卡住读硕还是工作时开始清晰起来"],
        [
            h("这个目标我想了大概三年", "不是某一天突然立的 flag", "是反复想、反复确认"),
            h("从大三卡住读硕还是工作时开始清晰起来", "那时候特别迷茫", "后来才变成长期方向"),
        ],
        "这个目标我想了大概三年。说白了，不是某一天突然立的 flag，比如是反复想、反复确认。从大三卡住读硕还是工作时开始清晰起来。说白了，那时候特别迷茫，比如后来才变成长期方向。",
        "I have had this goal for about three years. In plain words, it was not a sudden slogan—for example, I kept thinking and checking it. It became clear in my third year when I was stuck between a master's and a job. In plain words, I felt lost then—for example, later it turned into a long-term direction.",
    ),
    step(
        "What it is",
        "目标是什么",
        ["我想读完自己真正喜欢领域的硕士", "不是只为了一张文凭好看"],
        [
            h("我想读完自己真正喜欢领域的硕士", "和兴趣相关", "以后工作也想建在这个基础上"),
            h("不是只为了一张文凭好看", "我想要的是能沉下心学一阵", "再决定更细的方向"),
        ],
        "我想读完自己真正喜欢领域的硕士。说白了，和兴趣相关，比如以后工作也想建在这个基础上。不是只为了一张文凭好看。说白了，我想要的是能沉下心学一阵，比如再决定更细的方向。",
        "I want to finish a master's in a field I truly care about. In plain words, it should match my interest—for example, I also want my future work to grow from that base. It is not only about a nice diploma. In plain words, I want time to study properly—for example, then decide the finer direction.",
    ),
    step(
        "How you will achieve it",
        "怎么实现",
        ["我把目标拆成每周能做的小事", "英语、材料、研究想法，一步一步推"],
        [
            h("我把目标拆成每周能做的小事", "不一次想完三年", "只问这周推进了哪一块"),
            h("英语、材料、研究想法，一步一步推", "进度慢也记录", "累的时候就回顾为什么开始"),
        ],
        "我把目标拆成每周能做的小事。说白了，不一次想完三年，比如只问这周推进了哪一块。英语、材料、研究想法，一步一步推。说白了，进度慢也记录，比如累的时候就回顾为什么开始。",
        "I break the goal into small weekly tasks. In plain words, I do not try to finish three years in one night—for example, I only ask which part moved this week. English, documents, and research ideas go step by step. In plain words, I note progress even when it is slow—for example, when I am tired I recall why I started.",
    ),
    step(
        "And explain why you set it",
        "为何设定",
        ["我不想只被短期薪水推着走", "想把热情当成长期老师"],
        [
            h("我不想只被短期薪水推着走", "那会很容易后悔", "也容易被别人的焦虑带着跑"),
            h("想把热情当成长期老师", "朋友说过类似的话", "我设定目标就是为了让日常选择有方向"),
        ],
        "我不想只被短期薪水推着走。说白了，那会很容易后悔，比如也容易被别人的焦虑带着跑。想把热情当成长期老师。说白了，朋友说过类似的话，比如我设定目标就是为了让日常选择有方向。",
        "I do not want to be pushed only by short-term salary. In plain words, that often leads to regret—for example, it also makes you follow other people's anxiety. I want passion to be my long-term teacher. In plain words, a friend once said something similar—for example, I set this goal so daily choices have a direction.",
    ),
]
CUE_MATERIALS["长久目标/抱负"] = {
    "openingEn": "The long-term ambition I keep coming back to is finishing a master's degree in a field I truly care about.",
    "openingZh": "我反复想起的长期目标，是读完自己真正喜欢领域的硕士。",
    "endingTip": "目标是为了日常有方向，不是为了听起来漂亮。",
    "sampleEn": (
        "The long-term ambition I keep coming back to is finishing a master's degree in a field I truly care about. "
        "I have had this goal for about three years, ever since my third year when I felt lost between further study and work. "
        "It is not only about a diploma; I want a base built on interest so my future job can grow from the same direction. "
        "To achieve it, I improve English every week, collect research ideas, prepare documents, and move applications step by step. "
        "I do not try to finish three years in one night; I only ask which small part moved this week. "
        "I set this goal because I do not want short-term salary anxiety to decide my whole path. "
        "On tired days I still feel unsteady, but remembering why I started keeps me moving."
    ),
    "sampleZh": "三年前大三迷茫时定下读完热爱领域硕士的目标；拆成每周英语与申请步骤；为的是不被短期焦虑推着走。",
    "cueSteps": _s5,
    "applyOutline": outline_from_steps(_s5),
}

# ——— #6 保护环境的法律 ———
_s6 = [
    step(
        "What it is",
        "什么法",
        ["我想说的是景区/自然保护区里的保护规定", "核心很简单：禁乱扔垃圾，也禁私搭乱建"],
        [
            h("我想说的是景区/自然保护区里的保护规定", "不是抽象口号", "是进门就能看到的警示和罚款提示"),
            h("核心很简单：禁乱扔垃圾，也禁私搭乱建", "游客要带走垃圾", "不能在湖边随便开店开旅馆"),
        ],
        "我想说的是景区/自然保护区里的保护规定。说白了，不是抽象口号，比如是进门就能看到的警示和罚款提示。核心很简单：禁乱扔垃圾，也禁私搭乱建。说白了，游客要带走垃圾，比如不能在湖边随便开店开旅馆。",
        "I want to talk about protection rules in scenic areas and nature reserves. In plain words, they are not empty slogans—for example, you see warnings and fine notices at the entrance. The core is simple: no littering, and no unauthorized building. In plain words, visitors must take trash out—for example, people cannot open shops or hotels beside a protected lake.",
    ),
    step(
        "How you first learned about it",
        "怎么知道",
        ["我是去长白山天池时真正注意到的", "入口和步道反复提醒，讲解员也会说"],
        [
            h("我是去长白山天池时真正注意到的", "以前只在新闻里听过", "现场才觉得规定很具体"),
            h("入口和步道反复提醒，讲解员也会说", "为什么不能抄近路", "为什么烟头也不能随手扔"),
        ],
        "我是去长白山天池时真正注意到的。说白了，以前只在新闻里听过，比如现场才觉得规定很具体。入口和步道反复提醒，讲解员也会说。说白了，为什么不能抄近路，比如为什么烟头也不能随手扔。",
        "I first really noticed these rules when I visited Tianchi on Changbai Mountain. In plain words, I had only heard about them in the news—for example, on site they felt concrete. Entrances and trails repeated the reminders, and guides explained them too. In plain words, why you should not take shortcuts—for example, why even a cigarette butt cannot be dropped.",
    ),
    step(
        "Who benefits from it",
        "谁受益",
        ["游客能看到更干净的湖和天", "当地生态和以后来的人也能受益"],
        [
            h("游客能看到更干净的湖和天", "爬那么长阶梯，值得看到未被糟蹋的景色", "而不是瓶瓶罐罐"),
            h("当地生态和以后来的人也能受益", "湖水不被一点点啃坏", "下一批人还能有同样的震撼"),
        ],
        "游客能看到更干净的湖和天。说白了，爬那么长阶梯，值得看到未被糟蹋的景色，比如而不是瓶瓶罐罐。当地生态和以后来的人也能受益。说白了，湖水不被一点点啃坏，比如下一批人还能有同样的震撼。",
        "Visitors benefit because they can still see a clean lake and sky. In plain words, after such a long climb you deserve an unspoiled view—for example, not bottles everywhere. Local nature and future visitors benefit too. In plain words, the water is not nibbled away bit by bit—for example, the next group can feel the same wow moment.",
    ),
    step(
        "And explain how you feel about this law",
        "我的看法",
        ["我很支持这类规定", "没有它，美景很容易被方便毁掉"],
        [
            h("我很支持这类规定", "规矩看起来烦", "但能把短视行为拦住"),
            h("没有它，美景很容易被方便毁掉", "登顶那一刻的干净感", "值得用规则护住"),
        ],
        "我很支持这类规定。说白了，规矩看起来烦，比如但能把短视行为拦住。没有它，美景很容易被方便毁掉。说白了，登顶那一刻的干净感，比如值得用规则护住。",
        "I strongly support this kind of law. In plain words, rules can feel annoying—for example, but they stop short-sighted behaviour. Without them, beauty is easy to ruin for convenience. In plain words, that clean feeling at the top—for example, is worth protecting with clear rules.",
    ),
]
CUE_MATERIALS["保护环境的法律"] = {
    "openingEn": "One environmental rule I really support is the protection law for nature reserves: no littering and no unauthorized building.",
    "openingZh": "我很支持自然保护区那类规定：禁乱扔垃圾，也禁私搭乱建。",
    "endingTip": "规矩能护住登顶时那份干净的震撼。",
    "sampleEn": (
        "One environmental rule I really support is the protection law for nature reserves: no littering and no unauthorized building. "
        "I first understood it clearly when I visited Tianchi on Changbai Mountain, not only from the news. "
        "At the entrance and along the long staircase, signs and guides kept reminding us to stay on the path, take trash out, and not drop even a cigarette butt. "
        "Visitors, wildlife, and future travellers all benefit, because a lake that looks like jade can be spoiled quickly by plastic and noisy buildings. "
        "Without these rules, convenience would slowly eat the view. "
        "When I finally saw the lake, all the sweat felt worth it, and that clean moment made me respect the concrete rules even more."
    ),
    "sampleZh": "保护区禁扔垃圾、禁私搭；去天池时在入口和步道反复看到。游客和后续来的人都受益，我很支持。",
    "cueSteps": _s6,
    "applyOutline": outline_from_steps(_s6),
}

# ——— #7 包含动物的故事或书 ———
_s7 = [
    step(
        "What animals are in it",
        "什么动物",
        ["主角是一只会说话的小熊", "棕色，软软的，故事里常带着红丝带的感觉"],
        [
            h("主角是一只会说话的小熊", "不是恐怖故事", "是安慰小孩的温柔角色"),
            h("棕色，软软的，故事里常带着红丝带的感觉", "画面很简单", "但一看就想抱一下"),
        ],
        "主角是一只会说话的小熊。说白了，不是恐怖故事，比如是安慰小孩的温柔角色。棕色，软软的，故事里常带着红丝带的感觉。说白了，画面很简单，比如但一看就想抱一下。",
        "The main animal is a talking little bear. In plain words, it is not a scary story—for example, it is a gentle character that comforts a child. It is brown and soft, and in the pictures it often feels like it wears a red ribbon. In plain words, the art is simple—for example, but you immediately want to hug it.",
    ),
    step(
        "What the story/book is about",
        "故事讲什么",
        ["小熊陪一个紧张的孩子度过难关", "教他慢慢呼吸，把害怕说出来"],
        [
            h("小熊陪一个紧张的孩子度过难关", "孩子睡不着、心里慌", "小熊不讲大道理，就陪着"),
            h("教他慢慢呼吸，把害怕说出来", "情节不复杂", "可是情绪写得很准"),
        ],
        "小熊陪一个紧张的孩子度过难关。说白了，孩子睡不着、心里慌，比如小熊不讲大道理，就陪着。教他慢慢呼吸，把害怕说出来。说白了，情节不复杂，比如可是情绪写得很准。",
        "The story is about the bear helping a nervous child through a hard time. In plain words, the child cannot sleep and feels panicky—for example, the bear does not lecture, it just stays. It teaches slow breathing and saying fears out loud. In plain words, the plot is simple—for example, but the feelings are accurate.",
    ),
    step(
        "Why you read the story/book",
        "为什么读",
        ["好友送礼物时附上这本书", "压力大的晚上我会翻几页"],
        [
            h("好友送礼物时附上这本书", "和一只小熊玩偶一起", "所以书对我有纪念意义"),
            h("压力大的晚上我会翻几页", "比刷手机更安静", "十分钟就能把心放慢"),
        ],
        "好友送礼物时附上这本书。说白了，和一只小熊玩偶一起，比如所以书对我有纪念意义。压力大的晚上我会翻几页。说白了，比刷手机更安静，比如十分钟就能把心放慢。",
        "I read it because a friend gave it with a gift. In plain words, it came with a stuffed bear—for example, so the book also feels like a memory. On stressed nights I turn a few pages. In plain words, it is quieter than scrolling my phone—for example, ten minutes can slow my heart down.",
    ),
    step(
        "And explain what you think of this story/book",
        "我觉得怎样",
        ["我觉得它简单但很暖", "像有人轻轻拍拍你说没事的"],
        [
            h("我觉得它简单但很暖", "不靠刺激情节", "靠陪伴感"),
            h("像有人轻轻拍拍你说没事的", "所以我仍会重读", "也愿意推荐给紧张的朋友"),
        ],
        "我觉得它简单但很暖。说白了，不靠刺激情节，比如靠陪伴感。像有人轻轻拍拍你说没事的。说白了，所以我仍会重读，比如也愿意推荐给紧张的朋友。",
        "I think it is simple but warm. In plain words, it does not rely on exciting plot twists—for example, it relies on company. It feels like someone gently tapping your shoulder and saying you will be fine. In plain words, that is why I still reread it—for example, and why I recommend it to nervous friends.",
    ),
]
CUE_MATERIALS["包含动物的故事或书"] = {
    "openingEn": "I'd like to talk about a children's storybook about a little bear that a friend gave me with a gift.",
    "openingZh": "我想谈一本关于小熊的儿童故事书，朋友送礼时一起给的。",
    "endingTip": "简单但暖，像有人轻轻说没事的。",
    "sampleEn": (
        "I'd like to talk about a children's storybook about a little bear that a friend gave me with a gift. "
        "The main animal is a talking teddy who helps a nervous child by teaching slow breathing and saying fears out loud. "
        "The pictures are simple—brown, soft, almost with a red-ribbon feeling—but the emotions are accurate. "
        "I often read it before big exams because ten quiet minutes feel lighter than scrolling my phone, and the book also reminds me of that friendship. "
        "The plot is simple, but the feeling is clear: someone is with you when you panic. "
        "I think it is warm rather than childish, so I still keep it on my desk and sometimes recommend it to stressed friends."
    ),
    "sampleZh": "熊主角童书；陪紧张孩子呼吸、说出害怕；压力大时翻几页。简单但暖。",
    "cueSteps": _s7,
    "applyOutline": outline_from_steps(_s7),
}

# ——— #8 很久没收到回复的信息 ———
_s8 = [
    step(
        "Who you sent it to",
        "发给谁",
        ["我发给雨萌，从小一起长大的朋友", "平时她回消息通常很快"],
        [
            h("我发给雨萌，从小一起长大的朋友", "大事我习惯先找她", "所以那条信息对我很重要"),
            h("平时她回消息通常很快", "这次却迟了很久", "反差让我更慌"),
        ],
        "我发给雨萌，从小一起长大的朋友。说白了，大事我习惯先找她，比如所以那条信息对我很重要。平时她回消息通常很快。说白了，这次却迟了很久，比如反差让我更慌。",
        "I sent it to Yumeng, a friend I grew up with. In plain words, I usually go to her first when something big happens—for example, so that message mattered to me. She normally replies quickly. In plain words, this time she was much later—for example, the contrast made me more anxious.",
    ),
    step(
        "What the message/email was about",
        "信息说什么",
        ["内容是我卡在读硕还是工作", "写得很长，把自己的担心都摊开了"],
        [
            h("内容是我卡在读硕还是工作", "不是闲聊", "是想听一句靠谱的话"),
            h("写得很长，把自己的担心都摊开了", "发完就一直刷新", "越等越觉得自己是不是太矫情"),
        ],
        "内容是我卡在读硕还是工作。说白了，不是闲聊，比如是想听一句靠谱的话。写得很长，把自己的担心都摊开了。说白了，发完就一直刷新，比如越等越觉得自己是不是太矫情。",
        "The message was about being stuck between a master's and a job. In plain words, it was not casual chat—for example, I wanted one solid piece of advice. I wrote a long note and laid out all my worries. In plain words, after sending it I kept refreshing—for example, the longer I waited the more I doubted myself.",
    ),
    step(
        "Whether you finally received the reply",
        "后来有没有回",
        ["后来她回了，解释那段时间申请材料特别忙", "还约我见面把话说清楚"],
        [
            h("后来她回了，解释那段时间申请材料特别忙", "不是故意已读不回", "只是手头事堆满了"),
            h("还约我见面把话说清楚", "校园边走边听", "比线上几句更安心"),
        ],
        "后来她回了，解释那段时间申请材料特别忙。说白了，不是故意已读不回，比如只是手头事堆满了。还约我见面把话说清楚。说白了，校园边走边听，比如比线上几句更安心。",
        "She did reply later and explained she had been buried in application documents. In plain words, it was not intentional silence—for example, her hands were simply full. She also asked to meet and talk it through. In plain words, we walked on campus—for example, that felt safer than a few lines online.",
    ),
    step(
        "And explain how you felt about the experience",
        "感受",
        ["等待时又急又委屈", "弄清原因后能理解，也更珍惜她认真回应的方式"],
        [
            h("等待时又急又委屈", "大事没回音特别空", "会胡思乱想"),
            h("弄清原因后能理解，也更珍惜她认真回应的方式", "她宁可见面说透", "也不敷衍两句"),
        ],
        "等待时又急又委屈。说白了，大事没回音特别空，比如会胡思乱想。弄清原因后能理解，也更珍惜她认真回应的方式。说白了，她宁可见面说透，比如也不敷衍两句。",
        "While waiting I felt anxious and a bit hurt. In plain words, silence on a big topic feels empty—for example, your mind invents stories. After I understood why, I could accept it, and I valued how carefully she replied. In plain words, she would rather meet and talk it through—for example, than send two casual lines.",
    ),
]
CUE_MATERIALS["很久没收到回复的信息"] = {
    "openingEn": "I once sent a long message to my friend Yumeng and then received no reply for a long time.",
    "openingZh": "我曾给朋友雨萌发了一条很长的消息，却很久没收到回复。",
    "endingTip": "先急后懂：她忙完后当面说透，更显认真。",
    "sampleEn": (
        "I once sent a long message to my friend Yumeng and then received no reply for a long time. "
        "It was about whether I should do a master's or start working, so every hour of silence felt heavy and I kept refreshing my phone. "
        "She normally replies fast, which made the wait worse and made me invent bad stories in my head. "
        "Finally she explained she had been buried in her own application documents, not ignoring me on purpose. "
        "She also asked me to walk and talk on campus so we could go through it properly. "
        "I felt hurt at first, then relieved, because she chose to respond carefully instead of sending a rushed line. "
        "That experience taught me not to read the worst story into a delay."
    ),
    "sampleZh": "给雨萌发读硕纠结长消息却久等；她因申请忙迟回，后约见面说透。先急后理解。",
    "cueSteps": _s8,
    "applyOutline": outline_from_steps(_s8),
}

# ——— #9 名人出演的广告 ———
_s9 = [
    step(
        "Who the person is",
        "是谁",
        ["广告里的人是乒乓球运动员孙颖莎", "奥运后在国内特别有热度"],
        [
            h("广告里的人是乒乓球运动员孙颖莎", "很多人认得她的酒窝笑容", "不只是球迷才知道"),
            h("奥运后在国内特别有热度", "混双夺金印象深", "品牌也爱借这份熟悉感"),
        ],
        "广告里的人是乒乓球运动员孙颖莎。说白了，很多人认得她的酒窝笑容，比如不只是球迷才知道。奥运后在国内特别有热度。说白了，混双夺金印象深，比如品牌也爱借这份熟悉感。",
        "The person in the ad is table tennis player Sun Yingsha. In plain words, many people know her dimple smile—for example, not only sports fans. After the Olympics she became especially popular in China. In plain words, the mixed-doubles gold stuck in people's minds—for example, brands like that familiar warmth.",
    ),
    step(
        "Where you can see it",
        "在哪看到",
        ["地铁屏、短视频、朋友圈贴纸里都有", "不是只在电视正片里出现一次"],
        [
            h("地铁屏、短视频、朋友圈贴纸里都有", "通勤时一抬头就看见", "刷手机也会反复碰到"),
            h("不是只在电视正片里出现一次", "传播很碎、很密", "所以印象反而深"),
        ],
        "地铁屏、短视频、朋友圈贴纸里都有。说白了，通勤时一抬头就看见，比如刷手机也会反复碰到。不是只在电视正片里出现一次。说白了，传播很碎、很密，比如所以印象反而深。",
        "You can see it on subway screens, short-video apps, and even sticker packs in chats. In plain words, you look up on the commute and there it is—for example, scrolling your phone you hit it again. It is not a one-time TV spot. In plain words, the spread is small pieces everywhere—for example, that is why it sticks.",
    ),
    step(
        "What the advertisement is about",
        "广告讲什么",
        ["她代言一款运动饮料", "训练后微笑喝一口，强调活力和恢复"],
        [
            h("她代言一款运动饮料", "画面不复杂", "就是训练感+笑容"),
            h("训练后微笑喝一口，强调活力和恢复", "不硬吹黑科技", "更像“出完汗可以补一下”"),
        ],
        "她代言一款运动饮料。说白了，画面不复杂，比如就是训练感+笑容。训练后微笑喝一口，强调活力和恢复。说白了，不硬吹黑科技，比如更像“出完汗可以补一下”。",
        "She promotes a sports drink. In plain words, the images are simple—for example, training energy plus her smile. After a rally she drinks with a smile, stressing energy and recovery. In plain words, it does not oversell magic tech—for example, it feels like “after you sweat, you can refill a bit.”",
    ),
    step(
        "And explain how you feel about the advertisement",
        "我的感受",
        ["我觉得它自然，不假", "看完我会更想动一动，而不是只想买"],
        [
            h("我觉得它自然，不假", "人和产品贴合", "酒窝笑容也让人放松"),
            h("看完我会更想动一动，而不是只想买", "广告有时烦人", "这条至少传递了活力"),
        ],
        "我觉得它自然，不假。说白了，人和产品贴合，比如酒窝笑容也让人放松。看完我会更想动一动，而不是只想买。说白了，广告有时烦人，比如这条至少传递了活力。",
        "I feel the ad is natural, not fake. In plain words, the person fits the product—for example, the dimple smile also relaxes people. After watching it I want to move more, not only buy. In plain words, ads are often annoying—for example, this one at least passes on energy.",
    ),
]
CUE_MATERIALS["名人出演的广告"] = {
    "openingEn": "The advertisement that sticks in my mind stars table tennis player Sun Yingsha promoting a sports drink.",
    "openingZh": "我印象最深的广告，是孙颖莎代言的运动饮料。",
    "endingTip": "自然有活力，看完更想动一动。",
    "sampleEn": (
        "The advertisement that sticks in my mind stars table tennis player Sun Yingsha promoting a sports drink. "
        "After the Olympics she became extremely familiar in China, so the brand borrows that warm recognition. "
        "You can see the ad on subway screens, short-video apps, and even chat sticker packs, not only once on TV. "
        "In the commercial she finishes a training rally, smiles with her dimples, and drinks the product to show energy and recovery. "
        "It does not oversell magic technology; it feels like a simple refill after you sweat. "
        "I like it because it feels natural rather than fake, and after watching it I want to exercise a little, not only to buy a bottle. "
        "That is why this celebrity ad stayed in my mind longer than most commercials."
    ),
    "sampleZh": "孙颖莎运动饮料广告见于地铁与短视频；训练后带酒窝笑容喝一口。自然不假，看完更想运动。",
    "cueSteps": _s9,
    "applyOutline": outline_from_steps(_s9),
}

# ——— #10 拥有成功商业的人 ———
_s10 = [
    step(
        "Who this person is",
        "是谁",
        ["我想说的是我姨妈", "亲戚里做事最稳的一个"],
        [
            h("我想说的是我姨妈", "不是网红老板", "就是身边一个把小店做踏实的人"),
            h("亲戚里做事最稳的一个", "不爱吹牛", "但事情一件件落地"),
        ],
        "我想说的是我姨妈。说白了，不是网红老板，比如就是身边一个把小店做踏实的人。亲戚里做事最稳的一个。说白了，不爱吹牛，比如但事情一件件落地。",
        "The person is my aunt. In plain words, she is not an internet-famous boss—for example, she is someone nearby who runs a small shop steadily. She is one of the steadiest people in the family. In plain words, she does not boast—for example, she just gets things done one by one.",
    ),
    step(
        "How you got to know him/her",
        "怎么认识",
        ["她是亲戚，我从小看着她忙碌", "真正了解是假期帮她拆货摆架之后"],
        [
            h("她是亲戚，我从小看着她忙碌", "过年送礼常经过她的店", "大家会夸她会挑东西"),
            h("真正了解是假期帮她拆货摆架之后", "才看见日常有多细", "不是只会微笑收钱"),
        ],
        "她是亲戚，我从小看着她忙碌。说白了，过年送礼常经过她的店，比如大家会夸她会挑东西。真正了解是假期帮她拆货摆架之后。说白了，才看见日常有多细，比如不是只会微笑收钱。",
        "She is a relative, and I watched her busy from childhood. In plain words, we often passed her shop when buying festival gifts—for example, people praised her eye for presents. I really understood her work after helping unpack and display stock in the holidays. In plain words, that is when I saw how careful the daily work is—for example, it is not only smiling at the till.",
    ),
    step(
        "Why and how he/she started the business",
        "为何/如何开店",
        ["她觉得很多人送礼只看贵，不看是否安慰到人", "于是租了个不大的铺面，先从选品和陈列做起"],
        [
            h("她觉得很多人送礼只看贵，不看是否安慰到人", "考试季尤其明显", "她想做「买得安心、送得出手」的小店"),
            h("于是租了个不大的铺面，先从选品和陈列做起", "自己进货、自己摆", "假期亲戚帮忙，慢慢攒回头客"),
        ],
        "她觉得很多人送礼只看贵，不看是否安慰到人。说白了，考试季尤其明显，比如她想做「买得安心、送得出手」的小店。于是租了个不大的铺面，先从选品和陈列做起。说白了，自己进货、自己摆，比如假期亲戚帮忙，慢慢攒回头客。",
        "She felt many people only buy expensive gifts and ignore whether the gift really comforts someone. In plain words, that is obvious in exam season—for example, she wanted a shop where buying feels safe and gifting feels right. So she rented a small unit and started with stock and display. In plain words, she sourced and arranged things herself—for example, relatives helped in holidays while she slowly built regulars.",
    ),
    step(
        "What business he/she does",
        "做什么生意",
        ["店主打软萌、能安慰人的小礼物", "尤其是考试季卖得好的小熊一类"],
        [
            h("店主打软萌、能安慰人的小礼物", "货不在多，在选得准", "会问场合和预算再推荐"),
            h("尤其是考试季卖得好的小熊一类", "客人常说抱着心定一点", "回头客就这样来了"),
        ],
        "店主打软萌、能安慰人的小礼物。说白了，货不在多，在选得准，比如会问场合和预算再推荐。尤其是考试季卖得好的小熊一类。说白了，客人常说抱着心定一点，比如回头客就这样来了。",
        "The shop focuses on soft, comforting little gifts. In plain words, stock is not about quantity but careful choosing—for example, she asks about occasion and budget before recommending. Soft bears sell especially well in exam season. In plain words, customers say holding one settles them—for example, that is how regulars return.",
    ),
    step(
        "And explain why you think the business is successful",
        "为何算成功",
        ["我觉得成功在于懂情绪、服务耐心、回头客稳", "小店也能靠信任活得好"],
        [
            h("我觉得成功在于懂情绪、服务耐心、回头客稳", "不靠喊打折砸人", "靠客人愿意再来"),
            h("小店也能靠信任活得好", "假期看着流水和熟客名字", "我会觉得这份生意很踏实"),
        ],
        "我觉得成功在于懂情绪、服务耐心、回头客稳。说白了，不靠喊打折砸人，比如靠客人愿意再来。小店也能靠信任活得好。说白了，假期看着流水和熟客名字，比如我会觉得这份生意很踏实。",
        "I think the business is successful because she understands emotions, serves patiently, and keeps regulars. In plain words, she does not only shout discounts—for example, people come back because they trust her. A small shop can still do well on trust. In plain words, in the holidays I see steady sales and familiar names—for example, the business feels solid.",
    ),
]
CUE_MATERIALS["拥有成功商业的人"] = {
    "openingEn": "I'd like to talk about my aunt, who runs a small but steady gift boutique.",
    "openingZh": "我想说的是姨妈：她开了一家不大但很稳的精品礼品店。",
    "endingTip": "小店靠懂情绪和回头客，也算真成功。",
    "sampleEn": (
        "I'd like to talk about my aunt, who runs a small but steady gift boutique. "
        "I have known her all my life as a relative, but I really understood her work when I helped unpack and display stock in the holidays. "
        "She started the shop because she felt many people only buy expensive gifts and ignore whether the gift comforts someone. "
        "Now she sells soft comforting gifts, especially little bears that sell well in exam season, and she asks about occasion and budget before recommending anything. "
        "Customers feel respected, so they come back. "
        "I call the business successful because regulars return and trust her taste. "
        "It shows a small shop can grow on patience and understanding, not only on size or loud discounts."
    ),
    "sampleZh": "姨妈开精品礼品店；假期帮拆货才懂她有多细。主打安慰型礼物，考试季小熊好卖；靠耐心和回头客算成功。",
    "cueSteps": _s10,
    "applyOutline": outline_from_steps(_s10),
}
