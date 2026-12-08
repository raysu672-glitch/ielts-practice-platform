# -*- coding: utf-8 -*-
"""Singing Freestyle packs."""


def register(_p):
    _p(
        "What songs did you sing when you were a child?",
        "singing_ktv_songs",
        logic="先直接列举童年唱的歌，再扩展到后来 KTV，补频率与开心感受。",
        kitHint="KTV 套装：童年从儿歌讲起，再 lightly 连到朋友唱歌。",
        words={
            "正面回答": ["Simple children's songs", "School songs first", "Quite a few"],
            "来源或举例": ["nursery rhymes", "classroom favourites", "later pop at KTV"],
            "频次": ["often at home as a kid", "now at KTV with friends"],
            "感受": ["happy", "fun", "not about being talented"],
        },
        sample=(
            "When I was a child I sang simple children's songs and those easy nursery rhymes at home. "
            "At school we had a few classroom favourites too. "
            "Later with friends I moved on to pop songs at KTV, but the childish ones came first. "
            "I wasn't serious every day, but singing made me happy even without real talent."
        ),
        sampleZh=(
            "小时候在家唱简单的儿歌和那些好记的童谣。"
            "学校也有几首班上常唱的歌。"
            "后来和朋友去 KTV 才唱流行歌，但最早还是那些小儿歌。"
            "不是天天认真练，但就算没天赋唱着也开心。"
        ),
    )
    _p(
        "What songs did you sing when you were a child?",
        "school_choir_songs",
        logic="先答童年唱什么，紧扣音乐课与节日合唱，补上课频率与温暖感受。",
        kitHint="课堂歌曲：来源必须是学校合唱与儿歌。",
        words={
            "正面回答": ["Classroom songs", "Children's songs", "Festival songs"],
            "来源或举例": ["music teacher's choices", "whole-class singing", "spring festival rehearsing"],
            "频次": ["weekly music lessons", "before school shows"],
            "感受": ["warm", "memorable", "made shy kids join in"],
        },
        sample=(
            "Mostly classroom songs and simple children's songs from music lessons. "
            "Our teacher picked easy tunes, and the whole class sang together. "
            "Before school shows we also rehearsed festival songs, maybe weekly in term time. "
            "It felt warm, and even shy classmates would join in."
        ),
        sampleZh=(
            "主要是音乐课上的课堂歌和简单儿歌。"
            "老师选好唱的歌，全班一起唱。"
            "演出前还会排练节日歌曲，学期里大概每周都有。"
            "很温馨，害羞的同学也愿意开口。"
        ),
    )
    _p(
        "Have you ever learnt how to sing?",
        "singing_ktv_songs",
        logic="先正面答是否学过，说明主要是自学和 KTV 练出来的，补频率与放松影响。",
        kitHint="没正经声乐课也合法：KTV 与自我练习算「学过一点」。",
        words={
            "正面回答": ["A little", "Not professionally", "Mostly by practising"],
            "来源或举例": ["KTV with classmates", "following lyrics on screen", "copying singers"],
            "频次": ["most weekends with friends", "more before holidays"],
            "感受": ["enjoyable", "social", "helps me de-stress"],
        },
        sample=(
            "A little, but not in a professional way. "
            "I learnt mainly by going to KTV with classmates — following the lyrics on screen "
            "and copying how other people sing. "
            "I do that most weekends, more when we have holidays. "
            "It's enjoyable and social, and it helps me de-stress."
        ),
        sampleZh=(
            "算学过一点，但不是专业那种。"
            "主要是和同学去 KTV，盯着屏幕歌词、模仿别人怎么唱。"
            "大部分周末会去，放假前更勤。"
            "好玩也社交，还能减压。"
        ),
    )
    _p(
        "Have you ever learnt how to sing?",
        "school_choir_songs",
        logic="先答学校里有没有学过唱，举例音乐课，补频率与课堂影响。",
        kitHint="音乐课合唱即「学过怎么唱」的合法来源。",
        words={
            "正面回答": ["Yes, in school", "Basic skills", "Not private lessons"],
            "来源或举例": ["music class", "choir-style practice", "festival rehearsals"],
            "频次": ["every week in primary school", "extra before performances"],
            "感受": ["encouraging", "simple", "built my confidence"],
        },
        sample=(
            "Yes, in a basic way at school — we had music class and choir-style practice. "
            "The teacher showed us how to breathe and stay in tune for simple songs. "
            "That was every week in primary school, with extra rehearsals before performances. "
            "It was encouraging and built a bit of confidence, even though the songs were simple."
        ),
        sampleZh=(
            "在学校算学过基础——有音乐课，也有像合唱那样的练习。"
            "老师会教呼吸、简单歌怎么跟调子。"
            "小学大概每周都有，演出前会多加练。"
            "挺鼓励人的，歌虽简单但让我敢开口一点。"
        ),
    )
    _p(
        "Do you like singing?",
        "singing_ktv_songs",
        logic="先正面答喜不喜欢，再讲 KTV 与朋友原因，补频率与快乐感受。",
        kitHint="喜欢的是「唱」和社交氛围，不是炫技。",
        words={
            "正面回答": ["Yes, I do", "With friends", "Even if I'm not great"],
            "原因或时间": ["KTV nights are fun", "since high school hangouts"],
            "频次": ["most weekends", "sometimes after exams"],
            "感受": ["happy", "relaxed", "shared laughter"],
        },
        sample=(
            "Yes, I do, especially with friends at KTV — I'm not amazing, but it's fun anyway. "
            "I got into it more in high school when classmates started weekend hangouts. "
            "I sing most weekends, sometimes after exams when everyone wants to relax. "
            "It makes me happy and we always share a good laugh."
        ),
        sampleZh=(
            "喜欢，尤其和朋友在 KTV——唱得一般但好玩。"
            "高中同学常周末聚会后就更爱去了。"
            "大部分周末会唱，考完试想放松时也会。"
            "开心，大家总能笑成一团。"
        ),
    )
    _p(
        "Do you like singing?",
        "school_choir_songs",
        logic="先答是否喜欢唱，再连音乐课合唱原因，补频率与温馨感受。",
        kitHint="课堂合唱带来「喜欢集体唱」而非独唱表演。",
        words={
            "正面回答": ["Yes, casually", "In a group", "Simple songs"],
            "原因或时间": ["singing with classmates feels easy", "from music lessons"],
            "频次": ["still hum old songs at home", "when friends ask for a chorus"],
            "感受": ["warm", "nostalgic", "not stressful"],
        },
        sample=(
            "Yes, casually — I like singing in a group more than performing alone. "
            "Music lessons at school made it feel easy because everyone joined in. "
            "I still hum those old songs at home, or when friends want a quick chorus. "
            "It feels warm and nostalgic, and not stressful at all."
        ),
        sampleZh=(
            "喜欢，算随意那种——更爱跟大家一起唱，不爱单独表演。"
            "学校音乐课人人都唱，所以不觉得难。"
            "在家还会哼老歌，朋友起哄时也会跟两句。"
            "温馨又怀旧，也不紧张。"
        ),
    )
    _p(
        "When do you usually sing?",
        "singing_ktv_songs",
        logic="先答通常何时唱，再讲 KTV 时间线与行为，补频率与社交影响。",
        kitHint="行为习惯：周末 KTV 为主轴。",
        words={
            "正面回答": ["At weekends", "With friends", "After busy weeks"],
            "原因": ["need to relax", "KTV is our usual hangout"],
            "时间线+行为描述": ["book a small room", "take turns on the mic"],
            "影响": ["relieves stress", "strengthens friendships", "lightens my mood"],
        },
        sample=(
            "I usually sing at weekends with friends, especially after a busy week. "
            "We book a small KTV room, order snacks, and take turns on the mic. "
            "That happens most Saturdays if everyone is free, sometimes on Sunday evenings too. "
            "It relieves stress, lightens my mood, and keeps us close."
        ),
        sampleZh=(
            "一般在周末和朋友唱，忙完一周尤其会。"
            "我们会订小包厢，吃点东西，轮流拿麦。"
            "周六大家有空时多半会去，周日晚上有时也会。"
            "能减压、心情变好，感情也保持着。"
        ),
    )
    _p(
        "When do you usually sing?",
        "school_choir_songs",
        logic="先答何时会唱（如今多为即兴），再连童年课堂习惯，补频率与放松影响。",
        kitHint="现在时点：居家哼唱/朋友小聚，素材仍扣 singing。",
        words={
            "正面回答": ["Evenings at home", "When I'm in a good mood", "Sometimes with classmates"],
            "原因": ["old school songs pop into my head", "humming is easy"],
            "时间线+行为描述": ["play a classroom song softly", "sing along while tidying"],
            "影响": ["lifts my spirits", "quick break from study", "reminds me of school"],
        },
        sample=(
            "These days I usually sing in the evening at home when I'm in a good mood. "
            "Old school songs pop into my head, so I play one softly or hum while I'm tidying. "
            "Maybe a few times a week — sometimes classmates join in on a video call. "
            "It's a quick break from study and lifts my spirits."
        ),
        sampleZh=(
            "现在多半晚上在家心情好时会唱。"
            "老课堂歌会突然冒出来，我就轻轻放或边收拾边哼。"
            "一周大概几次，有时同学视频里也会跟唱。"
            "算学习间隙，也让人提神。"
        ),
    )
    _p(
        "Do you think singing can bring happiness to people?",
        "singing_ktv_songs",
        logic="先正面观点，再举 KTV 例子，说明作用与个人感受。",
        kitHint="观点类：用聚会唱歌证明「带来快乐」。",
        words={
            "正面回答": ["Yes, definitely", "Especially together", "Even average singers"],
            "举例或原因": ["KTV nights with friends", "laughing at mistakes", "shared favourites"],
            "作用或影响": ["releases stress", "creates memories", "bonds people"],
            "感受": ["hopeful", "happy", "inclusive"],
        },
        sample=(
            "Yes, definitely — singing can bring happiness, especially when people do it together. "
            "At KTV we laugh at small mistakes and cheer when someone nails a favourite song. "
            "That releases stress and creates shared memories after tough study weeks. "
            "I always leave feeling happier and more connected to my friends."
        ),
        sampleZh=(
            "当然能——一起唱特别容易让人开心。"
            "KTV 里唱砸了我们也会笑，唱好一首大家爱的歌会一起欢呼。"
            "能释放压力，备考苦一点的日子也会留下共同回忆。"
            "我出来情绪总是更好，跟朋友的联结也更紧。"
        ),
    )
    _p(
        "Do you think singing can bring happiness to people?",
        "school_choir_songs",
        logic="先肯定观点，再举学校合唱例子，说明对害羞同学的作用与感受。",
        kitHint="课堂合唱体现「人人能参与的快乐」。",
        words={
            "正面回答": ["Yes, I think so", "Simple songs work", "Group singing matters"],
            "举例或原因": ["whole-class singing", "festival rehearsals", "easy melodies"],
            "作用或影响": ["shy students join in", "lightens the school day", "builds belonging"],
            "感受": ["warm", "inclusive", "encouraging"],
        },
        sample=(
            "Yes, I think so. Even simple songs can make people happy when everyone sings together. "
            "In school music class, shy students would finally join festival rehearsals "
            "because the melodies were easy. "
            "That lightened the school day and gave people a sense of belonging. "
            "The mood always felt warm and encouraging."
        ),
        sampleZh=(
            "我觉得能。简单的歌大家一起唱也容易让人高兴。"
            "学校音乐课上，害羞的同学也会在节日排练里开口，"
            "因为旋律好跟。"
            "让上学轻松一点，也有归属感。"
            "气氛总是温馨、让人敢试。"
        ),
    )
    _p(
        "How popular is karaoke now compared with the past?",
        "school_choir_songs",
        logic="对比现在 KTV 与过去课堂唱歌的流行程度，再谈个人感受。",
        kitHint="对比类：课堂集体唱「当年更普遍」vs 现在商业 KTV。",
        words={
            "正面回答": ["Karaoke is still popular", "Different from school days", "Both have fans"],
            "选项1的特点与作用": ["past: everyone sang together in music class", "low cost and inclusive"],
            "选项2的特点与作用": ["now: KTV apps and rooms are trendy", "more private and flexible"],
            "个人感受": ["I miss classroom singing", "modern KTV is convenient"],
        },
        sample=(
            "Karaoke is still popular, but it feels different from when I was a child. "
            "In the past, almost everyone sang together in music class — it was low cost and very inclusive. "
            "Now KTV apps and private rooms are trendy, so people choose their own time and songs. "
            "I miss that classroom warmth, yet I enjoy how convenient modern karaoke is."
        ),
        sampleZh=(
            "卡拉 OK 还是受欢迎，但跟小时候感觉不一样。"
            "以前几乎人人都在音乐课一起唱——花得少，谁都能参与。"
            "现在是 KTV 软件和包厢更潮，时间歌曲都自选。"
            "我怀念课堂那种热闹，但也觉得现在的 KTV 很方便。"
        ),
    )
    _p(
        "How popular is karaoke now compared with the past?",
        "singing_ktv_songs",
        logic="对比过去家庭/简单娱乐与现在 KTV 社交，说明各自特点与个人观感。",
        kitHint="个人从儿歌到周末 KTV 亲历对比。",
        words={
            "正面回答": ["More commercial now", "Still part of social life", "Definitely still common"],
            "选项1的特点与作用": ["past: simple singing at home or school", "fewer choices but more daily"],
            "选项2的特点与作用": ["now: weekend KTV with friends", "wide song lists and better sound"],
            "个人感受": ["I go out to sing more now", "it feels more like an event"],
        },
        sample=(
            "I'd say karaoke is more commercial now, but still a big part of social life. "
            "In the past I mostly sang simple songs at home or at school, with fewer choices but more daily habit. "
            "Now my friends book KTV most weekends — huge song lists and better sound systems. "
            "I go out to sing more than before, and it feels more like a proper event."
        ),
        sampleZh=(
            "我觉得现在更商业化了，但仍是社交生活很大一块。"
            "以前主要在家或学校唱简单的歌，选择少但更日常。"
            "现在朋友周末常订 KTV，歌多、音响也好。"
            "我外出唱歌比过去多，更像一件像样的活动。"
        ),
    )
    _p(
        "Did you learn to sing when you were at school?",
        "school_choir_songs",
        logic="先答在学校学过一点，再举音乐课儿歌和跟调，补每周频率与不那么害羞的感受。",
        kitHint="课堂合唱就是在学校学唱的来源。",
        words={
            "正面回答": ["Yes, in a simple way", "In music class", "Not private lessons"],
            "来源或举例": ["children's songs", "stay in tune", "the whole class"],
            "频次": ["every week in primary school", "extra practice before shows"],
            "感受": ["warm", "less shy", "happy to try"],
        },
        sample=(
            "Yes, I did, in a simple way. "
            "In music class the teacher taught us children's songs and how to stay roughly in tune. "
            "We had lessons every week in primary school, and extra practice before shows. "
            "It felt warm, and I became less shy about singing."
        ),
        sampleZh=(
            "学过，就是很基础的那种。"
            "音乐课上老师教儿歌，也教我们大概怎么跟调。"
            "小学几乎每周都有，演出前还会加练。"
            "气氛很暖，我也没那么怕开口了。"
        ),
    )
    _p(
        "Did you learn to sing when you were at school?",
        "singing_ktv_songs",
        logic="先答学校只学了简单歌，再补充后来用那些歌在 KTV 练，补当时课上频率与好玩感受。",
        kitHint="题干是在学校学没学过；KTV 只作为后来延续，不能抢成现在才学。",
        words={
            "正面回答": ["A bit at school", "Simple songs", "Not serious training"],
            "来源或举例": ["music class", "festival songs", "later the same songs at KTV"],
            "频次": ["weekly at school", "before festivals"],
            "感受": ["fun", "I was not great", "still useful later"],
        },
        sample=(
            "Yes, a bit. At school we learned simple songs in music class, not real vocal training. "
            "We practised festival songs with classmates, and later I sang that kind of easy pop song at KTV. "
            "School practice was every week in term time. "
            "I was not great, but it was fun and it gave me songs I still know."
        ),
        sampleZh=(
            "学过一点。学校音乐课教的是简单的歌，不是正经声乐。"
            "我们和同学练节日歌曲，后来在 KTV 也唱这种好跟上的流行歌。"
            "学期里学校练习大概每周都有。"
            "我唱得一般，但很好玩，也留下了现在还会的歌。"
        ),
    )
    _p(
        "Did you like singing when you were a child?",
        "school_choir_songs",
        logic="先答喜欢跟大家一起唱，原因是歌简单、全班都唱，补每周音乐课与不紧张的感受。",
        kitHint="童年喜好来自课堂合唱，不是独唱表演。",
        words={
            "正面回答": ["Yes, I did", "In a group", "Simple songs"],
            "原因或时间": ["everyone joined in", "music lessons", "as a child"],
            "频次": ["every week", "before school shows"],
            "感受": ["happy", "not nervous", "warm"],
        },
        sample=(
            "Yes, I did. I liked singing with the whole class more than singing alone. "
            "The songs were simple, so it felt easy when everyone joined in. "
            "We did that every week in music lessons. "
            "I felt happy and not nervous."
        ),
        sampleZh=(
            "喜欢。我更爱跟全班一起唱，不爱一个人唱。"
            "歌很简单，大家一起开口就不觉得难。"
            "音乐课几乎每周都有。"
            "我觉得开心，也不紧张。"
        ),
    )
    _p(
        "Did you like singing when you were a child?",
        "singing_ktv_songs",
        logic="先答喜欢但没天赋，再写在家唱儿歌、后来跟家人唱简单流行歌，补晚上频率与开心感受。",
        kitHint="童年喜欢唱是在家和家人，KTV 只作后来的轻松延伸。",
        words={
            "正面回答": ["Yes", "Even without talent", "Children's songs first"],
            "原因或时间": ["at home in the evening", "easy tunes", "with family"],
            "频次": ["quite often as a child", "most evenings when I was free"],
            "感受": ["fun", "it makes me smile", "not serious"],
        },
        sample=(
            "Yes, I liked it, even though I was not talented. "
            "I sang children's songs at home, and sometimes easy songs with my family. "
            "I did that quite often in the evenings when I was a child. "
            "It felt fun, and those memories still make me smile."
        ),
        sampleZh=(
            "喜欢，虽然我没什么天赋。"
            "我在家唱儿歌，有时也和家人唱简单的歌。"
            "小时候晚上经常这样。"
            "很好玩，现在想起来还会笑。"
        ),
    )
    _p(
        "Do you like singing now?",
        "school_choir_songs",
        logic="先答现在只是轻轻哼，原因是老课堂歌还在，补一周几次与没压力的感受。",
        kitHint="现在的喜欢是哼学校老歌，不是上台。",
        words={
            "正面回答": ["Yes, in a light way", "I hum old songs", "Not performing"],
            "原因或时间": ["school songs come back", "when I am in a good mood", "at home"],
            "频次": ["a few evenings a week", "when I tidy my room"],
            "感受": ["warm", "no pressure", "it reminds me of school"],
        },
        sample=(
            "Yes, but only in a light way. I am not trying to perform. "
            "I still hum old school songs when I am in a good mood at home. "
            "I do that a few evenings a week, sometimes while I tidy my room. "
            "It feels warm, and there is no pressure."
        ),
        sampleZh=(
            "喜欢，但只是随便哼哼，不是要表演。"
            "在家心情好时，我还会哼以前学校的歌。"
            "一周有几个晚上会这样，有时边收拾房间边哼。"
            "很暖，也没有任何压力。"
        ),
    )
    _p(
        "Do you like singing now?",
        "singing_ktv_songs",
        logic="先答喜欢和朋友唱，原因是周末放松，补 KTV 频率与大笑的感受。",
        kitHint="现在的喜欢指向朋友 KTV，不是课堂。",
        words={
            "正面回答": ["Yes, with friends", "At KTV", "Even if I am average"],
            "原因或时间": ["easy way to relax", "after a busy week"],
            "频次": ["most weekends", "when everyone is free"],
            "感受": ["happy", "we laugh a lot", "less stressed"],
        },
        sample=(
            "Yes, I do, especially with friends. "
            "KTV is an easy way to relax after a busy week, and I do not mind that I am only average. "
            "We go most weekends if everyone is free. "
            "I feel happy, and we always laugh a lot."
        ),
        sampleZh=(
            "喜欢，尤其是和朋友一起。"
            "忙完一周去 KTV 很容易放松，我唱得一般也没关系。"
            "大家有空的话，多数周末都会去。"
            "我很开心，我们总会笑很久。"
        ),
    )
    _p(
        "Do you enjoy singing in the car?",
        "singing_ktv_songs",
        logic="先答喜欢在车上跟着唱，歌来自已经会的 KTV 曲，补较长路程的频率与旅途感受。",
        kitHint="必须答在车里唱；KTV 只说明歌从哪来。",
        words={
            "正面回答": ["Yes, I do", "I sing along", "Not on a very short ride"],
            "原因或时间": ["songs I know from KTV", "longer car rides"],
            "频次": ["on longer trips", "when there is music on"],
            "感受": ["the journey feels shorter", "more fun", "relaxed"],
        },
        sample=(
            "Yes, I enjoy singing in the car. "
            "I sing along to songs I already know from KTV when the music is on. "
            "I do that on longer rides, not on a five-minute trip. "
            "It makes the journey feel shorter and more fun."
        ),
        sampleZh=(
            "喜欢在车上唱歌。"
            "有音乐时，我会跟着 KTV 里已经会的歌唱。"
            "路程长一点才会，五分钟的短途就算了。"
            "这样旅途显得更短，也更好玩。"
        ),
    )
    _p(
        "Do you enjoy singing in the car?",
        "family_car_passenger",
        logic="先答家人开车时会轻轻唱，再写后座和妈妈放的歌，补假期次数与不无聊的感受。",
        kitHint="全家车后座唱歌，直接扣 in the car。",
        words={
            "正面回答": ["Yes, with my family", "Softly in the back seat", "When we travel by car"],
            "原因或时间": ["mum plays music", "long holiday rides", "I am a passenger"],
            "频次": ["once or twice a year", "on family trips"],
            "感受": ["relaxed", "less boring", "happy"],
        },
        sample=(
            "Yes, when my family drives. "
            "I sit in the back and sing softly with the music my mum plays. "
            "We do that on holiday trips, about once or twice a year. "
            "I feel relaxed, and the long ride is less boring."
        ),
        sampleZh=(
            "喜欢，主要是家人开车的时候。"
            "我坐后座，跟着妈妈放的音乐轻轻唱。"
            "假期出行大概一年一两次。"
            "我觉得放松，长路也不那么闷。"
        ),
    )
    _p(
        "Do you like listening to other people sing?",
        "school_choir_songs",
        logic="先答喜欢听别人唱，再举同学课堂合唱，补现在仍会听老歌与温暖感受。",
        kitHint="听的是同学和课堂合唱，不是自己炫技。",
        words={
            "正面回答": ["Yes, I do", "Classmates together", "Even if it is not perfect"],
            "原因或时间": ["music class", "old school songs", "easy to enjoy"],
            "频次": ["in lessons back then", "when friends sing those songs now"],
            "感受": ["warm", "easy", "nostalgic"],
        },
        sample=(
            "Yes, I do. I liked hearing classmates sing together in music class, even if some voices were not perfect. "
            "The simple songs made it easy to listen and join in a little. "
            "I still enjoy it when friends sing those old school songs. "
            "It feels warm and easy."
        ),
        sampleZh=(
            "喜欢。我喜欢听同学在音乐课上一起唱，就算有人没那么准。"
            "歌很简单，听着也容易，自己也能跟着一点。"
            "现在朋友唱那些老校歌，我还是喜欢听。"
            "觉得温暖，也很轻松。"
        ),
    )
    _p(
        "Do you like listening to other people sing?",
        "singing_ktv_songs",
        logic="先答喜欢在 KTV 听朋友唱，再写轮流拿麦和喝彩，补周末频率与开心感受。",
        kitHint="听别人唱是 KTV 里朋友轮唱，自己可以不拿麦。",
        words={
            "正面回答": ["Yes, especially at KTV", "Friends taking turns", "I do not have to sing"],
            "原因或时间": ["weekend hangouts", "a song they know well"],
            "频次": ["most weekends", "when we book a room"],
            "感受": ["happy just listening", "we cheer", "relaxed"],
        },
        sample=(
            "Yes, especially at KTV. "
            "I like hearing friends take turns, and I cheer when they sing a song well. "
            "That happens most weekends when we book a room. "
            "I feel happy just listening, even if I do not take the mic."
        ),
        sampleZh=(
            "喜欢，尤其在 KTV。"
            "我喜欢听朋友轮流唱，唱得好我就给他们鼓掌。"
            "我们订包厢的周末大多会这样。"
            "就算我不拿麦，光听也很开心。"
        ),
    )