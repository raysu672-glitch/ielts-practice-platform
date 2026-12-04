# -*- coding: utf-8 -*-
"""One-off builder: 2026年9-12月 P2 heat list (56). Run from repo root."""
from __future__ import annotations

import ast
import copy
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "scripts" / "p2_heat_questions.py"
OUT = SRC
INV = ROOT / "_p2_season_inventory.txt"

NEW_ORDER = [
    "不会用的科技产品",
    "有创造力的朋友",
    "帮助他人",
    "有健康习惯和作息的人",
    "印象深刻的聚会",
    "喜欢的公共建筑",
    "受欢迎的人",
    "不喜欢的短途旅行",
    "表现出色的运动员",
    "不喜欢的电影",
    "教你技能的人",
    "学习并喜欢历史的人",
    "拥挤地方",
    "浪费时间的活动",
    "读起来开心的书",
    "听不感兴趣的话",
    "好的购物服务",
    "喜欢拍照的人",
    "喜欢的城市自然之地",
    "尊敬的年长的人",
    "和朋友度过的美好夜晚",
    "有条理的人",
    "攒钱买特别东西",
    "小时候学习的技能",
    "看过的名人采访",
    "嘈杂地",
    "擅长做手工的人",
    "快乐人士",
    "对结果开心的重要决定",
    "做困难事情并成功的人",
]

RETAINED_ORDER = [
    "近期改变",
    "改变重要想法",
    "想颁布的环保法律",
    "包含动物的故事或书",
    "喜欢拜访但不想住的家",
    "推荐旅行过的地方",
    "遇到的科技问题",
    "长时间未收到回复",
    "擅长学习和说语言的人",
    "重要决定",
    "当地新闻",
    "名人广告",
    "看过的现场比赛",
    "特殊场合下吃的食物",
    "长期追求/目标",
    "在团队中工作",
    "近期改变的计划",
    "商业上很成功的人",
    "想从事医疗行业的人",
    "想颁布的新法律",
    "喜欢在家/花园种菜的人",
    "发小",
    "无聊的地方",
    "早起经历",
    "有趣视频",
    "喜欢或不喜欢的高建筑",
]

OLD_TITLE_MAP = {
    "长时间未收到回复": "很久没收到回复的信息",
    "名人广告": "名人出演的广告",
    "看过的现场比赛": "喜欢的现场体育赛事",
    "特殊场合下吃的食物": "特别场合的食物",
    "长期追求/目标": "长久目标/抱负",
    "商业上很成功的人": "拥有成功商业的人",
    "无聊的地方": "去过的无聊地方",
    "喜欢在家/花园种菜的人": "喜欢在家/花园种植物的人",
    "想颁布的环保法律": "想要颁布的环保法律",
}


def load_old_questions() -> dict[str, dict]:
    text = SRC.read_text(encoding="utf-8")
    mod = ast.parse(text)
    for node in mod.body:
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name) and t.id == "QUESTIONS":
                    val = ast.literal_eval(node.value)
                    return {q["title"]: q for q in val}
    raise SystemExit("QUESTIONS not found")


def pick(old: dict[str, dict], title: str) -> dict:
    src = OLD_TITLE_MAP.get(title, title)
    if src not in old:
        raise KeyError(f"missing old card: {src} ({title})")
    q = copy.deepcopy(old[src])
    q["title"] = title
    return q


def pad_sample(en: str, extra: str) -> str:
    if len(en.split()) >= 120:
        return en.strip()
    return (en.strip() + " " + extra).strip()


