# -*- coding: utf-8 -*-
"""补全缺失的 applyOutline / applyMaterialAngle，写回 heat 并重建 p2-data.js。

- 保留 p2-data.js 里已有答题线
- 对缺线题按现行 sample 写可背中文线
- 跨型题写入 applyMaterialAngle（素材里须有对应角度步）
"""
from __future__ import annotations

import json
import pprint
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from p2_heat_questions import QUESTIONS  # noqa: E402

HEAT_PATH = ROOT / "scripts" / "p2_heat_questions.py"
P2_PATH = ROOT / "sources" / "kouyulianxi" / "p2-data.js"

# title -> outline rows（仅缺线题；已有线的从 p2-data 回收）
FILL_OUTLINES: dict[str, list[dict[str, str]]] = {
    "近期改变": [
        {"label": "改变是什么", "line": "开始固定打羽毛球，一周约两回"},
        {"label": "原因", "line": "申请硕士+学英语把我累垮，朋友劝我运动"},
        {"label": "我做了什么", "line": "逼自己到场、和陌生人组队，周末也约球"},
        {"label": "感受", "line": "更外向了；挥拍那会儿能把压力先放一边，我对这个改变很满意"},
    ],
    "改变重要想法": [
        {"label": "何时", "line": "大三那年，毕业路径选不定的时候"},
        {"label": "原来怎么想", "line": "觉得该赶紧工作，减轻家里压力"},
        {"label": "为何改", "line": "雨萌校园边走边听，让我先问自己想过什么样的生活"},
        {"label": "感受", "line": "先慌后松：改成认真准备读硕，至今感激那次谈话"},
    ],
    "长久目标/抱负": [
        {"label": "想了多久 / 是什么", "line": "大约三年；读完自己真正喜欢领域的硕士"},
        {"label": "怎么实现", "line": "按雨萌说的：每周练英语、攒研究想法、一步步交申请"},
        {"label": "为何设定", "line": "不想只被短期薪水推着走，想把热情当老师"},
        {"label": "感受", "line": "目标清楚后日常更稳，累的时候会想起她那句 go for it"},
    ],
    "名人出演的广告": [
        {"label": "是谁", "line": "乒乓球运动员孙颖莎"},
        {"label": "在哪看到", "line": "地铁屏、短视频、粉丝贴纸里到处是"},
        {"label": "广告讲什么", "line": "训练后喝运动饮料；酒窝笑容很自然"},
        {"label": "感受", "line": "不像硬广，奥运热度+可爱形象让品牌跟着火，我也更想动起来"},
    ],
    "推荐旅行过的地方": [
        {"label": "是什么 / 在哪", "line": "长白山天池；中国东北偏远自然区"},
        {"label": "看到/做了什么", "line": "爬极长阶梯，登顶看碧玉般湖面、极清的天"},
        {"label": "为何推荐", "line": "未过度开发，一看到湖，爬阶的汗都值了"},
        {"label": "感受", "line": "累但震撼，适合想躲开城市噪音的朋友"},
    ],
    "遇到的科技问题": [
        {"label": "问题是什么", "line": "新扫地机建图老失败"},
        {"label": "何时何地", "line": "刚买回家那周，猫毛满地的公寓"},
        {"label": "有多难 / 怎么解决", "line": "两只猫挡路捣乱；关猫、升级固件、设禁区后才稳住"},
        {"label": "结果", "line": "能定时清扫后真省时间"},
    ],
    "发小": [
        {"label": "是谁 / 怎么认识", "line": "雨萌；同街区、同学校一起长大"},
        {"label": "常一起做什么", "line": "小时候骑车分享零食；大学仍校园边走边聊大事"},
        {"label": "为何喜欢", "line": "聪明乐观，肯听，关键时刻给靠谱建议"},
        {"label": "感受", "line": "发小变成至今最信任的人"},
    ],
    "有趣视频": [
        {"label": "何时何地看", "line": "上周末睡前，在手机上看"},
        {"label": "讲什么", "line": "《夏洛特烦恼》剪辑：时间旅行、追梦、梦醒"},
        {"label": "为何看", "line": "朋友说剪辑好笑，我想放松一下"},
        {"label": "感受", "line": "又笑又能想一想：爱才是最宝贵的"},
    ],
    "喜欢的现场体育赛事": [
        {"label": "是什么", "line": "大屏转播孙颖莎奥运混双"},
        {"label": "何时何地 / 和谁", "line": "巴黎奥运期间，市区体育酒吧，和两个同学"},
        {"label": "为何喜欢", "line": "高压表现+全场喊比分，比一个人看更燃"},
        {"label": "感受", "line": "实力与酒窝笑容叠在一起，那晚很难忘"},
    ],
    "擅长做计划的人": [
        {"label": "是谁 / 怎么认识", "line": "雨萌；同街区长大的挚友"},
        {"label": "她做什么计划", "line": "申请时间表、实习目标、周末阅读清单，拆成一步步"},
        {"label": "例子", "line": "大三迷茫时她帮我把读硕路径排成可执行步骤"},
        {"label": "感受", "line": "有逻辑也有人情味，跟着她做计划我不那么慌"},
    ],
    "近期看过且享受的电影": [
        {"label": "何时何地 / 和谁", "line": "最近在家重温；有时和室友一起"},
        {"label": "讲什么", "line": "夏洛特时间旅行：追秋雅、成名，最后发现是梦"},
        {"label": "为何看 / 为何享受", "line": "沈腾马丽搞笑，又落到「爱最宝贵」"},
        {"label": "感受", "line": "笑完心里暖，想再安利给朋友"},
    ],
    "早起经历": [
        {"label": "何时", "line": "申请季压力最大那个月，早上六点"},
        {"label": "做什么", "line": "抢羽毛球场，清晨组队挥拍"},
        {"label": "为何早起", "line": "需要运动把脑子清空，再回去学"},
        {"label": "感受", "line": "虽困，但整天更清醒，压力小了"},
    ],
    "在团队中工作": [
        {"label": "做什么", "line": "组织周末羽毛球组队局"},
        {"label": "和谁 / 问题", "line": "不太熟的球友；时间难齐、水平差大"},
        {"label": "为何组队", "line": "羽毛球要搭档，也为减压交友"},
        {"label": "感受", "line": "磨合后更外向，体会到团队合作"},
    ],
    "想拥有的科技产品": [
        {"label": "是什么 / 大概价", "line": "更聪明的扫地机器人；比入门款贵一截"},
        {"label": "怎么知道", "line": "家里两只猫毛太多，用过基础款后想升级"},
        {"label": "为何想要", "line": "更好建图、更稳清扫，省出学习时间"},
        {"label": "感受", "line": "不是炫技，是真想把琐事交给机器"},
    ],
    "想见的名人": [
        {"label": "是谁 / 怎么知道", "line": "孙颖莎；奥运混双夺金后刷到她的采访与比赛"},
        {"label": "想见在哪", "line": "公开见面会或表演赛后签名区"},
        {"label": "为何想见", "line": "想当面问高压下怎么稳住，也想见酒窝笑容"},
        {"label": "感受", "line": "她既强又接地气，见一面会更有动力练"},
    ],
    "当地新闻": [
        {"label": "新闻讲什么", "line": "孙颖莎来本市表演赛"},
        {"label": "在哪看到 / 谁相关", "line": "本地媒体和朋友圈；运动员与市民"},
        {"label": "为何大家关心", "line": "奥运热度+可爱形象，想现场看"},
        {"label": "感受", "line": "本地也能沾上国际赛事热，很兴奋"},
    ],
    "重要决定": [
        {"label": "什么决定", "line": "申请读硕，而不是立刻工作"},
        {"label": "怎么决定", "line": "找雨萌长谈，先问自己想过什么生活，再行动"},
        {"label": "结果", "line": "申请推进更顺，方向更清晰"},
        {"label": "为何重要", "line": "影响未来几年路径，且结果让我安心"},
    ],
    "完美工作": [
        {"label": "是什么", "line": "体育内容/运动员运营类工作，能靠近孙颖莎这样的榜样"},
        {"label": "怎么知道", "line": "看奥运与采访后发现：讲清训练故事也很有价值"},
        {"label": "要学什么", "line": "沟通、基础媒体技能、懂一点运动心理"},
        {"label": "为何合适", "line": "我喜欢把高压表现讲成人话，激励普通人动起来"},
    ],
    "安静的地方": [
        {"label": "在哪 / 怎么知道", "line": "天池附近观景平台一侧；爬长阶后朋友带我发现"},
        {"label": "多久去", "line": "旅行时去过，回城后偶尔会想起那静"},
        {"label": "做什么", "line": "不说话，看湖面与天，把喘匀"},
        {"label": "感受", "line": "比城市任何角落都静，心会慢慢落下"},
    ],
    "微笑的场合": [
        {"label": "何时 / 和谁", "line": "去年夏天，和三个朋友爬完长白山长阶"},
        {"label": "发生了什么", "line": "登顶看见天池，陌生人、向导、我们同时笑出来"},
        {"label": "为何微笑", "line": "湖如碧玉钻石，前面的累一下子值了"},
        {"label": "感受", "line": "共患难再看见美，笑容最齐"},
    ],
    "发挥想象力": [
        {"label": "何时", "line": "重温《夏洛特烦恼》后，朋友让我改写结局作业/闲聊"},
        {"label": "为何需要想象", "line": "要把「如果不是梦」的另一条人生线编圆"},
        {"label": "难不难", "line": "开头好玩，中间要把因果接住才费劲"},
        {"label": "感受", "line": "想象力让笑话背后的「爱最宝贵」更立体"},
    ],
    "近期改变的计划": [
        {"label": "何时 / 原计划", "line": "大三；原计划毕业立刻工作"},
        {"label": "为何改", "line": "雨萌听完后让我先问自己想过什么生活"},
        {"label": "新计划", "line": "申请读硕，按步骤准备英语与材料"},
        {"label": "感受", "line": "从忐忑到坚定"},
    ],
    "乐于助人的人": [
        {"label": "是谁", "line": "雨萌"},
        {"label": "多常帮 / 怎么帮", "line": "同学有事常找她；先听后说，帮理清选择"},
        {"label": "例子", "line": "我读硕纠结时她陪走校园，给出可执行建议"},
        {"label": "感受", "line": "助人不喧哗，但特别靠得住，我很佩服"},
    ],
    "App/程序": [
        {"label": "是什么", "line": "常用聊天 App（贴纸和群聊功能）"},
        {"label": "多常 / 何时用", "line": "每天；压力大时用孙颖莎酒窝贴纸活跃气氛"},
        {"label": "怎么发现", "line": "奥运后粉丝贴纸火了，同学拉我进贴纸群"},
        {"label": "感受", "line": "小功能也能把沉闷对话点亮"},
    ],
    "花费超过预期的物品": [
        {"label": "是什么 / 花多少", "line": "一只 Jellycat 小熊；比预算贵一截"},
        {"label": "为何买", "line": "高考压力大，想要软软能抱的安慰物"},
        {"label": "为何超预期", "line": "品牌溢价+限定款，结账才发现贵"},
        {"label": "感受", "line": "贵是贵，但后来真帮我睡着，不后悔"},
    ],
    "自行车/摩托车/汽车旅行": [
        {"label": "和谁 / 去哪", "line": "想和朋友自驾或骑行去长白山天池一带"},
        {"label": "何时", "line": "天气稳的夏末，避开最拥挤周末"},
        {"label": "为何这种交通", "line": "路上能停能看，比跟团自由"},
        {"label": "感受", "line": "用自己的节奏靠近未开发自然，更期待登顶"},
    ],
    "喜欢的电视/网络节目": [
        {"label": "是什么 / 讲什么", "line": "重温《夏洛特烦恼》及相关访谈剪辑"},
        {"label": "和谁看", "line": "常和室友一起笑"},
        {"label": "为何喜欢", "line": "笑点稳，又落到爱与选择"},
        {"label": "感受", "line": "比无脑刷短视频更解压"},
    ],
    "机智解决问题的人": [
        {"label": "是谁", "line": "雨萌"},
        {"label": "什么问题", "line": "我在读硕/工作间卡住，越想越乱"},
        {"label": "怎么机智解决", "line": "不硬给答案，先听，再把选择拆成小问题"},
        {"label": "感受", "line": "机智在提问方式，不在炫技"},
    ],
    "商店": [
        {"label": "什么店", "line": "姨妈的精品礼品店，主打软萌小熊"},
        {"label": "在哪 / 卖什么", "line": "小区附近；安慰型礼物，选得准不堆货"},
        {"label": "为何特别", "line": "懂考试季情绪，问场合预算再推荐"},
        {"label": "感受", "line": "小店靠耐心也能成，我常帮拆货"},
    ],
    "对家庭重要的东西": [
        {"label": "是什么", "line": "小学好友送的 Jellycat 小熊（男生版：父亲送的篮球）"},
        {"label": "何时有的", "line": "小学生日那时起，家里一直留着"},
        {"label": "怎么来的", "line": "好友知道我喜欢软萌特意挑的；全家当纪念物"},
        {"label": "为何重要", "line": "高考压力时抱着能平静；像老朋友，谁也不许扔"},
    ],
    "禁用手机的场合": [
        {"label": "什么场合", "line": "羽毛球场上对打的那一小时"},
        {"label": "为何不能玩手机", "line": "要盯球、换边、组队，一摸手机节奏就断"},
        {"label": "你怎么做", "line": "包里静音，打完再回消息"},
        {"label": "感受", "line": "强制离线反而让脑子清一点"},
    ],
    "鼓励别人做不愿做的事": [
        {"label": "是谁", "line": "害羞的室友"},
        {"label": "鼓励他做什么", "line": "去试羽毛球，哪怕只打一小时"},
        {"label": "他反应", "line": "先找借口；下场组队后开始笑、渐渐外向"},
        {"label": "为何鼓励", "line": "我自己靠挥拍减压，想把这办法推给他"},
    ],
    "朋友自学": [
        {"label": "是谁 / 学什么", "line": "一位同学；自学羽毛球（视频+下场）"},
        {"label": "为何学", "line": "申请压力大，想找便宜方式清空脑子"},
        {"label": "有无老师更好", "line": "有教练动作更快；但自学逼他观察试错，更自信"},
        {"label": "感受", "line": "自学让他更外向，挥拍也能忘压"},
    ],
    "有趣的建筑": [
        {"label": "在哪 / 什么样", "line": "天池附近观景亭；木石简单、开敞"},
        {"label": "功能", "line": "避风喝水、框住湖景"},
        {"label": "为何有趣", "line": "建筑本身不炫，和自然绑在一起才有意义"},
        {"label": "感受", "line": "从亭边看见天池时，爬阶的汗都值了"},
    ],
    "遇到困难终成功的人": [
        {"label": "是谁", "line": "孙颖莎"},
        {"label": "遇到什么难", "line": "奥运混双高压、关键分、外界噪音"},
        {"label": "如何克服", "line": "基本功扎实、稳住呼吸、专注每一分"},
        {"label": "感受", "line": "强不是没怕，是怕了还能打好；我很佩服"},
    ],
    "别人帮助解决问题": [
        {"label": "谁帮 / 什么问题", "line": "雨萌；我卡在读硕还是工作"},
        {"label": "怎么帮", "line": "校园边走边听，帮我把恐惧和热情分开"},
        {"label": "结果", "line": "我决定申请读硕并开始准备"},
        {"label": "感受", "line": "被认真听过一次，问题就没那么大了"},
    ],
}

