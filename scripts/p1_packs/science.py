# -*- coding: utf-8 -*-
"""Science topic Freestyle packs."""


def register(_p):
    _p(
        "How does science affect your daily life?",
        "daily_tech_science",
        logic="先正面说会影响日常生活，再举手机地图/天气/地铁，补工作日频率与方便感受。",
        kitHint="本题切「出行与手机科技」：地图、天气、地铁系统，直接回答科学如何影响生活。",
        words={
            "正面回答": ["It affects me every day", "In small daily ways", "Through my phone and transport"],
            "来源或举例": ["phone maps", "weather apps", "subway systems", "online classes"],
            "频次": ["every weekday", "whenever I go out", "most mornings"],
            "感受": ["really convenient", "practical", "makes tasks faster"],
        },
        sample=(
            "It affects me every day through my phone and the subway. "
            "I use maps and weather apps before I go out, and trains also need modern systems. "
            "I notice this every weekday on campus. "
            "I find it really convenient in ordinary life."
        ),
        sampleZh=(
            "它每天都影响我，主要体现在手机和地铁上。"
            "出门前我会用地图和天气软件，火车也靠现代系统运行。"
            "上学的工作日我都能感觉到。"
            "我觉得这在日常生活里很方便。"
        ),
    )
    _p(
        "How does science affect your daily life?",
        "weather_search_tools",
        logic="先扣「影响生活」，再举查天气、搜索引擎、在线课等家里常用工具，补晚上/学习时频率与实用感受。",
        kitHint="本题切「家里常用小工具」：天气、搜索、在线课；和出行科技形成第二套答法，仍紧扣日常生活。",
        words={
            "正面回答": ["Yes, in small ways", "It helps at home and in study", "Through simple online tools"],
            "来源或举例": ["check the weather", "a search engine", "online classes", "look things up quickly"],
            "频次": ["most evenings", "when I do homework", "almost every day"],
            "感受": ["practical", "saves time", "really useful"],
        },
        sample=(
            "It affects my daily life in small but clear ways at home. "
            "I check the weather on my phone, use a search engine for homework, and take online classes when I need to. "
            "I do this most evenings after study. "
            "I find these simple tools practical and time-saving."
        ),
        sampleZh=(
            "它在家里也一点点影响着我的日常生活。"
            "我会查天气、用搜索引擎写作业，需要时也上网课。"
            "多数在学习后的晚上。"
            "我觉得这些小工具实用又省时间。"
        ),
    )
    _p(
        "When did you start to learn about science?",
        "school_science_lab",
        logic="先正面说小学/中学开始，再举科学课实验例子，补上课频率与好奇感受。",
        kitHint="本题切「学校实验课」：回答何时开始学科学，实验课是合法来源，不是硬套到生活影响题。",
        words={
            "正面回答": ["In primary school", "In secondary school", "Quite early"],
            "来源或举例": ["biology experiments", "science class", "simple school labs"],
            "频次": ["in science lessons every week", "when we had lab sessions"],
            "感受": ["keeps me curious", "feels practical", "interesting"],
        },
        sample=(
            "I started to learn about science in primary school. "
            "Later in secondary school we did simple biology experiments, which made the subject feel real. "
            "We had science lessons every week. "
            "I find those classes still keep me curious."
        ),
        sampleZh=(
            "我小学就开始学科学了。"
            "后来中学时我们做了简单的生物实验，让这门课变得具体。"
            "每周都有科学课。"
            "我觉得那些课现在仍让我保持好奇。"
        ),
    )
    _p(
        "When did you start to learn about science?",
        "space_docs_night",
        logic="先说学校入门时间，再补夜里看科普视频加深兴趣，说明晚上频率与轻松感受。",
        kitHint="本题切「课后科普视频」：开始学科学仍从学校说起，视频是第二套加深兴趣的细节。",
        words={
            "正面回答": ["In primary school", "From school, then videos", "Quite early"],
            "来源或举例": ["science class first", "space documentaries", "short science videos"],
            "频次": ["a few nights a week", "after homework"],
            "感受": ["interesting", "helps me chill out", "curious"],
        },
        sample=(
            "I started in primary school with simple science lessons. "
            "Later I also watched short space documentaries at night, which made me more curious. "
            "I do that a few nights a week after homework. "
            "I find it interesting and a soft break from study."
        ),
        sampleZh=(
            "我小学就在科学课里入门了。"
            "后来晚上也会看短一点的航天纪录片，让我更好奇。"
            "一周会看几个晚上，写完作业后。"
            "我觉得有意思，也是学习后的轻松休息。"
        ),
    )
    _p(
        "Which area of science interests you the most?",
        "school_science_lab",
        logic="先直接点出生物/实验，再说明课堂实验为何有趣，补上课场景与感受。",
        kitHint="本题切「生物实验」：回答最感兴趣的科学领域，课堂实验是正面例子。",
        words={
            "正面回答": ["Biology", "Hands-on experiments", "School lab science"],
            "来源或举例": ["biology experiments", "science class", "lab work"],
            "频次": ["in secondary-school lessons", "when we had labs"],
            "感受": ["keeps me curious", "clearer than pure theory"],
        },
        sample=(
            "Biology interests me the most. "
            "I liked simple experiments in science class because they made ideas easier to see. "
            "We did that in secondary-school lessons. "
            "I find hands-on science clearer than only reading theory."
        ),
        sampleZh=(
            "我对生物最感兴趣。"
            "我喜欢科学课里的简单实验，因为能把概念看得更清楚。"
            "中学课上常做。"
            "我觉得动手学科学比只读理论更清楚。"
        ),
    )
    _p(
        "Which area of science interests you the most?",
        "space_docs_night",
        logic="先点出太空/航天，再说明靠纪录片了解，补晚上观看频率与好奇感受。",
        kitHint="本题切「太空科普」：最感兴趣的领域是太空，用纪录片举例，不扯课堂实验。",
        words={
            "正面回答": ["Space science", "Astronomy", "Outer space"],
            "来源或举例": ["space documentaries", "videos about planets", "night-sky clips"],
            "频次": ["a few nights a week", "before I sleep"],
            "感受": ["exciting", "curious", "calming"],
        },
        sample=(
            "Space science interests me the most. "
            "I watch short documentaries about planets and stars when I want a calm break. "
            "I usually do this a few nights a week before sleep. "
            "I find it exciting and it keeps me curious."
        ),
        sampleZh=(
            "我对太空科学最感兴趣。"
            "想放松时会看行星、星星的短纪录片。"
            "一周大概几个晚上，睡前看。"
            "我觉得很有意思，也能保持好奇。"
        ),
    )
    _p(
        "Did you like science at school?",
        "school_science_lab",
        logic="先正面说喜欢，再举实验课例子，补上课频率与清晰/有趣感受。",
        kitHint="本题切「学校实验」：直接回答是否喜欢学校科学课。",
        words={
            "正面回答": ["Yes, I did", "Especially experiments", "I liked biology most"],
            "来源或举例": ["biology experiments", "science class", "lab sessions"],
            "频次": ["every week in secondary school", "when we had labs"],
            "感受": ["interesting", "keeps me curious", "clearer"],
        },
        sample=(
            "Yes, I did. I liked science at school, especially when we did simple biology experiments. "
            "Those classes happened every week in secondary school. "
            "I find experiments clearer and more interesting than only reading the book."
        ),
        sampleZh=(
            "喜欢。我喜欢学校的科学课，尤其是做简单生物实验的时候。"
            "中学每周都有。"
            "我觉得实验比只看书更清楚、更好玩。"
        ),
    )
    _p(
        "Did you like science at school?",
        "space_docs_night",
        logic="先说喜欢，再说明课堂之外还看科普视频，补晚上频率与好奇感受。",
        kitHint="本题切「课后科普」：喜欢学校科学，并用纪录片说明兴趣延续。",
        words={
            "正面回答": ["Yes, I did", "I liked it", "Science was interesting"],
            "来源或举例": ["science class", "space documentaries", "short science videos"],
            "频次": ["in school, then a few nights a week", "after homework"],
            "感受": ["curious", "interesting", "calming"],
        },
        sample=(
            "Yes, I liked science at school. "
            "After class I also watched short space documentaries, which kept me curious. "
            "I still watch them a few nights a week after homework. "
            "I find science interesting both in class and at home."
        ),
        sampleZh=(
            "喜欢。我喜欢学校的科学课。"
            "课后我还会看短一点的航天纪录片，保持好奇。"
            "现在一周还会看几个晚上。"
            "我觉得课堂和家里的科学都很有意思。"
        ),
    )
    _p(
        "What science programmes or videos do you enjoy?",
        "space_docs_night",
        logic="先点出航天/星空纪录片，再说明为何喜欢，补晚上观看频率与放松感受。",
        kitHint="本题切「航天纪录片」：直接回答喜欢的科学节目类型。",
        words={
            "正面回答": ["Space documentaries", "Short science videos", "Programmes about planets"],
            "来源或举例": ["space documentaries", "night-sky clips", "videos about stars"],
            "频次": ["a few nights a week", "before I sleep"],
            "感受": ["calming", "interesting", "helps me chill out"],
        },
        sample=(
            "I enjoy short space documentaries and videos about planets. "
            "They are easy to watch after study and still teach me something new. "
            "I usually watch them a few nights a week before sleep. "
            "I find them calming and interesting."
        ),
        sampleZh=(
            "我喜欢短一点的航天纪录片和行星视频。"
            "学习后也好看，还能学到一点新东西。"
            "一周大概几个晚上，睡前看。"
            "我觉得平静又有意思。"
        ),
    )
    _p(
        "What science programmes or videos do you enjoy?",
        "school_science_lab",
        logic="先说喜欢实验/生物类科普短片，再连到学校兴趣，补观看频率与清晰感受。",
        kitHint="本题切「实验类科普」：节目内容贴近课堂实验兴趣，仍回答「喜欢什么科学节目」。",
        words={
            "正面回答": ["Videos about experiments", "Biology clips", "Simple lab science videos"],
            "来源或举例": ["experiment videos", "biology clips", "school-style science shows"],
            "频次": ["at weekends", "when I revise science"],
            "感受": ["clear", "practical", "keeps me curious"],
        },
        sample=(
            "I enjoy short videos about experiments and biology. "
            "They remind me of science class and make ideas easier to understand. "
            "I watch them at weekends when I revise. "
            "I find them clear and practical."
        ),
        sampleZh=(
            "我喜欢实验和生物类的短视频。"
            "会让我想起科学课，也更容易懂。"
            "周末复习时会看。"
            "我觉得清楚又实用。"
        ),
    )
    _p(
        "What scientific discovery would you like to see in the future?",
        "space_docs_night",
        logic="先点出希望的太空/探索类发现，再说明为何关心，补平时关注方式与期待感受。",
        kitHint="本题切「太空探索」：未来想看到的科学发现与航天兴趣一致。",
        words={
            "正面回答": ["Safer space travel", "New planet discoveries", "Clearer space research"],
            "来源或举例": ["space documentaries", "news about planets", "research videos"],
            "频次": ["when I watch science videos", "a few times a month"],
            "感受": ["exciting", "hopeful", "curious"],
        },
        sample=(
            "I would like to see safer space travel and clearer discoveries about other planets. "
            "I already watch space documentaries, so this future feels exciting to me. "
            "I follow this kind of news a few times a month. "
            "I find it hopeful and curious."
        ),
        sampleZh=(
            "我希望看到更安全的太空旅行，以及对其他星球更清楚的发现。"
            "我本来就看航天纪录片，所以对这种未来很期待。"
            "一个月会关注几次相关新闻。"
            "我觉得充满希望，也很好奇。"
        ),
    )
    _p(
        "What scientific discovery would you like to see in the future?",
        "school_science_lab",
        logic="先点出医学/生物类发现，再连到学校兴趣，补关注频率与实用期待。",
        kitHint="本题切「生物/医学」：未来发现与课堂生物兴趣相关，仍直接回答题干。",
        words={
            "正面回答": ["Better medical discoveries", "Useful biology research", "Health science progress"],
            "来源或举例": ["biology lessons", "health science videos", "simple lab ideas"],
            "频次": ["when I read science news", "from time to time"],
            "感受": ["useful", "hopeful", "practical"],
        },
        sample=(
            "I would like to see better medical discoveries from biology research. "
            "Since I liked biology experiments at school, health science feels meaningful to me. "
            "I read this kind of news from time to time. "
            "I find that future useful and hopeful."
        ),
        sampleZh=(
            "我希望看到更多来自生物研究的医学发现。"
            "我以前喜欢学校生物实验，所以健康科学对我很有意义。"
            "我会偶尔看这类新闻。"
            "我觉得那种未来实用又有希望。"
        ),
    )
    _p(
        "What scientific discovery would you like to see in the future?",
        "daily_tech_science",
        logic="先点出清洁能源/日常科技类发现，再说明对生活的影响，补关注频率与方便期待。",
        kitHint="本题切「日常科技」：未来发现要能改善出行/手机生活，紧扣日常生活。",
        words={
            "正面回答": ["Cleaner energy tech", "Smarter daily tools", "Better transport systems"],
            "来源或举例": ["phone tools", "subway systems", "everyday technology"],
            "频次": ["in daily news", "when I use my phone"],
            "感受": ["convenient", "practical", "useful"],
        },
        sample=(
            "I would like to see cleaner energy and smarter daily tools for transport and phones. "
            "Science already affects my weekday maps and subway trips, so better tech would help a lot. "
            "I notice this topic in daily news. "
            "I find that kind of discovery practical and useful."
        ),
        sampleZh=(
            "我希望看到更清洁的能源，以及更聪明的出行和手机工具。"
            "科学已经影响我工作日的地图和地铁，更好的科技会很有帮助。"
            "日常新闻里常能看到这类话题。"
            "我觉得这种发现实用又有用。"
        ),
    )
    _p(
        "When did you start to learn about science?",
        "daily_tech_science",
        logic="先答中学开始把科学和日常工具联系起来，再举地图、天气和地铁，补工作日频率与实用感受。",
        kitHint="日常生活里的科技是入门场景，不要改成实验室。",
        words={
            "正面回答": ["In secondary school", "From daily tools", "Not only from books"],
            "来源或举例": ["phone maps", "a weather app", "the subway"],
            "频次": ["most mornings", "every weekday"],
            "感受": ["practical", "useful", "science felt real"],
        },
        sample=(
            "I started to connect science with real life in secondary school. "
            "Phone maps, the weather app and the subway showed me science in ordinary trips, not only in a textbook. "
            "I still check those tools most mornings before I go out. "
            "It feels practical, and that was when science began to feel useful."
        ),
        sampleZh=(
            "我是中学时开始把科学和真实生活连起来的。"
            "手机地图、天气软件和地铁，让我在普通出行里看到科学，不只是课本。"
            "现在多数早上出门前仍会看这些。"
            "很实用，也是从那时起我觉得科学有用。"
        ),
    )
    _p(
        "Which science subject is interesting to you?",
        "daily_tech_science",
        logic="先答日常工具背后的科学最有趣，再举天气和地图，补出门频率与清楚有用的感受。",
        kitHint="兴趣点是生活中的科技，不要改答生物实验。",
        words={
            "正面回答": ["Everyday science", "Weather and maps", "Tools I actually use"],
            "来源或举例": ["weather apps", "phone maps", "subway systems"],
            "频次": ["whenever I go out", "every weekday"],
            "感受": ["clear", "useful", "easy to notice"],
        },
        sample=(
            "The science behind everyday tools is the most interesting to me. "
            "Weather apps and phone maps are things I use, so the ideas feel real. "
            "I notice this every weekday when I go out. "
            "I find it clear and useful."
        ),
        sampleZh=(
            "我最感兴趣的是日常工具背后的科学。"
            "天气软件和手机地图是我真的在用的，所以那些道理很具体。"
            "每个工作日出门时都能感觉到。"
            "我觉得清楚，也很有用。"
        ),
    )
    _p(
        "Which science subject is interesting to you?",
        "school_science_lab",
        logic="先答生物最有趣，再举科学课实验看得见，补中学每周与仍然好奇的感受。",
        kitHint="课堂生物实验是兴趣科目，不要改成看纪录片。",
        words={
            "正面回答": ["Biology", "Hands-on science", "School experiments"],
            "来源或举例": ["simple lab work", "science class", "I could see the result"],
            "频次": ["every week in secondary school", "in lab sessions"],
            "感受": ["curious", "clearer than theory", "still interesting"],
        },
        sample=(
            "Biology is the most interesting science subject to me. "
            "Simple experiments in science class made the ideas easy to see. "
            "We did that every week in secondary school. "
            "I still feel curious about how living things work."
        ),
        sampleZh=(
            "对我来说最有趣的科学科目是生物。"
            "科学课上的简单实验让道理看得见。"
            "中学时几乎每周都做。"
            "我现在仍对生物怎么运作感到好奇。"
        ),
    )
    _p(
        "What kinds of interesting things have you done with science?",
        "daily_tech_science",
        logic="先答做过的是日常小事，再举用天气决定穿衣、用地图选地铁，补工作日过程与省时影响。",
        kitHint="做过的事是生活里的科技应用，禁止改成实验室。",
        words={
            "正面回答": ["Small daily things", "Not big projects", "Weather and routes"],
            "来源或举例": ["a weather app", "phone maps", "a faster subway line"],
            "频次": ["most weekdays", "before I leave"],
            "感受": ["saves time", "ordinary trips feel easier", "practical"],
        },
        sample=(
            "With science, I mostly do small daily things, not big projects. "
            "I use a weather app to decide what to wear, and maps to choose a faster subway route. "
            "I do that on most weekdays before I leave. "
            "That bit of science saves time and makes ordinary trips easier."
        ),
        sampleZh=(
            "跟科学相关的，我大多做日常小事，不是大项目。"
            "我会用天气软件决定穿什么，用地图选一条更快的地铁。"
            "多数工作日出门前都会做。"
            "这点科学应用能省时间，普通出行也更轻松。"
        ),
    )
    _p(
        "What kinds of interesting things have you done with science?",
        "school_science_lab",
        logic="先答学校做过简单生物实验，再写观察和记录，补实验课频率与更好记的感受。",
        kitHint="做过的事是课堂实验，和日常查天气区分开。",
        words={
            "正面回答": ["School experiments", "Simple biology labs", "Hands-on work"],
            "来源或举例": ["small samples", "science class", "we wrote down what we saw"],
            "频次": ["in lab sessions", "during secondary school"],
            "感受": ["easier to remember", "curious", "theory felt real"],
        },
        sample=(
            "At school I did simple biology experiments. "
            "We looked at small samples in science class and wrote down what we saw. "
            "That happened in lab sessions during secondary school. "
            "It made the theory easier to remember, and it kept me curious."
        ),
        sampleZh=(
            "在学校我做过简单的生物实验。"
            "科学课上我们看小样本，再把看到的记下来。"
            "中学的实验课会这样。"
            "理论更好记，我也一直觉得好奇。"
        ),
    )
    _p(
        "Do Chinese people often visit science museums?",
        "school_science_lab",
        logic="先答学生不常去、多是学校组织，再举科学课后的一次参观，补自己去过的次数与时间不够的感受。",
        kitHint="博物馆频率用学校集体参观说明，不要改成日常生活实验。",
        words={
            "正面回答": ["Not very often", "Mainly school trips", "Students are busy"],
            "来源或举例": ["after science class", "a class visit", "one organised trip"],
            "频次": ["once or twice in secondary school", "not a weekly habit"],
            "感受": ["interesting", "study takes most of the time", "worth going"],
        },
        sample=(
            "Not very often, I think. Many students only go when the school organises a trip. "
            "We visited a science museum once after science class, with the whole group. "
            "For me that was once or twice in secondary school. "
            "It was interesting, but daily study takes most of people's time."
        ),
        sampleZh=(
            "我觉得不常去。很多学生只在学校组织时才去。"
            "我们有一次科学课后，全班一起去了科技馆。"
            "我中学里大概也就一两次。"
            "挺有意思，但日常学习占了大部分时间。"
        ),
    )
    _p(
        "Do Chinese people often visit science museums?",
        "space_docs_night",
        logic="先答不算经常，很多人在家看科普片代替逛馆，再举自己晚上看航天片，补一周几次与仍然好奇的感受。",
        kitHint="纪录片是不去博物馆时的替代，题干仍是参观频率。",
        words={
            "正面回答": ["Not that often", "Videos at home are easier", "Museums are good but rare"],
            "来源或举例": ["short space documentaries", "science clips at night", "after homework"],
            "频次": ["a few nights a week at home", "museum maybe once a year"],
            "感受": ["still curious", "easier than a trip", "I learn something"],
        },
        sample=(
            "Not that often. A lot of people, including me, watch short science or space videos at home instead. "
            "A museum visit takes half a day, while a documentary is easy after homework. "
            "I watch those a few nights a week, and I might visit a museum once a year. "
            "I still feel curious, and the videos are the easier habit."
        ),
        sampleZh=(
            "不算经常。包括我在内，很多人在家看科学或航天短片来代替。"
            "逛一次博物馆要半天，纪录片写完作业就能看。"
            "我一周会看几个晚上，博物馆也许一年一次。"
            "我仍然好奇，但看片是更容易的习惯。"
        ),
    )
    _p(
        "Do you like science?",
        "daily_tech_science",
        logic="先答喜欢生活里能碰到的科学，原因是地图天气地铁好懂，补工作日频率与有用的感受。",
        kitHint="喜好落在日常科技，不要改成实验室爱好。",
        words={
            "正面回答": ["Yes, the everyday kind", "Maps and weather", "Not only theory"],
            "原因或时间": ["I meet it every day", "phones and the subway", "easy to understand"],
            "频次": ["most weekdays", "whenever I go out"],
            "感受": ["useful", "not hard", "practical"],
        },
        sample=(
            "Yes, I do, mainly the kind I meet every day. "
            "Maps, weather apps and the subway show science in ordinary life, so it is not hard to understand. "
            "I notice them on most weekdays. "
            "I feel they are useful."
        ),
        sampleZh=(
            "喜欢，主要是每天能碰到的那种。"
            "地图、天气软件和地铁把科学放在普通生活里，不难懂。"
            "多数工作日我都能注意到。"
            "我觉得很有用。"
        ),
    )
    _p(
        "Do you like science?",
        "school_science_lab",
        logic="先答喜欢动手做的科学，原因是实验能看见结果，补每周课与更有信心的感受。",
        kitHint="喜好来自学校实验课，和日常查地图区分开。",
        words={
            "正面回答": ["Yes, especially hands-on science", "Biology experiments", "I liked lab work"],
            "原因或时间": ["I could see the result", "science class", "at school"],
            "频次": ["every week", "in secondary school"],
            "感受": ["interested", "more confident", "clearer"],
        },
        sample=(
            "Yes, especially hands-on science. "
            "I liked biology experiments because I could see the result, not only read it. "
            "We had those lessons every week at school. "
            "I still feel interested, and a bit more confident with the subject."
        ),
        sampleZh=(
            "喜欢，尤其是动手做的科学。"
            "我喜欢生物实验，因为能看到结果，不只是读课文。"
            "在学校几乎每周都有这种课。"
            "我现在仍感兴趣，对这门课也更有信心一点。"
        ),
    )
    _p(
        "Do you like watching science TV programs?",
        "space_docs_night",
        logic="先答喜欢，再写晚上看短航天纪录片，补一周几个晚上与平静好奇的感受。",
        kitHint="电视节目具体是航天纪录片。",
        words={
            "正面回答": ["Yes, I like them", "Short space documentaries", "Easy to follow"],
            "原因或时间": ["at night after homework", "planets and rockets", "a calm break"],
            "频次": ["a few nights a week", "before sleep"],
            "感受": ["calm", "more curious", "interesting"],
        },
        sample=(
            "Yes, I like them. "
            "Short space documentaries are easy to follow at night, with planets and rockets. "
            "I watch them a few nights a week after homework. "
            "I feel calm, and more curious about space."
        ),
        sampleZh=(
            "喜欢。"
            "短的航天纪录片晚上很好跟，讲行星和火箭。"
            "写完作业后，一周会看几个晚上。"
            "我觉得平静，也对太空更好奇。"
        ),
    )
    _p(
        "Do you like watching science TV programs?",
        "daily_tech_science",
        logic="先答喜欢短节目，内容是天气和手机地图这类日常科学，补晚上查预报时顺带看的频率与实用感受。",
        kitHint="节目是日常生活科技，不要改成实验室或只讲航天片。",
        words={
            "正面回答": ["Yes, short ones", "Daily science", "Weather and maps"],
            "原因或时间": ["easier than long shows", "when I check the forecast", "in the evening"],
            "频次": ["most evenings", "a short clip"],
            "感受": ["practical", "easy to understand", "useful"],
        },
        sample=(
            "Yes, but I prefer short programmes about daily science. "
            "I like clips on weather and how phone maps work, because I use those tools myself. "
            "I watch one most evenings when I check the forecast. "
            "I find them practical and easier than long shows."
        ),
        sampleZh=(
            "喜欢，但我更喜欢讲日常科学的短节目。"
            "我会看天气、以及手机地图怎么工作的片段，因为我自己也用这些。"
            "多数晚上查预报时会看一条。"
            "很实用，也比很长的节目容易。"
        ),
    )