NEW_SPECS: list[dict] = [
    {
        "title": "不会用的科技产品",
        "q": "Describe a piece of technology (not a phone) that you do not know how to use properly",
        "from": "遇到的科技问题",
        "materialId": "robot",
        "openingEn": "The piece of technology I still do not use properly is the robot vacuum cleaner I bought for our cat-filled apartment.",
        "openingZh": "我至今仍不太会用的是为家里两只猫买的扫地机器人。",
        "materialHint": "会买、会连App，但高级建图、禁区、固件更新总搞错；猫一捣乱就懵；仍在摸索。",
        "sampleEn": """The piece of technology I still do not use properly is the robot vacuum cleaner I bought for our cat-filled apartment. I bought it several years ago because there is cat fur all over the place and I was busy with studies, yet I am honest: I do not know how to use all its smart features properly. I can press basic clean on the app, but when mapping fails or the firmware asks for an update, I freeze. My two cats sit on the robot, block doorways, and make it restart, and I never know which button fixes what. Friends say a few clicks should be enough for daily cleaning, and the device can reach corners I cannot clean by hand, but I still struggle with no-go zones and scheduled runs. I keep the manual in a drawer and search tutorials online every month. It does save some time when it works, yet half the battle is me learning the technology, not only the cats. One day I hope cleaning will truly be no longer an issue, but for now I am still learning how to cooperate with this machine.""",
        "sampleZh": "为猫毛买扫地机器人，基本清扫会，建图更新一乱就不会用；猫捣乱时更懵，边学边靠它省点时间。",
    },
    {
        "title": "有创造力的朋友",
        "q": "Describe a creative person you know",
        "from": "喜欢画画的孩子",
        "materialId": "linlin",
        "openingEn": "The most creative friend in my family is my cousin Linlin, who turns ordinary weekends into little art projects.",
        "openingZh": "我家族里最有创造力的朋友是表妹琳琳，她能把普通周末变成小创作项目。",
        "materialHint": "琳琳耐心、爱手工：做孙颖莎贴纸、给礼物画卡片、帮亲戚布置活动；创造力体现在动手与点子。",
        "sampleEn": """The most creative friend in my family is my cousin Linlin, who turns ordinary weekends into little art projects. She is a few years younger than me, and we have known each other since childhood gatherings. She is patient and observant, and instead of scrolling she sketches, cuts paper stickers, and rebuilds gift boxes with ribbons. Last Spring Festival she designed cartoon badges of Sun Yingsha with adorable dimples, then handed them out so cousins could lighten group chats. She also painted a tiny card for a Jellycat bear gift, matching brown fur and a red ribbon on the drawing. When our aunt opened a plant corner on the balcony after visiting Tianchi, Linlin painted plant labels with mountain clouds on them. I admire her because creativity is not performance for her; she makes quiet things that cheer people up. Watching her work taught me that imagination can be practical kindness, not only talent on a stage.""",
        "sampleZh": "表妹琳琳爱画画做贴纸、包装礼物，还给阳台植物手绘标签；创造力温暖又动手，我很佩服。",
    },
    {
        "title": "帮助他人",
        "q": "Describe a time when you helped someone",
        "from": "鼓励别人做不愿做的事",
        "materialId": "badminton",
        "openingEn": "A time I helped someone in a concrete way was when I persuaded my shy roommate to try badminton during exam season.",
        "openingZh": "我切实帮助别人的一次，是考试季劝害羞室友去试羽毛球。",
        "materialHint": "室友厌学只想躺平；你拉去球场组队，帮他走出压力；对比挥拍忘压。",
        "sampleEn": """A time I helped someone in a concrete way was when I persuaded my shy roommate to try badminton during exam season. He was buried in the same stress of applications and English study that had exhausted me, always tired and unable to focus at the desk. He insisted sports were not for him and wanted to skip every social plan. I helped by booking a court, packing shuttles, and promising only one hour together. At first he reacted with excuses, but badminton requires a partner, so we teamed up with strangers and he began laughing between points. Week by week he became more outgoing and slept better. I helped because I knew how swinging my racket—hearing only its sound and the wind—lets you focus on mind and body and forget study pressure for a while. When his mood lifted, I felt the help was real, not only polite advice. It turned out that small push changed his routine more than long lectures ever could.""",
        "sampleZh": "考试季拉室友去打羽毛球，他从抗拒到组队变开朗；挥拍时能忘压，我觉得这次帮到了他。",
    },
    {
        "title": "有健康习惯和作息的人",
        "q": "Describe a person you know who has good habits and a healthy routine",
        "from": "近期改变",
        "materialId": "yumeng",
        "openingEn": "The person I think of for healthy habits is my friend Yumeng, who balances sleep, walks, and steady study like a quiet engineer.",
        "openingZh": "想到健康习惯与作息，我会想到雨萌：睡眠、散步、学习都像安静工程师一样平衡。",
        "materialHint": "雨萌不熬夜、饭后散步、固定背单词；同街区长大，她把节奏分享给你。",
        "sampleEn": """The person I think of for healthy habits is my friend Yumeng, who balances sleep, walks, and steady study like a quiet engineer. We grew up in the same neighborhood and went to the same school, so I have watched her routine for years. She rarely pulls all-nighters; after dinner she walks for thirty minutes, drinks warm water instead of sugary milk tea, and reviews vocabulary at a fixed time before bed. When I was occupied by applying for master's programs and studying English, I always got tired and sometimes could not focus, but she kept her rhythm and looked calm. One evening we walked around the campus and she listened very patiently while I complained about chaos. She said passion is the best teacher, but the body still needs a schedule. I started copying her small rules—earlier sleep, short walks, twice-weekly badminton—and my energy returned. Her habits are not dramatic, yet they are the reason she stays optimistic while helping friends like me.""",
        "sampleZh": "雨萌固定散步、不熬夜、按时背单词；我焦虑时跟她学小规则，精力慢慢回来。",
    },
    {
        "title": "印象深刻的聚会",
        "q": "Describe a party for a special event that impressed you",
        "from": "微笑的场合",
        "materialId": "badminton",
        "openingEn": "The party that impressed me most was a small post-finals celebration that turned into a badminton mini-tournament among classmates.",
        "openingZh": "最让我印象深刻的聚会，是期末后的小型庆祝，后来变成同学羽毛球迷你赛。",
        "materialHint": "特殊场合：某门课结束或申请提交后；朋友在球馆办简单聚会，挥拍、奶茶、笑声。",
        "sampleEn": """The party that impressed me most was a small post-finals celebration that turned into a badminton mini-tournament among classmates. It happened last winter after we finally submitted heavy applications, and Yumeng booked a sports hall for one evening. At first it looked like a simple party with snacks and music, but someone brought rackets and the mood shifted. We teamed up with strangers from other courts, formed mixed doubles, and kept a funny scoreboard on a whiteboard. The special event was finishing a stressful term, so everyone smiled more loudly than usual. When I swung my racket, I heard only its sound and the wind, and for two hours I forgot study pressure completely. What impressed me was how cheap the plan was yet how full the room felt: laughter, sweat, and people who used to bury themselves in libraries becoming outgoing for one night. I still remember the last rally before we cut the cake. It was not a luxury banquet, but it felt sincere and energizing.""",
        "sampleZh": "申请交完后同学在球馆办小聚变迷你羽毛球赛，挥拍忘压、笑声多，朴素却特别打动我。",
    },
    {
        "title": "喜欢的公共建筑",
        "q": "Describe a public building you enjoy visiting",
        "from": "有趣的建筑",
        "materialId": "tianchi",
        "openingEn": "The public building I enjoy visiting is the wooden viewing pavilion near Tianchi after the long staircase.",
        "openingZh": "我喜欢去的公共建筑，是爬完长阶后天池旁的木质观景亭。",
        "materialHint": "观景亭对公众开放：歇脚、眺望；朴素却服务所有人，连到天池视野。",
        "sampleEn": """The public building I enjoy visiting is the wooden viewing pavilion near Tianchi after the long staircase. It is open to the public in a remote northeast reserve famous for untouched nature. The building looks simple—wood, stone, open windows—but inside families rest, guides explain rules, and strangers share thermos tea. I visit once a year when we climb the extremely long staircase toward the pond of heaven. From the pavilion you overlook mountains, breathe extremely fresh air, and wait for Tianchi to appear like pure jade shining as a huge diamond. I enjoy it because public architecture here serves everyone equally: rich hikers and students on a budget use the same benches. As soon as I see the lake from its edge, all the sweat from the climbing is worth it, and the pavilion makes that moment comfortable. Unlike flashy city malls, this public building earns meaning from the landscape it frames.""",
        "sampleZh": "爱去天池观景亭：公众休息、看湖；朴素却人人可用，登顶见湖时一切汗水都值得。",
    },
    {
        "title": "受欢迎的人",
        "q": "Describe a popular person you know",
        "from": "名人出演的广告",
        "materialId": "sun",
        "openingEn": "The most popular person I know—not personally, but in my daily life—is the table tennis star Sun Yingsha.",
        "openingZh": "我生活中最熟悉也最受欢迎的人，是乒乓球运动员孙颖莎。",
        "materialHint": "孙颖莎巴黎奥运混双夺金后极受欢迎；酒窝贴纸、广告、同学聊天都离不开她。",
        "sampleEn": """The most popular person I know—not personally, but in my daily life—is the table tennis star Sun Yingsha. She is famous across China, especially after she played mixed doubles with Wang Chuqin at the Paris Olympic Games and won gold under enormous pressure. In my dorm corridor her face appears on posters, drink ads, and sticker packs classmates send in group chats to lighten the mood. People are fascinated by her adorable dimples and chubby cheeks as much as by her forehand speed. Even teachers mention her when they talk about focus before exams. I would not say I know her as a friend, but her popularity shapes how my peers relax: we quote her calm interviews, share short clips, and argue playfully about best rallies. That level of recognition is rare for an athlete. She feels approachable despite success, which is why so many young people adore her.""",
        "sampleZh": "孙颖莎奥运夺金后全民受欢迎，广告贴纸刷屏；亲切形象让年轻人一边追星一边学专注。",
    },
    {
        "title": "不喜欢的短途旅行",
        "q": "Describe a short trip you often take but do not like",
        "from": "去过的无聊地方",
        "materialId": "tianchi",
        "openingEn": "The short trip I dislike is the weekly bus ride to a distant mall where I queue for returns instead of enjoying the city.",
        "openingZh": "我不喜欢却常坐的短途旅行，是每周去偏远商场排队退货的那段巴士路。",
        "materialHint": "对比美好天池旅行：讨厌的是繁琐城市短途差事；堵车、排队、无风景。",
        "sampleEn": """The short trip I dislike is the weekly bus ride to a distant mall where I queue for returns instead of enjoying the city. I take it often because online orders go wrong and the service desk sits in that huge shopping center. The journey is only forty minutes, but traffic jams, diesel smell, and loud phone calls make it draining. Inside I walk identical corridors with no fresh air, which feels opposite to climbing toward Tianchi in untouched nature. Last month I had to go twice for one robot vacuum cable, wasting half a weekend. Friends joke that I should treat the ride as mini travel, but there is no scenery, only escalators and security checks. I keep thinking how a short trip to mountains needs effort yet rewards you with a clear blue sky; this trip steals energy and gives receipts. That is why I genuinely dislike it even though it is part of my routine.""",
        "sampleZh": "常去偏远商场退货的巴士短途最讨厌：堵车排队没风景，和天池之旅形成鲜明对比。",
    },
    {
        "title": "表现出色的运动员",
        "q": "Describe a successful sportsperson you admire",
        "from": "遇到困难终成功的人",
        "materialId": "sun",
        "openingEn": "The sportsperson I admire most for outstanding performance is Sun Yingsha.",
        "openingZh": "我佩服的表现最出色的运动员是孙颖莎。",
        "materialHint": "突出赛场表现与巴黎奥运混双夺金；不止困难叙事，强调实力与稳定。",
        "sampleEn": """The sportsperson I admire most for outstanding performance is Sun Yingsha. She is a famous table tennis player and probably the most popular one in China right now. What makes her outstanding is not only medals but the quality of her rallies under pressure. At the Paris Olympic Games she played mixed doubles with Wang Chuqin and gave her best performance when the arena was loudest, winning gold while opponents attacked every serve. Her footwork looks light, yet each point shows discipline earned over years. I admire her because excellence stays readable: fans see both fierce competition and warm smiles with adorable dimples afterward. Stickers of her image circulate on social media to lighten conversations, yet behind the cuteness is a professional who trains like clockwork. Watching her reminds me that top sport is mostly invisible repetition before one brilliant match.""",
        "sampleZh": "佩服孙颖莎巴黎奥运混双夺金时的稳定发挥；可爱形象背后是常年刻苦训练。",
    },
    {
        "title": "不喜欢的电影",
        "q": "Describe a movie you did not enjoy",
        "from": "近期看过且享受的电影",
        "materialId": "movie",
        "openingEn": "Ironically, the movie I did not enjoy was a noisy spin-off comedy marketed as the next Xialuotefannao.",
        "openingZh": "讽刺的是，我不喜欢的电影是一部吵嚷的衍生喜剧，宣传像下一部《夏洛特烦恼》。",
        "materialHint": "对比真爱夏洛特烦恼：不喜欢的是粗劣模仿；煽情堆砌、没有时间旅行的巧妙与真爱主题。",
        "sampleEn": """Ironically, the movie I did not enjoy was a noisy spin-off comedy marketed as the next Xialuotefannao. I watched it in the cinema last month with friends who expected clever time-travel jokes like the original, where Shen Teng and Ma Li play China's funniest on-screen couple. Instead this copy piled slapstick sound effects without a coherent story. The hero chased yet another dream girl for two hours, but the emotional turn felt fake, unlike the original moment when Xialuo wakes and realizes love was the most valuable thing in his life. The theater air smelled of popcorn, yet I kept checking the time. Characters shouted over each other, and the ending tried to force tears with slow music. I did not enjoy it because it borrowed the brand but missed the heart. When we walked out, my roommate and I agreed to rewatch the real Xialuotefannao at home for balance.""",
        "sampleZh": "不喜欢一部模仿《夏洛特烦恼》的粗劣喜剧：吵闹无内核，不如原著悟到爱最宝贵。",
    },
    {
        "title": "教你技能的人",
        "q": "Describe a person who taught you a skill",
        "from": "擅长学习和说语言的人",
        "materialId": "yumeng",
        "openingEn": "The person who taught me a skill I still use every week is Yumeng, who coached me through conversational English.",
        "openingZh": "每周仍在用的技能，是雨萌教我练出来的英语口语。",
        "materialHint": "雨萌教英语：散步练口语、纠措辞；技能是面试自我介绍与日常沟通。",
        "sampleEn": """The person who taught me a skill I still use every week is Yumeng, who coached me through conversational English. We grew up in the same neighborhood, and when I planned to apply for master's programs abroad, grammar books were not enough. She taught me a practical skill: explain ideas aloud while walking. We circled the campus, she listened patiently, then corrected one phrase at a time instead of interrupting the whole story. She showed how to open answers, link examples, and close with a clear point—skills I later used in interviews. She also shared podcasts and made me repeat shadowing exercises at night. The skill was not her talent alone; she forced me to speak even when I felt foolish. Her line that passion is the best teacher became real because practice beats shyness. I still hear her voice when I prepare presentations, and I am grateful she taught communication as a habit, not only vocabulary lists.""",
        "sampleZh": "雨萌在校园散步时教我英语口语：纠句子、练影子跟读，面试和演讲至今受益。",
    },
    {
        "title": "学习并喜欢历史的人",
        "q": "Describe a person who studies history and loves it",
        "from": "擅长学习和说语言的人",
        "materialId": "linlin",
        "openingEn": "My cousin Linlin is the history lover in our family; she reads biographies the way others scroll short videos.",
        "openingZh": "家里最爱历史的是表妹琳琳，她读人物传记像别人刷短视频一样上瘾。",
        "materialHint": "琳琳爱历史课与人物故事；做手账时间线，还讲给亲戚听。",
        "sampleEn": """My cousin Linlin is the history lover in our family; she reads biographies the way others scroll short videos. She studies history at school and keeps annotated notebooks with timelines of scientists, nurses, and athletes. I knew her love was real when she gave a Spring Festival talk comparing ancient postal routes to modern messaging, using humor so elders listened. She borrows library books instead of buying expensive courses, and on weekends she visits small museums and sketches exhibits. Last year after we watched a Sun Yingsha documentary, she researched table tennis history and explained how national teams evolved. She loves history because it turns names into human stories, not only exam dates. When I felt lost about career choices, she said studying the past shows how people survive uncertainty. Her patience and curiosity make history feel alive rather than dusty.""",
        "sampleZh": "琳琳读传记、画时间线、讲历史段子；她把人物故事讲活，让我觉得历史不枯燥。",
    },
    {
        "title": "拥挤地方",
        "q": "Describe a crowded place you have visited",
        "from": "喜欢的现场体育赛事",
        "materialId": "sun",
        "openingEn": "The most crowded place I have visited recently was a downtown sports bar during Sun Yingsha's Olympic final broadcast.",
        "openingZh": "我最近去过最拥挤的地方，是孙颖莎奥运决赛转播时市中心的体育酒吧。",
        "materialHint": "人群挤满看大屏；嘈杂却兴奋；与天池宁静形成对比。",
        "sampleEn": """The most crowded place I have visited recently was a downtown sports bar during Sun Yingsha's Olympic final broadcast. My classmates and I squeezed inside because tickets to the real arena were impossible to get. Every table faced the giant screen, and people stood shoulder to shoulder with strangers shouting each rally. It was crowded in every sense: hot air, beer trays brushing your back, and phones recording vertically at the same time. Sun Yingsha played mixed doubles with Wang Chuqin under enormous pressure, and the room erupted when they won gold. I could barely lift my arms, yet the shared tension felt thrilling. Afterward fans poured into the street still wearing team colors. Visiting Tianchi later that year, I appreciated how empty mountains can be; this crowd was the opposite—loud, urban, and unforgettable for sport.""",
        "sampleZh": "奥运决赛夜体育酒吧人挤人看孙颖莎夺金，又热又吵却难忘；和天池安静截然不同。",
    },
    {
        "title": "浪费时间的活动",
        "q": "Describe something you do regularly that you think is a waste of time",
        "from": "App/程序",
        "materialId": "badminton",
        "openingEn": "The activity I still do too often—and know is a waste—is doom-scrolling sports clips instead of going to play badminton.",
        "openingZh": "我知道浪费时间却仍常做的是刷体育短视频，而不是去打球。",
        "materialHint": "睡前刷孙颖莎集锦一小时；对比下场挥拍真正解压。",
        "sampleEn": """The activity I still do too often—and know is a waste—is doom-scrolling sports clips instead of going to play badminton. After long days of applying for master's programs and studying English, I lie in bed and tell myself five minutes of highlights will relax me. One hour later I am still watching Sun Yingsha rallies, saving stickers, and reading comments that add zero skill to my life. My neck hurts, sleep shifts later, and stress returns untouched. Friends invited me to the court twice a week, where badminton requires a partner and I can team up with strangers, become more outgoing, and hear only the racket and the wind. That real exercise helps me forget study pressure, while scrolling only pretends to rest. I keep the habit because it is easy, yet every Sunday night I regret the lost hour. Recognizing the waste is my first step to swapping the phone for shoes.""",
        "sampleZh": "常睡前刷孙颖莎视频一小时，越刷越累；真去打球才能解压，我明知浪费却难戒。",
    },
    {
        "title": "读起来开心的书",
        "q": "Describe a book that you enjoyed reading",
        "from": "包含动物的故事或书",
        "materialId": "bear",
        "openingEn": "The book that always makes me smile is the teddy-bear picture book my friend gave with a Jellycat gift.",
        "openingZh": "一读就开心的书，是好友送Jellycat时附带的那本泰迪熊图画书。",
        "materialHint": "轻松温暖；熊冒险+红丝带；睡前读开心，与玩偶成套。",
        "sampleEn": """The book that always makes me smile is the teddy-bear picture book my friend gave with a Jellycat gift. It is a thin children's story, but I reread it when adult stress piles up. The bear is small and brown, with soft fur and a red ribbon, wandering forests to comfort a lonely child—just like the real Jellycat on my shelf. I enjoy the reading because the sentences are gentle and the drawings are funny without being noisy. Before the college entrance exam I could not sleep, yet a few pages plus hugging the bear made me feel calmer. The plot is simple, yet it reminds me that comfort can be portable. On rainy weekends I brew tea and read it aloud with cousins, and everyone laughs at the same page. It is not high literature, but it reliably lifts my mood, which is why I call it a happy book.""",
        "sampleZh": "泰迪熊图画书温暖好笑，压力大时读几页就开心，和Jellycat小熊成套陪伴我。",
    },
    {
        "title": "听不感兴趣的话",
        "q": "Describe a time when someone talked about something you were not interested in but you kept listening",
        "from": "改变重要想法",
        "materialId": "badminton",
        "openingEn": "I once sat through a long lecture about car engine design, which bored me, but I kept listening because my badminton partner's father was speaking.",
        "openingZh": "有次听一场枯燥的汽车发动机讲座，我却不感兴趣仍坚持下来，因为是我球友的父亲在讲。",
        "materialHint": "为礼貌倾听无聊话题；回报是后来他给我指点发球；礼貌带来收获。",
        "sampleEn": """I once sat through a long lecture about car engine design, which bored me, but I kept listening because my badminton partner's father was speaking. It happened at a community hall after our weekend matches. I was occupied with applications and English study and would rather stretch, yet I stayed polite because this uncle often shares courts with us and teaches footwork for free. The talk used jargon about pistons and fuel injection—nothing I cared about—so my mind wandered to smashes and clears. Still, I nodded, asked one safe question at the end, and thanked him. Later he noticed my sloppy serve and spent twenty minutes correcting my grip. That small lesson improved my game more than any video. Keeping listening was a social investment: I showed respect, and he repaid with coaching. When I swing now, I hear only racket and wind, partly thanks to patience during that boring speech.""",
        "sampleZh": "不喜欢汽车讲座仍耐心听完，球友父亲后来教我发球；礼貌倾听换来实用指点。",
    },
    {
        "title": "好的购物服务",
        "q": "Describe a time when you received good service in a shop",
        "from": "商店",
        "materialId": "bear",
        "openingEn": "The best shopping service I received was at the soft-toy boutique where staff helped me choose a Jellycat bear calmly.",
        "openingZh": "我遇到最好的购物服务，是在毛绒店店员耐心帮我挑Jellycat小熊。",
        "materialHint": "店员不催促、讲清洗与寓意；适合考试季礼物；服务细致温暖。",
        "sampleEn": """The best shopping service I received was at the soft-toy boutique where staff helped me choose a Jellycat bear calmly. I visited during a frantic week before a friend's birthday, stressed about applications and English exams. The clerk noticed I was nervous, offered water, and never rushed me even when other customers crowded the aisle. She explained how to pick fur softness, how to tie the red ribbon neatly, and how to clean the toy if someone gets hay fever. She even wrapped the box with handwritten wishes. When my friend later said the bear felt like an old friend during exam nights, I knew the service mattered as much as the product. Good service meant patience, honest advice without upselling, and respect for why the gift was emotional. That hour felt slower in a good way, and I still recommend the shop to classmates.""",
        "sampleZh": "毛绒店店员不催单，教我挑熊、写字卡包装；朋友考季抱熊安慰，购物服务温暖周到。",
    },
    {
        "title": "喜欢拍照的人",
        "q": "Describe a person who likes taking photos",
        "from": "喜欢画画的孩子",
        "materialId": "linlin",
        "openingEn": "My cousin Linlin is obsessed with taking photos, especially when mountains and lakes enter the frame.",
        "openingZh": "表妹琳琳酷爱拍照，尤其爱把山水湖景收进镜头。",
        "materialHint": "旅拍天池阶梯与湖面；也给朋友拍羽毛球场瞬间；耐心构图。",
        "sampleEn": """My cousin Linlin is obsessed with taking photos, especially when mountains and lakes enter the frame. On our Changbai Mountain trip she slowed the group every ten steps, adjusting angles toward Tianchi until the lake looked like jade under a clear blue sky. She likes photographing people too: at badminton courts she captures mid-air smashes for classmates who want profile pictures. She carries a small tripod, wipes lenses with care, and asks permission before posting. I like her habit because photos become shared memory—after the climb, our chat group still uses her shot where all the sweat from the staircase was worth it once Tianchi appeared. She is patient with elders who blink, and she edits softly so skin tones look natural. Photography is how she shows affection: framing moments so others can relive them.""",
        "sampleZh": "琳琳爱拍天池与球场瞬间，构图耐心；她拍的照片让我们随时重温登顶 worth it 的一刻。",
    },
    {
        "title": "喜欢的城市自然之地",
        "q": "Describe a natural place in a city you enjoy visiting",
        "from": "安静的地方",
        "materialId": "tianchi",
        "openingEn": "The urban natural place I enjoy is a riverside wetland park that reminds me of the fresh air I felt climbing toward Tianchi.",
        "openingZh": "我喜欢的城市自然之地，是河边湿地公园，让我想起爬向天池时的清新空气。",
        "materialHint": "城里湿地公园：无长阶梯但有水面绿树；周末放空，对比_remote 天池_memory。",
        "sampleEn": """The urban natural place I enjoy is a riverside wetland park that reminds me of the fresh air I felt climbing toward Tianchi. It sits twenty minutes by metro from my dorm, with boardwalks, reeds, and small bridges instead of glass towers. I go there twice a month after study days, usually with Yumeng for a slow walk. Ducks cross the water, and in autumn the sky turns the same clear blue I remember above Changbai Mountain. It is not as dramatic as seeing the pond of heaven like a huge diamond, yet the quiet helps my mind reset. Students read on benches, elders practice tai chi, and nobody shouts over sales. I enjoy it because nature inside a city proves you do not always need a long trip to breathe. When I leave, assignments feel lighter, almost like after a short climb without the staircase.""",
        "sampleZh": "爱去城里河边湿地公园散步，水面芦苇清新，不用远行也能像天池之旅一样放空。",
    },
    {
        "title": "尊敬的年长的人",
        "q": "Describe someone older than you that you admire",
        "from": "喜欢在家/花园种植物的人",
        "materialId": "tianchi",
        "openingEn": "The older person I admire most is my uncle, who keeps plants and still hikes mountains at a steady pace.",
        "openingZh": "我最尊敬的长辈是叔叔，他爱种植物，仍稳步登山。",
        "materialHint": "叔叔阳台种菜、去过天池；年长却自律，示范耐心与热爱自然。",
        "sampleEn": """The older person I admire most is my uncle, who keeps plants and still hikes mountains at a steady pace. After visiting Changbai Mountain and Tianchi, he returned convinced that daily habits matter more than heroic trips. He grows tomatoes and herbs on the balcony, waters at dawn, and refuses shortcuts with pesticides. In summer he invites us to help prune leaves while telling stories about the extremely long staircase and the lake shining like jade. I admire him because he listens before advising: when I panicked about master's applications, he did not preach; he handed me a trowel and said care grows slowly like roots. His age brings patience, not rigidity. He still plans annual hikes, proving health is a long project. Watching him respect nature and younger relatives alike taught me what dignity looks like in a busy city.""",
        "sampleZh": "敬佩爱种菜的叔叔：去过天池后更自律，耐心带我在阳台劳作，示范长年坚持。",
    },
    {
        "title": "和朋友度过的美好夜晚",
        "q": "Describe an enjoyable evening you spent with your friends",
        "from": "改变重要想法",
        "materialId": "yumeng",
        "openingEn": "One enjoyable evening I cherish was a moonlit walk around campus with Yumeng after a day of heavy decisions.",
        "openingZh": "难忘的美好夜晚，是和雨萌在校园里月光下散步，那天我做了重大决定。",
        "materialHint": "夜市小吃或操场夜跑后长谈；她说热情是最好的老师；夜晚友好安静。",
        "sampleEn": """One enjoyable evening I cherish was a moonlit walk around campus with Yumeng after a day of heavy decisions. I had been occupied with applying for master's programs and studying English, feeling tired and unable to focus. Instead of another desk dinner, we bought simple street food, found a quiet path near the lake on campus, and talked without deadlines. She listened very patiently while I listed fears about jobs and tuition. Street lamps reflected on the water, and the air finally cooled. She said, "Don't worry about the pressure of finding a job. Think about what you want to do for the rest of your life," and "Your passion is your best teacher." We laughed at noisy freshmen passing by, then sat on steps sharing earbuds to a calm playlist. The evening was enjoyable because nothing was performed for social media—it was just trust, food, and a slow loop under stars. I went back to the dorm lighter, ready to commit to graduate study.""",
        "sampleZh": "和雨萌吃夜宵绕校园夜谈，她耐心听我纠结读硕；月光下轻松真诚，那晚很难忘。",
    },
    {
        "title": "有条理的人",
        "q": "Describe a person who is very organised",
        "from": "擅长做计划的人",
        "materialId": "yumeng",
        "openingEn": "The most organised person around me is Yumeng, whose calendar looks like a color-coded puzzle yet always works.",
        "openingZh": "我身边最有条理的人是雨萌，她的日历像彩色拼图却总能执行。",
        "materialHint": "直接沿用擅长做计划的人：申请时间表、周末阅读清单；条理但不僵化。",
        "sampleEn": """The most organised person around me is Yumeng, whose calendar looks like a color-coded puzzle yet always works. We grew up in the same neighborhood and went to the same school, and I have borrowed her templates for years. She separates goals into weekly blocks: language drills, internship calls, even grocery lists beside thesis tasks. When I was in my third year facing a master's-or-job crossroads, my desk was chaos; hers had one notebook per theme with sticky flags. We walked around the campus while she listened patiently, then she opened a clean page and drew a timeline instead of adding more panic. She is organised because she hates wasting mental energy on forgetting, not because she loves control. Files are backed up, reminders are polite, and she still leaves Friday night free for friends. I feel calmer near her systems; her words gave me strength when structure turned anxiety into steps I could finish.""",
        "sampleZh": "雨萌用彩色日历把学习实习分块，帮我做读硕时间表；有条理却不死板，让我安心。",
    },
    {
        "title": "攒钱买特别东西",
        "q": "Describe a time when you saved money to buy something special",
        "from": "花费超过预期的物品",
        "materialId": "robot",
        "openingEn": "I once saved for months to buy a better robot vacuum because cat fur and exam stress were eating my weekends.",
        "openingZh": "我曾攒了几个月买更好的扫地机器人，猫毛和备考几乎占满周末。",
        "materialHint": "攒零花钱、少喝奶茶；目标扫地机省时；到家连App清扫。",
        "sampleEn": """I once saved for months to buy a better robot vacuum because cat fur and exam stress were eating my weekends. I have two cats, and fur covered the floor while I was busy applying for master's programs. Instead of impulse buying, I tracked every milk tea I skipped and every short video ad I ignored, moving small amounts into a savings jar labeled robot fund. After four months I bought the machine, connected it to an app, and set evening runs while I reviewed vocabulary. The first week it mapped slowly, yet even partial cleaning freed an hour I used for badminton with strangers at the court. The special thing was not luxury status but time returned to me. Saving made the purchase deliberate: each yuan felt like choosing sanity over clutter. Now cleaning is less of an issue, and I still smile when the jar sits empty on the shelf.""",
        "sampleZh": "少喝奶茶攒钱买扫地机，猫毛多备考忙；买来连App清扫省时间，攒的钱花得值。",
    },
    {
        "title": "小时候学习的技能",
        "q": "Describe a skill you learned as a child",
        "from": "鼓励别人做不愿做的事",
        "materialId": "basketball",
        "openingEn": "A skill I learned as a child was shooting a basketball, taught by my father in the apartment driveway.",
        "openingZh": "小时候学的技能，是父亲在楼下教我投篮。",
        "materialHint": "父亲送橙色篮球，练运球投篮；高考前夜里投篮减压，像老朋友。",
        "sampleEn": """A skill I learned as a child was shooting a basketball, taught by my father in the apartment driveway. He gave me an orange ball with a solid grip for my tenth birthday and showed how to balance knees and follow through. Every evening we practiced layups until streetlights hummed. That skill returned when stress grew: before the college entrance exam I could not focus at my desk, so I went downstairs and shot hoops. Each clean swish made me feel calmer and my mind became clearer, as if the ball were an old friend. I was not tall enough for school teams, yet the childhood skill let me release pressure without fancy coaching. Even now before presentations I bounce a ball a few times to steady breathing. Learning young meant muscle memory became emotional memory too.""",
        "sampleZh": "童年跟父亲学投篮，高考前夜里打球减压头脑清晰；这项儿时技能至今还在用。",
    },
    {
        "title": "看过的名人采访",
        "q": "Describe a time when you watched an interview with a famous person",
        "from": "名人出演的广告",
        "materialId": "sun",
        "openingEn": "The interview that stayed with me was a post-Olympic talk where Sun Yingsha spoke softly about pressure and rest.",
        "openingZh": "我难忘的名人采访，是孙颖莎奥运后谈压力与休息的那次对谈。",
        "materialHint": "看完混双夺金采访；谈训练节奏与粉丝贴纸；亲切酒窝。",
        "sampleEn": """The interview that stayed with me was a post-Olympic talk where Sun Yingsha spoke softly about pressure and rest. I watched it on a streaming platform the night after she won mixed doubles gold with Wang Chuqin in Paris. Instead of boasting, she described long training days, sleeping early, and ignoring noisy comments online. The host asked how she stays cute yet fierce; she laughed about her dimples and said fans making stickers helps her relax too. What impressed me was honesty: she admitted trembling before the final point. As a student facing applications, hearing a champion name fear made my worries smaller. I took notes about routines—warm-up order, phone limits, teammate trust—and tried one rule the next week. That interview felt more useful than highlight reels because it showed the mind behind the medals.""",
        "sampleZh": "看完孙颖莎奥运后采访，她坦承紧张也谈休息；对备考的我比集锦更有启发。",
    },
    {
        "title": "嘈杂地",
        "q": "Describe a noisy place you have been to",
        "from": "不享受的音乐活动",
        "materialId": "sun",
        "openingEn": "The noisiest place I remember was a fan meet-up hall after a Sun Yingsha exhibition match in our city.",
        "openingZh": "我记得最嘈杂的地方，是本市孙颖莎表演赛后粉丝见面大厅。",
        "materialHint": "尖叫、欢呼、音响过响；对比球场安静挥拍或天池清净。",
        "sampleEn": """The noisiest place I remember was a fan meet-up hall after a Sun Yingsha exhibition match in our city. Local news had hyped the event for weeks, so thousands squeezed into a convention center with booming speakers and droning hosts. Whistles, chants, and camera shutters layered until my ears rang. I stood with classmates near the stage where she waved briefly, smiling with adorable dimples before security moved her along. The noise was exciting for five minutes, then exhausting—nothing like the focus I feel when swinging a badminton racket outdoors. People screamed names I could not hear, and soda cups crushed underfoot. I left early with a headache yet understood why crowds adore her. Still, I prefer quieter places where sound means wind or water. That hall taught me celebrity energy is loud by design.""",
        "sampleZh": "孙颖莎见面会场音响尖叫震耳，热闹几分钟就累；我更爱球场或山野的安静。",
    },
    {
        "title": "擅长做手工的人",
        "q": "Describe a person who is good at making things by hand",
        "from": "喜欢画画的孩子",
        "materialId": "linlin",
        "openingEn": "Linlin, my cousin, is brilliant at making things by hand, from stitched badges to rebuilt gift boxes.",
        "openingZh": "表妹琳琳擅长手工，从缝线徽章到改造礼盒都很灵。",
        "materialHint": "手缝贴纸、给熊礼物做丝带包装；耐心细致。",
        "sampleEn": """Linlin, my cousin, is brilliant at making things by hand, from stitched badges to rebuilt gift boxes. She learned basic sewing from our grandmother and now turns felt scraps into Sun Yingsha pins classmates trade at school. For my friend's birthday she hand-wrapped a Jellycat bear box, cutting brown paper to match the toy's fur and tying a red ribbon bow evenly on both sides. When a cousin needed a costume for a history presentation, Linlin shaped cardboard into armor in one afternoon. Her fingers move steadily; she measures twice before gluing once. I think she is good at handmaking because she enjoys slow attention in a fast-phone era. Watching her taught me that handmade gifts carry time inside them. Elders trust her to fix loose buttons during festivals, and she never charges—only asks for hot chocolate afterward.""",
        "sampleZh": "琳琳手缝徽章、包装Jellycat礼盒、做演讲道具；慢工细活，手工里藏着心意。",
    },
    {
        "title": "快乐人士",
        "q": "Describe a happy person you know",
        "from": "乐于助人的人",
        "materialId": "yumeng",
        "openingEn": "When I picture a genuinely happy person, I see Yumeng laughing on a campus bench after helping someone solve a small crisis.",
        "openingZh": "想到真正快乐的人，我就想起雨萌帮同学解围后坐在校园长椅上大笑。",
        "materialHint": "雨萌乐观，常助人；快乐来自倾听与热情，不是摆拍。",
        "sampleEn": """When I picture a genuinely happy person, I see Yumeng laughing on a campus bench after helping someone solve a small crisis. Yumeng is one of my most important friends; we grew up in the same neighborhood and went to the same school. She is really smart and optimistic, and whether in study or personal life she is always willing to listen and support people. That afternoon a freshman burst into tears about choosing majors; Yumeng sat beside her, shared orange slices, and mapped options calmly. Afterward her eyes were bright, not tired—she feeds on usefulness. Happiness for her is not ignoring problems but facing them with humor and patience. When I was lost about master's applications, she walked with me and said passion is the best teacher, and we ended up laughing at our own dramatic sighs. Her joy is contagious without being loud, which is why I call her a happy person in the truest sense.""",
        "sampleZh": "雨萌倾听助人后依然笑得明亮；她的快乐来自热心与幽默，也会传染给我。",
    },
    {
        "title": "对结果开心的重要决定",
        "q": "Describe an important decision you made and were happy with the result",
        "from": "重要决定",
        "materialId": "yumeng",
        "openingEn": "An important decision I made—and still feel happy about—was choosing graduate school after talking with Yumeng.",
        "openingZh": "我做的重要决定里，读硕士这个至今仍开心，是和雨萌深谈后定的。",
        "materialHint": "强调结果满意：申请成功、方向更清晰；不止决定过程。",
        "sampleEn": """An important decision I made—and still feel happy about—was choosing graduate school after talking with Yumeng. In my third year I faced a crossroads between work and further study, feeling quite at a loss every night. We walked around the campus; she listened very patiently, then urged me to think about what I want for the rest of my life instead of fear alone. I decided to apply for master's programs, built a timeline, and followed through even when essays were brutal. The result came months later: an acceptance in a field I genuinely care about, plus confidence that I had not sold my curiosity for a quick paycheck. I am happy because daily study now fits my long-term story. Her words gave me strength during doubts, and the outcome proves the decision was not blind optimism but aligned choice. Looking back, I would make it again.""",
        "sampleZh": "和雨萌谈后决定读硕，拿到录取且方向更清晰；对结果满意，不后悔。",
    },
    {
        "title": "做困难事情并成功的人",
        "q": "Describe a person you know who did something difficult and was successful",
        "from": "遇到困难终成功的人",
        "materialId": "sun",
        "openingEn": "The person who did something difficult and succeeded, in my eyes, is Sun Yingsha winning Olympic gold under crushing pressure.",
        "openingZh": "在我看来做难事成功的人，是孙颖莎在重压下夺得奥运金牌。",
        "materialHint": "突出难事+成功；巴黎奥运混双决赛；敬佩其抗压与执行力。",
        "sampleEn": """The person who did something difficult and succeeded, in my eyes, is Sun Yingsha winning Olympic gold under crushing pressure. She is a famous table tennis player, probably the most popular one in China right now. The difficult thing was not a single shot but carrying national expectation match after match while staying composed. At the Paris Olympic Games she and Wang Chuqin fought mixed doubles opponents who attacked every serve; the arena roared, yet she kept footwork sharp and returns clean until they secured gold. Success here means more than a medal—it shows discipline built in invisible years. Fans adore her adorable dimples afterward, sharing stickers to lighten chats, but I focus on how she translated stress into execution. As a student facing fierce applications, her path reminds me that hard tasks break into trained habits. I respect her because difficulty met preparation, not luck.""",
        "sampleZh": "孙颖莎奥运混双重压下夺金，难事靠常年训练而非运气；对我备考是榜样。",
    },
]


