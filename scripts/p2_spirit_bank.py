# -*- coding: utf-8 -*-
"""P2 精神层面补充（含中英四步 enSteps）"""
from __future__ import annotations

SPIRIT_BANK = {'frame': ['先亮态度或判断', '把心里的、或平时能看见的说清楚', '说这不是一下子的事', '用一句扣回本题'],
 'categories': [{'id': 'spirit-1',
                 'num': 1,
                 'name': '喜欢、放松、还想再来',
                 'use': '喜欢的公共建筑；和朋友度过的愉快夜晚；喜欢的城市自然之地；想再去一次的城市；推荐旅行过的地方；喜欢的现场体育赛事；读起来开心的书；包含动物的故事或书；有趣视频；印象深刻的聚会；印象深刻的课程；看过的名人采访；名人出演的广告。高建筑如果事先定成喜欢，也用这类。',
                 'zhSteps': ['喜欢这里', '一到就放松，能暂时忘掉平时的压力，也不用赶', '离开时这感觉还在，已经想再来；忙的时候想起来也会心情变好', '所以我喜欢，还想再去'],
                 'en': "I really like it. Whenever I'm there, I feel relaxed, and I can forget about my "
                       "usual stress for a while. I don't have to rush, and my mind feels clearer than it "
                       'does on a normal day. When I leave, I already want to go again, because that easy '
                       'feeling stays with me for a bit. Even on a busy day, just thinking about it can put '
                       "me in a better mood and make me smile. That's why I enjoy it, and that's why I'd "
                       'like to go back.',
                 'variants': [],
                 'enSteps': ['I really like it.',
                             "Whenever I'm there, I feel relaxed, and I can forget about my usual stress for "
                             "a while. I don't have to rush, and my mind feels clearer than it does on a "
                             'normal day.',
                             'When I leave, I already want to go again, because that easy feeling stays with '
                             'me for a bit. Even on a busy day, just thinking about it can put me in a '
                             'better mood and make me smile.',
                             "That's why I enjoy it, and that's why I'd like to go back."]},
                {'id': 'spirit-2',
                 'num': 2,
                 'name': '佩服、感激、有好感',
                 'use': '一见且想继续了解的人；有健康习惯和作息的人；教你新技能的人；学习并喜欢历史的人；喜欢拍照的人；做困难事情并成功的人；尊敬的比你年长的人；擅长学习和说语言的人；钦佩的运动员；发小。',
                 'zhSteps': ['佩服他，也感激他对我的帮助',
                             '觉得能认识他很幸运，不只是某一刻，而是他待人的方式；遇到难处时他也总是耐心、和善',
                             '现在还记得从他那儿学到的，仍然看得上他；有时我也会试着学他那样做',
                             '这就是我对他的感觉'],
                 'en': "I really admire him/her, and I'm grateful for what he/she did for me. When I think "
                       'about this person, I feel I was lucky to meet him/her, not just because of one '
                       'moment, but because of the way he/she treats people. He/she is always patient and '
                       'kind, even when things get difficult. I still look up to him/her, and I often '
                       'remember the things I learned from this person. Sometimes I try to follow that '
                       "example in my own life. That's how I feel about him/her.",
                 'variants': [],
                 'enSteps': ["I really admire him/her, and I'm grateful for what he/she did for me.",
                             'When I think about this person, I feel I was lucky to meet him/her, not just '
                             'because of one moment, but because of the way he/she treats people. He/she is '
                             'always patient and kind, even when things get difficult.',
                             'I still look up to him/her, and I often remember the things I learned from '
                             'this person. Sometimes I try to follow that example in my own life.',
                             "That's how I feel about him/her."]},
                {'id': 'spirit-3',
                 'num': 3,
                 'name': '满意、放心、觉得值得',
                 'use': '对结果开心的重要决定；攒钱买特别物品；好的购物服务；节约时间的方法/改变；近期改变；帮助他人；小时候学到的新技能；改变重要想法。近期改变如果并不正向，改用第 4 '
                        '类，不要硬说值得。',
                 'zhSteps': ['对结果满意，觉得值得',
                             '以前挺担心，不确定能不能成；有时甚至想过要不要放弃',
                             '现在踏实了，不后悔花的时间；看到现在的样子，终于能放松下来享受结果',
                             '回看也觉得这件事做对了'],
                 'en': "I'm happy with the result. It felt worth it. I used to worry about it a lot, and I "
                       "wasn't sure it would work out. There were times when I wondered if I should just "
                       "give up. Now I feel more settled, and I don't regret the time I spent on it. Looking "
                       'at where things are today, I can finally relax and enjoy the outcome. When I look '
                       "back, I can see it was the right thing to do. That's how I feel about it.",
                 'variants': [],
                 'enSteps': ["I'm happy with the result. It felt worth it.",
                             "I used to worry about it a lot, and I wasn't sure it would work out. There "
                             'were times when I wondered if I should just give up.',
                             "Now I feel more settled, and I don't regret the time I spent on it. Looking at "
                             'where things are today, I can finally relax and enjoy the outcome.',
                             "When I look back, I can see it was the right thing to do. That's how I feel "
                             'about it.']},
                {'id': 'spirit-4',
                 'num': 4,
                 'name': '着急、卡住、无奈',
                 'use': '不会用的科技产品；听不感兴趣的话；很久没收到回复的信息；拥挤地方；公共场所丢物品；早起经历；近期改变的计划。喜欢拜访但不想住的家，尾问用下面的换词版。',
                 'zhSteps': ['当时又着急又无奈',
                             '觉得自己该能处理好，可就是做不到，反而更急；越试越紧张',
                             '不知道还要卡多久，只想快点结束；那时很难专心做别的事',
                             '后来好一点，但还记得当时有多卡住'],
                 'en': 'At the time I felt quite frustrated, and a bit helpless. I kept thinking I should be '
                       "able to handle it, but I just couldn't, and that made me more anxious. The more I "
                       "tried, the more nervous I became. I didn't know how long it would take, so I just "
                       'wanted the situation to be over. It was hard to focus on anything else at that '
                       "point. Later I felt a bit better, but I still remember how stuck I was. That's how I "
                       'felt about it.',
                 'variants': [{'title': '不想住的那家（86 词，约 30–40 秒）',
                               'zhSteps': ['不想住，因为不适合日常',
                                           '短住可以，长住就放松不了，也难按自己的方式做事；大概很快就会想念平时的生活节奏',
                                           '住几天也会一直觉得不对劲；一开始无所谓的小事也会开始让我难受',
                                           '所以我喜欢去，但不想住'],
                               'en': "I wouldn't like to live there because it doesn't feel comfortable for "
                                     "daily life. A short visit is fine, but if I stayed there, I don't "
                                     "think I could really relax or get things done in my own way. I'd "
                                     "probably miss my usual routine quite quickly. I'd keep feeling it "
                                     "wasn't quite right for me, even after a few days. Small things that "
                                     "seem fine at first would start to bother me. That's why I like to "
                                     "visit, but I wouldn't like to live there.",
                               'enSteps': ["I wouldn't like to live there because it doesn't feel "
                                           'comfortable for daily life.',
                                           "A short visit is fine, but if I stayed there, I don't think I "
                                           "could really relax or get things done in my own way. I'd "
                                           'probably miss my usual routine quite quickly.',
                                           "I'd keep feeling it wasn't quite right for me, even after a few "
                                           'days. Small things that seem fine at first would start to bother '
                                           'me.',
                                           "That's why I like to visit, but I wouldn't like to live "
                                           'there.']}],
                 'enSteps': ['At the time I felt quite frustrated, and a bit helpless.',
                             "I kept thinking I should be able to handle it, but I just couldn't, and that "
                             'made me more anxious. The more I tried, the more nervous I became.',
                             "I didn't know how long it would take, so I just wanted the situation to be "
                             'over. It was hard to focus on anything else at that point.',
                             "Later I felt a bit better, but I still remember how stuck I was. That's how I "
                             'felt about it.']},
                {'id': 'spirit-5',
                 'num': 5,
                 'name': '无聊、失望、不想再来',
                 'use': '去过的无聊地方；不喜欢的电影；浪费时间的活动；不喜欢的短途旅行。高建筑如果事先定成不喜欢，也用这类。这类不要再挂能力收获。',
                 'zhSteps': ['觉得无聊，不想再来一次',
                             '老看时间，感觉没完没了，其实时间并没有那么长；没什么能吸引我，注意力老是跑掉',
                             '满脑子想做别的，只想快点结束；更想待在能真正享受的地方',
                             '事后也觉得不值，所以不喜欢'],
                 'en': "I'm often bored, and I wouldn't really want to do this again. I keep looking at the "
                       "time, and it feels like it's going on forever, even when it isn't actually that "
                       'long. Nothing really holds my attention, so my mind keeps wandering. I start '
                       "thinking about other things I'd rather do, and I just want it to be over. I'd much "
                       "rather be somewhere I can actually enjoy myself. Afterwards I usually feel it wasn't "
                       "worth my time. That's why I don't really like it.",
                 'variants': [],
                 'enSteps': ["I'm often bored, and I wouldn't really want to do this again.",
                             "I keep looking at the time, and it feels like it's going on forever, even when "
                             "it isn't actually that long. Nothing really holds my attention, so my mind "
                             'keeps wandering.',
                             "I start thinking about other things I'd rather do, and I just want it to be "
                             "over. I'd much rather be somewhere I can actually enjoy myself.",
                             "Afterwards I usually feel it wasn't worth my time. That's why I don't really "
                             'like it.']},
                {'id': 'spirit-6',
                 'num': 6,
                 'name': '支持、觉得有必要（只用于法律题）',
                 'use': '保护环境的法律；想颁布的新法律；想要颁布的环保法律。这是态度、说理，不是心情故事。不要保证立法效果。不要再挂能力收获。',
                 'zhSteps': ['觉得这条法有用，有必要',
                             '不是处处方便，开始也可能不习惯，但我仍觉得重要；没有明确规定，很多人不会改变习惯',
                             '不说能立刻解决所有问题，但会好一点；时间长了，小改变也能积累出有用的效果',
                             '即便如此，还是需要这样的规定'],
                 'en': "I think this law is useful. It's not always convenient, and some people may find it "
                       'hard at first, but I still think it matters. Without a clear rule, many people '
                       "simply wouldn't change their habits. If more people followed it, things could be a "
                       "bit better organised, though I don't think it would solve everything overnight. Over "
                       'time, small changes could add up to something useful. Even so, I still think we need '
                       "this kind of rule. That's how I feel about this law.",
                 'variants': [],
                 'enSteps': ['I think this law is useful.',
                             "It's not always convenient, and some people may find it hard at first, but I "
                             "still think it matters. Without a clear rule, many people simply wouldn't "
                             'change their habits.',
                             'If more people followed it, things could be a bit better organised, though I '
                             "don't think it would solve everything overnight. Over time, small changes "
                             'could add up to something useful.',
                             "Even so, I still think we need this kind of rule. That's how I feel about this "
                             'law.']},
                {'id': 'spirit-7',
                 'num': 7,
                 'name': '为什么觉得是这样（判断，不是心情）',
                 'use': '有创造力的朋友；擅长做手工的人；有条理的人；快乐人士；受欢迎的人；拥有成功商业的人；喜欢在家/花园种植物的人。嘈杂地用下面的换词版。不要改口成「我很喜欢他」或一段成长。',
                 'zhSteps': ['我这样看，是因为他平时就是这样，不是只有一次',
                             '从他做事的方式能看出来，不像做给别人看；在日常小事里也显得很自然',
                             '时间久了这点一直在，不是碰运气，也不是看了一天就下的判断；认识他的人多半也会这么说',
                             '所以我才觉得他是这样的人'],
                 'en': 'I think so because this is how he/she usually is, not just once. You can see it in '
                       "the way he/she does things, and it doesn't feel like a show for other people. It "
                       'comes across as something completely natural, even in small everyday situations. '
                       "Over time, that same quality keeps showing up, so it isn't a lucky moment. I didn't "
                       'come to this idea after only one day. Other people who know him/her would probably '
                       "say the same. That's why I think he/she is like that.",
                 'variants': [{'title': '嘈杂地（84 词，约 30–40 秒）',
                               'zhSteps': ['我觉得吵，是因为声音几乎一直有，不是一下子',
                                           '人声车声都在，想专心做别的也难忽略；有时得提高嗓门才能和人说话',
                                           '声音停不下来，这个地方静不下来，过一会儿最先注意到的就是吵；待久了会有点累',
                                           '所以我觉得这里吵'],
                               'en': "I think it's noisy because the sound is almost always there, not just "
                                     "for a moment. You can hear people and traffic, and it's hard to "
                                     'ignore, even if you try to focus on something else. Sometimes I have '
                                     "to raise my voice to talk to someone. The noise doesn't really stop, "
                                     'so the place never feels quiet. After a while, that is the first thing '
                                     "you notice. Staying too long can make me feel tired. That's why I feel "
                                     "it's a noisy place.",
                               'enSteps': ["I think it's noisy because the sound is almost always there, not "
                                           'just for a moment.',
                                           "You can hear people and traffic, and it's hard to ignore, even "
                                           'if you try to focus on something else. Sometimes I have to raise '
                                           'my voice to talk to someone.',
                                           "The noise doesn't really stop, so the place never feels quiet. "
                                           'After a while, that is the first thing you notice. Staying too '
                                           'long can make me feel tired.',
                                           "That's why I feel it's a noisy place."]}],
                 'enSteps': ['I think so because this is how he/she usually is, not just once.',
                             "You can see it in the way he/she does things, and it doesn't feel like a show "
                             'for other people. It comes across as something completely natural, even in '
                             'small everyday situations.',
                             "Over time, that same quality keeps showing up, so it isn't a lucky moment. I "
                             "didn't come to this idea after only one day. Other people who know him/her "
                             'would probably say the same.',
                             "That's why I think he/she is like that."]},
                {'id': 'spirit-8',
                 'num': 8,
                 'name': '为什么这样选 / 为什么这样做（理由，不是心情） · 我自己的理由',
                 'use': '送朋友的礼物；长久目标/抱负；重要决定；在团队中工作。送朋友的礼物不要收成「我很开心」，也不要挂收获。重要决定、在团队中工作，答完理由后对得上可再短补一句收获。',
                 'zhSteps': ['我选这个，是因为它真的适合，也真的有用，不是只图一时好看',
                             '长期也重要，不会很快被忘掉；几个月甚至几年后价值还在',
                             '跟别的比，还是这个更说得通；别的选择也有优点，但都没有这个合适',
                             '所以我会这样选'],
                 'en': 'I would go with this because it actually fits the situation, and it would be useful, '
                       'not just something that looks good at first. I also think it matters in the long '
                       "run, so it wouldn't be forgotten after a short time. The value should still be there "
                       'months or even years later. When I compare it with other options, this one still '
                       'makes more sense to me. Other choices have good points, but none of them feels as '
                       "right as this one. That's why I would choose it.",
                 'variants': [{'id': '8A',
                               'title': '我自己的理由',
                               'use': '送朋友的礼物；长久目标/抱负；重要决定；在团队中工作。送朋友的礼物不要收成「我很开心」，也不要挂收获。重要决定、在团队中工作，答完理由后对得上可再短补一句收获。',
                               'zhSteps': ['我选这个，是因为它真的适合，也真的有用，不是只图一时好看',
                                           '长期也重要，不会很快被忘掉；几个月甚至几年后价值还在',
                                           '跟别的比，还是这个更说得通；别的选择也有优点，但都没有这个合适',
                                           '所以我会这样选'],
                               'en': 'I would go with this because it actually fits the situation, and it '
                                     'would be useful, not just something that looks good at first. I also '
                                     "think it matters in the long run, so it wouldn't be forgotten after a "
                                     'short time. The value should still be there months or even years '
                                     'later. When I compare it with other options, this one still makes more '
                                     'sense to me. Other choices have good points, but none of them feels as '
                                     "right as this one. That's why I would choose it.",
                               'enSteps': ['I would go with this because it actually fits the situation, and '
                                           'it would be useful, not just something that looks good at first.',
                                           "I also think it matters in the long run, so it wouldn't be "
                                           'forgotten after a short time. The value should still be there '
                                           'months or even years later.',
                                           'When I compare it with other options, this one still makes more '
                                           'sense to me. Other choices have good points, but none of them '
                                           'feels as right as this one.',
                                           "That's why I would choose it."]},
                              {'id': '8B',
                               'title': '别人的理由',
                               'use': '想从事医疗行业的人；特别场合的食物；当地新闻。说的是别人为什么这样做，不要改口成自己的心情。',
                               'zhSteps': ['他们这样做，是因为这对他们有意义，也适合那个场合',
                                           '不是随便做的，人们有理由在意；背后往往有和他们生活或价值观相关的东西',
                                           '这么看就很自然，也不难理解；换作同样的处境，很多人也会有同感',
                                           '所以人们才会关心'],
                               'en': 'I think they do it because it means something to them, and it fits '
                                     "that situation or that occasion. It isn't just a random choice; people "
                                     'have a reason to care about it. There is usually something behind it '
                                     'that connects with their own lives or values. When you look at it that '
                                     "way, it feels natural that they would do this, and it isn't hard to "
                                     'understand. In the same position, I think many people would feel the '
                                     "same way. That's why people care about it.",
                               'enSteps': ['I think they do it because it means something to them, and it '
                                           'fits that situation or that occasion.',
                                           "It isn't just a random choice; people have a reason to care "
                                           'about it. There is usually something behind it that connects '
                                           'with their own lives or values.',
                                           'When you look at it that way, it feels natural that they would '
                                           "do this, and it isn't hard to understand. In the same position, "
                                           'I think many people would feel the same way.',
                                           "That's why people care about it."]}],
                 'enSteps': ['I would go with this because it actually fits the situation, and it would be '
                             'useful, not just something that looks good at first.',
                             "I also think it matters in the long run, so it wouldn't be forgotten after a "
                             'short time. The value should still be there months or even years later.',
                             'When I compare it with other options, this one still makes more sense to me. '
                             'Other choices have good points, but none of them feels as right as this one.',
                             "That's why I would choose it."]},
                {'id': 'spirit-gain',
                 'num': 0,
                 'name': '可选：一句能力收获',
                 'use': '只在对得上时短补一句，不要说成 30 秒',
                 'zhSteps': ['之后觉得这类事更能应付一点', '更仔细，也学会先处理而不是卡住', '这就是我从这件事里得到的'],
                 'en': 'After that, I felt I could handle this kind of thing a bit better. I became more '
                       "careful, and I also learned to deal with it instead of just getting stuck. That's "
                       'what I got from this experience.',
                 'variants': [],
                 'enSteps': ['After that, I felt I could handle this kind of thing a bit better.',
                             'I became more careful, and I also learned to deal with it instead of just '
                             'getting stuck.',
                             "That's what I got from this experience."]}]}
