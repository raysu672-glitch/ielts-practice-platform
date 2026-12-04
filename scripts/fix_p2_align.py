# -*- coding: utf-8 -*-
"""Align all 56 P2 questions: cuePoints + endingTip + hint + applyOutline, then rebuild p2-data.js."""
from __future__ import annotations

import pprint
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from p2_heat_questions import QUESTIONS  # noqa: E402
HEAT_PATH = ROOT / "scripts" / "p2_heat_questions.py"

# Correct IELTS-style cue cards (only titles that were wrong / weak).
CUE_FIXES: dict[str, list[str]] = {
    "和朋友度过的美好夜晚": [
        "Who you were with",
        "When and where it was",
        "What you did",
        "And explain why you enjoyed it",
    ],
    "看过的名人采访": [
        "Who the person is",
        "When and where you watched it",
        "What you learned from the interview",
        "And explain how you felt about it",
    ],
    "浪费时间的活动": [
        "What it is",
        "How often you do it",
        "Why you still do it",
        "And explain why you think it is a waste of time",
    ],
    "不喜欢的电影": [
        "When and where you watched it",
        "Who you watched it with",
        "What it was about",
        "And explain why you did not enjoy it",
    ],
    "攒钱买特别东西": [
        "What you bought",
        "How long it took you to save the money",
        "Why you wanted it",
        "And explain how you felt after buying it",
    ],
    "擅长做手工的人": [
        "Who he/she is",
        "How you know him/her",
        "What he/she makes by hand",
        "And explain why you think he/she is good at it",
    ],
    "喜欢拍照的人": [
        "Who he/she is",
        "How you know him/her",
        "What kinds of photos he/she takes",
        "And explain why he/she likes taking photos",
    ],
    "读起来开心的书": [
        "What the book is",
        "What it is about",
        "When you read it",
        "And explain why you enjoyed reading it",
    ],
    "快乐人士": [
        "Who this person is",
        "How you know him/her",
        "What makes him/her happy",
        "And explain how you feel about this person",
    ],
    "好的购物服务": [
        "When and where it happened",
        "What help you received",
        "Who helped you",
        "And explain why you think the service was good",
    ],
    "小时候学习的技能": [
        "What the skill was",
        "Who taught you",
        "How you learned it",
        "And explain how this skill helped you",
    ],
    "教你技能的人": [
        "Who taught you",
        "What the skill was",
        "How he/she taught you",
        "And explain how you feel about him/her",
    ],
    "有健康习惯和作息的人": [
        "Who this person is",
        "What good habits he/she has",
        "How he/she keeps the routine",
        "And explain how you feel about this person",
    ],
    "拥挤地方": [
        "Where it was",
        "When you went there",
        "Why it was crowded",
        "And explain how you felt about being there",
    ],
    "学习并喜欢历史的人": [
        "Who he/she is",
        "How you know him/her",
        "How he/she studies history",
        "And explain why he/she loves history",
    ],
    "受欢迎的人": [
        "Who this person is",
        "How you know about him/her",
        "Why he/she is popular",
        "And explain how you feel about him/her",
    ],
    "不喜欢的短途旅行": [
        "Where you go",
        "How often you take the trip",
        "What you usually do",
        "And explain why you do not like it",
    ],
    "尊敬的年长的人": [
        "Who this person is",
        "How you know him/her",
        "What he/she is like",
        "And explain why you admire him/her",
    ],
    "不会用的科技产品": [
        "What the technology is",
        "When you got it",
        "What you find difficult",
        "And explain how you feel about it",
    ],
    "听不感兴趣的话": [
        "Who you talked with",
        "What the conversation was about",
        "Why you were not interested",
        "And explain how you felt about it",
    ],
    "有创造力的朋友": [
        "Who he/she is",
        "How you know him/her",
        "What creative things he/she does",
        "And explain why you think he/she is creative",
    ],
    "嘈杂地": [
        "Where it was",
        "When you went there",
        "Why it was noisy",
        "And explain how you felt about it",
    ],
}