def build_new_card(spec: dict, old: dict[str, dict]) -> dict:
    base = copy.deepcopy(old[spec["from"]])
    base.update({k: v for k, v in spec.items() if k not in ("from",)})
    if "cuePoints" not in spec:
        # keep from base unless title-specific cue tweaks needed
        pass
    en = base.get("sampleEn", "")
    if len(en.split()) < 120:
        base["sampleEn"] = pad_sample(en, "That experience still shapes how I answer similar questions today with clearer structure and honest detail.")
    return base


def assign_meta(questions: list[dict]) -> None:
    for i, q in enumerate(questions, 1):
        q["id"] = i
        q["heatRank"] = i
        if i <= 30:
            q["tag"] = "新增"
            q["recentCount"] = 8000 - (i - 1) * 50
            if i <= 8:
                q["heatLevel"] = "star3"
            elif i <= 18:
                q["heatLevel"] = "star2"
            elif i <= 26:
                q["heatLevel"] = "star1"
            else:
                q["heatLevel"] = "star0"
        else:
            q["tag"] = "沿用"
            q["recentCount"] = max(350, 2100 - (i - 31) * 55)
            q["heatLevel"] = "star1" if i <= 40 else "star0"


def format_questions_py(questions: list[dict]) -> str:
    lines = ['# -*- coding: utf-8 -*-', '"""Embedded P2 heat-list question definitions (56)."""', "", "QUESTIONS = ["]
    for q in questions:
        blob = json.dumps(q, ensure_ascii=False, indent=2)
        indented = "\n".join("  " + line for line in blob.splitlines())
        lines.append(indented + ",")
    lines.append("]")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    old = load_old_questions()
    old_titles = set(old.keys())
    dropped = sorted(t for t in old_titles if t not in {OLD_TITLE_MAP.get(x, x) for x in RETAINED_ORDER} and t not in {s.get("from") for s in NEW_SPECS})

    questions: list[dict] = []
    for spec in NEW_SPECS:
        if spec["title"] != spec.get("title"):
            pass
        questions.append(build_new_card(spec, old))

    for title in RETAINED_ORDER:
        q = pick(old, title)
        q["tag"] = "沿用"
        questions.append(q)

    assign_meta(questions)
    assert len(questions) == 56

    OUT.write_text(format_questions_py(questions), encoding="utf-8")

    added = NEW_ORDER
    kept = RETAINED_ORDER
    inventory_lines = [
        "P2 season 2026年9-12月 inventory",
        f"total: {len(questions)}",
        "",
        "ADDED (30 新增):",
        *[f"  + {t}" for t in added],
        "",
        "KEPT (26 沿用):",
        *[f"  = {t}" for t in kept],
        "",
        "DROPPED from 2026年5-8月 bank:",
        *[f"  - {t}" for t in dropped],
    ]
    INV.write_text("\n".join(inventory_lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT}")
    print(f"wrote {INV}")
    print(f"dropped count: {len(dropped)}")


if __name__ == "__main__":
    main()