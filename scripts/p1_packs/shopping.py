# -*- coding: utf-8 -*-
"""Shopping Freestyle packs."""


def register(_p):
    _p(
        "What was the last thing you bought?",
        "fruit_groceries",
        logic="先答最近买的食物杂货，再细节、多久买一次、感受。",
        kitHint="水果生鲜：最近一次买苹果香蕉等。",
        words={
            "正面回答": ["Some apples", "Bananas and eggs", "Fresh groceries"],
            "来源或举例": ["campus shop", "vitamins in fruit", "cook simple meals"],
            "频次": ["picked them up yesterday", "small top-up trips"],
            "感受": ["practical", "fresh", "worth the walk"],
        },
        sample=(
            "The last thing I bought was a bag of apples and a few bananas at a shop near campus. "
            "I wanted something fresh to snack on instead of only instant noodles. "
            "I picked them up just yesterday on a quick errand. "
            "I find that choice practical and worth the short walk."
        ),
        sampleZh=(
            "我最近买的是学校附近店里的一袋苹果和几个香蕉。"
            "想吃点新鲜的，不总泡面。"
            "就是昨天顺路买的。"
            "挺实用，走几步也值得。"
        ),
    )
    _p(
        "What was the last thing you bought?",
        "mall_street_market",
        logic="先答最近买的日用品或衣服，商超或街市场景，频次感受。",
        kitHint="商超街市：手机支付、日用杂物。",
        words={
            "正面回答": ["Toothpaste", "A phone cable", "Socks"],
            "来源或举例": ["shopping mall basement", "paid with my phone", "discount shelf"],
            "频次": ["bought last weekend", "when something breaks"],
            "感受": ["convenient", "quick", "good enough quality"],
        },
        sample=(
            "The last thing I bought was a phone charging cable in a mall near the subway. "
            "My old one broke, so I paid with my phone at a small electronics counter. "
            "I got it last weekend on the way back from class. "
            "It was quick and convenient, and the quality is good enough for daily use."
        ),
        sampleZh=(
            "我最近买的是地铁口商场里的一根手机充电线。"
            "原来的坏了，就在小柜台用手机付款。"
            "上周末下课顺路买的。"
            "又快又方便，质量日常够用。"
        ),
    )
    _p(
        "Who did you go shopping with when you were a child?",
        "mall_street_market",
        logic="点名童年陪购者（父母），再写去哪儿买、频次、感受。",
        kitHint="必须点明 parents；商超或街市购物场景。",
        words={
            "正面回答": ["My parents", "Mum and dad", "Mainly my mum"],
            "来源或举例": ["weekend mall", "street market snacks", "cart full of basics"],
            "频次": ["most Saturdays", "before spring festival"],
            "感受": ["warm", "a bit boring as a kid", "safe"],
        },
        sample=(
            "When I was a child I usually went shopping with my parents, especially my mum. "
            "We visited malls for clothes and sometimes a street market for snacks before festivals. "
            "That was most Saturdays or before spring festival. "
            "It felt warm and safe, though a bit boring when I just waited by the fitting room."
        ),
        sampleZh=(
            "小时候我通常和父母一起逛，尤其是妈妈。"
            "周末去商场买衣服，过节前有时去街市买小吃。"
            "多是周六，或者春节前。"
            "觉得很安心亲切，就是等试衣时小孩觉得有点闷。"
        ),
    )
    _p(
        "Who did you go shopping with when you were a child?",
        "fruit_groceries",
        logic="童年和妈妈（或父母）买蔬菜水果，点名人物，频次感受。",
        kitHint="生鲜购物=和 parents 去菜场或超市果蔬区。",
        words={
            "正面回答": ["My mum", "Both parents", "My mum picked fruit"],
            "来源或举例": ["touch oranges", "weigh vegetables", "small wet market"],
            "频次": ["twice a week", "Sunday mornings often"],
            "感受": ["learned to choose ripe fruit", "noisy but lively", "family habit"],
        },
        sample=(
            "I usually went with my mum, and my dad came along when we needed heavier bags. "
            "She taught me to tap oranges and pick leafy greens at the wet market or supermarket. "
            "We shopped for groceries about twice a week, often on Sunday mornings. "
            "It was noisy but lively, and it became a small family habit."
        ),
        sampleZh=(
            "一般是妈妈带我去，东西多的时候爸爸也会跟去。"
            "她教我在菜场或超市挑橘子、挑青菜。"
            "一周大概两次买生鲜，很多是周日上午。"
            "虽吵但热闹，也成了家里的小习惯。"
        ),
    )
    _p(
        "Do you enjoy shopping?",
        "mall_street_market",
        logic="喜好：是否享受，原因可短逛不长按，频次，感受。",
        kitHint="商超街市：喜欢边逛边吃小吃、用手机付钱。",
        words={
            "正面回答": ["Sometimes", "Only short trips", "Not big sales crowds"],
            "原因或时间": ["street food smells", "easy phone pay", "no long queues"],
            "频次": ["once or twice a month", "with friends sometimes"],
            "感受": ["relaxed in small doses", "tiring if too long", "social fun"],
        },
        sample=(
            "Sometimes I enjoy shopping if it is a short trip to a mall or street market with friends. "
            "I like the food smells and paying quickly with my phone without long queues. "
            "I do that about once or twice a month. "
            "In small doses it feels relaxed and social; too many hours feel tiring."
        ),
        sampleZh=(
            "有时候挺享受，尤其是和朋友短途逛商场或街市。"
            "喜欢小吃香味，也喜欢手机快付、不用排长队。"
            "一个月一两次吧。"
            "短逛轻松又有社交感，太久还是会累。"
        ),
    )
    _p(
        "Do you enjoy shopping?",
        "fruit_groceries",
        logic="喜不喜欢买菜挑水果；原因健康；频次；实用感受。",
        kitHint="买菜享受=挑蔬果的烟火气，不是买衣服。",
        words={
            "正面回答": ["Yes, light grocery runs", "Picking fruit is OK", "Not fashion shopping"],
            "原因或时间": ["fresh colours", "cook healthier", "quick list in mind"],
            "频次": ["weekly small trips", "after class sometimes"],
            "感受": ["grounded", "practical joy", "not exciting but fine"],
        },
        sample=(
            "I enjoy light grocery runs more than fashion shopping. "
            "Choosing colourful fruit and planning a simple meal feels grounded and healthy. "
            "I make those trips weekly, sometimes after class. "
            "It is not exciting, but I get practical joy from it."
        ),
        sampleZh=(
            "比起买衣服，我更享受轻量的买菜。"
            "挑水果、想一顿简单饭，让人觉得踏实健康。"
            "每周都会去，有时下课后顺路。"
            "不算刺激，但有实在的满足感。"
        ),
    )
    _p(
        "Do you like shopping?",
        "mall_street_market",
        logic="同 enjoy 结构略换表述：喜不喜欢购物，原因、频次、感受。",
        kitHint="街市夜市闲逛 vs 网购对比可轻点。",
        words={
            "正面回答": ["Generally yes", "In moderation", "Depends on the place"],
            "原因或时间": ["live music at night markets", "see products in hand", "chat with stall owners"],
            "频次": ["a few times a month", "more before holidays"],
            "感受": ["lively", "wallet careful", "happy enough"],
        },
        sample=(
            "Generally I like shopping in moderation, especially night markets where music and lights feel lively. "
            "I can hold products, chat with stall owners and pay with a quick scan. "
            "I go a few times a month, more before holidays. "
            "I stay careful with my wallet but leave happy enough."
        ),
        sampleZh=(
            "总体来说喜欢适度逛，尤其夜市有音乐灯光很热闹。"
            "能摸实物、跟摊主聊两句，扫码也快。"
            "一个月几次，节前更勤。"
            "钱包会管住，但心情还挺不错。"
        ),
    )
    _p(
        "Do you like shopping?",
        "fruit_groceries",
        logic="喜欢买菜胜过长时间逛街；原因新鲜实惠；频次感受。",
        kitHint="like shopping = 果蔬区短购。",
        words={
            "正面回答": ["For groceries yes", "Not hours of malls", "Short lists only"],
            "原因或时间": ["save money cooking", "fruit for study snacks", "ten-minute errand"],
            "频次": ["twice a week", "quick after subway"],
            "感受": ["efficient", "satisfying", "less guilt than takeaways"],
        },
        sample=(
            "For groceries I do like shopping — short lists of fruit and vegetables near the subway. "
            "Cooking saves money and gives me healthier study snacks. "
            "I shop about twice a week on quick errands. "
            "It feels efficient and less guilty than ordering takeaways every night."
        ),
        sampleZh=(
            "买菜我还是喜欢的——地铁口附近短清单买点果蔬。"
            "自己煮省钱，学习零食也健康些。"
            "一周大概两次，很快买完。"
            "高效，也比天天外卖少点负罪感。"
        ),
    )
    _p(
        "How often do you go shopping?",
        "mall_street_market",
        logic="行为习惯：频率、原因、过程、影响。",
        kitHint="一月几次商超街市补货。",
        words={
            "正面回答": ["Once or twice a week", "Small trips", "Not every day"],
            "原因": ["daily needs", "see friends at the mall", "street market bargains"],
            "时间线+行为描述": ["after class detour", "phone pay", "twenty minutes max"],
            "影响": ["stays affordable", "break from desk", "don't overspend"],
        },
        sample=(
            "I go shopping about once or twice a week for small daily needs. "
            "I often detour after class to a mall or nearby street stalls, pay by phone, and leave within twenty minutes. "
            "That keeps spending affordable and gives me a short break from my desk. "
            "I try not to overspend on things I do not need."
        ),
        sampleZh=(
            "一周购物大概一两次，多是补日用品。"
            "下课后常绕去商场或街边摊，手机付钱，二十分钟以内走人。"
            "开销可控，也能离开书桌透口气。"
            "尽量不乱买用不上的东西。"
        ),
    )
    _p(
        "How often do you go shopping?",
        "fruit_groceries",
        logic="买菜频率更高；原因吃饭；行为；饮食影响。",
        kitHint="果蔬采购频率=how often shopping 的合理解读。",
        words={
            "正面回答": ["Two or three times a week", "Fresh top-ups", "More if I cook"],
            "原因": ["fruit goes off fast", "cheap canteen plus fruit", "parents' habit"],
            "时间线+行为描述": ["evening market run", "check fridge first", "carry light bag"],
            "影响": ["eat more vitamins", "less instant food", "steady routine"],
        },
        sample=(
            "For groceries I shop two or three times a week because fruit goes off quickly. "
            "I check the fridge, buy a light bag of apples or greens, and cook simple meals. "
            "Evening market runs fit my schedule after study. "
            "I eat more vitamins and rely less on instant noodles."
        ),
        sampleZh=(
            "买菜一周两三次，水果放不住。"
            "先看冰箱，买一轻袋苹果或青菜，简单做点饭。"
            "学习后傍晚去一趟刚好。"
            "维生素多些，也少泡方便面了。"
        ),
    )
    _p(
        "Do you prefer shopping online or in shops?",
        "mall_street_market",
        logic="对比：倾向线下街市商超摸实物，线上快但品质不稳，感受。",
        kitHint="手机付实体店=偏线下但现代。",
        words={
            "正面回答": ["In shops for most things", "Online for books", "Depends on item"],
            "选项1的特点与作用": ["see colour and size", "street food nearby", "instant take home"],
            "选项2的特点与作用": ["cheaper delivery", "good for heavy items", "return hassle"],
            "感受": ["trust my eyes", "mix both", "enjoy walking to stalls"],
        },
        sample=(
            "For clothes and snacks I prefer shops and street markets where I can see colour and size. "
            "I still pay with my phone, but I like taking food home instantly. "
            "Online is fine for books or heavy items, though returns can be a hassle. "
            "Overall I trust my eyes in person, yet I mix both channels."
        ),
        sampleZh=(
            "衣服零食我更爱去店里或街市，能看颜色和尺码。"
            "照样手机付款，但能马上拎回家。"
            "买书或重物网购也行，就是退换麻烦。"
            "总体信眼睛，线上线下会搭配用。"
        ),
    )
    _p(
        "Do you prefer shopping online or in shops?",
        "fruit_groceries",
        logic="生鲜偏线下挑；线上套餐偶尔；对比品质；感受。",
        kitHint="水果蔬菜必须线下，别把答题说成只网购。",
        words={
            "正面回答": ["In shops for produce", "Online for staples", "Touch fruit in person"],
            "选项1的特点与作用": ["smell and ripeness", "talk to sellers", "small local market"],
            "选项2的特点与作用": ["apps for rice and oil", "heavy bags delivered", "less fun"],
            "感受": ["fresher in hand", "convenient blend", "weekly ritual"],
        },
        sample=(
            "I prefer buying fruit and vegetables in shops so I can check ripeness by smell and touch. "
            "Talking to sellers at a small market near campus feels fresher than mystery boxes online. "
            "I only use apps for rice, oil and other heavy staples. "
            "I enjoy the weekly ritual in person and still like the convenience of mixed shopping."
        ),
        sampleZh=(
            "果蔬我宁愿去店里，能闻能摸成熟度。"
            "校门小市场跟摊主聊两句，比网购盲盒踏实。"
            "米面油重物才用应用下单。"
            "每周亲手挑菜挺有仪式感，也保留了网购的方便。"
        ),
    )

    # --- Do you compare prices when you shop? Why? (shishi) ---
    _p(
        "Do you compare prices when you shop? Why?",
        "mall_street_market",
        logic="先答会比价，再讲街市或商场看两家再买，补周末频率和省钱感受。",
        kitHint="实体店比价是看摊位和价签，不是打开购物网站。",
        words={
            "正面回答": ["Yes, I do", "I compare prices"],
            "来源或举例": ["two stalls at the street market", "snacks or fruit in the mall"],
            "频次": ["most weekends", "whenever I shop in person"],
            "感受": ["I save a little money", "I feel better about what I pay"],
        },
        sample=(
            "Yes, I do compare prices. At the mall or a street market I look at two stalls before I buy snacks or fruit. "
            "The cheaper one is often fine if it looks fresh. "
            "I do this most weekends when I shop. "
            "It saves a little money, and I feel better about what I pay."
        ),
        sampleZh=(
            "会比价。在商场或街市，买零食或水果前我会看两家。"
            "便宜的如果看着新鲜，往往就够了。"
            "大多数周末购物都会这样。"
            "能省一点，付钱也更安心。"
        ),
    )
    _p(
        "Do you compare prices when you shop? Why?",
        "phone_xiaohongshu_wechat",
        logic="先答网购会比价，再讲小红书或购物网站看几家，补每月几次和更放心的感受。",
        kitHint="手机购物比的是链接价格和评论，和街市看摊不同。",
        words={
            "正面回答": ["Yes, especially online", "I compare before I pay"],
            "来源或举例": ["Xiaohongshu or a shopping site", "a few prices on my phone"],
            "频次": ["almost every time I buy", "a few times a month"],
            "感受": ["I waste less money", "I feel safer about the choice"],
        },
        sample=(
            "Yes, especially when I shop online. On Xiaohongshu or a shopping site I check a few prices before I pay. "
            "I also read one or two comments so I do not buy the cheapest bad thing. "
            "I do this a few times a month. "
            "I waste less money, and I feel safer about the choice."
        ),
        sampleZh=(
            "会，尤其网购。在小红书或购物网站付款前，我会看几家价格。"
            "也会看一两句评论，免得买到最便宜但很差的。"
            "一个月大概几次。"
            "少花冤枉钱，选择也更放心。"
        ),
    )

    # --- Is it difficult for you to make choices when you shop? (shishi) ---
    _p(
        "Is it difficult for you to make choices when you shop?",
        "mall_street_market",
        logic="先答有时很难选，再讲商场同类衣服太多，补一月一次和看累了空手离开。",
        kitHint="实体店选择困难来自相似商品摆在一起。",
        words={
            "正面回答": ["Sometimes, yes", "Choices can be difficult"],
            "来源或举例": ["many similar shirts in a mall", "I stand and compare them"],
            "频次": ["about once a month", "when I shop for clothes"],
            "感受": ["a bit tired", "I often leave without buying"],
        },
        sample=(
            "Sometimes, yes. It is a bit difficult to make a choice in a mall, because there are many similar shirts. "
            "I stand there and compare them, and none looks clearly better. "
            "This happens about once a month when I shop for clothes. "
            "I feel a bit tired, and I often leave without buying anything."
        ),
        sampleZh=(
            "有时很难。商场里相似的衬衫很多，不太好选。"
            "我站在那儿比来比去，没有一件明显更好。"
            "买衣服时大概一个月遇到一次。"
            "有点累，常常什么也不买就走。"
        ),
    )
    _p(
        "Is it difficult for you to make choices when you shop?",
        "phone_xiaohongshu_wechat",
        logic="先答经常难选，再讲小红书图片都好看、收藏太多，补一周几次和更不确定的感受。",
        kitHint="网购的选择困难来自信息太多，不是商场试穿。",
        words={
            "正面回答": ["Yes, quite often", "Online choices are difficult"],
            "来源或举例": ["every Xiaohongshu photo looks good", "too many saved links"],
            "频次": ["a few evenings a week", "when I browse before buying"],
            "感受": ["it wastes time", "I feel less sure than in a shop"],
        },
        sample=(
            "Yes, quite often. On Xiaohongshu every photo looks good, so I save too many links and cannot choose. "
            "A real shop is easier because I can only see what is in front of me. "
            "I get stuck like this a few evenings a week. "
            "It wastes time, and I feel less sure than in a shop."
        ),
        sampleZh=(
            "经常很难。小红书上每张图都好看，我收藏太多链接，选不下来。"
            "实体店反而简单，因为眼前就那些。"
            "一周有几个晚上会这样卡住。"
            "浪费时间，也比在店里更拿不定主意。"
        ),
    )

    # --- Do you like shopping? (xihao) phone kit; mall pack already exists ---
    _p(
        "Do you like shopping?",
        "phone_xiaohongshu_wechat",
        logic="先答喜欢但主要是手机上买，原因是能看图和评论，再补一周几次和不用拎包的感受。",
        kitHint="喜好落在网购和小红书，不重复夜市闲逛那套。",
        words={
            "正面回答": ["Yes, but mostly on my phone", "I like shopping online"],
            "原因或时间": ["Xiaohongshu shows photos and comments", "I can decide at home"],
            "频次": ["a few times a week after class", "short browsing"],
            "感受": ["easy", "I do not carry heavy bags"],
        },
        sample=(
            "Yes, but I like shopping mostly on my phone. Xiaohongshu lets me see photos and read comments before I buy. "
            "I can do it in the dorm, so I do not need a free afternoon. "
            "I browse a few times a week after class. "
            "It feels easy, and I do not have to carry heavy bags."
        ),
        sampleZh=(
            "喜欢，但主要是在手机上买。小红书能先看图片和评论。"
            "在宿舍就能看，不用专门空出一个下午。"
            "下课后一周会逛几次。"
            "很轻松，也不用拎重袋子。"
        ),
    )

    # --- How often do you go shopping? (xingwei) phone kit; mall pack already exists ---
    _p(
        "How often do you go shopping?",
        "phone_xiaohongshu_wechat",
        logic="先说网购大约一周一次，再讲下课后比较链接并付款，最后说省了去商场但有时多买一件。",
        kitHint="频率题答线上购物次数，不和一周两次逛商场重复。",
        words={
            "正面回答": ["About once a week online", "Not a daily shop"],
            "原因": ["I need small things for school", "Xiaohongshu or a WeChat shop is enough"],
            "时间线+行为描述": ["after class I compare two links", "pay on my phone", "wait for the box"],
            "影响": ["saves a trip to the mall", "I sometimes buy one extra thing"],
        },
        sample=(
            "I go shopping online about once a week. "
            "I open Xiaohongshu or a WeChat shop when I need something small for school. "
            "After class I compare two links, pay on my phone, and wait for the box. "
            "It saves a trip to the mall, though I sometimes buy one extra thing."
        ),
        sampleZh=(
            "网购大概一周一次。"
            "需要学习用的小东西时，我会打开小红书或微信店铺。"
            "下课后比两个链接，手机付款，然后等快递。"
            "省得去商场，不过有时会多买一件。"
        ),
    )

    # --- Do you think expensive products are always better than cheaper ones? (guandian) ---
    _p(
        "Do you think expensive products are always better than cheaper ones?",
        "mall_street_market",
        logic="先说不一定，用街市便宜水果和商场贵零食对比，再讲价格不等于品质，最后说公平价格更开心。",
        kitHint="街市和商场的实物价差，用来否定「贵就一定好」。",
        words={
            "正面回答": ["No, not always", "A high price is not everything"],
            "举例或原因": ["cheap fruit at the street market tastes fine", "some mall snacks cost more and taste the same"],
            "作用或影响": ["price does not always mean better quality", "I check the item, not only the tag"],
            "感受": ["happier with a fair price", "simple things are enough"],
        },
        sample=(
            "No, not always. At a street market I buy cheap fruit that tastes fine, while some mall snacks cost more and taste the same. "
            "I look at the food itself, not only the price tag. "
            "A high price does not always mean a better product. "
            "I feel happier when I pay a fair price for something simple."
        ),
        sampleZh=(
            "不一定。街市上便宜水果味道就很好，有些商场零食更贵，吃起来却差不多。"
            "我看东西本身，不只看价签。"
            "贵并不总是更好。"
            "简单的东西买得公道，我会更高兴。"
        ),
    )
    _p(
        "Do you think expensive products are always better than cheaper ones?",
        "phone_xiaohongshu_wechat",
        logic="先说不一定，用小红书上便宜好评和贵的广告对比，再讲先看评论，最后说不按价格判断更安心。",
        kitHint="网购用评论而不是标价判断好坏，和街市尝水果不同。",
        words={
            "正面回答": ["Not always", "Expensive is not a promise"],
            "举例或原因": ["cheap things with good comments on Xiaohongshu", "expensive posts that are mostly ads"],
            "作用或影响": ["I read comments before I trust the price", "I skip things that only look costly"],
            "感受": ["safer this way", "the number on the tag is not enough"],
        },
        sample=(
            "Not always. On Xiaohongshu I see cheap things with good comments and expensive ones that are mostly ads. "
            "I read what other people say before I trust the price. "
            "That stops me buying something just because it costs more. "
            "I feel safer when I judge a product by comments, not by how expensive it is."
        ),
        sampleZh=(
            "不一定。小红书上有便宜但评论好的，也有很贵、其实主要是广告的。"
            "我会先看别人怎么说，再决定信不信价格。"
            "这样就不会只因为贵就买。"
            "按评论判断比按贵不贵判断更安心。"
        ),
    )

    # --- Do you prefer online shopping or in-store shopping? (duibi) ---
    _p(
        "Do you prefer online shopping or in-store shopping?",
        "phone_xiaohongshu_wechat",
        logic="先选网购，说在家能看评论比价，再承认实体店能摸衣服但费时，最后说学生生活更适合线上。",
        kitHint="手机购物是主选项，实体店只作对照。",
        words={
            "正面回答": ["I prefer online shopping", "For most things, online"],
            "选项1的特点与作用": ["read comments at home", "compare prices on my phone", "no heavy bags"],
            "选项2的特点与作用": ["a store lets me touch clothes", "it takes more time"],
            "个人感受": ["online fits student life", "I still go out for a few things"],
        },
        sample=(
            "I prefer online shopping for most things. On my phone I can read comments and compare prices at home. "
            "In a store I can touch the item, which helps with clothes, but it takes more time. "
            "Online shopping is the one I use more as a student. "
            "Personally it fits my week better, even if I still visit a shop sometimes."
        ),
        sampleZh=(
            "大多数东西我更喜欢网购。在家就能用手机看评论、比价格。"
            "店里能摸到东西，买衣服有用，但更花时间。"
            "作为学生，我用网购更多。"
            "更适合我的一周，不过有时还是会去店里。"
        ),
    )
    _p(
        "Do you prefer online shopping or in-store shopping?",
        "mall_street_market",
        logic="先选实体店买衣服零食，说能看真实颜色尺码，再讲网购适合书但图片可能不准，最后说当面买更有把握。",
        kitHint="商场和街市能看到实物，用来支持线下，不把回答写成只逛夜市。",
        words={
            "正面回答": ["I prefer in-store shopping", "Shops for clothes and snacks"],
            "选项1的特点与作用": ["I see the real colour and size", "mall or street market", "I can take it home at once"],
            "选项2的特点与作用": ["online is faster for books", "the photo can be wrong"],
            "个人感受": ["more sure in person", "I enjoy the short walk"],
        },
        sample=(
            "I prefer in-store shopping for clothes and snacks. At a mall or street market I can see the real colour and size. "
            "I pay and take the thing home the same day. "
            "Online shopping is faster for books, but the photo can be wrong. "
            "I feel more sure when I buy things in person."
        ),
        sampleZh=(
            "衣服和零食我更喜欢在店里买。商场或街市能看到真实颜色和尺码。"
            "当天付款就能拿走。"
            "书用网购更快，但图片可能不准。"
            "当面买我更有把握。"
        ),
    )