ENDING_FIXES: dict[str, str] = {
    "浪费时间的活动": "我知道刷短视频浪费时间，下场打球才真能解压",
    "喜欢的城市自然之地": "城里也能喘气，走完心里就静一点",
    "商业上很成功的人": "成功靠懂情绪和耐心服务，不只靠便宜",
    "嘈杂地": "热闹五分钟，剩下是耳鸣；能不去就不去",
    "喜欢在家/花园种菜的人": "他把自然感带进日常，耐心比收成更让人佩服",
    "尊敬的年长的人": "敬的是年长仍自律，把耐心放在日常小事里",
    "不喜欢的电影": "借了壳子却没有真心，远不如原版《夏洛特烦恼》",
    "攒钱买特别东西": "攒了几个月终于买到，接上App能清扫时特别有成就感",
    "无聊的地方": "闷坐一天不是学习，是把无聊坐实了",
    "读起来开心的书": "几页温柔故事就能把心情托住",
    "好的购物服务": "不催促、讲得清楚，服务细才让人愿意再来",
    "喜欢或不喜欢的高建筑": "又高又吵又累，我能不去就不去",
    "受欢迎的人": "真正受欢迎的人，靠可靠和善意，不是热搜",
    "做困难事情并成功的人": "难在坚持与说服家人，成功在真正走进护理专业",
    "小时候学习的技能": "这项技能陪我长大，压力大时仍能让我放松",
    "有趣视频": "笑完还能想一想，这段视频比刷无关短片有意思",
    "早起经历": "虽然困，但早起打球让一整天都更清醒",
    "在团队中工作": "团队磨合不容易，但一起把事情做成很值得",
    "有健康习惯和作息的人": "她的节奏稳定，也带动我把作息收一收",
    "拥挤地方": "人多很吵，但那股挤劲让人难忘，也让人想快点离开",
    "帮助他人": "看到他情绪回来，我觉得这次真帮到了他",
    "不喜欢的短途旅行": "又堵又琐碎，每次都提不起劲",
    "想从事医疗行业的人": "她愿意耐心照顾人，走医疗方向很合适",
    "不会用的科技产品": "机器能省事，但我还在慢慢学怎么真正用好它",
    "印象深刻的聚会": "简单却热闹，大家笑着挥拍的画面一直记得",
    "听不感兴趣的话": "对方很投入，我却提不起兴趣，只好礼貌听完",
    "喜欢的公共建筑": "人人能进、安静好逛，所以我常愿意去",
    "有创造力的朋友": "她的点子安静又贴心，创造力体现在动手里",
    "近期改变": "这次改变虽小，但让我日常轻松了不少",
}

HINT_FIXES: dict[str, str] = {
    "喜欢的城市自然之地": "一素材多角度·雨萌：地点框=校园湖边；中间展开边走边说读硕主线。",
    "受欢迎的人": "雨萌人缘好：耐心倾听、乐观助人；同学有事都找她，不是追星名人。",
    "做困难事情并成功的人": "琳琳高中医院志愿→决心读护理；家人犹豫、功课压力大，她仍查专业并考上相关方向。",
    "不喜欢的短途旅行": "一素材多角度·扫地机：售后短途——堵车排队无风景。",
    "喜欢的公共建筑": "一素材多角度·琳琳：她爱历史→博物馆；以公共建筑功能为主。",
    "喜欢或不喜欢的高建筑": "一素材多角度·扫地机：远郊商场售后——电梯挤、楼高无好视野。",
    "读起来开心的书": "主线是图画书情节与语言；小熊玩偶只作伴读背景，不抢书本身。",
    "嘈杂地": "一素材多角度·孙颖莎：见面会场馆吵闹角度。",
    "无聊的地方": "一素材多角度·羽毛球：先图书馆闷坐，再接到下场打球。",
    "拥挤地方": "一素材多角度·孙颖莎：场馆外人潮看大屏。",
    "商业上很成功的人": "一素材多角度·小熊：姨妈开店主打Jellycat，用安慰属性解释成功。",
    "喜欢在家/花园种菜的人": "一素材多角度·天池：叔叔把山野感带回阳台种菜。",
    "尊敬的年长的人": "一素材多角度·天池：叔叔登顶自律，回家仍坚持。",
}