# 跨型题：角度关键字必须出现在素材 step label 里
FILL_ANGLES: dict[str, str] = {
    "为家人骄傲": "表弟",
    "去过的无聊地方": "图书馆",
    "爱护自然之人": "志愿者",
    "鼓励别人做不愿做的事": "室友",
    "朋友自学": "自学",
    "商店": "店",
    "拥有成功商业的人": "店",
    "喜欢在家/花园种植物的人": "种菜",
    "App/程序": "贴纸",
}


def extract_questions_from_p2(text: str) -> list[dict]:
    i = text.find("questions:")
    j = text.find("[", i)
    depth = 0
    for k in range(j, len(text)):
        if text[k] == "[":
            depth += 1
        elif text[k] == "]":
            depth -= 1
            if depth == 0:
                return json.loads(text[j : k + 1])
    raise SystemExit("questions not found")


def write_heat(questions: list[dict]) -> None:
    header = '''# -*- coding: utf-8 -*-
"""Embedded P2 heat-list question definitions (56) — 2026年9-12月，按考场热度排序。"""

QUESTIONS = '''
    HEAT_PATH.write_text(header + pprint.pformat(questions, width=100, sort_dicts=False) + "\n", encoding="utf-8")


def ensure_material_angles(text: str) -> str:
    """往 badminton / tianchi 素材补角度步（若尚未有）。"""
    badminton_angle_block = '''
        ,
        {
          label: "图书馆闷坐（无聊地方题用这个角度）",
          zhOutline: [
            "周末我硬坐在图书馆最里侧角落",
            "越坐越空，后来才去打球把自己拉回来"
          ],
          hooks: [
            {
              hook: "周末我硬坐在图书馆最里侧角落",
              pattern: "explain",
              s1: "以为闷坐十小时就能学进去",
              s2: "其实只听见翻书声，题一个也看不进"
            },
            {
              hook: "越坐越空，后来才去打球把自己拉回来",
              pattern: "explain",
              s1: "那种安静不是放松，是闷",
              s2: "下场挥拍后才觉得人活过来了"
            }
          ],
          zh: "周末我硬坐在图书馆最里侧角落。说白了，以为闷坐十小时就能学进去，比如其实只听见翻书声，题一个也看不进。越坐越空，后来才去打球把自己拉回来。说白了，那种安静不是放松，是闷，比如下场挥拍后才觉得人活过来了。",
          en: "On weekends I forced myself into the farthest library corner. In plain words, I thought ten quiet hours would equal real study—for example, I only heard page turns and could not take in a single question. The longer I sat, the emptier I felt, so I finally went to play and pulled myself back. In plain words, that quiet was not rest, it was dull—for example, after swinging a racket I finally felt alive again."
        },
        {
          label: "表弟坚持打球（为家人骄傲题用这个角度）",
          zhOutline: [
            "表弟申请季压力大，后来坚持打羽毛球",
            "他跟陌生人组队，整个人开朗起来"
          ],
          hooks: [
            {
              hook: "表弟申请季压力大，后来坚持打羽毛球",
              pattern: "explain",
              s1: "全家都看他熬夜熬到眼神发直",
              s2: "朋友劝他运动后，他一周能去两回"
            },
            {
              hook: "他跟陌生人组队，整个人开朗起来",
              pattern: "explain",
              s1: "以前话少，现在会主动约球",
              s2: "我为他没被压力压垮而骄傲"
            }
          ],
          zh: "表弟申请季压力大，后来坚持打羽毛球。说白了，全家都看他熬夜熬到眼神发直，比如朋友劝他运动后，他一周能去两回。他跟陌生人组队，整个人开朗起来。说白了，以前话少，现在会主动约球，比如我为他没被压力压垮而骄傲。",
          en: "My cousin was crushed by application season, then stuck with badminton. In plain words, the whole family saw him stay up until his eyes looked empty—for example, after a friend suggested exercise he managed two sessions a week. He teamed up with strangers and became much more open. In plain words, he used to be quiet and now books games himself—for example, I felt proud he was not crushed by the pressure."
        },
        {
          label: "拉室友上场（鼓励别人题用这个角度）",
          zhOutline: [
            "我拉害羞室友去试羽毛球",
            "他先抗拒，下场后慢慢敢笑、敢组队"
          ],
          hooks: [
            {
              hook: "我拉害羞室友去试羽毛球",
              pattern: "explain",
              s1: "他总说运动不适合自己",
              s2: "我保证只打一小时，把他带出门"
            },
            {
              hook: "他先抗拒，下场后慢慢敢笑、敢组队",
              pattern: "explain",
              s1: "开头找借口，后来分数之间会笑",
              s2: "我鼓励他，是因为自己靠挥拍减压"
            }
          ],
          zh: "我拉害羞室友去试羽毛球。说白了，他总说运动不适合自己，比如我保证只打一小时，把他带出门。他先抗拒，下场后慢慢敢笑、敢组队。说白了，开头找借口，后来分数之间会笑，比如我鼓励他，是因为自己靠挥拍减压。",
          en: "I dragged my shy roommate to try badminton. In plain words, he kept saying sport was not for him—for example, I promised just one hour and got him out the door. He resisted first, then slowly laughed and teamed up. In plain words, excuses came first, then smiles between points—for example, I pushed him because swinging a racket had helped me reset."
        },
        {
          label: "朋友自学打球（朋友自学题用这个角度）",
          zhOutline: [
            "有个同学靠视频和下场练习自学羽毛球",
            "没请教练，却打得越来越敢上场"
          ],
          hooks: [
            {
              hook: "有个同学靠视频和下场练习自学羽毛球",
              pattern: "explain",
              s1: "申请压力大，想找便宜方式清空脑子",
              s2: "先看脚步和发球短视频，再去公场练"
            },
            {
              hook: "没请教练，却打得越来越敢上场",
              pattern: "explain",
              s1: "有老师或许更快，但自学逼他观察试错",
              s2: "组队后人也外向了，挥拍能忘压"
            }
          ],
          zh: "有个同学靠视频和下场练习自学羽毛球。说白了，申请压力大，想找便宜方式清空脑子，比如先看脚步和发球短视频，再去公场练。没请教练，却打得越来越敢上场。说白了，有老师或许更快，但自学逼他观察试错，比如组队后人也外向了，挥拍能忘压。",
          en: "A classmate taught himself badminton with videos and court time. In plain words, application stress made him want a cheap way to clear his head—for example, he watched footwork clips then practised at the public court. No coach, yet he grew braver on court. In plain words, a teacher might be faster, but self-learning forced him to watch and adjust—for example, teaming up made him more outgoing and the swings helped him forget pressure."
        }
'''
    tianchi_angle_block = '''
        ,
        {
          label: "志愿者向导（爱护自然之人题用这个角度）",
          zhOutline: [
            "去天池路上遇到一位志愿者向导",
            "他捡垃圾、劝游客，几乎每周末都来"
          ],
          hooks: [
            {
              hook: "去天池路上遇到一位志愿者向导",
              pattern: "explain",
              s1: "穿着志愿马甲，走在长阶附近",
              s2: "不是导游推销，是提醒保护规矩"
            },
            {
              hook: "他捡垃圾、劝游客，几乎每周末都来",
              pattern: "explain",
              s1: "看见烟头就弯腰，劝人别抄近路踩植被",
              s2: "我觉得爱护自然是具体行动，不是口号"
            }
          ],
          zh: "去天池路上遇到一位志愿者向导。说白了，穿着志愿马甲，走在长阶附近，比如不是导游推销，是提醒保护规矩。他捡垃圾、劝游客，几乎每周末都来。说白了，看见烟头就弯腰，劝人别抄近路踩植被，比如我觉得爱护自然是具体行动，不是口号。",
          en: "On the way to Tianchi I met a volunteer guide. In plain words, he wore a volunteer vest near the long stairs—for example, he was not selling tours, he was reminding people of the rules. He picks up litter and talks to visitors almost every weekend. In plain words, he bends for cigarette butts and stops shortcuts across plants—for example, caring for nature looks like concrete action, not a slogan."
        }
'''

    def material_slice(full: str, material_id: str) -> tuple[int, int]:
        start = full.find(f'id: "{material_id}"')
        if start < 0:
            raise SystemExit(f"missing material {material_id}")
        # next top-level material id or questions
        nxt = len(full)
        for mid in ("yumeng", "sun", "movie", "badminton", "bear", "basketball", "tianchi", "robot", "linlin"):
            if mid == material_id:
                continue
            o = full.find(f'id: "{mid}"', start + 10)
            if 0 <= o < nxt:
                nxt = o
        qpos = full.find("\n  questions:", start)
        if 0 <= qpos < nxt:
            nxt = qpos
        return start, nxt

    def inject_before_ending(full: str, material_id: str, angle_js: str, already_token: str) -> str:
        start, end = material_slice(full, material_id)
        mat = full[start:end]
        if already_token in mat:
            return full
        m = re.search(r'(\n\s*endingTip:\s*")', mat)
        if not m:
            raise SystemExit(f"cannot find endingTip for {material_id}")
        # absolute index of endingTip inside full
        tip_abs = start + m.start()
        close = full.rfind("]", start, tip_abs)
        if close < 0:
            raise SystemExit(f"cannot find steps close for {material_id}")
        return full[:close] + angle_js + full[close:]

    sun_angle_block = '''
        ,
        {
          label: "贴纸聊天（App题用这个角度）",
          zhOutline: [
            "奥运后大家把她的酒窝做成聊天贴纸",
            "压力群聊里丢一张，气氛就轻松一点"
          ],
          hooks: [
            {
              hook: "奥运后大家把她的酒窝做成聊天贴纸",
              pattern: "explain",
              s1: "地铁广告和短视频里都是她的笑",
              s2: "同学拉我进贴纸群，一天能用好几次"
            },
            {
              hook: "压力群聊里丢一张，气氛就轻松一点",
              pattern: "explain",
              s1: "不是谈战术，就是让对话没那么沉",
              s2: "小功能也能把人从紧绷里拽出来"
            }
          ],
          zh: "奥运后大家把她的酒窝做成聊天贴纸。说白了，地铁广告和短视频里都是她的笑，比如同学拉我进贴纸群，一天能用好几次。压力群聊里丢一张，气氛就轻松一点。说白了，不是谈战术，就是让对话没那么沉，比如小功能也能把人从紧绷里拽出来。",
          en: "After the Olympics people turned her dimples into chat stickers. In plain words, her smile was everywhere on subway ads and short videos—for example, classmates pulled me into a sticker group I use several times a day. Drop one into a stressed group chat and the mood lightens. In plain words, it is not about tactics, just making talk less heavy—for example, a tiny feature can pull people out of tension."
        }
'''

    # 种菜角度（人物题：喜欢在家种植物的人）
    tianchi_plant = '''
        ,
        {
          label: "叔叔阳台种菜（种植物题用这个角度）",
          zhOutline: [
            "叔叔把山野那股劲带回城里阳台",
            "早晚浇水松土，像对待天池路边的植物一样认真"
          ],
          hooks: [
            {
              hook: "叔叔把山野那股劲带回城里阳台",
              pattern: "explain",
              s1: "去过天池后，他更想在家也碰碰土",
              s2: "阳台不大，辣椒青菜排得整整齐齐"
            },
            {
              hook: "早晚浇水松土，像对待天池路边的植物一样认真",
              pattern: "explain",
              s1: "不敷衍，记日照、不滥浇",
              s2: "我觉得他爱的是照料本身，不只是收成"
            }
          ],
          zh: "叔叔把山野那股劲带回城里阳台。说白了，去过天池后，他更想在家也碰碰土，比如阳台不大，辣椒青菜排得整整齐齐。早晚浇水松土，像对待天池路边的植物一样认真。说白了，不敷衍，记日照、不滥浇，比如我觉得他爱的是照料本身，不只是收成。",
          en: "My uncle brought that mountain care back to a city balcony. In plain words, after Tianchi he wanted soil at home too—for example, the small balcony holds chili and greens in neat rows. Morning and evening he waters and loosens soil as carefully as plants by the trail. In plain words, he does not phone it in; he notes sunlight and never overwaters—for example, I think he loves the looking-after itself, not only the harvest."
        }
'''

    text = inject_before_ending(text, "badminton", badminton_angle_block, "图书馆闷坐")
    text = inject_before_ending(text, "tianchi", tianchi_angle_block + tianchi_plant, "志愿者向导")
    text = inject_before_ending(text, "sun", sun_angle_block, "贴纸聊天")
    return text


