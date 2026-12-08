# -*- coding: utf-8 -*-
"""Teachers and Secondary school Freestyle packs."""


def register(_p):
  # --- Teachers ---
    _p(
        "What makes someone a good teacher?",
        "patient_teacher_help",
        logic="先点耐心与讲清楚，再举课后答疑例子，说常见场景与感激感受。",
        kitHint="耐心老师：好老师=讲解+鼓励，library 料勿硬套。",
        words={
            "正面回答": ["Patience", "Clear explanations", "Encouragement"],
            "来源或举例": ["after-class help", "step by step", "no rushing"],
            "频次": ["often before exams", "when topics were hard"],
            "感受": ["less stressed", "motivated", "respected"],
        },
        sample=(
            "I think patience and clear explanations make a good teacher. "
            "In secondary school one teacher stayed after class to explain ideas step by step without rushing us. "
            "That happened often before exams when topics were hard. "
            "I felt less stressed and more motivated — I really respected that teacher."
        ),
        sampleZh=(
            "我觉得耐心和讲清楚是好老师的关键。"
            "中学有一位老师课后留下来，一步一步讲，不催我们。"
            "难题多、考前尤其常见。"
            "压力小了很多，也更有动力——我很敬重那位老师。"
        ),
    )
    _p(
        "What makes someone a good teacher?",
        "study_library_classes",
        logic="先答会引导自学与用好图书馆的老师好，再举借书、翻实体书例子，说频率与成长感受。",
        kitHint="图书馆料=好老师鼓励阅读习惯，扣老师品质非只讲自己学习。",
        words={
            "正面回答": ["Guides self-study", "Pushes good habits", "Uses real books"],
            "来源或举例": ["library tasks", "flip through books", "after-class reading lists"],
            "频次": ["weekly reading", "before essays"],
            "感受": ["more independent", "deeper thinking", "grateful"],
        },
        sample=(
            "A good teacher also guides students to study by themselves and use the library well. "
            "One lecturer gave us short reading lists and told us to flip through real books, not only slides. "
            "We did that weekly before essays. "
            "It made me more independent and I am grateful for that habit."
        ),
        sampleZh=(
            "好老师还会引导自学、用好图书馆。"
            "有一位老师开短书单，让我们翻实体书，不全靠幻灯片。"
            "写论文前每周都会这样安排。"
            "我更独立了，也很感激这习惯。"
        ),
    )
    _p(
        "Have you ever wanted to be a teacher?",
        "patient_teacher_help",
        logic="先如实答短暂想过/没坚定想过，再连受到耐心老师影响的例子，说当年情境与感受。",
        kitHint="耐心榜样：是否想过当老师=被好老师触动，非图书馆主线。",
        words={
            "正面回答": ["Briefly", "Not seriously", "Maybe when I was younger"],
            "来源或举例": ["helpful teacher", "explaining to classmates", "after-school tutoring"],
            "频次": ["once in junior high", "a short phase"],
            "感受": ["admiring", "realised it is hard work", "chose another path"],
        },
        sample=(
            "Briefly, when I was younger — not seriously long term. "
            "A patient teacher who helped after class made me think teaching could be meaningful. "
            "I even tried explaining homework to classmates for a short phase in junior high. "
            "I admired the job, but I soon realised how tiring it is and chose another path."
        ),
        sampleZh=(
            "小时候短暂想过——不是长期的坚定计划。"
            "一位课后耐心讲解的老师让我觉得教书很有意义。"
            "初中有一阵子我还给同学讲过作业。"
            "我很钦佩这职业，但很快发现很累，就走了别的路。"
        ),
    )
    _p(
        "Have you ever wanted to be a teacher?",
        "study_library_classes",
        logic="先答没特别想当，但欣赏会带学生去图书馆的老师，再举例，说频率与尊重感受。",
        kitHint="图书馆视角：不想当老师但佩服引路型老师。",
        words={
            "正面回答": ["Not really", "Respect them", "Prefer studying"],
            "来源或举例": ["library sessions", "research skills", "quiet study corners"],
            "频次": ["a few times a term", "for big projects"],
            "感受": ["good example", "still a student myself", "thankful"],
        },
        sample=(
            "Not really — I prefer being a student myself. "
            "Still, I respect teachers who lead library sessions and show us how to find sources. "
            "That happened a few times a term for big projects. "
            "They were good examples for me, and I am thankful, but I never wanted the job full time."
        ),
        sampleZh=(
            "没有特别想——我更喜欢自己当学生。"
            "但我佩服会带大家去图书馆、教查资料的老师。"
            "大作业前一学期会碰到几次。"
            "他们是榜样，我也很感激，可从没想过全职当老师。"
        ),
    )
    _p(
        "What kind of teacher do you learn best from?",
        "patient_teacher_help",
        logic="先答从耐心、愿意复述的老师学得最好，再举课堂例子，说频率与轻松感受。",
        kitHint="学习偏好=耐心讲解型老师。",
        words={
            "正面回答": ["Patient", "Repeats calmly", "Checks understanding"],
            "来源或举例": ["simple examples", "extra minutes after class", "encouraging tone"],
            "频次": ["throughout secondary school", "especially maths"],
            "感受": ["less afraid to ask", "catch up faster", "confident"],
        },
        sample=(
            "I learn best from patient teachers who repeat ideas calmly and check if we understand. "
            "My maths teacher used simple examples and waited extra minutes after class for questions. "
            "That style ran through secondary school, especially in maths. "
            "I was less afraid to ask and caught up faster — I felt more confident."
        ),
        sampleZh=(
            "我从耐心、愿意平静重复并确认听懂的老师那里学得最好。"
            "数学老师爱用简单例子，课后还多留几分钟答疑。"
            "中学阶段一直如此，数学课尤甚。"
            "敢问问题了，跟上也快——更有信心。"
        ),
    )
    _p(
        "What kind of teacher do you learn best from?",
        "study_library_classes",
        logic="先答喜欢会布置深度阅读、带队进图书馆的老师，再举例，说频率与钻研感受。",
        kitHint="学习偏好=引导查阅、自学型老师。",
        words={
            "正面回答": ["Guides research", "Library trips", "Clear reading tasks"],
            "来源或举例": ["flip books", "note-taking tips", "essay feedback"],
            "频次": ["each major essay", "before presentations"],
            "感受": ["think deeper", "skills last longer", "enjoy class more"],
        },
        sample=(
            "I learn best from teachers who guide research and actually take us to the library. "
            "They show how to flip through books, take notes, and turn reading into essay feedback. "
            "I met that style before each major essay and presentation. "
            "I think deeper and the skills last longer — I enjoy those classes more."
        ),
        sampleZh=(
            "我最适应会带查资料、真把我们带进图书馆的老师。"
            "他们教怎么翻书、做笔记，把阅读变成作文反馈。"
            "大论文、展示前常常会这样。"
            "想得深，技能也更持久——我更喜欢这类课。"
        ),
    )
    _p(
        "Who was your favourite teacher when you were at school?",
        "patient_teacher_help",
        logic="先点名喜欢的耐心老师，再说明科目与课后帮助，说相处频率与感激感受。",
        kitHint="最喜欢的老师=耐心品质主线。",
        words={
            "正面回答": ["My maths teacher", "Very patient", "Always fair"],
            "原因或时间": ["stayed after class", "simple explanations", "secondary school"],
            "频次": ["a few times a week", "near exams"],
            "感受": ["trusted her", "grades improved", "still remember"],
        },
        sample=(
            "My favourite was a very patient maths teacher in secondary school. "
            "She stayed after class with simple explanations, and she was always fair when we made mistakes. "
            "I saw her extra help a few times a week near exams. "
            "I trusted her, my grades improved, and I still remember her tone."
        ),
        sampleZh=(
            "我最喜欢的是中学一位很有耐心的数学老师。"
            "她课后留下来用简单方式讲，我们犯错她也公平对待。"
            "考前一周能见她几次额外辅导。"
            "我信她，成绩也上去了，还记得她说话的样子。"
        ),
    )
    _p(
        "Who was your favourite teacher when you were at school?",
        "study_library_classes",
        logic="先答最喜欢会带大家去图书馆的语文老师/通识老师，再举阅读任务，说频率与启发感受。",
        kitHint="最喜欢=引阅读习惯的老师，library 料作老师品质。",
        words={
            "正面回答": ["Chinese teacher", "Loved reading", "Library lover"],
            "原因或时间": ["reading lists", "quiet library hour", "wrote comments on essays"],
            "频次": ["every two weeks", "through junior high"],
            "感受": ["like reading more", "felt cared for", "warm memory"],
        },
        sample=(
            "My favourite teacher was a Chinese teacher who loved reading and took us to the library. "
            "She gave short reading lists and wrote careful comments on our essays. "
            "We had a quiet library hour every two weeks through junior high. "
            "She helped me like reading more, and I felt cared for."
        ),
        sampleZh=(
            "我最喜欢的是一位爱阅读的语文老师，常带我们进图书馆。"
            "她开短书单，作文评语写得很细。"
            "初中每两周会有一节安静阅读时间。"
            "让我更爱看书，也觉得被关心。"
        ),
    )
    _p(
        "In what way has your favourite teacher helped you?",
        "patient_teacher_help",
        logic="先答帮我在难题前保持耐心与信心，再举课后辅导例子，说持续影响。",
        kitHint="老师帮助=耐心辅导带来的信心。",
        words={
            "正面回答": ["Built confidence", "Taught patience", "Explained again"],
            "原因或时间": ["before exams", "when I fell behind", "secondary school"],
            "频次": ["weekly help", "whole semester"],
            "感受": ["less scared of maths", "study habits improved", "grateful"],
        },
        sample=(
            "My favourite teacher helped me stay patient and confident when topics were hard. "
            "Before exams, when I fell behind, she explained things again until I nodded. "
            "That support lasted a whole semester, almost weekly. "
            "I became less scared of maths and my study habits improved — I am still grateful."
        ),
        sampleZh=(
            "最喜欢的老师帮我在难题前保持耐心和信心。"
            "考前掉队时，她会一遍遍讲到点头为止。"
            "差不多一个学期，每周都有这种支持。"
            "我不那么怕数学了，学习习惯也好起来——一直很感激。"
        ),
    )
    _p(
        "In what way has your favourite teacher helped you?",
        "study_library_classes",
        logic="先答教我自学查资料与做笔记，再举图书馆任务，说对大学学习的持续影响。",
        kitHint="老师帮助=阅读习惯与方法，非主课内容复述。",
        words={
            "正面回答": ["Research skills", "Note-taking", "Independent reading"],
            "原因或时间": ["library tasks", "essay season", "after class tips"],
            "频次": ["each term", "before big assignments"],
            "感受": ["ready for university", "less reliant on slides", "thankful"],
        },
        sample=(
            "She helped me learn to find sources and take useful notes on my own. "
            "Library tasks before big assignments forced me to flip through real books, not only copy slides. "
            "That happened each term in essay season. "
            "I felt more ready for university and less reliant on PowerPoints — still thankful."
        ),
        sampleZh=(
            "她教会我自己找资料、做有用的笔记。"
            "大作业前的图书馆任务逼着我翻实体书，不能只会抄幻灯片。"
            "每个学期写论文季都会这样。"
            "感觉更适应大学学习，不那么依赖 PPT——还是很感谢她。"
        ),
    )
    _p(
        "How has the way teachers teach changed since you were a child?",
        "patient_teacher_help",
        logic="先答现在更注重互动与个别关注，再对比小时候照本宣科，说个人感受。",
        kitHint="教学法对比：过去 lecturing vs 现在耐心互动。",
        words={
            "正面回答": ["More interaction", "Less one-way lecture", "Slower pace for weak students"],
            "选项1的特点与作用": ["today: quizzes in class", "small groups", "after-class chat"],
            "选项2的特点与作用": ["childhood: chalk and listen", "fewer questions", "bigger classes"],
            "个人感受": ["less boring", "still uneven", "better for me"],
        },
        sample=(
            "Teaching feels more interactive now — teachers slow down for weak students and chat after class. "
            "Today we get in-class quizzes and small groups, not only chalk and listen. "
            "When I was a child lessons were more one-way and fewer students dared to ask. "
            "Classes are less boring for me now, though quality is still uneven."
        ),
        sampleZh=(
            "现在上课互动更多——老师会放慢照顾落后的同学，课后也聊。"
            "有课堂小测、小组，不全是对着黑板听。"
            "小时候更像单向讲授，敢提问的人少。"
            "我觉得没那么枯燥了，不过好坏老师差距还是有。"
        ),
    )
    _p(
        "How has the way teachers teach changed since you were a child?",
        "study_library_classes",
        logic="先答如今线上线下资料更多，但仍要进馆阅读；再对比童年只有纸质，说个人感受。",
        kitHint="对比：现在数字资源 vs 以前实体书，老师角色变引路人。",
        words={
            "正面回答": ["More online", "Still need libraries", "Guides instead of only talking"],
            "选项1的特点与作用": ["now: slides, videos, apps", "homework on phones"],
            "选项2的特点与作用": ["childhood: textbooks only", "copy from blackboard"],
            "个人感受": ["handy but easy to get distracted", "like teachers who still use books"],
        },
        sample=(
            "Teachers use more slides and videos now, but good ones still ask us to read real books. "
            "We often get homework on apps, while when I was a child we mostly used textbooks and copied from the board. "
            "Teachers guide us more and talk less for a whole lesson. "
            "It is handy, but easy to get distracted — I still like teachers who take us to the library."
        ),
        sampleZh=(
            "老师现在更多用幻灯片和视频，好的仍会让我们读实体书。"
            "作业常在手机应用里交，小时候多半翻教材、抄板书。"
            "老师更多是引导，而不是整节课一直讲。"
            "方便，但也容易分心——我还是喜欢会带我们去图书馆的老师。"
        ),
    )

  # --- Secondary school ---
    _p(
        "Do you still keep in touch with your classmates from secondary school?",
        "school_choir_songs",
        logic="先答还联系几位合唱过的同学，再举节日群聊/聚会例子，说频率与怀念感受。",
        kitHint="合唱班同学：保持联系=音乐课圈子。",
        words={
            "正面回答": ["A few close ones", "WeChat group", "Not everyone"],
            "来源或举例": ["choir classmates", "festival songs", "graduation photos"],
            "频次": ["a few times a year", "long holidays"],
            "感受": ["warm", "busy now", "good memories"],
        },
        sample=(
            "I still keep in touch with a few classmates from our school choir. "
            "We have a small WeChat group and sometimes meet for milk tea during long holidays. "
            "That is only a few times a year — campus life is busy now. "
            "It feels warm and brings back good memories of those festival songs."
        ),
        sampleZh=(
            "还和几位合唱团同学有联系。"
            "有个小微信群，长假有时约奶茶。"
            "一年就几次——现在校园生活忙。"
            "挺温暖，也想起当年排节日歌的日子。"
        ),
    )
    _p(
        "Do you still keep in touch with your classmates from secondary school?",
        "school_science_lab",
        logic="先答和做实验的同桌仍偶尔联系，再举讨论升学例子，说频率与友谊感受。",
        kitHint="科学课同桌：联系=实验课小伙伴。",
        words={
            "正面回答": ["Yes, my lab partner", "Sometimes online", "Not a big group"],
            "来源或举例": ["science projects", "exam revision", "university choices"],
            "频次": ["every few months", "around New Year"],
            "感受": ["supportive", "different cities", "still close"],
        },
        sample=(
            "Yes — mainly my science lab partner from secondary school. "
            "We still message about university choices and laugh about old experiments that almost failed. "
            "We chat every few months, often around New Year. "
            "We live in different cities now, but it still feels close and supportive."
        ),
        sampleZh=(
            "有——主要是中学科学实验的搭档。"
            "还会聊升学选择，也会笑差点搞砸的旧实验。"
            "几个月聊一次，过年前后常联系。"
            "现在在异地，但还是很亲近、互相打气。"
        ),
    )
    _p(
        "Do you still keep in touch with your classmates from secondary school?",
        "yellow_bike_gift",
        logic="先答会和一起骑车上学的几位同学偶尔联系，再举群发骑行照片例子，说频率与亲近感。",
        kitHint="黄自行车：联系=骑车通勤小圈子。",
        words={
            "正面回答": ["A small circle", "Still say hi", "Mainly online"],
            "来源或举例": ["rode yellow bike together", "rainy days stories", "class group chat"],
            "频次": ["a few messages a month", "summer holidays"],
            "感受": ["friendly", "busy schedules", "shared jokes"],
        },
        sample=(
            "I keep in touch with a small circle who used to ride to school with me on my yellow bike. "
            "We drop memes in the class group chat and compare busy schedules in summer. "
            "Maybe a few messages a month — not daily. "
            "It stays friendly with shared jokes about rainy rides."
        ),
        sampleZh=(
            "还和几个当年一起骑车上学的小伙伴有联系。"
            "在班级群里发梗图，暑假会比谁更忙。"
            "一个月几条消息，不是天天聊。"
            "挺友好，也还会提起雨天骑车那些事。"
        ),
    )
    _p(
        "Is there anything you miss about your secondary school?",
        "school_choir_songs",
        logic="先答想念合唱排练和齐唱氛围，再举具体场景，说怀念频率与心情。",
        kitHint="校园合唱：想念=课后排练齐心感。",
        words={
            "正面回答": ["Choir practice", "Simple songs", "Team feeling"],
            "来源或举例": ["music room", "festival performance", "classmates singing"],
            "频次": ["every week back then", "before Spring Festival"],
            "感受": ["nostalgic", "less pressure", "happy noise"],
        },
        sample=(
            "I miss choir practice and the happy noise when classmates sang together. "
            "We rehearsed simple songs every week in the music room before festivals. "
            "That rhythm is gone at university where everyone is busier. "
            "I feel nostalgic — those afternoons had less pressure."
        ),
        sampleZh=(
            "想念合唱排练和大家一齐唱的声音。"
            "音乐节目前每周在音乐教室练简单的歌。"
            "大学各忙各的，那种节奏没了。"
            "挺怀旧——那时下午没那么大压力。"
        ),
    )
    _p(
        "Is there anything you miss about your secondary school?",
        "school_science_lab",
        logic="先答想念亲手做实验的兴奋，再举有趣失败例子，说对现在学习的对比感受。",
        kitHint="科学实验：想念=动手的课堂乐趣。",
        words={
            "正面回答": ["Hands-on labs", "Curious class", "Fun failures"],
            "来源或举例": ["biology class", "colour changes", "group reports"],
            "频次": ["monthly labs", "exam terms"],
            "感受": ["more alive than slides", "simpler life", "still smile"],
        },
        sample=(
            "I miss the excitement of hands-on science labs — colour changes and messy notes felt more alive than slides. "
            "Our group reports sometimes failed in funny ways, but we laughed and fixed them. "
            "We had labs about monthly, heavier near exams. "
            "Life felt simpler then, and I still smile when I remember."
        ),
        sampleZh=(
            "想念亲手做实验的兴奋——颜色变化、乱七八糟的笔记比幻灯片生动。"
            "小组报告有时搞笑地失败，但我们笑着改。"
            "大概每月一次实验，考前更密。"
            "那时生活简单些，想起来还会笑。"
        ),
    )
    _p(
        "Is there anything you miss about your secondary school?",
        "yellow_bike_gift",
        logic="先答想念骑车上学的自由，再举黄自行车与校门口例子，说天气细节与感受。",
        kitHint="黄自行车：想念=骑车通勤的自由感。",
        words={
            "正面回答": ["Cycling freedom", "Short commute", "Fresh air"],
            "来源或举例": ["yellow bike", "school gate", "avoid traffic"],
            "频次": ["almost daily", "even light rain"],
            "感受": ["independent", "convenient", "miss that routine"],
        },
        sample=(
            "I miss the freedom of cycling to school on my small yellow bike. "
            "The ride to the gate was short, with fresh air and no rush-hour bus squeeze. "
            "I did it almost daily, even in light rain some days. "
            "It felt independent and convenient — I miss that routine now."
        ),
        sampleZh=(
            "想念骑黄色小自行车上学的自由。"
            "到校门路程短，有风、不用挤公交。"
            "差不多每天，小雨天有时也骑。"
            "觉得独立又方便——现在挺想念这节奏。"
        ),
    )
    _p(
        "What was your secondary school like?",
        "school_choir_songs",
        logic="先总体描述普通市立中学，再突出音乐课与合唱活跃，说整体氛围感受。",
        kitHint="学校画像=有合唱氛围的中学。",
        words={
            "正面回答": ["Medium-sized", "Friendly", "Active music classes"],
            "原因或时间": ["children's songs", "year shows", "normal timetable"],
            "频次": ["music once a week", "choir after lunch sometimes"],
            "感受": ["lively", "not fancy", "warm classmates"],
        },
        sample=(
            "It was a medium-sized local school — not fancy, but friendly. "
            "Music class was lively; we learned children's songs and sometimes practised after lunch for shows. "
            "We had music once a week with a normal heavy timetable besides. "
            "Classmates were warm, and the place felt lively rather than stressful."
        ),
        sampleZh=(
            "一所普通规模的市立中学——不豪华，但挺友好。"
            "音乐课很活跃，学儿歌，有时午休后排节目。"
            "每周一堂音乐课，其他课表照常很满。"
            "同学热情，整体气氛活泼，不算压抑。"
        ),
    )
    _p(
        "What was your secondary school like?",
        "school_science_lab",
        logic="先描述重视理科实验的学校，再举实验室与竞赛例子，说氛围感受。",
        kitHint="学校画像=实验条件不错的中学。",
        words={
            "正面回答": ["Science-focused", "Decent labs", "Hard-working"],
            "原因或时间": ["biology experiments", "science weeks", "exam pressure"],
            "频次": ["labs monthly", "science club Fridays"],
            "感受": ["busy", "curious crowd", "competitive but fair"],
        },
        sample=(
            "My secondary school was hard-working with decent science labs. "
            "We did biology experiments monthly and had science weeks with posters in the corridor. "
            "A small science club met on Fridays when exams allowed. "
            "It was busy and a bit competitive, but teachers were fair and students were curious."
        ),
        sampleZh=(
            "我的中学挺用功，实验条件也还可以。"
            "每月有生物实验，科学周走廊贴海报。"
            "不忙考试时有小科学社周五活动。"
            "节奏紧、有点竞争，但老师公平，同学也好奇心强。"
        ),
    )
    _p(
        "What was your secondary school like?",
        "yellow_bike_gift",
        logic="先答校门近、骑车同学多的学校，再写停车区与早晨场景，说整体感受。",
        kitHint="学校画像=骑车上学常见的校园氛围。",
        words={
            "正面回答": ["Near a main road", "Lots of cyclists", "Open gate mornings"],
            "原因或时间": ["bike racks full", "yellow bikes common", "short distance"],
            "频次": ["every morning rush", "after-school rides"],
            "感受": ["energetic", "convenient area", "less sleepy"],
        },
        sample=(
            "It sat near a main road, and lots of students cycled in every morning — bike racks were often full. "
            "The open gate at rush hour felt energetic, with yellow bikes lined up like mine. "
            "Distances were short, so riding was normal after school too. "
            "The area was convenient and mornings felt less sleepy than on a long bus ride."
        ),
        sampleZh=(
            "学校在主干道旁，早上很多人骑车来，车棚常满。"
            "高峰时校门敞开很热闹，一排排小黄车，我的也在里面。"
            "路不远，放学骑车也普遍。"
            "交通方便，早上比坐长途公交精神。"
        ),
    )
    _p(
        "What was your favourite subject at secondary school?",
        "school_choir_songs",
        logic="先答最喜欢音乐课，再说明合唱快乐与不费心的原因，说上课频率与感受。",
        kitHint="最喜欢科目=音乐/合唱，扣 secondary school Q。",
        words={
            "正面回答": ["Music", "Choir time", "Easy to enjoy"],
            "原因或时间": ["sing with friends", "festival shows", "less exam fear"],
            "频次": ["weekly lessons", "extra practice before shows"],
            "感受": ["relaxed", "confident on stage", "happy"],
        },
        sample=(
            "Music was my favourite — singing with friends felt relaxed compared with heavy exam subjects. "
            "We prepared simple choir songs for festivals, which gave me confidence on stage. "
            "Lessons were weekly, with extra practice before shows. "
            "I felt happy there, not afraid of tests."
        ),
        sampleZh=(
            "最喜欢音乐——和朋友唱歌比应试课轻松。"
            "为节日排合唱，上台也有信心。"
            "每周一堂，演出前加练。"
            "在那里很开心，不怕测验。"
        ),
    )
    _p(
        "What was your favourite subject at secondary school?",
        "school_science_lab",
        logic="先答最喜欢科学/生物，再举实验例子说明兴趣来源，说频率与好奇感受。",
        kitHint="最喜欢科目=科学实验兴趣。",
        words={
            "正面回答": ["Biology", "Science", "Hands-on class"],
            "原因或时间": ["colour experiments", "see results fast", "patient teacher"],
            "频次": ["science every week", "labs monthly"],
            "感受": ["curious", "proud of reports", "less boring"],
        },
        sample=(
            "Biology was my favourite because experiments showed results quickly — colour changes made ideas real. "
            "A patient science teacher let us retry when we failed, so labs felt less boring. "
            "We had science every week with labs about monthly. "
            "I stayed curious and proud when our group reports worked."
        ),
        sampleZh=(
            "最喜欢生物——实验很快就看到结果，颜色一变概念就活了。"
            "科学老师耐心，失败还能重做，实验不腻。"
            "每周有科学课，大概每月一次实验。"
            "保持好奇，小组报告成功时特别有成就感。"
        ),
    )
    _p(
        "What was your favourite subject at secondary school?",
        "yellow_bike_gift",
        logic="先答最喜欢体育或课外骑行情形，但用骑车上学活力说清楚对学校的喜爱，仍扣「科目/校园生活」。",
        kitHint="骑车活力：最喜欢=体育/活动课带来与骑车类似的放松（学校生活细节答 Q）。",
        words={
            "正面回答": ["PE", "Outdoor energy", "Break from desks"],
            "原因或时间": ["cycled to school", "fresh after riding", "team games"],
            "频次": ["twice a week PE", "daily bike commute"],
            "感受": ["awake", "less stiff", "fun"],
        },
        sample=(
            "PE was my favourite subject because it woke me up after cycling to school. "
            "Team games outdoors were a fun break from desks, especially after morning rides on my yellow bike. "
            "We had PE twice a week plus my daily bike commute. "
            "I felt awake, less stiff, and actually looked forward to class."
        ),
        sampleZh=(
            "最喜欢体育——骑车到学校后再上体育课特别精神。"
            "户外运动是对着课桌的调节，尤其早上骑小黄车来之后。"
            "每周两节体育，加上每天骑车通勤。"
            "人清醒、身子不僵，还挺期待上课。"
        ),
    )
    _p(
        "How did you usually spend your breaks at school?",
        "school_choir_songs",
        logic="先答课间常和同学哼歌或排练，再写走廊/音乐教室场景，说习惯影响。",
        kitHint="行为习惯：课间=哼唱排练。",
        words={
            "正面回答": ["Hummed songs", "Quick choir practice", "With close friends"],
            "原因": ["music show coming", "needed a break", "small group fun"],
            "时间线+行为描述": ["finish class", "walk to music room", "ten-minute rehearsal", "grab water"],
            "影响": ["less sleepy", "bond with classmates", "ready for shows"],
        },
        sample=(
            "I usually spent breaks humming songs or doing quick choir practice with close friends. "
            "A show was always coming, and singing woke me up more than sitting. "
            "We finished class, walked to the music room for ten minutes, then grabbed water before the bell. "
            "It bonded us and kept us ready for performances."
        ),
        sampleZh=(
            "课间常跟熟友哼歌或短排练。"
            "演出总在下一场，唱歌比干坐着醒神。"
            "下课走去音乐教室练十分钟，再抢在铃响前喝水。"
            "感情更近，演出也更跟得上。"
        ),
    )
    _p(
        "How did you usually spend your breaks at school?",
        "school_science_lab",
        logic="先答课间会讨论实验或看标本，再写走廊聊天链，说对成绩与兴趣的影响。",
        kitHint="课间=聊实验、看笔记，科学课堂延伸。",
        words={
            "正面回答": ["Talked about labs", "Checked notes", "Asked teacher quick questions"],
            "原因": ["exam soon", "curious results", "group report due"],
            "时间线+行为描述": ["open notebook", "compare colour changes", "line up at office"],
            "影响": ["clearer reports", "less panic", "science stayed fun"],
        },
        sample=(
            "I usually discussed labs or compared notes with classmates during breaks. "
            "We were curious about colour changes and nervous before group reports. "
            "We opened notebooks in the corridor, then sometimes lined up at the teacher's office with quick questions. "
            "Breaks made reports clearer and kept science fun instead of panicky."
        ),
        sampleZh=(
            "课间常跟同学聊实验、对笔记。"
            "好奇颜色变化，也怕小组报告。"
            "走廊摊开本子，有时去办公室门口排队问老师。"
            "课间把报告理清楚，科学课好玩而不是慌。"
        ),
    )
    _p(
        "How did you usually spend your breaks at school?",
        "yellow_bike_gift",
        logic="先答课间去车棚看车或和同学聊骑行，再写十分钟动线，说提神影响。",
        kitHint="课间骑车圈：行为链=车棚+短聊。",
        words={
            "正面回答": ["Bike shed", "Short walks", "Chat about rides"],
            "原因": ["needed fresh air", "rain coming", "fix a chain"],
            "时间线+行为描述": ["run downstairs", "check yellow bike", "talk at gate", "back before bell"],
            "影响": ["awake for next class", "small freedom", "closer friends"],
        },
        sample=(
            "I usually ran to the bike shed during breaks to check my yellow bike or chat about rides. "
            "Fresh air woke me up, and friends warned each other when rain was coming. "
            "Downstairs, a quick look at the chain, talk at the gate, then back before the bell — only ten minutes. "
            "I felt awake for the next class and enjoyed that small freedom with closer friends."
        ),
        sampleZh=(
            "课间常跑下车棚看小黄车，或聊骑车的事。"
            "透口气醒神，朋友也会互相提醒要下雨。"
            "下楼看一下链条，门口聊几句，铃响前赶回教室——就十分钟。"
            "下节课精神些，那点自由也拉近了朋友。"
        ),
    )
    _p(
        "How are secondary schools today different from when you were there?",
        "school_choir_songs",
        logic="先答如今更重视素质与社团但时间仍紧，再对比当年合唱机会，说个人感受。",
        kitHint="对比：现在社团资源 vs 当年简单合唱。",
        words={
            "正面回答": ["More clubs", "Still exam-heavy", "Better equipment maybe"],
            "选项1的特点与作用": ["today: maker clubs, streaming shows", "parents pay for tutors"],
            "选项2的特点与作用": ["my time: simple choir", "fewer facilities", "less homework online"],
            "个人感受": ["mixed", "kids still stressed", "music access improved"],
        },
        sample=(
            "Schools today offer more clubs and better gear for shows, but exams still dominate. "
            "Students stream performances online, while we only had a simple choir and a rusty piano. "
            "Parents pay heavily for tutors now; homework arrives on apps instead of paper. "
            "I feel mixed — music access improved, yet kids look just as stressed."
        ),
        sampleZh=(
            "现在学校社团更多、演出设备更好，但考试压力仍大。"
            "学生能把演出上网，我们只有简单合唱和老钢琴。"
            "家长砸钱补课，作业也走 App 了。"
            "感受复杂——音乐资源好了，孩子看着一样紧绷。"
        ),
    )
    _p(
        "How are secondary schools today different from when you were there?",
        "school_science_lab",
        logic="先答实验数字化更多但动手机会应保留，再对比自己当年的实验室，说看法。",
        kitHint="对比：现在虚拟实验 vs 当年动手 lab。",
        words={
            "正面回答": ["More simulations", "Safer labs", "Still need hands-on"],
            "选项1的特点与作用": ["today: VR demos", "online pre-labs", "stricter safety"],
            "选项2的特点与作用": ["my time: real flames", "handwritten logs", "smaller kits"],
            "个人感受": ["progress but balance", "hope they keep real tests", "interesting change"],
        },
        sample=(
            "Science teaching today uses more simulations and online pre-labs, with stricter safety rules. "
            "Students may watch VR demos before touching equipment. "
            "When I was there we had real flames, handwritten logs, and smaller kits but more smell and fun. "
            "Progress is clear, though I hope schools still keep real tests — the change is interesting."
        ),
        sampleZh=(
            "现在科学课更多模拟和线上预习，安全规定也更严。"
            "学生可能先戴 VR 看演示再摸器材。"
            "我那会儿是真火、手写记录、套件小但味道足、也好玩。"
            "进步明显，但希望别丢掉真做实验——这变化挺有意思。"
        ),
    )
    _p(
        "How are secondary schools today different from when you were there?",
        "yellow_bike_gift",
        logic="先答现在电动车与门禁更多，骑车入校政策变严，再对比当年自由骑车，说感受。",
        kitHint="对比：现在交通/门禁 vs 当年骑车自由。",
        words={
            "正面回答": ["Stricter gates", "More e-bikes", "Helmet rules"],
            "选项1的特点与作用": ["today: register bikes", "security cards", "shared bikes outside"],
            "选项2的特点与作用": ["my time: yellow bike at gate", "park anywhere", "shorter commutes"],
            "个人感受": ["safer maybe", "less romantic", "understand the rules"],
        },
        sample=(
            "Gates and traffic rules feel stricter now — students register bikes and wear helmets more often. "
            "Shared bikes pile up outside, while e-bikes buzz past the security card readers. "
            "When I was there I parked my yellow bike freely near the gate and commuted in minutes. "
            "It may be safer today, but less romantic — still, I understand why rules tightened."
        ),
        sampleZh=(
            "现在校门和交规更严——自行车要登记，头盔也更常见。"
            "校门口堆着共享单车，电动车嗡嗡过门禁。"
            "我那会儿小黄车随便停门口，几分钟就到。"
            "也许更安全，但没那么浪漫了——规矩变严我也理解。"
        ),
    )

    # ---- Secondary school：group A ----
    _p(
        "Do you remember your first day at secondary school?",
        "yellow_bike_gift",
        logic="先答记得很清楚，再写那天早上骑妈妈买的黄色小自行车到校门，补课上紧张但下午就还好的感受。",
        kitHint="自行车只说明第一天怎么到校，主线是记得开学第一天。",
        words={
            "正面回答": ["Yes, quite clearly", "I remember that morning", "First day stands out"],
            "来源或举例": ["small yellow bike", "mum bought it", "got to the gate early"],
            "频次": ["that one morning", "the first day", "I was early"],
            "感受": ["nervous in class", "OK by the afternoon", "a new start"],
        },
        sample=(
            "Yes, I remember my first day at secondary school quite clearly. "
            "That morning I rode a small yellow bike my mum had bought me, and I got to the gate early. "
            "I was nervous in class, but the ride itself was fine. "
            "It felt like a new start, and I was OK by the afternoon."
        ),
        sampleZh=(
            "记得，中学第一天我记得挺清楚。"
            "那天早上我骑妈妈买的黄色小自行车，很早就到了校门口。"
            "上课有点紧张，但骑车那段还好。"
            "像是一个新开始，到下午我就平静了。"
        ),
    )
    _p(
        "Do you remember your first day at secondary school?",
        "study_library_classes",
        logic="先答记得，再写坐在新教室、同学带路并一起找图书馆，补那天又长又忙与先紧张后有兴趣的感受。",
        kitHint="教室和图书馆是第一天的场景，不要答成现在的学习日常。",
        words={
            "正面回答": ["Yes, I remember", "A new classroom", "I didn't know the way"],
            "来源或举例": ["a classmate showed me", "we found the library", "next class"],
            "频次": ["that morning", "the whole first day", "one long day"],
            "感受": ["nervous at first", "busy", "interested by the afternoon"],
        },
        sample=(
            "Yes, I remember my first day at secondary school. "
            "I sat in a new classroom and did not know where to go for the next class. "
            "A classmate showed me the rooms, and later we found the library together. "
            "The day felt long and busy. I was nervous at first, but interested by the afternoon."
        ),
        sampleZh=(
            "记得，中学开学第一天我还记得。"
            "我坐在新教室里，不知道下一节课该去哪。"
            "一位同学带我认了教室，后来我们一起找到了图书馆。"
            "那天又长又忙。一开始紧张，到下午就觉得有意思了。"
        ),
    )
    _p(
        "Were there any subjects that you found difficult at secondary school?",
        "study_library_classes",
        logic="先答有，数学很难，再写课上没懂就去图书馆和朋友重做题，补考试前大多数工作日与仍然难但额外时间有用的感受。",
        kitHint="图书馆是补难科的地方，先点明哪一科难。",
        words={
            "正面回答": ["Yes", "Maths was hard", "I didn't get it in class"],
            "来源或举例": ["library with friends", "redo the exercises", "secondary school"],
            "频次": ["most weekdays before tests", "after class", "before exams"],
            "感受": ["still a bit hard", "extra time was useful", "I kept trying"],
        },
        sample=(
            "Yes, there were subjects I found difficult at secondary school, especially maths. "
            "I didn't get it in class, so I went to the library with friends and redid the exercises. "
            "I did that most weekdays before tests. "
            "It was still a bit hard, but the extra time was useful."
        ),
        sampleZh=(
            "有。中学里有些科目我觉得难，尤其是数学。"
            "课上没听懂，我就和朋友去图书馆把练习再做一遍。"
            "考试前大多数工作日都这样。"
            "还是有点难，但多花的时间有用。"
        ),
    )
    _p(
        "Were there any subjects that you found difficult at secondary school?",
        "patient_teacher_help",
        logic="先答有难科，科学一开始最难，再写耐心老师课后慢慢讲，补作业难时一周几次与后来没那么紧张的感受。",
        kitHint="老师帮助是度过难科的例子，先回答有没有难的科目。",
        words={
            "正面回答": ["Yes, there were", "Science was hard at first", "I got stuck"],
            "来源或举例": ["a patient teacher", "stayed after class", "explained slowly"],
            "频次": ["a few times a week", "when homework was hard", "that year"],
            "感受": ["less nervous", "the subject became OK", "glad she helped"],
        },
        sample=(
            "Yes, there were subjects I found difficult at secondary school, and science was the hardest at first. "
            "One patient teacher stayed after class and explained it slowly when I was stuck. "
            "I went to her a few times a week if the homework was hard. "
            "I felt less nervous, and the subject became OK."
        ),
        sampleZh=(
            "有。中学里有些科目我觉得难，科学一开始最难。"
            "有一位很有耐心的老师课后留下来，我卡住时她会慢慢讲。"
            "作业难的时候，我一周会去找她几次。"
            "我没那么紧张了，这门课也变得还行。"
        ),
    )
    _p(
        "Is there anything you miss about your secondary school?",
        "study_library_classes",
        logic="先答有想念的，再举下课后和同学一起写作业，补当时几乎每个工作日与忙但温暖的感受。",
        kitHint="想念的是一起学习的下午，不是现在大学图书馆日常。",
        words={
            "正面回答": ["Yes", "I miss studying with classmates", "After lessons"],
            "来源或举例": ["sat together", "finished homework", "before going home"],
            "频次": ["almost every weekday", "back then", "after school"],
            "感受": ["busy but warm", "I still miss them", "those afternoons"],
        },
        sample=(
            "Yes. Anything I miss about my secondary school starts with those afternoons. "
            "I miss studying with classmates after lessons, when we sat together and finished homework before going home. "
            "We did that almost every weekday. "
            "Those afternoons were busy but warm, and I still miss them."
        ),
        sampleZh=(
            "有。要说想念中学的什么，我先想到那些下午。"
            "我想念下课后和同学一起坐着，回家前把作业写完。"
            "那时几乎每个工作日都这样。"
            "那些下午很忙，但很暖，我现在还想念。"
        ),
    )
    _p(
        "Is there anything you miss about your secondary school?",
        "patient_teacher_help",
        logic="先答最想念一位耐心老师，再写她课后不催我，补那一年一周几次与敢提问、现在仍想念的感受。",
        kitHint="想念的人是那位老师，不要改成现在的课程评价。",
        words={
            "正面回答": ["Yes", "One patient teacher", "I miss her help"],
            "来源或举例": ["stayed after class", "didn't rush me", "when I was stuck"],
            "频次": ["a few times a week", "that year", "after lessons"],
            "感受": ["safe to ask", "I still miss that", "grateful"],
        },
        sample=(
            "Yes. Anything I miss most about my secondary school is one patient teacher. "
            "She stayed after class when I was stuck and didn't rush me. "
            "I went to her a few times a week that year. "
            "I felt safe asking questions, and I still miss that help."
        ),
        sampleZh=(
            "有。我最想念中学的，是一位很有耐心的老师。"
            "我卡住时她会课后留下来，也不会催我。"
            "那一年我一周会去找她几次。"
            "我觉得提问很安心，现在还想念那种帮助。"
        ),
    )
    _p(
        "What was your favourite subject at secondary school?",
        "study_library_classes",
        logic="先答最喜欢英语，原因是读真正的书、在图书馆里觉得清楚，补一周几次与时间过得快的感受。",
        kitHint="图书馆是喜欢这门课的场景，先点明科目名称。",
        words={
            "正面回答": ["English", "My favourite", "Real books"],
            "原因或时间": ["ideas felt clear", "I could sit in the library", "secondary school"],
            "频次": ["a few times a week", "regular lessons", "that year"],
            "感受": ["interested", "time went quickly", "I liked it"],
        },
        sample=(
            "My favourite subject at secondary school was English. "
            "I liked it because we read real books, and I could sit in the library and the ideas felt clear. "
            "We had it a few times a week. "
            "I felt interested, and the time went quickly."
        ),
        sampleZh=(
            "我中学最喜欢的科目是英语。"
            "我喜欢它，是因为我们读真正的书，我可以坐在图书馆里，内容也清楚。"
            "一周有几次课。"
            "我觉得有意思，时间过得很快。"
        ),
    )
    _p(
        "What was your favourite subject at secondary school?",
        "patient_teacher_help",
        logic="先答最喜欢那位耐心老师教的课，原因是她把难点讲简单还会留下来讲，补每周上课和需要时加辅导与敢问、开心的感受。",
        kitHint="老师是喜欢这门课的原因，仍然要回答最喜欢的科目。",
        words={
            "正面回答": ["The class with a patient teacher", "My favourite", "Hard ideas made simple"],
            "原因或时间": ["she stayed to explain", "I understood more", "secondary school"],
            "频次": ["every week", "extra help when I needed it", "that year"],
            "感受": ["happy", "less afraid to ask", "I looked forward to it"],
        },
        sample=(
            "My favourite subject at secondary school was the one with a patient teacher. "
            "She made hard ideas simple and stayed to explain when I didn't understand. "
            "We had the class every week, and extra help when I needed it. "
            "I felt happy, and less afraid to ask questions."
        ),
        sampleZh=(
            "我中学最喜欢的科目，是一位很有耐心的老师教的那门。"
            "她把难的想法讲得很简单，我不懂时还会留下来讲。"
            "每周都有课，需要时还有额外帮助。"
            "我很开心，也没那么怕提问了。"
        ),
    )

    # --- group D: Teachers ---
    _p(
        "Do you want to be a teacher in the future?",
        "patient_teacher_help",
        logic="先直接说不想当老师，再举一位耐心课后讲解的老师，补当时频率与仍觉太累的感受。",
        kitHint="耐心老师只说明我尊重这工作；主线仍是未来不想当老师。",
        words={
            "正面回答": ["Not really", "I don't want to", "I respect the job"],
            "来源或举例": ["after-class help", "explained slowly", "secondary school"],
            "频次": ["almost every week", "before exams"],
            "感受": ["less stressed then", "too tiring for me", "still respect her"],
        },
        sample=(
            "Not really. I respect the job, but I don't want to be a teacher. "
            "In secondary school one teacher stayed after class and explained hard ideas slowly, and I saw that almost every week before exams. "
            "I felt less stressed then, but teaching still looks too tiring for me."
        ),
        sampleZh=(
            "不太想。我尊重这份工作，但自己不想当老师。"
            "中学有一位老师课后留下来，慢慢讲难的地方，考前几乎每周都这样。"
            "当时压力小一些，可我觉得教书还是太累了。"
        ),
    )
    _p(
        "Do you want to be a teacher in the future?",
        "study_library_classes",
        logic="先说不打算当老师，再举图书馆自学的例子，补工作日频率与更想当学生的感受。",
        kitHint="图书馆是我当学生的日常，用来说明更喜欢学而不是教。",
        words={
            "正面回答": ["No, I don't plan to", "Happier as a student", "Not teaching"],
            "来源或举例": ["classes and the library", "finding books", "a lecturer showed us"],
            "频次": ["most weekday afternoons"],
            "感受": ["useful for me", "don't want to teach", "more comfortable learning"],
        },
        sample=(
            "No, I don't plan to. I'm happier as a student in class and in the library. "
            "A lecturer once showed us how to find books there, and I still study that way most weekday afternoons. "
            "It feels useful for me, but I don't want to stand at the front and teach."
        ),
        sampleZh=(
            "不打算。我更喜欢当学生，上课、泡图书馆。"
            "有位老师教过我们怎么在图书馆找书，现在多数工作日下午我还是这样学。"
            "对我有用，但我不想站到前面去教。"
        ),
    )
    _p(
        "Do you have a teacher from your past that you still remember?",
        "patient_teacher_help",
        logic="先答记得，点出中学数学老师，再讲课后拆步骤，补考前频率与敢问的感受。",
        kitHint="记得的是耐心讲解的那位，不是图书馆故事。",
        words={
            "正面回答": ["Yes, I still remember", "My maths teacher", "Secondary school"],
            "来源或举例": ["stayed after class", "one step at a time", "when I was stuck"],
            "频次": ["often before tests"],
            "感受": ["safer to ask", "stays in my mind", "grateful"],
        },
        sample=(
            "Yes, I still remember my secondary-school maths teacher. "
            "She stayed after class and explained one hard step at a time when I was stuck. "
            "That happened often before tests. "
            "I felt safer asking questions, and that is why she stays in my mind."
        ),
        sampleZh=(
            "记得，我还记得中学数学老师。"
            "我卡住时，她课后留下来，一次只讲一个难步骤。"
            "考试前经常这样。"
            "我敢问问题了，所以一直记得她。"
        ),
    )
    _p(
        "Do you have a teacher from your past that you still remember?",
        "study_library_classes",
        logic="先答记得大学一位老师，再举带去图书馆看书，补大作业前的频率与习惯还在的感受。",
        kitHint="记得的是带查书的老师，扣记忆而非泛泛夸学习。",
        words={
            "正面回答": ["Yes", "One university teacher", "I remember her"],
            "来源或举例": ["took us to the library", "real books", "not only slides"],
            "频次": ["before each big project"],
            "感受": ["the habit remains", "clear memory", "still useful"],
        },
        sample=(
            "Yes, one university teacher. "
            "She took our class to the library and told us to read real books before essays, not only slides. "
            "We did that before each big project. "
            "I still use that habit, so I remember her clearly."
        ),
        sampleZh=(
            "记得，大学里有一位老师。"
            "她带我们去图书馆，让我们写文章前读真书，别只看幻灯片。"
            "每次大作业前都这样。"
            "这习惯我还在用，所以记得很清楚。"
        ),
    )
    _p(
        "Are you still in touch with your primary school teachers?",
        "patient_teacher_help",
        logic="先答不怎么联系，再说明春节给耐心的小学老师发消息，补一年一次与感激。",
        kitHint="联系频率是主答；耐心只解释为什么还想问候。",
        words={
            "正面回答": ["Not really", "Only now and then", "Not often in touch"],
            "来源或举例": ["primary teacher", "short message", "she explained after class"],
            "频次": ["once a year", "at Spring Festival"],
            "感受": ["grateful", "not close now", "still thankful"],
        },
        sample=(
            "Not really — only now and then. "
            "My primary teacher was patient and often explained things after class, so I send her a short message at Spring Festival. "
            "That is about once a year. "
            "I feel grateful, even though we are not really in touch."
        ),
        sampleZh=(
            "不怎么联系，只是偶尔。"
            "小学老师很有耐心，常在课后讲题，所以春节我会给她发条短消息。"
            "大概一年一次。"
            "还是很感激，虽然算不上常联系。"
        ),
    )
    _p(
        "Are you still in touch with your primary school teachers?",
        "polite_thank_you",
        logic="先答很少联系，再举回乡见到老师会说谢谢，补一年一次与见面时的温暖。",
        kitHint="礼貌套装服务「还联系吗」：见面道谢，不是讲礼貌专题。",
        words={
            "正面回答": ["Only a little", "Not often", "When I see her"],
            "来源或举例": ["say thank you", "old primary teacher", "school event"],
            "频次": ["about once a year"],
            "感受": ["warm", "glad I can thank her", "a bit formal"],
        },
        sample=(
            "Only a little. "
            "When I go back and see my old primary teacher, I still say thank you, because she taught us to be polite. "
            "That happens about once a year at a school event. "
            "It feels warm, and I'm glad I can still thank her in person."
        ),
        sampleZh=(
            "只有一点点联系。"
            "回去见到以前的小学老师，我还会说谢谢，因为她教过我们要有礼貌。"
            "大概一年一次，在学校活动上。"
            "感觉挺暖的，也很高兴还能当面谢她。"
        ),
    )
    _p(
        "Do you have a favorite teacher?",
        "patient_teacher_help",
        logic="先答有，再讲她耐心重讲，补每周上课与喜欢提问的感受。",
        kitHint="最喜欢的是耐心型老师。",
        words={
            "正面回答": ["Yes, I do", "She is my favourite", "A patient teacher"],
            "原因或时间": ["explained ideas again", "when I didn't understand", "secondary school"],
            "频次": ["every week in her class"],
            "感受": ["happy to ask", "still my favourite", "comfortable"],
        },
        sample=(
            "Yes, I do. "
            "She was patient and explained ideas again when I didn't understand. "
            "I had her class every week in secondary school. "
            "I felt happy to ask questions, and she is still my favourite teacher."
        ),
        sampleZh=(
            "有的。"
            "她很有耐心，我没听懂时会再讲一遍。"
            "中学时每周都上她的课。"
            "我愿意提问，到现在她仍是我最喜欢的老师。"
        ),
    )
    _p(
        "Do you have a favorite teacher?",
        "study_library_classes",
        logic="先答有，点出带阅读的大学老师，补每周写论文前去图书馆与能专注的感受。",
        kitHint="喜欢的是安排图书馆阅读的老师。",
        words={
            "正面回答": ["Yes", "My library teacher", "One university teacher"],
            "原因或时间": ["clear reading tasks", "flip through books", "after class"],
            "频次": ["most weeks before essays"],
            "感受": ["helps me focus", "I like her classes", "still useful"],
        },
        sample=(
            "Yes, my library teacher at university. "
            "She gave us clear reading tasks and time to flip through books after class. "
            "I did that most weeks before essays. "
            "I like her because those classes still help me focus."
        ),
        sampleZh=(
            "有，大学里带我们去图书馆的那位老师。"
            "她布置清楚的阅读任务，课后留时间翻书。"
            "写论文前大多数星期我都会这样。"
            "我喜欢她，因为这些课到现在还能帮我集中注意力。"
        ),
    )
    _p(
        "Do you like your primary school teachers more than your high school teachers?",
        "patient_teacher_help",
        logic="先答不是更喜欢小学老师，再对比高中耐心讲难题，补考前频率与觉得更有用。",
        kitHint="对比两段老师；高中那位以耐心讲解取胜。",
        words={
            "正面回答": ["Not really", "High school more", "Not primary more"],
            "原因或时间": ["patient after class", "hard topics", "secondary school"],
            "频次": ["a lot before exams"],
            "感受": ["more useful", "primary teachers were kind", "I liked high school help"],
        },
        sample=(
            "Not really. I liked my high school teachers more. "
            "One of them was very patient and stayed after class to explain hard topics, which happened a lot before exams. "
            "Primary teachers were kind, but that high school help felt more useful to me."
        ),
        sampleZh=(
            "不算。我更喜欢高中老师。"
            "有一位很有耐心，课后讲难题，考前经常这样。"
            "小学老师也很和气，但高中那种帮助对我更有用。"
        ),
    )
    _p(
        "Do you like your primary school teachers more than your high school teachers?",
        "polite_thank_you",
        logic="先答有一点更喜欢小学老师，再举他们教说谢谢，补每天使用与高中更严的对比感受。",
        kitHint="礼貌习惯来自小学老师，用来解释为什么更喜欢他们。",
        words={
            "正面回答": ["Yes, a little", "Primary teachers more", "Warmer memory"],
            "原因或时间": ["taught us thank you", "hold the door", "small habits"],
            "频次": ["every day at primary school"],
            "感受": ["warmer", "high school was stricter", "still like them"],
        },
        sample=(
            "Yes, a little. I like my primary teachers more because they taught me to say thank you and hold the door. "
            "I used those small habits every day at primary school. "
            "High school teachers were stricter, so primary school still feels warmer to me."
        ),
        sampleZh=(
            "有一点。我更喜欢小学老师，因为他们教我说谢谢、帮人拉门。"
            "小学时我每天都用这些小习惯。"
            "高中老师更严，所以小学那段还是觉得更暖。"
        ),
    )