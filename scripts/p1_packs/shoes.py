# -*- coding: utf-8 -*-
"""Shoes Freestyle packs."""


def register(_p):
    _p(
        "What kind of shoes do you wear most often?",
        "campus_sneakers",
        logic="先答最常穿的鞋型，举例舒适球鞋，补工作日频率与脚感感受。",
        kitHint="舒适球鞋：校园通勤为核心。",
        words={
            "正面回答": ["Comfortable sneakers", "Simple trainers", "Most days"],
            "来源或举例": ["a pair my parents bought", "soft soles for walking"],
            "频次": ["every weekday on campus", "when I commute"],
            "感受": ["loose and comfortable", "practical", "no sore feet"],
        },
        sample=(
            "I wear comfortable sneakers most often — simple trainers with soft soles for walking. "
            "My parents bought me a reliable pair before a busy school term. "
            "I put them on every weekday on campus and when I commute. "
            "They feel loose and comfortable, and my feet don't get sore."
        ),
        sampleZh=(
            "最常穿舒服的运动鞋——鞋底软、适合走路的板鞋。"
            "爸妈在忙学期前给我买过一双靠谱的。"
            "平日上学、通勤每天都穿。"
            "宽松舒服，脚也不会酸。"
        ),
    )
    _p(
        "What kind of shoes do you wear most often?",
        "style_shoes_weekend",
        logic="先答工作日与周末分别穿什么，补频率与不同场合感受。",
        kitHint="周末好看鞋：平日仍球鞋为主，周末鞋是补充细节。",
        words={
            "正面回答": ["Sneakers on weekdays", "Stylish pair at weekends", "Depends on plans"],
            "来源或举例": ["roommate's suggestion", "city-centre shopping trips"],
            "频次": ["sneakers most days", "nicer shoes when I hang out"],
            "感受": ["comfort daily", "happy on weekends", "balanced"],
        },
        sample=(
            "On weekdays I still wear sneakers most often for walking around campus. "
            "At weekends I sometimes change to a slightly stylish pair when I hang out in the city centre. "
            "Sneakers win on busy days; the nicer shoes come out maybe once or twice a week. "
            "That balance keeps me comfortable but still lets me dress up a little."
        ),
        sampleZh=(
            "工作日还是最常穿球鞋在校园走。"
            "周末去市中心玩有时会换一双好看一点的。"
            "忙的日子一定是球鞋；时髦些的鞋大概一周一两次。"
            "既舒服，偶尔也能打扮一下。"
        ),
    )
    _p(
        "What kind of shoes did you wear as a child?",
        "campus_sneakers",
        logic="先答童年鞋型，再连父母选购与现在球鞋习惯，补频率与舒服感受。",
        kitHint="童年可与现在舒适路线一脉相承。",
        words={
            "正面回答": ["School shoes and sneakers", "Parents chose", "Mostly practical"],
            "来源或举例": ["white sneakers for PE", "sturdy school shoes"],
            "频次": ["every school day", "for sports class too"],
            "感受": ["safe for running", "comfortable enough", "not fashion-focused"],
        },
        sample=(
            "As a child I mostly wore sturdy school shoes on weekdays and simple sneakers for PE. "
            "My parents usually chose them — they cared more about fit than fashion. "
            "I wore those almost every school day. "
            "They felt safe for running and comfortable enough, even if they weren't trendy."
        ),
        sampleZh=(
            "小时候平日多是结实的皮鞋，体育课穿简单球鞋。"
            "多半是父母挑的，看重合脚胜过好看。"
            "差不多天天上学都穿。"
            "跑步稳、也够舒服，就是不潮。"
        ),
    )
    _p(
        "What kind of shoes did you wear as a child?",
        "style_shoes_weekend",
        logic="先答童年鞋，对比当时学校鞋与后来想要的款式，补频率与感受。",
        kitHint="可提小时候也以舒适鞋为主，长大才在意周末款式。",
        words={
            "正面回答": ["Plain school shoes", "Later wanted nicer ones", "Childhood was practical"],
            "来源或举例": ["uniform rules", "festival shoes occasionally"],
            "频次": ["school shoes daily", "special shoes rarely"],
            "感受": ["practical", "a bit plain", "happy on rare dress-up days"],
        },
        sample=(
            "As a child I mainly wore plain school shoes because of uniform rules. "
            "I only had slightly nicer shoes for festivals or family photos — not very often. "
            "So practically every school day was the same practical pair. "
            "They felt a bit plain, but I was happy on those rare dress-up days."
        ),
        sampleZh=(
            "小时候主要是朴素的校鞋，校服规定那样。"
            "过节或拍全家福才会穿稍好看一点的，很少。"
            "上学日子基本天天同一双实用的鞋。"
            "有点单调，但那种偶尔打扮的日子很开心。"
        ),
    )
    _p(
        "Do you like buying shoes?",
        "campus_sneakers",
        logic="先答喜不喜欢买鞋，说明偏好舒适实用，补购买频率与省心感受。",
        kitHint="舒适向：不爱频繁买，重耐穿。",
        words={
            "正面回答": ["Not really", "Only when needed", "Comfort first"],
            "原因或时间": ["sneakers last a long time", "busy with study"],
            "频次": ["once or twice a year", "when soles wear out"],
            "感受": ["practical", "not stressful", "saves money"],
        },
        sample=(
            "Not really — I only buy shoes when I really need a new pair. "
            "Good sneakers last a long time, and I'm usually busy with study anyway. "
            "I might shop once or twice a year, when the soles wear out. "
            "It feels practical, not stressful, and it saves money."
        ),
        sampleZh=(
            "不太喜欢——真要换才买。"
            "好球鞋能穿很久，平常也忙学习。"
            "一年也就买一两次，鞋底磨坏了再说。"
            "挺务实，不费神，也省钱。"
        ),
    )
    _p(
        "Do you like buying shoes?",
        "style_shoes_weekend",
        logic="先答是否喜欢买鞋，周末款带来一点乐趣，补频率与心情感受。",
        kitHint="周末好看鞋让「买鞋」有一点兴趣但不沉迷。",
        words={
            "正面回答": ["Sometimes", "For weekends", "A little enjoyable"],
            "原因或时间": ["hanging out with friends", "trying on nicer designs"],
            "频次": ["a few times a year", "when there are sales"],
            "感受": ["fun but not addictive", "makes weekends special"],
        },
        sample=(
            "Sometimes — I don't love shoe shopping, but picking a stylish weekend pair can be fun. "
            "Usually a roommate or friend comes along when we hang out near the mall. "
            "I only do it a few times a year, often when there are sales. "
            "It's enjoyable but not addictive, and it makes weekends feel a bit special."
        ),
        sampleZh=(
            "有时——不算爱逛鞋店，但挑一双周末穿得好看的还挺开心。"
            "一般室友或朋友一起去商场附近玩时会顺路看。"
            "一年也就几次，常有打折才去。"
            "好玩但不上头，也让周末有点仪式感。"
        ),
    )
    _p(
        "What is your favourite type of shoes?",
        "campus_sneakers",
        logic="先答最爱鞋型，再讲舒适原因，补穿着频率与脚感感受。",
        kitHint="最爱=舒适球鞋，与素材一致。",
        words={
            "正面回答": ["Sneakers", "Light trainers", "Comfort above all"],
            "原因或时间": ["long walks on campus", "since my parents bought a good pair"],
            "频次": ["almost every day", "for sports too"],
            "感受": ["supportive", "easy to match clothes", "reliable"],
        },
        sample=(
            "My favourite type is sneakers — light trainers that are easy to walk in all day. "
            "I prefer them because campus involves long walks between classes. "
            "I wear them almost every day, even for light sports. "
            "They feel supportive, match most clothes, and stay reliable."
        ),
        sampleZh=(
            "最喜欢运动鞋——轻便、能走一整天那种。"
            "校园上课来回走很远，所以偏爱这个。"
            "几乎天天穿，轻度运动也穿。"
            "支撑好、好搭配，也一直耐穿。"
        ),
    )
    _p(
        "What is your favourite type of shoes?",
        "style_shoes_weekend",
        logic="先答最爱类型（分场景），平日球鞋周末稍有型，补频率与心情感受。",
        kitHint="最爱可「分场景」但仍先回答 favourite 逻辑。",
        words={
            "正面回答": ["Sneakers for weekdays", "Cleaner leather or canvas for weekends", "Depends"],
            "原因或时间": ["comfort on busy days", "want to look neat when I go out"],
            "频次": ["sneakers daily", "stylish pair on outings"],
            "感受": ["comfortable routine", "confident on weekends"],
        },
        sample=(
            "If I have to choose, I still love sneakers for daily life, "
            "but my favourite 'dress-up' type is a cleaner canvas or leather pair for weekends. "
            "Weekdays need comfort; going out with friends I want to look a bit neater. "
            "So sneakers are daily, and the stylish ones appear on outings — that mix makes me feel confident."
        ),
        sampleZh=(
            "硬要选的话，日常生活还是最爱球鞋，"
            "但周末最爱干净一点的帆布或皮质款。"
            "平日要舒服，跟朋友外出想利落些。"
            "所以平日球鞋、外出好看鞋——这样我比较有自信。"
        ),
    )
    _p(
        "How often do you buy new shoes?",
        "campus_sneakers",
        logic="先答购买频率，再讲球鞋耐穿原因，补时间线与省钱影响。",
        kitHint="舒适球鞋耐穿 → 低频购买。",
        words={
            "正面回答": ["Not very often", "Once or twice a year", "When worn out"],
            "原因": ["quality sneakers last", "don't chase fashion"],
            "时间线+行为描述": ["check soles after a term", "order online or at a mall"],
            "影响": ["saves money", "less decision fatigue", "feet stay used to one pair"],
        },
        sample=(
            "Not very often — maybe once or twice a year when my sneakers are clearly worn out. "
            "I don't chase fashion, and a decent pair can last a full term or more. "
            "After exams I usually check the soles, then buy online or at a nearby mall. "
            "It saves money and I don't waste time comparing styles every month."
        ),
        sampleZh=(
            "不常买——一年大概一两次，球鞋明显穿坏了才换。"
            "不追潮流，好一点的能撑一学期甚至更久。"
            "考完试我会看鞋底，再网上或商场买。"
            "省钱，也不用老花时间比款式。"
        ),
    )
    _p(
        "How often do you buy new shoes?",
        "style_shoes_weekend",
        logic="先答频率，区分平日球鞋与周末鞋更换节奏，补行为与预算影响。",
        kitHint="两双逻辑：球鞋慢换，周末鞋稍快。",
        words={
            "正面回答": ["Sneakers rarely", "Weekend shoes sometimes", "A few times a year"],
            "原因": ["weekday comfort is priority", "weekend style is extra"],
            "时间线+行为描述": ["replace sneakers when old", "pick a new weekend pair in sales season"],
            "影响": ["balanced spending", "feet stay comfortable", "weekends feel fresher"],
        },
        sample=(
            "I replace everyday sneakers slowly — only when they're old, so that might be once a year. "
            "For a slightly stylish weekend pair I sometimes shop in the sales season with friends. "
            "Overall I'd buy new shoes a few times a year at most, not every month. "
            "That keeps spending balanced, my feet comfortable, and weekends feeling a bit fresher."
        ),
        sampleZh=(
            "平时球鞋换得慢——旧了才换，大概一年一双。"
            "周末好看一点的鞋有时会趁打折季跟朋友去买。"
            "加起来一年最多买几次，不会月月买。"
            "花费均衡，脚也舒服，周末还有点新意。"
        ),
    )
    _p(
        "Which matters more to you in a pair of shoes, comfort or style?",
        "style_shoes_weekend",
        logic="先正面表态，再分别说舒适与好看的用处，强调分场景但表态清晰。",
        kitHint="周末鞋套装也要诚实对比：平日舒适周末可看重一点 style。",
        words={
            "正面回答": ["Comfort on weekdays", "Style matters a bit at weekends", "It depends"],
            "选项1的特点与作用": ["comfort: long walks and classes", "protects feet all week"],
            "选项2的特点与作用": ["style: cleaner look when hanging out", "boosts confidence briefly"],
            "个人感受": ["comfort wins overall", "style is a weekend bonus"],
        },
        sample=(
            "Overall comfort matters more, especially on weekdays with long walks between classes. "
            "Comfortable sneakers protect my feet all week, so I won't trade that for fashion daily. "
            "Style still has a role — a cleaner pair can boost my confidence when I hang out at weekends. "
            "So comfort wins overall, and style is more like a weekend bonus for me."
        ),
        sampleZh=(
            "总的来说舒适更重要，工作日上课走来走去尤其如此。"
            "舒服的球鞋能护脚一整周，我不会天天拿好看换这个。"
            "好看也有用——周末出门一双利落的鞋会让我自信一点。"
            "所以整体还是舒适优先，好看算周末加成。"
        ),
    )
    _p(
        "Which matters more to you in a pair of shoes, comfort or style?",
        "campus_sneakers",
        logic="明确舒适优先，再对比好看鞋的局限，补个人坚定感受。",
        kitHint="舒适球鞋套装：comfort clearly wins，仍要写 style 一侧。",
        words={
            "正面回答": ["Comfort, definitely", "Style is secondary", "No doubt"],
            "选项1的特点与作用": ["comfort: soft soles and support", "keeps me active without pain"],
            "选项2的特点与作用": ["style: looks sharper but can hurt", "fine for short outings only"],
            "个人感受": ["I choose sneakers first", "uncomfortable shoes ruin the day"],
        },
        sample=(
            "Comfort matters more to me, definitely. "
            "Soft soles and good support let me walk around campus without pain — that's essential. "
            "Stylish shoes can look sharper, but tight or hard ones ruin my day after an hour. "
            "I pick sneakers first, and I only accept style when the pair still feels OK on my feet."
        ),
        sampleZh=(
            "对我来说绝对是舒适更重要。"
            "软底、支撑好才能在校园走一天不难受——这是刚需。"
            "好看的鞋是利落，但挤脚或硬的一小时就毁一天。"
            "我先选球鞋，只有脚上也舒服时才接受一点款式。"
        ),
    )

    # ---- Shoes：网购、频率、花费、舒适或好看 ----
    _p(
        "Have you ever bought shoes online?",
        "campus_sneakers",
        logic="先答网上买过鞋，再举学期忙时网购一双舒服球鞋，补不是每年都买与校园走路还行的感受。",
        kitHint="舒适球鞋是网上买的那双，先回答有没有网购过鞋。",
        words={
            "正面回答": ["Yes", "Comfortable sneakers", "One simple pair"],
            "来源或举例": ["ordered online", "the shop was far", "before a busy term"],
            "频次": ["not every year", "about once", "when I need them"],
            "感受": ["they fit OK", "feet felt fine", "practical"],
        },
        sample=(
            "Yes, I have bought shoes online. "
            "Before a busy term I ordered a simple pair of comfortable sneakers, because the shop was far. "
            "I don't do it often — not every year, about once when I really need them. "
            "They fit OK, and my feet felt fine when I walked on campus."
        ),
        sampleZh=(
            "买过，我在网上买过鞋。"
            "一个很忙的学期开始前，我网购了一双简单、舒服的运动鞋，因为店太远。"
            "我不常这么做，不是每年都买，真需要时才买一次。"
            "合脚，在校园走起来脚也还好。"
        ),
    )
    _p(
        "Have you ever bought shoes online?",
        "phone_xiaohongshu_wechat",
        logic="先答网购过鞋，再写在小红书看评价后用手机下单，补去年一次、不是每个月与仍想试穿的感受。",
        kitHint="手机是下单渠道，题干是有没有在网上买过鞋。",
        words={
            "正面回答": ["Yes", "I ordered on my phone", "One pair"],
            "来源或举例": ["saw them on Xiaohongshu", "checked the size in comments", "bought online"],
            "频次": ["once last year", "not every month", "not a habit"],
            "感受": ["the shoes were OK", "I still prefer trying them on", "a bit unsure"],
        },
        sample=(
            "Yes, I have bought shoes online. "
            "I saw a pair on Xiaohongshu, checked the size in the comments, and ordered them on my phone. "
            "That was once last year, not every month. "
            "The shoes were OK, though I still prefer trying them on in a shop."
        ),
        sampleZh=(
            "买过，我在网上买过鞋。"
            "我在小红书看到一双，在评论里对了尺码，就用手机下单了。"
            "去年有一次，不是每个月都买。"
            "鞋还行，不过我还是更想在店里试穿。"
        ),
    )
    _p(
        "Do you like buying shoes? How often?",
        "campus_sneakers",
        logic="先答不太喜欢买，只在旧鞋坏了才换舒服的球鞋，补大约一年一次与省钱实用的感受。",
        kitHint="舒适球鞋说明为什么买得少，频率要直接回答。",
        words={
            "正面回答": ["Not really", "Only when the old pair is worn out", "Comfort first"],
            "原因或时间": ["sneakers last", "I don't chase new styles", "busy with study"],
            "频次": ["about once a year", "not often", "when I need a new pair"],
            "感受": ["practical", "saves money", "no stress"],
        },
        sample=(
            "Not really. I don't enjoy buying shoes, and I only get new sneakers when the old pair is worn out. "
            "Comfort matters more to me than a new style. "
            "I buy them about once a year. "
            "It feels practical, and I save money."
        ),
        sampleZh=(
            "不太喜欢。我不爱买鞋，旧的磨坏了才换新运动鞋。"
            "对我来说舒服比新款式更重要。"
            "大约一年买一次。"
            "挺实用，也省钱。"
        ),
    )
    _p(
        "Do you like buying shoes? How often?",
        "style_shoes_weekend",
        logic="先答有时喜欢，是为周末出门看更好看的鞋，补一年两三次、常有打折才买与好看又合脚就开心。",
        kitHint="周末鞋是偶尔买的那类，频率要说清，不要答成天天逛。",
        words={
            "正面回答": ["Sometimes", "Not all the time", "Nicer pairs for weekends"],
            "原因或时间": ["when I hang out", "with friends", "if there is a sale"],
            "频次": ["two or three times a year", "not every month", "weekends only"],
            "感受": ["a bit fun", "happy if they look good", "still need to fit"],
        },
        sample=(
            "Sometimes I like buying shoes, but not all the time. "
            "I look at nicer pairs for weekends when I hang out with friends. "
            "I buy them maybe two or three times a year, often if there is a sale. "
            "It is a bit fun, and I feel happy if the pair looks good and still fits."
        ),
        sampleZh=(
            "有时喜欢买鞋，但不是一直想买。"
            "和朋友出门过周末时，我会看更好看一点的鞋。"
            "一年大概买两三次，常常是有打折才买。"
            "有一点好玩，好看又合脚的话我会很开心。"
        ),
    )
    _p(
        "How much money do you usually spend on shoes?",
        "campus_sneakers",
        logic="先答花得不多，原因是一双球鞋能穿很久，再写等鞋底坏了才买一双几百块，最后说脚还行也不浪费钱。",
        kitHint="校园球鞋解释花费低，要给出大概多少钱。",
        words={
            "正面回答": ["Not much", "One simple pair", "A few hundred yuan"],
            "原因": ["sneakers last a long time", "I don't need many pairs", "comfort is enough"],
            "时间线+行为描述": ["wait until the soles are bad", "then buy one pair", "for campus"],
            "影响": ["feet stay OK", "I don't waste money", "practical"],
        },
        sample=(
            "I don't spend much money on shoes. "
            "One simple pair of sneakers is enough, because they last a long time on campus. "
            "I wait until the soles are bad, then I buy one pair, usually a few hundred yuan. "
            "My feet stay OK, and I don't waste money."
        ),
        sampleZh=(
            "我在鞋上花的钱不多。"
            "一双简单的运动鞋就够了，在校园里能穿很久。"
            "我等到鞋底坏了再买一双，一般是几百块。"
            "脚还舒服，钱也没浪费。"
        ),
    )
    _p(
        "How much money do you usually spend on shoes?",
        "style_shoes_weekend",
        logic="先答周末那双会多花一点但仍然不多，原因是出门想好看些，再写和朋友试穿、价格合适才买，最后说周末开心、平日鞋仍便宜。",
        kitHint="好看的周末鞋是多花的那一点，仍要回答通常花多少。",
        words={
            "正面回答": ["A bit more for a weekend pair", "Still not a lot", "One pair at a time"],
            "原因": ["I want them to look nicer", "for hanging out", "weekday shoes stay cheap"],
            "时间线+行为描述": ["go with a friend", "try a few pairs", "buy if the price is OK"],
            "影响": ["happy at weekends", "don't overspend", "feet still OK"],
        },
        sample=(
            "I spend a bit more money on shoes when it is a weekend pair, but still not a lot. "
            "I want them to look nicer when I hang out, so I pay a little extra. "
            "I go with a friend, try a few pairs, and buy one if the price is OK. "
            "I feel happy at weekends, and my weekday sneakers stay cheap."
        ),
        sampleZh=(
            "如果是周末穿的鞋，我会多花一点钱，但仍然不多。"
            "出门时我想好看一点，所以愿意稍微多付。"
            "我和朋友一起去，试几双，价格合适才买一双。"
            "周末我很开心，平日的运动鞋还是便宜的。"
        ),
    )
    _p(
        "Which do you prefer, fashionable shoes or comfortable shoes?",
        "campus_sneakers",
        logic="先答更喜欢舒服的鞋，再写球鞋适合校园走一天，然后说好看的鞋长途难穿，最后个人还是选舒服。",
        kitHint="对比两边都要写；这套站舒服的校园球鞋。",
        words={
            "正面回答": ["I prefer comfortable shoes", "Not fashionable ones for daily wear", "Sneakers"],
            "选项1的特点与作用": ["soft sneakers", "easy for walking all day", "feet don't hurt"],
            "选项2的特点与作用": ["fashionable shoes look nice", "hard for a long busy day", "short wear only"],
            "个人感受": ["comfortable ones feel better", "I choose them", "on busy days"],
        },
        sample=(
            "I prefer comfortable shoes to fashionable shoes. "
            "Soft sneakers are easy for walking all day on campus, and my feet don't hurt. "
            "Fashionable shoes can look nice, but they are hard to wear for a long busy day. "
            "Personally I feel better in comfortable ones."
        ),
        sampleZh=(
            "比起好看的鞋，我更喜欢舒服的鞋。"
            "软软的运动鞋适合在校园走一整天，脚也不疼。"
            "好看的鞋外表不错，但忙的一天很难一直穿。"
            "我个人还是穿舒服的更自在。"
        ),
    )
    _p(
        "Which do you prefer, fashionable shoes or comfortable shoes?",
        "style_shoes_weekend",
        logic="先答平日选舒服、只偶尔选好看，再分别说上课走路和周末出门，最后个人大多数天仍选舒服。",
        kitHint="周末好看鞋是另一侧，两边特点都要说到，个人选择要明确。",
        words={
            "正面回答": ["Comfort on weekdays", "Fashionable shoes sometimes", "It depends on the day"],
            "选项1的特点与作用": ["comfortable sneakers", "walk between classes", "no sore feet"],
            "选项2的特点与作用": ["fashionable shoes look better", "for a weekend hang-out", "not all day"],
            "个人感受": ["comfort most days", "style for short plans", "that feels OK"],
        },
        sample=(
            "I prefer comfortable shoes on weekdays and fashionable shoes only sometimes. "
            "Comfortable sneakers help me walk between classes without sore feet. "
            "Fashionable shoes look better when I hang out at the weekend, but I can't wear them all day. "
            "Personally I choose comfort most days, and style just for short plans."
        ),
        sampleZh=(
            "工作日我更喜欢舒服的鞋，好看的鞋只是偶尔穿。"
            "舒服的运动鞋让我在教室之间走来走去，脚也不会酸。"
            "好看的鞋周末出门更好看，但我不能穿一整天。"
            "我大多数天还是选舒服，好看只留给短时间的安排。"
        ),
    )