# 本题答题线：按题说，只借素材细节（避免整段贴错素材提纲）
APPLY_OUTLINES: dict[str, list[dict[str, str]]] = {
    "和朋友度过的美好夜晚": [
        {"label": "和谁 / 何时何地", "line": "和雨萌；申请季某晚，校园湖边小路"},
        {"label": "做了什么", "line": "买夜宵边走边聊读硕纠结，她耐心听，不打断"},
        {"label": "为何美好", "line": "没有表演欲，只有信任与安静；她说热情是最好的老师"},
        {"label": "感受", "line": "回宿舍轻松许多，更敢做决定"},
    ],
    "看过的名人采访": [
        {"label": "是谁", "line": "孙颖莎奥运后访谈"},
        {"label": "何时何地看", "line": "混双夺金后当晚，在流媒体上看"},
        {"label": "学到什么", "line": "谈训练、早睡、忽略噪音；坦承决赛前紧张"},
        {"label": "感受", "line": "比看集锦更有用，冠军也怕，我焦虑小了"},
    ],
    "浪费时间的活动": [
        {"label": "是什么", "line": "睡前刷乒乓球短视频/孙颖莎集锦"},
        {"label": "频率", "line": "几乎每天，一刷常超过一小时"},
        {"label": "为何还做", "line": "以为五分钟能休息，实际停不下来"},
        {"label": "为何浪费", "line": "脖子酸、睡更晚、压力没减；下场打球才真解压"},
    ],
    "喜欢的城市自然之地": [
        {"label": "在哪", "line": "大学校园湖边小路（教学楼与宿舍之间）"},
        {"label": "怎么知道 / 多久去", "line": "住宿舍后抄近路发现；现在一周一两回"},
        {"label": "做什么", "line": "沿湖慢走、坐凳看水/鸭子，不跑步不拍照"},
        {"label": "感受", "line": "城里也能喘气，走完肩膀松、心里静"},
    ],
    "商业上很成功的人": [
        {"label": "是谁 / 怎么认识", "line": "姨妈；亲戚，假期帮拆货"},
        {"label": "做什么生意", "line": "精品礼品店，安慰型礼物"},
        {"label": "为何成功", "line": "懂情绪、讲得清、回头客"},
        {"label": "感受", "line": "小店靠稳服务也能成"},
    ],
    "不喜欢的电影": [
        {"label": "何时何地 / 和谁", "line": "上个月影院，和朋友一起"},
        {"label": "讲什么", "line": "仿《夏洛特烦恼》的闹腾喜剧，堆笑点无逻辑"},
        {"label": "为何不喜欢", "line": "只有外壳，没有时间旅行巧思与真爱主题"},
        {"label": "感受", "line": "出来决定回家重温原版"},
    ],
    "嘈杂地": [
        {"label": "在哪 / 何时", "line": "城东会展中心；表演赛后见面会"},
        {"label": "为何嘈杂", "line": "大喇叭、连麦、喊名字、快门；通道也挤"},
        {"label": "感受", "line": "短兴奋后耳鸣疲惫，不愿主动再去"},
    ],
    "攒钱买特别东西": [
        {"label": "买了什么", "line": "更好用的扫地机器人（家里两只猫）"},
        {"label": "攒多久", "line": "少喝奶茶、攒零花，攒了好几个月"},
        {"label": "为何想买", "line": "猫毛+备考忙，想省打扫时间"},
        {"label": "买后感受", "line": "连上App能清扫很有成就感，虽还在学高级功能"},
    ],
    "无聊的地方": [
        {"label": "在哪 / 和谁", "line": "图书馆顶层靠窗角；和同学周末早到"},
        {"label": "做了什么", "line": "硬坐盯书、偷看手机、咬耳抱怨"},
        {"label": "为何无聊", "line": "无交流无节奏，越坐越空"},
        {"label": "感受", "line": "不再用闷坐一天当学习法"},
    ],
    "擅长学习和说语言的人": [
        {"label": "是谁 / 怎么认识", "line": "雨萌；同街区长大的挚友"},
        {"label": "怎么学", "line": "为读硕认真练英语：校园边走边说、纠错、坚持"},
        {"label": "会什么", "line": "日常口语+申请相关表达越来越稳"},
        {"label": "感受", "line": "热情驱动学习，我很佩服也常跟她练"},
    ],
    "擅长做手工的人": [
        {"label": "是谁", "line": "表妹琳琳"},
        {"label": "做什么", "line": "手缝贴纸徽章、礼盒丝带包装、手绘卡片"},
        {"label": "为何擅长", "line": "耐心细致，动手把点子做成能送人的东西"},
        {"label": "感受", "line": "创造力很落地，我很佩服"},
    ],
    "喜欢拍照的人": [
        {"label": "是谁", "line": "表妹琳琳"},
        {"label": "拍什么", "line": "天池山湖构图；也给朋友拍羽毛球场瞬间"},
        {"label": "习惯", "line": "带小脚架、先征得同意再发、修图很克制"},
        {"label": "为何喜欢", "line": "用照片留住共同记忆，是表达关心的方式"},
    ],
    "读起来开心的书": [
        {"label": "什么书", "line": "短篇泰迪熊图画故事"},
        {"label": "讲什么", "line": "小熊安慰孤独孩子，文字简单画面暖"},
        {"label": "何时读", "line": "备考压力大或雨天周末翻几页"},
        {"label": "为何开心", "line": "节奏温柔，比刷手机更能把心情托住"},
    ],
    "快乐人士": [
        {"label": "是谁", "line": "雨萌"},
        {"label": "快乐从哪来", "line": "乐观、肯倾听、常帮同学解决小危机"},
        {"label": "具体画面", "line": "校园长椅上笑着帮人理清思绪，不是摆拍快乐"},
        {"label": "感受", "line": "她的快乐有感染力，让我也更敢说真话"},
    ],
    "名人广告": [
        {"label": "是谁 / 在哪看到", "line": "孙颖莎代言运动饮料；地铁屏/社交媒体"},
        {"label": "广告讲什么", "line": "夺金后的活力、酒窝笑容与贴纸风传播"},
        {"label": "感受", "line": "形象贴合运动，比硬广更自然，我也更想运动"},
    ],
    "有条理的人": [
        {"label": "是谁", "line": "雨萌"},
        {"label": "如何有条理", "line": "申请时间表、周末阅读清单，颜色标记但不僵化"},
        {"label": "例子", "line": "大事先拆步骤，再一件件推进"},
        {"label": "感受", "line": "条理给她安全感，也影响我做计划"},
    ],
    "遇到的科技问题": [
        {"label": "问题是什么", "line": "新扫地机建图失败，两只猫不断干扰"},
        {"label": "何时何地", "line": "刚买回家第一周，猫毛满地的公寓"},
        {"label": "有多难 / 怎么解决", "line": "反复重启；最终设禁区+定时清扫，查教程"},
        {"label": "结果", "line": "能稳定跑后确实省时"},
    ],
    "改变重要想法": [
        {"label": "原想法", "line": "毕业赶紧工作"},
        {"label": "如何改变", "line": "雨萌校园边走边听，劝我想清楚一生想做什么"},
        {"label": "新想法", "line": "决定申请读硕"},
        {"label": "感受", "line": "从焦虑被推着走，变成自己选方向"},
    ],
    "表现出色的运动员": [
        {"label": "是谁", "line": "孙颖莎"},
        {"label": "出色表现", "line": "巴黎奥运混双夺金，关键球稳、抗压强"},
        {"label": "为何佩服", "line": "实力+稳定，不只靠人设"},
        {"label": "感受", "line": "看她比赛会提醒自己把基本功练扎实"},
    ],
    "做困难事情并成功的人": [
        {"label": "是谁 / 难事", "line": "表妹琳琳；选择辛苦的护理路并说服家人"},
        {"label": "如何克服", "line": "医院志愿、查专业、练基本功、耐心沟通"},
        {"label": "成功点", "line": "进入护理相关专业并开始病房实践"},
        {"label": "感受", "line": "敬佩把难事拆成一步步准备"},
    ],
    "长时间未收到回复": [
        {"label": "发给谁 / 内容", "line": "雨萌；长消息谈考研/工作纠结"},
        {"label": "等待", "line": "比预期久很多没回，心里发慌"},
        {"label": "后来", "line": "她解释在忙申请；见面校园再听我说并给建议"},
        {"label": "感受", "line": "先着急后理解，仍感激她认真回应"},
    ],
    "好的购物服务": [
        {"label": "何时何地", "line": "考试季去软萌礼品店挑礼物"},
        {"label": "服务怎样", "line": "店员不催，讲清洗与寓意，帮我选Jellycat小熊"},
        {"label": "为何好", "line": "细致、尊重选择，买完心里踏实"},
        {"label": "感受", "line": "愿意再来，也更愿意推荐朋友"},
    ],
    "近期改变的计划": [
        {"label": "原计划", "line": "毕业立即工作"},
        {"label": "为何改", "line": "雨萌倾听后让我先问自己想过什么生活"},
        {"label": "新计划", "line": "申请读硕，按步骤准备"},
        {"label": "感受", "line": "从忐忑到坚定"},
    ],
    "喜欢或不喜欢的高建筑": [
        {"label": "是什么 / 在哪", "line": "城边多层玻璃商场"},
        {"label": "外观用途", "line": "中庭回声、上层售后、购物走廊"},
        {"label": "为何不喜欢", "line": "越高越奔波，没有好视野"},
        {"label": "感受", "line": "能线上解决就绝不爱去"},
    ],
    "小时候学习的技能": [
        {"label": "什么技能", "line": "投篮/运球"},
        {"label": "谁教", "line": "父亲，小区车道练"},
        {"label": "怎么学", "line": "橙色篮球，反复练基本动作"},
        {"label": "如何帮到我", "line": "高考前夜里投篮减压，像老朋友"},
    ],
    "教你技能的人": [
        {"label": "是谁 / 教什么", "line": "雨萌教我英语口语沟通"},
        {"label": "怎么教", "line": "散步练口语、纠措辞、练面试自我介绍"},
        {"label": "收获", "line": "现在每周仍在用"},
        {"label": "感受", "line": "耐心又具体，我很感激"},
    ],
    "有趣视频": [
        {"label": "什么视频", "line": "手机上《夏洛特烦恼》精彩片段"},
        {"label": "讲什么", "line": "时间旅行、追秋雅，梦醒悟到爱最宝贵"},
        {"label": "为何有趣", "line": "又笑又能想一想，比无效刷屏有意思"},
        {"label": "感受", "line": "看完想重温整部电影"},
    ],
    "早起经历": [
        {"label": "何时", "line": "申请压力大的某月，早上六点"},
        {"label": "做什么", "line": "抢羽毛球场，清晨组队挥拍"},
        {"label": "为何早起", "line": "需要运动清空脑子"},
        {"label": "感受", "line": "虽困但整天更清醒，压力小了"},
    ],
    "包含动物的故事或书": [
        {"label": "什么书 / 动物", "line": "泰迪熊主角的温柔图画书"},
        {"label": "内容", "line": "小冒险，红丝带与软毛细节"},
        {"label": "为何读", "line": "朋友送熊时附赠，压力大时翻"},
        {"label": "看法", "line": "书和玩偶互相呼应，很治愈"},
    ],
    "喜欢在家/花园种菜的人": [
        {"label": "是谁", "line": "叔叔；住处不远，阳台小菜圃"},
        {"label": "种什么 / 怎么做", "line": "辣椒青菜；早晚浇水松土记日照"},
        {"label": "为何喜欢", "line": "把自然感带进日常，耐心示范"},
        {"label": "感受", "line": "敬佩的是坚持，不只是收成"},
    ],
    "看过的现场比赛": [
        {"label": "什么比赛", "line": "体育酒吧大屏看孙颖莎奥运比赛"},
        {"label": "何时何地 / 和谁", "line": "巴黎奥运期间；和同学一起"},
        {"label": "为何喜欢", "line": "高压表现+现场欢呼，比独自看更燃"},
        {"label": "感受", "line": "一起喊比分的夜晚很难忘"},
    ],
    "推荐旅行过的地方": [
        {"label": "哪里", "line": "长白山天池"},
        {"label": "看到/做了什么", "line": "长阶梯攀登、看碧玉般湖面与清新空气"},
        {"label": "为何推荐", "line": "未过度开发，登顶震撼值得"},
        {"label": "感受", "line": "累但值，想让朋友也去一次"},
    ],
    "特殊场合下吃的食物": [
        {"label": "什么食物 / 场合", "line": "生日自制蛋糕"},
        {"label": "怎么来的", "line": "当天好友送Jellycat小熊，蛋糕一起分享"},
        {"label": "为何特别", "line": "软毛红丝带+蛋糕，变成珍贵回忆"},
        {"label": "感受", "line": "不只是吃，是被认真对待的感觉"},
    ],
    "在团队中工作": [
        {"label": "做什么", "line": "组织周末羽毛球组队局"},
        {"label": "和谁 / 问题", "line": "不太熟的人；协调时间与水平差"},
        {"label": "为何组队", "line": "需要搭档才能打，也为减压交友"},
        {"label": "感受", "line": "磨合后更外向，体会到团队合作"},
    ],
    "长期追求/目标": [
        {"label": "目标是什么 / 多久", "line": "读完真正喜欢的专业硕士；大约想了两三年"},
        {"label": "如何实现", "line": "按雨萌建议：热情驱动，拆步骤准备申请与英语"},
        {"label": "为何设定", "line": "不想被短期焦虑推着走"},
        {"label": "感受", "line": "目标清晰后日常更稳"},
    ],
    "发小": [
        {"label": "是谁 / 怎么认识", "line": "雨萌；同街区同学校长大"},
        {"label": "常一起做什么", "line": "从小玩到大，大学仍互相倾听支持"},
        {"label": "为何喜欢", "line": "聪明乐观，大事给睿智建议"},
        {"label": "感受", "line": "发小变成至今最信任的人"},
    ],
    "有健康习惯和作息的人": [
        {"label": "是谁", "line": "雨萌"},
        {"label": "好习惯", "line": "不熬夜、饭后散步、固定背单词"},
        {"label": "如何保持", "line": "把节奏写进日常，也能分享给你"},
        {"label": "感受", "line": "稳定作息有感染力，我也跟着收一收"},
    ],
    "拥挤地方": [
        {"label": "在哪 / 何时", "line": "会展中心外广场，见面会当晚看大屏"},
        {"label": "为何拥挤", "line": "室外也挤满，亮点一出人潮前涌"},
        {"label": "感受", "line": "好奇又闷，最后退到边缘"},
    ],
    "学习并喜欢历史的人": [
        {"label": "是谁", "line": "表妹琳琳"},
        {"label": "怎么学", "line": "读人物传记、做手账时间线，还讲给亲戚听"},
        {"label": "为何爱历史", "line": "故事感强，比刷短视频更有沉浸感"},
        {"label": "感受", "line": "她能把历史讲活，我很佩服"},
    ],
    "帮助他人": [
        {"label": "帮谁 / 做什么", "line": "害羞室友；考试季拉他去打羽毛球"},
        {"label": "他反应", "line": "先找借口，后来组队后开始笑、睡得更好"},
        {"label": "为何帮", "line": "我知道挥拍能暂时忘掉申请压力"},
        {"label": "感受", "line": "小推动比长篇说教更有效"},
    ],
    "受欢迎的人": [
        {"label": "是谁 / 怎么认识", "line": "朋友雨萌；同街区长大又同校"},
        {"label": "为何受欢迎", "line": "先听后说、记得细节、照顾安静同学"},
        {"label": "日常表现", "line": "聚会不喧哗却有人围坐；老师也放心把任务交给她"},
        {"label": "感受", "line": "真正受欢迎是靠可靠与善意"},
    ],
    "不喜欢的短途旅行": [
        {"label": "去哪 / 多频", "line": "坐公交约四十分钟去城边商场"},
        {"label": "做什么", "line": "售后/取件、挤电梯、干等"},
        {"label": "为何不喜欢", "line": "无风景，琐碎消耗"},
        {"label": "感受", "line": "能网购解决就尽量不去"},
    ],
    "尊敬的年长的人": [
        {"label": "是谁", "line": "叔叔，六十多岁，住得近"},
        {"label": "为何尊敬", "line": "日常自律，阳台劳作不敷衍"},
        {"label": "如何相处", "line": "手把手教，不笑问题笨"},
        {"label": "感受", "line": "愿向这样的长辈学习"},
    ],
    "当地新闻": [
        {"label": "新闻内容", "line": "孙颖莎来本市表演赛"},
        {"label": "在哪看到 / 谁相关", "line": "本地媒体与朋友圈；运动员与市民"},
        {"label": "为何感兴趣", "line": "奥运热度+可爱形象，大家想现场看"},
        {"label": "感受", "line": "本地也能沾上国际赛事热度，很兴奋"},
    ],
    "喜欢拜访但不想住的家": [
        {"label": "在哪 / 什么样", "line": "长白山附近山间小屋，自然未开发"},
        {"label": "为何爱拜访", "line": "短住可看天池清新空气与安静"},
        {"label": "为何不想长住", "line": "偏远、爬阶梯累、生活不便"},
        {"label": "感受", "line": "旅行很美，日常还是要便利"},
    ],
    "想从事医疗行业的人": [
        {"label": "是谁", "line": "雨萌"},
        {"label": "何时有想法", "line": "一直爱照顾人，近两年更明确护理/医学方向"},
        {"label": "为何", "line": "聪明乐观、愿倾听支持，适合照顾他人"},
        {"label": "感受", "line": "这个方向和她性格很匹配，我支持"},
    ],
    "对结果开心的重要决定": [
        {"label": "什么决定", "line": "和雨萌聊后选择读研"},
        {"label": "怎么做决定", "line": "听完建议，问自己想过什么生活，再行动"},
        {"label": "结果", "line": "申请推进更顺，方向更清晰，自己满意"},
        {"label": "为何重要", "line": "不是被推着走，结果也证明值得"},
    ],
    "不会用的科技产品": [
        {"label": "什么产品", "line": "扫地机器人（非手机）"},
        {"label": "何时入手", "line": "几年前为猫毛购买"},
        {"label": "哪里不会", "line": "高级建图、禁区、固件更新常搞错；猫捣乱更懵"},
        {"label": "感受", "line": "基本清扫会，但还在学真正用好它"},
    ],
    "印象深刻的聚会": [
        {"label": "何时 / 和谁", "line": "期末或申请提交后；同学在球馆"},
        {"label": "发生什么", "line": "小型羽毛球迷你赛+奶茶，笑声不断"},
        {"label": "为何印象深", "line": "简单却真诚，大家真的在放松"},
        {"label": "感受", "line": "比正式宴会更难忘"},
    ],
    "听不感兴趣的话": [
        {"label": "和谁 / 谈什么", "line": "球友父亲在社区厅讲汽车发动机，我礼貌听完"},
        {"label": "为何不感兴趣", "line": "当时满脑子申请与英语，更想去拉伸打球"},
        {"label": "后来", "line": "仍耐心听；后来他反而指点我发球"},
        {"label": "感受", "line": "话题无聊，但礼貌换来意外收获"},
    ],
    "喜欢的公共建筑": [
        {"label": "在哪 / 外观", "line": "老城地铁旁，石材入口+玻璃窗"},
        {"label": "功能", "line": "对公众开放，看展、休息"},
        {"label": "为何喜欢", "line": "安静有序，人人可用"},
        {"label": "感受", "line": "逛完更清醒，所以常去"},
    ],
    "想颁布的新法律": [
        {"label": "什么法", "line": "保护城市自然岸线/湿地不被乱占的法规"},
        {"label": "带来什么变化", "line": "保留散步空间与水面，限制噪音摊贩侵占"},
        {"label": "会否受欢迎", "line": "居民欢迎，部分商家可能反对"},
        {"label": "感受", "line": "自然空间是公共福利，值得立法护住"},
    ],
    "想颁布的环保法律": [
        {"label": "什么法", "line": "更严的生活垃圾分类与公共自然区保护"},
        {"label": "为何遵守", "line": "减少污染，留住像天池那样的清新环境"},
        {"label": "是否受欢迎", "line": "长期受欢迎，短期需习惯成本"},
        {"label": "感受", "line": "环保法是对下一代负责"},
    ],
    "有创造力的朋友": [
        {"label": "是谁", "line": "表妹琳琳"},
        {"label": "做什么", "line": "贴纸、手绘卡片、礼物包装、植物标签"},
        {"label": "为何算有创造力", "line": "把普通周末变成小创作，点子服务别人"},
        {"label": "感受", "line": "创造力可以是安静的善意"},
    ],
    "近期改变": [
        {"label": "改变是什么", "line": "把刷短视频的时间换成固定打球"},
        {"label": "原因", "line": "发现刷完更累，挥拍才能忘压"},
        {"label": "我做了什么", "line": "约固定场地、设就寝前提早放下手机"},
        {"label": "感受", "line": "睡眠与情绪都更好"},
    ],
    "重要决定": [
        {"label": "什么决定", "line": "决定申请读硕而不是立刻工作"},
        {"label": "怎么决定", "line": "找雨萌长谈，先问自己想要什么生活"},
        {"label": "结果", "line": "开始系统准备，方向更稳"},
        {"label": "为何重要", "line": "影响未来几年路径，且结果让我安心"},
    ],
}