def main() -> None:
    p2_text = P2_PATH.read_text(encoding="utf-8")
    p2_qs = {q["title"]: q for q in extract_questions_from_p2(p2_text)}

    qs = [dict(q) for q in QUESTIONS]
    filled = 0
    kept = 0
    angled = 0
    missing_fill = []
    for q in qs:
        title = q["title"]
        existing = (p2_qs.get(title) or {}).get("applyOutline")
        if existing:
            q["applyOutline"] = existing
            kept += 1
        elif title in FILL_OUTLINES:
            q["applyOutline"] = FILL_OUTLINES[title]
            filled += 1
        else:
            missing_fill.append(title)

        # angles: prefer explicit fill; keep existing from p2
        if title in FILL_ANGLES:
            q["applyMaterialAngle"] = FILL_ANGLES[title]
            angled += 1
        elif (p2_qs.get(title) or {}).get("applyMaterialAngle"):
            q["applyMaterialAngle"] = p2_qs[title]["applyMaterialAngle"]

    if missing_fill:
        raise SystemExit(f"no outline for: {missing_fill}")

    # 只从 p2-data 回收「挂载相关」字段；示范文优先保留 heat 里够长的版本
    sync_keys = (
        "materialHint",
        "endingTip",
        "materialId",
        "materialIds",
        "materialHintById",
        "openingById",
        "sampleEnById",
        "sampleZhById",
        "materialOptions",
        "applyMaterialAngle",
    )

    def wc(s: str) -> int:
        return len((s or "").split())

    for q in qs:
        src = p2_qs.get(q["title"]) or {}
        for k in sync_keys:
            if k in src and src[k]:
                # angle 已在上面 FILL_ANGLES 优先写过，这里补漏
                if k == "applyMaterialAngle" and q.get("applyMaterialAngle"):
                    continue
                q[k] = src[k]
        # opening/sample：仅当 p2 更长（或 heat 过短）才覆盖
        for k in ("openingEn", "openingZh", "sampleEn", "sampleZh"):
            if k not in src or not src[k]:
                continue
            if k.endswith("En"):
                if wc(src[k]) >= max(wc(q.get(k, "")), 120) or wc(q.get(k, "")) < 120:
                    if wc(src[k]) >= 120 or wc(src[k]) > wc(q.get(k, "")):
                        q[k] = src[k]
            else:
                # 中文：有内容且更贴现行 hint 时可同步；避免空覆盖
                if src[k] and (not q.get(k) or len(src[k]) >= len(q.get(k, ""))):
                    q[k] = src[k]

    write_heat(qs)
    print(f"heat updated: kept_outline={kept} filled={filled} angled={angled}")

    # inject material angles then gen (gen keeps materials block)
    p2_text = ensure_material_angles(P2_PATH.read_text(encoding="utf-8"))
    P2_PATH.write_text(p2_text, encoding="utf-8")
    print("material angles ensured")

    subprocess.check_call([sys.executable, str(ROOT / "scripts" / "gen_p2_from_heat.py")], cwd=ROOT)
    print("gen done")


if __name__ == "__main__":
    main()
