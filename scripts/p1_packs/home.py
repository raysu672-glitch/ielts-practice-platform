# -*- coding: utf-8 -*-
"""Home & Accommodation Freestyle packs."""


def register(_p):
    # --- Do you live in a house or a flat? (shishi) ---
    _p(
        "Do you live in a house or a flat?",
        "dorm_apartment_life",
        logic="先直接说住宿舍还是租房，再举例说明位置与室友，补居住多久与踏实感受。",
        kitHint="本题切「居所类型」：dorm 或 rented flat，不要跑去聊整洁习惯。",
        words={
            "正面回答": ["a flat", "campus dorms", "a rented apartment"],
            "来源或举例": ["with my roommate", "a residential area", "10 minutes from the subway"],
            "频次": ["since I started university", "for about two years now"],
            "感受": ["practical", "loose and comfortable", "easy for commuting"],
        },
        sample=(
            "I live in a flat — well, campus dorms that work like a small flat with my roommate. "
            "It's in a residential area about 10 minutes' walk from the subway. "
            "I've been there since I started university, for about two years now. "
            "I find it practical and quite comfortable after classes."
        ),
        sampleZh=(
            "我住的是公寓——其实是和室友一起住的宿舍，跟小平层差不多。"
            "在居民区，离地铁走大概十分钟。"
            "上大学后就一直住那儿，快两年了。"
            "下课后住着挺实用、也蛮舒服的。"
        ),
    )
    _p(
        "Do you live in a house or a flat?",
        "tidy_desk_habit",
        logic="先答住所类型，再轻轻带到书桌角落是主要活动区，补晚上学习频率与顺手感受。",
        kitHint="整洁素材在本题只做「书桌角落」软性场景，主答仍是 house/flat。",
        words={
            "正面回答": ["a flat", "dorm rooms", "not a house"],
            "来源或举例": ["a desk corner", "two beds in one room", "storage boxes"],
            "频次": ["every evening before study", "most nights at the desk"],
            "感受": ["compact but workable", "helps me focus", "fine for a student"],
        },
        sample=(
            "I live in a flat, or more exactly a university dorm room with my roommate — not a house. "
            "My main spot at home is a desk corner where I keep books in small boxes. "
            "I sit there most evenings before I study. "
            "It's compact, but a clear desk still helps me focus."
        ),
        sampleZh=(
            "我住公寓，准确说是和室友的宿舍，不是独栋房子。"
            "家里我常待的是书桌那一角，书用小箱子收着。"
            "多数晚上学习前都会坐那儿。"
            "空间不大，但书桌干净时我更能集中。"
        ),
    )
    _p(
        "Do you live in a house or a flat?",
        "parents_tidy_home",
        logic="先答现在住 flat，再对比童年家里更像 house，补周末回家频率与想念感受。",
        kitHint="父母整理素材仅作童年家的柔和背景；现在仍是 flat/dorm 正面回答。",
        words={
            "正面回答": ["a flat now", "campus accommodation", "not a house anymore"],
            "来源或举例": ["childhood house with parents", "my own small room back then", "weekend visits home"],
            "频次": ["every month or so", "on longer holidays"],
            "感受": ["different but normal", "warmer at parents' place", "used to both"],
        },
        sample=(
            "I live in a flat on campus now, not a house. "
            "When I was a child we had a small house with my parents, and my mum kept everything neat there. "
            "I still go back every month or so on a longer weekend. "
            "Both feel normal — campus is practical, and home still feels warm."
        ),
        sampleZh=(
            "我现在住校内公寓，不是独栋房子。"
            "小时候和父母住过小房子，妈妈会把家里收拾得很整齐。"
            "大概每个月长一点的周末会回去一趟。"
            "两种生活都习惯——学校这边方便，家里仍很温馨。"
        ),
    )

    # --- Who do you live with? (shishi) ---
    _p(
        "Who do you live with?",
        "dorm_apartment_life",
        logic="直接点明室友姓名/关系，再补是否曾与校外租房同伴，最后说平时相处频率与感受。",
        kitHint="必须点名「和谁」：室友、父母等人物，不能只描述宿舍家具。",
        words={
            "正面回答": ["my roommate", "one classmate", "just the two of us"],
            "来源或举例": ["Li Wei from my major", "we share one dorm", "sometimes cook noodles together"],
            "频次": ["every night on campus", "most weekdays together"],
            "感受": ["easy to get along", "not lonely", "practical for study"],
        },
        sample=(
            "I live with my roommate Li Wei — he's from my major and we share one dorm. "
            "Sometimes we cook simple noodles together after evening classes. "
            "We're together most nights on campus during term time. "
            "It's easy to get along, and I don't feel lonely."
        ),
        sampleZh=(
            "我和室友李伟住一起，同专业，一个宿舍。"
            "晚上没课后有时会一起煮点面条。"
            "学期里大多数晚上都在一块儿。"
            "相处挺顺，也不觉得孤单。"
        ),
    )
    _p(
        "Who do you live with?",
        "tidy_desk_habit",
        logic="先答室友是谁，再提到俩人轮流收拾共用桌，补每晚习惯与少摩擦感受。",
        kitHint="仍先答「和谁住」；书桌整洁只是共同生活的细节。",
        words={
            "正面回答": ["my roommate", "two of us in the dorm", "no family on campus"],
            "来源或举例": ["we agreed to tidy the desk", "put textbooks away", "split small chores"],
            "频次": ["every night before sleep", "before long study sessions"],
            "感受": ["fewer small arguments", "respectful", "works for both"],
        },
        sample=(
            "I live with my roommate — just the two of us in the dorm, no family here. "
            "We agreed to clear the shared desk every night and put textbooks away. "
            "We do that before sleep or before a long study session. "
            "It keeps small arguments down and feels respectful."
        ),
        sampleZh=(
            "我和室友住，宿舍里就我们俩，家人不在这边。"
            "我们约好每晚收拾共用书桌，把课本收好。"
            "睡前或长时间学习前都会做。"
            "小摩擦少了，彼此也更尊重一点。"
        ),
    )
    _p(
        "Who do you live with?",
        "parents_tidy_home",
        logic="先说现在与室友住，童年曾与父母同住并点名妈妈，补假期回家与父母相处感受。",
        kitHint="对比童年父母家与现在室友；人物必须是父母/室友，不是房间摆设。",
        words={
            "正面回答": ["my roommate now", "my parents when I was young", "family back in my hometown"],
            "来源或举例": ["mum kept our rooms tidy", "dad worked nearby", "holiday visits"],
            "频次": ["every long holiday", "a few times a month by video"],
            "感受": ["warm at parents' home", "independent at dorm", "close to both"],
        },
        sample=(
            "Right now I live with my roommate on campus. "
            "As a child I lived with my parents — my mum mostly kept our rooms tidy and my dad worked nearby. "
            "I go back to see them every long holiday. "
            "The dorm feels independent, but I still feel close to my family."
        ),
        sampleZh=(
            "现在我与室友住在学校。"
            "小时候和父母住，妈妈主要收拾房间，爸爸在附近上班。"
            "每个长假期都会回去看他们。"
            "宿舍让我更独立，但和家人的联系仍然很近。"
        ),
    )

    # --- Which room in your home do you like best? (xihao) ---
    _p(
        "Which room in your home do you like best?",
        "dorm_apartment_life",
        logic="先点名最喜欢的房间/角落，再讲原因与常用时间，补频率与放松感受。",
        kitHint="必须答具体房间：书桌角、阳台等，不能把「整栋宿舍」当房间名。",
        words={
            "正面回答": ["the desk corner", "our little balcony", "the quiet side by the window"],
            "原因或时间": ["good light for reading", "after evening classes", "me time"],
            "频次": ["most evenings", "whenever I stay in"],
            "感受": ["loose and comfortable", "my own little space", "helps me unwind"],
        },
        sample=(
            "I like the desk corner by the window best — it's my own little space in the dorm. "
            "The light is good for reading after evening classes, so I can have some me time. "
            "I'm there most evenings when I don't go out. "
            "It feels loose and comfortable, and helps me unwind."
        ),
        sampleZh=(
            "我最喜欢窗边的书桌角，在宿舍里算我的小天地。"
            "傍晚课后光线适合看书，能有点自己的时间。"
            "不出去的话大多数晚上都在那儿。"
            "松弛舒服，也能缓一缓。"
        ),
    )
    _p(
        "Which room in your home do you like best?",
        "parents_tidy_home",
        logic="先说童年家里最喜欢的房间（如客厅/自己卧室），再讲妈妈收拾得干干净净的原因，补周末与温馨感受。",
        kitHint=" childhood 家的具体房间；整洁父母素材可作背景，房间名仍要清楚。",
        words={
            "正面回答": ["my bedroom at home", "the small living room", "the tidy side of our flat"],
            "原因或时间": ["mum kept it calm", "quiet on Sunday mornings", "childhood memories"],
            "频次": ["every time I visit", "on holidays at home"],
            "感受": ["warm", "organised", "relaxed"],
        },
        sample=(
            "I like my bedroom at my parents' place best, though I live on campus now. "
            "My mum always kept it calm and organised, so Sunday mornings there felt quiet. "
            "I still sleep there whenever I visit on holidays. "
            "It feels warm and relaxed, with childhood memories."
        ),
        sampleZh=(
            "我最喜欢我父母家的卧室，虽然平时住学校。"
            "妈妈总把那儿收拾得安静整齐，周日早上特别静。"
            "放假回家还是睡那间。"
            "温馨放松，也有很多童年记忆。"
        ),
    )
    _p(
        "Which room in your home do you like best?",
        "tidy_desk_habit",
        logic="直接答最喜欢书桌区，解释收拾干净才好学习，补每晚整理频率与专注感受。",
        kitHint="「书桌角/学习区」是合法房间答案；紧扣喜好与使用习惯。",
        words={
            "正面回答": ["the desk area", "my study corner", "where my laptop sits"],
            "原因或时间": ["a clear desk helps", "before homework every night", "less clutter"],
            "频次": ["every evening before study", "weekend mornings too"],
            "感受": ["practical", "easier to focus", "less stressed"],
        },
        sample=(
            "I like the desk area in our dorm best — it's basically my study corner. "
            "A clear desk helps me focus, so I put things away before homework every night. "
            "I tidy it every evening and sometimes on weekend mornings. "
            "I feel less stressed and it's practical for long assignments."
        ),
        sampleZh=(
            "最喜欢宿舍的书桌区，算我的学习角。"
            "桌面干净更好集中，所以每晚写作业前都会收一收。"
            "晚上基本都会整理，周末早上有时也会。"
            "压力小一点，写长作业也更顺手。"
        ),
    )

    # --- What kind of home would you like to have in the future? (xihao) ---
    _p(
        "What kind of home would you like to have in the future?",
        "dorm_apartment_life",
        logic="先描述理想住所类型与位置，再讲安静、近地铁等原因，补毕业后设想与期待感受。",
        kitHint="未来家：租房/小公寓近地铁，从 dorm 生活自然延伸。",
        words={
            "正面回答": ["a small rented flat", "near the subway", "a quiet residential area"],
            "原因或时间": ["after graduation", "easier commute", "a bit more space"],
            "频次": ["maybe in a few years", "when I start working"],
            "感受": ["independent", "practical", "comfortable"],
        },
        sample=(
            "I'd like a small rented flat near the subway in a quiet residential area. "
            "After graduation an easier commute matters, and I'd want a bit more space than a dorm. "
            "Maybe in a few years when I start working. "
            "It sounds independent, practical and comfortable."
        ),
        sampleZh=(
            "希望以后租一间离地铁近的小公寓，在安静的居民区。"
            "毕业后通勤很重要，也想比宿舍宽敞一点。"
            "大概几年后工作时会考虑。"
            "那样会更独立、实用也舒服。"
        ),
    )
    _p(
        "What kind of home would you like to have in the future?",
        "tidy_desk_habit",
        logic="先说要带书房/书桌的家，再解释整洁工作区的原因，补日常整理习惯与效率感受。",
        kitHint="未来家可强调「有书桌的书房」；仍是 home 题，不是纯整洁题。",
        words={
            "正面回答": ["a flat with a proper desk", "a small study room", "enough shelves"],
            "原因或时间": ["study and work from home", "keep things in order", "after university"],
            "频次": ["daily when I work", "evenings for side projects"],
            "感受": ["comfortable", "organised", "less messy"],
        },
        sample=(
            "I'd like a flat with a proper desk or even a small study corner, not just a bed and a chair. "
            "I may study or work from home after university, so I want shelves to keep things in order. "
            "I'd use it every day for notes and homework. "
            "A tidy corner would feel comfortable and less messy."
        ),
        sampleZh=(
            "希望以后住的公寓能有一张像样的书桌，甚至一小块学习角，而不是只有床和椅子。"
            "大学毕业后可能在家学习或工作，需要柜子把东西收整齐。"
            "每天都会用来看笔记和作业。"
            "整齐的一角会更舒服，也少乱糟糟的。"
        ),
    )
    _p(
        "What kind of home would you like to have in the future?",
        "parents_tidy_home",
        logic="先说想离父母不远的小家，再提干净温馨像童年家，补假期相聚频率与踏实感受。",
        kitHint="父母家记忆软化描绘「温馨整洁」，未来家仍是你自己的住所设想。",
        words={
            "正面回答": ["a small place not too far from parents", "clean and cosy", "my own flat"],
            "原因或时间": ["visit on weekends", "childhood home felt calm", "balance independence and family"],
            "频次": ["maybe Sunday lunch together", "long holidays at their place"],
            "感受": ["warm", "settled", "not too lonely"],
        },
        sample=(
            "I'd like my own small flat, not too far from my parents' hometown. "
            "A clean, cosy place would remind me of how calm their home felt when I was a child. "
            "I'd visit for Sunday lunch sometimes and stay longer in holidays. "
            "That balance feels warm and settled, not too lonely."
        ),
        sampleZh=(
            "想有自己的小公寓，离父母老家别太遠。"
            "干净温馨一点，像小时候家里那种安稳的感觉。"
            "也许周日一起吃午饭，长假多待几天。"
            "独立和亲情兼顾，踏实又不孤单。"
        ),
    )

    # --- What do you usually do at home in the evenings? (xingwei) ---
    _p(
        "What do you usually do at home in the evenings?",
        "dorm_apartment_life",
        logic="先概括晚上在家做什么，再讲原因与时间线（课后回宿舍），补习惯影响与放松感受。",
        kitHint="晚间宿舍生活：作业、聊天、简单做饭，扣「在家」而非外出通勤。",
        words={
            "正面回答": ["stay in the dorm", "homework and relax", "sometimes cook"],
            "原因": ["tired after classes", "save money", "quiet time"],
            "时间线+行为描述": ["come back around six", "shower, eat, then review notes", "chat with roommate"],
            "影响": ["keeps the day steady", "some me time", "ready for tomorrow"],
        },
        sample=(
            "I usually stay in the dorm in the evenings. "
            "I'm often tired after classes, so I save money and enjoy quiet time instead of going out. "
            "I come back around six, shower, eat something simple, review notes and chat with my roommate. "
            "It keeps my day steady and leaves me ready for tomorrow."
        ),
        sampleZh=(
            "晚上我多半待在宿舍。"
            "上完课挺累，也想省点钱，就在宿舍安静待着。"
            "大概六点回来，洗澡吃饭，看看笔记，和室友聊几句。"
            "一天节奏稳，也为明天做好准备。"
        ),
    )
    _p(
        "What do you usually do at home in the evenings?",
        "tidy_desk_habit",
        logic="先说晚上先收拾书桌再学习，再讲怕杂物分心的原因，补每晚流程与专注影响。",
        kitHint="收拾书桌是晚间行为的一部分，主答仍是「晚上在家做什么」。",
        words={
            "正面回答": ["tidy then study", "clear the desk first", "short break after dinner"],
            "原因": ["clutter distracts me", "roommate agreed", "easier to start homework"],
            "时间线+行为描述": ["after dinner about seven", "put books in boxes", "then one or two hours of study"],
            "影响": ["focus faster", "fewer conflicts", "sleep with a clear mind"],
        },
        sample=(
            "In the evening I usually tidy the desk and then study. "
            "Clutter distracts me, and my roommate agreed we should clear it first. "
            "After dinner, around seven, I put books in boxes and study for one or two hours. "
            "I focus faster and go to sleep with a clearer mind."
        ),
        sampleZh=(
            "晚上我通常先收拾书桌再学习。"
            "东西乱我会分心，室友也同意先清桌面。"
            "晚饭后大概七点，把书放进箱子，学一两个小时。"
            "更容易进入状态，睡前心里也清爽些。"
        ),
    )
    _p(
        "What do you usually do at home in the evenings?",
        "parents_tidy_home",
        logic="先说现在宿舍晚间学习与休息，对比童年在家帮妈妈收玩具，补假期在家晚间习惯与温馨影响。",
        kitHint="父母整理仅作童年晚间小事对比；当前答案仍是宿舍晚间 routine。",
        words={
            "正面回答": ["study and rest in the dorm", "on holidays help a bit at home", "watch something light"],
            "原因": ["assignments due", "childhood habit of small chores", "wind down"],
            "时间线+行为描述": ["evenings on campus: notes then videos", "at parents' home: put things away after dinner"],
            "影响": ["keeps family calm", "feels responsible", "relaxed before bed"],
        },
        sample=(
            "On campus I usually study a bit and then watch something light in the evening. "
            "At my parents' place on holidays I still put small things away after dinner, like I did as a kid when Mum asked me to. "
            "That old habit keeps their home calm, and I feel responsible. "
            "Either way I can relax properly before bed."
        ),
        sampleZh=(
            "在学校晚上一般会学一会儿，再看看轻松的视频。"
            "放假在父母家饭后还是会收拾小东西，像小时候妈妈让我收玩具那样。"
            "家里更清静，我也觉得有担当。"
            "不管怎样，睡前都能好好放松。"
        ),
    )

    # --- How is your home different from the one you lived in as a child? (duibi) ---
    _p(
        "How is your home different from the one you lived in as a child?",
        "dorm_apartment_life",
        logic="先总述现在宿舍与童年家的不同，再分述宿舍特点与父母家特点，补个人感受。",
        kitHint="对比「现在 flat/dorm」与「童年 house/家」；人物与空间都要点到。",
        words={
            "正面回答": ["quite different", "dorm now, family house before", "smaller but mine"],
            "选项1的特点与作用": ["campus dorm with roommate", "independent", "near class"],
            "选项2的特点与作用": ["parents' house", "more space", "family meals together"],
            "个人感受": ["freer now", "still miss home", "both suit their time"],
        },
        sample=(
            "It's quite different — I live in a campus dorm with a roommate now, but I grew up in my parents' house. "
            "The dorm is smaller and nearer class, so I feel freer and more independent day to day. "
            "Their house had more space and we always had family meals together. "
            "I still miss that warmth, but both homes suit their time in my life."
        ),
        sampleZh=(
            "很不一样——现在和室友住宿舍，小时候在父母家。"
            "宿舍更小、离课近，日常更自由独立。"
            "以前房子大，一家人经常一起吃饭。"
            "我还是会想家的温馨，但两个阶段都挺适合当时的我。"
        ),
    )
    _p(
        "How is your home different from the one you lived in as a child?",
        "tidy_desk_habit",
        logic="先答整体不同，再比「现在自己收书桌」与「童年家里较整齐」，补感受。",
        kitHint="整洁差异是对比的一个维度，仍要描述两处「家」本身。",
        words={
            "正面回答": ["I manage my own desk now", "Mum handled more before", "dorm vs childhood bedroom"],
            "选项1的特点与作用": ["roommate and shared desk", "tidy every night", "student life"],
            "选项2的特点与作用": ["parents' home", "mum cleaned more", "calmer weekends"],
            "个人感受": ["more responsible", "sometimes messy", "proud when it's clear"],
        },
        sample=(
            "My home today is a dorm with a shared desk, while childhood was my own bedroom at my parents' place. "
            "Now I tidy every night with my roommate; back then Mum handled most of the cleaning. "
            "The dorm fits busy student life; their place felt calmer on weekends. "
            "I'm more responsible now, and proud when the desk stays clear."
        ),
        sampleZh=(
            "现在是和室友共用书桌的宿舍，小时候是父母家的独立卧室。"
            "如今每晚和室友一起收；那时大多是妈妈打扫。"
            "宿舍配繁忙学业；老家周末更宁静。"
            "我现在更负责，桌面干净时也挺有成就感。"
        ),
    )
    _p(
        "How is your home different from the one you lived in as a child?",
        "parents_tidy_home",
        logic="先概括从父母家到宿舍的变化，再对比妈妈打理的家与自己独立住，补情感感受。",
        kitHint="父母整理视角突出「谁收拾」变化，但两个问题选项仍是两个「家」。",
        words={
            "正面回答": ["from parents' tidy house to dorm", "less help now", "more choices myself"],
            "选项1的特点与作用": ["dorm with roommate", "cook simple meals", "no parents nearby"],
            "选项2的特点与作用": ["mum kept rooms neat", "dad at home evenings", "family routine"],
            "个人感受": ["grown up", "occasionally homesick", "grateful for both"],
        },
        sample=(
            "Today I live in a dorm with a roommate and no parents nearby; as a child I was in my mum's tidy house with my dad home in the evenings. "
            "We cook simple meals ourselves now, while back then family routine meant Mum kept everything neat and we ate together. "
            "I feel more grown up, though sometimes a bit homesick. "
            "I'm grateful for both stages."
        ),
        sampleZh=(
            "现在和室友住宿舍，父母不在身边；小时候住在妈妈收拾得很整齐的家，爸爸晚上也常在家。"
            "如今自己煮简单饭，那时妈妈操持家务，一家人一起吃饭。"
            "觉得更长大了，偶尔也会想家。"
            "两个阶段我都很感激。"
        ),
    )

    # --- group D: Home & Accommodation ---
    _p(
        "Do you live in a house or an apartment?",
        "dorm_apartment_life",
        logic="先答住宿舍式公寓，再举和室友一起搬入，补学期多数晚上与觉得实用。",
        kitHint="住哪用宿舍，书桌整洁不要出现。",
        words={
            "正面回答": ["An apartment", "A campus dorm", "Not a house"],
            "来源或举例": ["with my roommate", "like a small flat", "since university"],
            "频次": ["most nights during term"],
            "感受": ["practical", "comfortable enough", "fine after class"],
        },
        sample=(
            "I live in an apartment — well, a campus dorm that is like a small flat. "
            "I moved in with my roommate when I started university. "
            "I stay there most nights during term. "
            "It feels practical and comfortable enough after class."
        ),
        sampleZh=(
            "我住公寓——其实是像小套间的宿舍。"
            "上大学时和室友一起搬进去的。"
            "学期里多数晚上都住那儿。"
            "下课后觉得实用，也够舒服。"
        ),
    )
    _p(
        "Do you live in a house or an apartment?",
        "parents_tidy_home",
        logic="先答现在住宿舍不是房子，再对比父母的小房子只在假期住，补一年一两次与两边的感受。",
        kitHint="父母家是另一处住所，不写书桌整洁抢戏。",
        words={
            "正面回答": ["A dorm now", "Not a house", "Parents live in a house"],
            "来源或举例": ["a small house", "only on holidays", "their home"],
            "频次": ["once or twice a year"],
            "感受": ["fine for study", "their home feels warm", "both are normal"],
        },
        sample=(
            "At the moment I live in a dorm, not a house. "
            "My parents live in a small house, and I only stay with them on holidays. "
            "I go back once or twice a year. "
            "The dorm is fine for study, and their home still feels warm."
        ),
        sampleZh=(
            "我现在住宿舍，不是房子。"
            "父母住一栋小房子，我只在假期回去住。"
            "一年大概回去一两次。"
            "宿舍适合学习，他们那儿仍然很暖。"
        ),
    )
    _p(
        "Do you live with anyone else? Why/Why not?",
        "dorm_apartment_life",
        logic="先答和室友住，原因是离课近也更省钱，补学期多数晚上与不孤单。",
        kitHint="和谁住必须点出室友，不要写书桌。",
        words={
            "正面回答": ["Yes, my roommate", "We share a dorm", "Not alone"],
            "来源或举例": ["close to class", "cheaper than renting alone", "one dorm"],
            "频次": ["most nights in term time"],
            "感受": ["easy to get along", "not lonely", "practical"],
        },
        sample=(
            "Yes, I live with my roommate. "
            "We share a campus dorm because it is close to class and cheaper than renting alone. "
            "We are there together most nights in term time. "
            "It is easy to get along, and I don't feel lonely."
        ),
        sampleZh=(
            "是的，我和室友住。"
            "我们合住宿舍，因为离上课近，也比一个人租房便宜。"
            "学期里多数晚上都在一起。"
            "相处不难，我也不觉得孤单。"
        ),
    )
    _p(
        "Do you live with anyone else? Why/Why not?",
        "parents_tidy_home",
        logic="先答学期和室友、假期和父母，再说明两边原因，补一年两次回家与宿舍实用、父母家更暖。",
        kitHint="和谁住分成室友与父母，整洁不抢主线。",
        words={
            "正面回答": ["A roommate in term", "My parents on holidays", "Yes, with someone"],
            "来源或举例": ["campus dorm", "go back home", "family house"],
            "频次": ["most nights at school", "about twice a year at home"],
            "感受": ["dorm is practical", "home feels warmer", "I like both"],
        },
        sample=(
            "In term time I live with one roommate in the dorm. "
            "On holidays I go back and live with my parents. "
            "That is about twice a year. "
            "I like both: the dorm is practical, and home with my parents feels warmer."
        ),
        sampleZh=(
            "学期里我和一个室友住宿舍。"
            "假期回去和父母住。"
            "大概一年两次。"
            "两边我都喜欢：宿舍实用，和父母在一起更暖。"
        ),
    )
    _p(
        "Do you like the place you currently live in? Why/Why not?",
        "dorm_apartment_life",
        logic="先答喜欢，原因是安静居民区里的宿舍方便休息，补每天晚上与上完课能歇的感受。",
        kitHint="喜欢现在的宿舍，不写书桌。",
        words={
            "正面回答": ["Yes, I do", "I like the dorm", "It's OK for me"],
            "原因或时间": ["quiet residential area", "close enough for class", "a place to rest"],
            "频次": ["every evening after lectures"],
            "感受": ["comfortable", "I can rest", "fine after a long day"],
        },
        sample=(
            "Yes, I do. "
            "It is a campus dorm in a quiet residential area, close enough for class. "
            "I stay there every evening after lectures. "
            "I feel comfortable, and I can rest there after a long day."
        ),
        sampleZh=(
            "喜欢。"
            "是安静居民区里的宿舍，上课也够近。"
            "每天下课晚上都住那儿。"
            "觉得舒服，忙完一天能在那儿休息。"
        ),
    )
    _p(
        "Do you like the place you currently live in? Why/Why not?",
        "parents_tidy_home",
        logic="先答大体喜欢宿舍，但更喜欢回去时的父母家，补一年两次长假与两边感受。",
        kitHint="比较现在的宿舍和父母家，不展开打扫。",
        words={
            "正面回答": ["Mostly yes", "The dorm is OK", "I like my parents' home more"],
            "原因或时间": ["fine for study", "warmer when I visit", "longer holidays"],
            "频次": ["about twice a year"],
            "感受": ["practical", "warmer at home", "I like both in different ways"],
        },
        sample=(
            "Mostly yes. I live in a dorm now, and it is OK for study, but I still like my parents' home more when I visit. "
            "I go back on longer holidays, about twice a year. "
            "The dorm is practical, and their place feels warmer."
        ),
        sampleZh=(
            "大体喜欢。我现在住宿舍，学习够用，但回去时还是更喜欢父母家。"
            "长假会回去，大概一年两次。"
            "宿舍实用，他们那儿更暖。"
        ),
    )
    _p(
        "What do you usually do in your flat?",
        "dorm_apartment_life",
        logic="先答通常学习一会儿再休息，原因是宿舍够安静，补多数晚上吃饭看笔记与能早点睡。",
        kitHint="做什么用宿舍晚上的活动，不写整理书桌。",
        words={
            "正面回答": ["Study a little, then rest", "Eat and review notes", "Stay in"],
            "原因": ["quiet enough after class", "I can finish small homework", "no need to go out"],
            "时间线+行为描述": ["most evenings", "a simple meal with my roommate", "look at notes"],
            "影响": ["quiet time", "sleep earlier", "ready for the next day"],
        },
        sample=(
            "I usually study a little, then rest. "
            "The dorm is quiet enough after class, so I can finish small homework there. "
            "Most evenings I eat a simple meal with my roommate and look at my notes. "
            "It gives me some quiet time and helps me sleep earlier."
        ),
        sampleZh=(
            "我通常学一会儿，然后休息。"
            "下课后宿舍够安静，小作业可以在那儿做完。"
            "多数晚上我和室友吃顿简单的饭，再看一看笔记。"
            "有段安静时间，也能早点睡。"
        ),
    )
    _p(
        "What do you usually do in your flat?",
        "parents_tidy_home",
        logic="先答吃饭、给父母打电话、早睡，原因是房子小，补工作日晚饭后打电话与休息更好。",
        kitHint="父母只作晚上打电话的对象，不写书桌整洁。",
        words={
            "正面回答": ["Eat, call my parents, sleep", "Simple evenings", "Not much else"],
            "原因": ["the flat is small", "I don't go out much", "I want a quiet night"],
            "时间线+行为描述": ["after dinner", "most weekdays", "chat on the phone then sleep"],
            "影响": ["a bit like their house", "I rest better", "the evening feels warm"],
        },
        sample=(
            "I usually eat, call my parents, and go to bed early. "
            "The flat is small, so I don't do much else at home. "
            "After dinner on most weekdays I chat with them on the phone and then sleep. "
            "It makes the evening feel a bit like being at their house, and I rest better."
        ),
        sampleZh=(
            "我通常吃饭、给父母打电话，然后早睡。"
            "房子不大，在家也做不了太多别的。"
            "多数工作日晚饭后和他们聊一会儿，再睡觉。"
            "晚上有点像在他们家里，我也能休息得更好。"
        ),
    )
    _p(
        "What do you think makes a place comfortable to live in?",
        "dorm_apartment_life",
        logic="先答安静和离课近，再举自己的宿舍，补多数晚上能写作业睡觉与觉得放松。",
        kitHint="舒服的标准来自宿舍生活，不写书桌。",
        words={
            "正面回答": ["A quiet room", "A short walk to class", "Rest matters"],
            "举例或原因": ["my dorm", "a residential area", "after lectures"],
            "作用或影响": ["finish homework", "sleep on time", "most nights"],
            "感受": ["relaxed", "it works for me", "comfortable"],
        },
        sample=(
            "I think a quiet room and a short walk to class make a place comfortable. "
            "My dorm is in a residential area, and I can rest there after lectures. "
            "That helps me finish homework and sleep on time most nights. "
            "I feel relaxed, so the place works for me."
        ),
        sampleZh=(
            "我觉得房间安静、上课走得近，住着才舒服。"
            "我的宿舍在居民区，下课后能在那儿歇。"
            "这样多数晚上能写完作业并按时睡。"
            "我觉得放松，所以这地方适合我。"
        ),
    )
    _p(
        "What do you think makes a place comfortable to live in?",
        "parents_tidy_home",
        logic="先答人比家具重要，再举父母家一起吃饭，补每次假期回去都能感到与更安心。",
        kitHint="舒服来自和父母在一起，不写打扫书桌。",
        words={
            "正面回答": ["The people", "Not the furniture", "A warm home"],
            "举例或原因": ["eat together at my parents' home", "simple evenings in the dorm", "family"],
            "作用或影响": ["I notice it on holidays", "makes me calmer", "I feel looked after"],
            "感受": ["warm", "calmer", "looked after"],
        },
        sample=(
            "For me, it is the people, not the furniture. "
            "At my parents' home we eat together, and the house feels warm, so I try to keep evenings simple in my dorm too. "
            "I notice that every time I go back on holidays. "
            "It makes me calmer, and I feel looked after."
        ),
        sampleZh=(
            "对我来说是人，不是家具。"
            "在父母家我们一起吃饭，房子很暖，所以宿舍里我也会把晚上过得简单一点。"
            "每次假期回去都能感觉到。"
            "这让我更安心，也觉得有人照顾。"
        ),
    )
    _p(
        "Do you prefer living in a house or an apartment?",
        "dorm_apartment_life",
        logic="先答现阶段更喜欢公寓宿舍，再比宿舍近课与房子更大但远，补个人觉得宿舍更实用。",
        kitHint="对比公寓宿舍和房子，不写书桌。",
        words={
            "正面回答": ["An apartment for now", "My campus dorm", "Not a house yet"],
            "选项1的特点与作用": ["close to class", "study or rest every evening", "practical for a student"],
            "选项2的特点与作用": ["a house is bigger", "better for a family", "far from school"],
            "个人感受": ["the dorm feels practical", "fine while I study", "house can wait"],
        },
        sample=(
            "I prefer an apartment for now, like my campus dorm. "
            "It is close to class, and I can study or rest there every evening. "
            "A house is bigger and better for a family, but it would be far from school for me. "
            "Personally, the dorm feels more practical while I am a student."
        ),
        sampleZh=(
            "我现阶段更喜欢公寓，比如学校宿舍。"
            "离上课近，每天晚上可以学习或休息。"
            "房子更大，也更适合一家人，但对我来说离学校远。"
            "就我个人而言，当学生时宿舍更实用。"
        ),
    )
    _p(
        "Do you prefer living in a house or an apartment?",
        "parents_tidy_home",
        logic="先答长远更喜欢父母那样的房子，再比家里一起吃饭更暖、宿舍现在更近学校，补个人更有家的感觉。",
        kitHint="房子用父母家，公寓用现在的宿舍，不写整洁。",
        words={
            "正面回答": ["A house long term", "Like my parents' home", "Apartment only for now"],
            "选项1的特点与作用": ["warmer house", "we eat together", "on holidays"],
            "选项2的特点与作用": ["dorm is near school", "easier for study", "practical now"],
            "个人感受": ["more at home in their house", "both have a use", "I prefer the house later"],
        },
        sample=(
            "I prefer a house, like my parents' home, if I think long term. "
            "Their house is warmer, and we eat together when I visit on holidays. "
            "An apartment or dorm is easier now because it is near school. "
            "Still, I feel more at home in their house."
        ),
        sampleZh=(
            "如果看长远，我更喜欢房子，像父母家那样。"
            "他们的房子更暖，假期回去我们会一起吃饭。"
            "公寓或宿舍现在更方便，因为离学校近。"
            "不过我还是觉得在他们家里更像家。"
        ),
    )