def write_heat(questions: list[dict]) -> None:
    header = '''# -*- coding: utf-8 -*-
"""Embedded P2 heat-list question definitions (56) — 2026年9-12月，按考场热度排序。"""

QUESTIONS = '''
    body = pprint.pformat(questions, width=100, sort_dicts=False)
    # pprint uses single quotes; keep readable python
    HEAT_PATH.write_text(header + body + "\n", encoding="utf-8")


def main() -> None:
    qs = [dict(q) for q in QUESTIONS]
    missing_outline = []
    for q in qs:
        title = q["title"]
        if title in CUE_FIXES:
            q["cuePoints"] = list(CUE_FIXES[title])
        if title in ENDING_FIXES:
            q["endingTip"] = ENDING_FIXES[title]
        if title in HINT_FIXES:
            q["materialHint"] = HINT_FIXES[title]
        if title in APPLY_OUTLINES:
            q["applyOutline"] = APPLY_OUTLINES[title]
        else:
            missing_outline.append(title)
        # light cleanup: broken hint tokens
        if q.get("materialHint"):
            q["materialHint"] = q["materialHint"].replace("对比_remote 天池_memory", "对比天池记忆")

    if missing_outline:
        raise SystemExit(f"missing applyOutline for: {missing_outline}")

    write_heat(qs)
    print(f"updated {HEAT_PATH.name}: {len(qs)} questions")
    import subprocess

    subprocess.check_call([sys.executable, str(ROOT / "scripts" / "gen_p2_from_heat.py")], cwd=ROOT)
    print("done")


if __name__ == "__main__":
    main()
