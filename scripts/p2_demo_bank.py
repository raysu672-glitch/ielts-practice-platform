# -*- coding: utf-8 -*-
"""P2 小问分步示范（从 雅思P2-小问分步示范.md 解析）"""
from __future__ import annotations

DEMO_BANK = {'titleMap': {'表现出色的运动员': '钦佩的运动员',
              '教你技能的人': '教你新技能的人',
              '尊敬的年长的人': '尊敬的比你年长的人',
              '和朋友度过的美好夜晚': '和朋友度过的愉快夜晚',
              '攒钱买特别东西': '攒钱买特别物品',
              '小时候学习的技能': '小时候学到的新技能',
              '长时间未收到回复': '很久没收到回复的信息',
              '名人广告': '名人出演的广告',
              '看过的现场比赛': '喜欢的现场体育赛事',
              '特殊场合下吃的食物': '特别场合的食物',
              '长期追求/目标': '长久目标/抱负',
              '商业上很成功的人': '拥有成功商业的人',
              '喜欢在家/花园种菜的人': '喜欢在家/花园种植物的人',
              '无聊的地方': '去过的无聊地方',
              '想颁布的环保法律': '想要颁布的环保法律'},
 'byTitle': {'有创造力的朋友': {'num': 1,
                         'title': '有创造力的朋友',
                         'group': 'A\u3000会动手的朋友',
                         'direction': '同一位会做手工的朋友：她常用彩纸、边角布和简单工具做卡片、纸花或简单布袋，这是平时就会做的，不是只有一次。',
                         'studentTip': '示范用「一位会动手的朋友」，学生换成自己真正会动手的朋友，不要全班背同一个假名字。',
                         'alsoUsed': '擅长做手工的人；送朋友的礼物；和朋友度过的愉快夜晚；印象深刻的聚会；喜欢拜访但不想住的家',
                         'openingEn': "I'd like to talk about a friend of mine who is creative.",
                         'openingZh': '',
                         'cues': [{'cue': 'Who he/she is',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': "She's a friend who is really good at making things by "
                                                      'hand.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': "I've known her for a few years now, and she's always "
                                                      "been like that. She doesn't buy fancy stuff; she just "
                                                      'uses what she has.',
                                                'zh': ''}]},
                                  {'cue': 'How you met him/her',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'We met at university, in the same class.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'We often sat near each other, and then we did some '
                                                      'group work together. After that, we started talking '
                                                      'more and became friends.',
                                                'zh': ''}]},
                                  {'cue': 'What materials he/she uses when making things by hand',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'She uses coloured paper, leftover fabric, glue, and '
                                                      'simple hand tools.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'She keeps a box with all these bits and pieces, and '
                                                      'she just pulls them out when she wants to make '
                                                      "something. She doesn't need any high-tech machines or "
                                                      'anything like that.',
                                                'zh': ''}]},
                                  {'cue': 'And explain why you think he/she is a creative person',
                                   'qtype': '观点',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': "I think she's creative because she often turns simple "
                                                      'materials into cards, paper flowers, or simple fabric '
                                                      'bags, and she adds her own small details.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': "It's not a one-off thing; she does this all the time. "
                                                      "So for me, that's what makes her creative.",
                                                'zh': ''}]}],
                         'spiritNum': 7,
                         'spiritSub': '',
                         'spiritNote': '第 7 类，约 30 秒',
                         'spiritZhSteps': ['我这样看，是因为他平时就是这样，不是只有一次',
                                           '从他做事的方式能看出来，不像做给别人看；在日常小事里也显得很自然',
                                           '时间久了这点一直在，不是碰运气，也不是看了一天就下的判断；认识他的人多半也会这么说',
                                           '所以我才觉得她是有创造力的人'],
                         'spiritEn': 'I think so because this is how he/she usually is, not just once. You '
                                     "can see it in the way he/she does things, and it doesn't feel like a "
                                     'show for other people. It comes across as something completely '
                                     'natural, even in small everyday situations. Over time, that same '
                                     "quality keeps showing up, so it isn't a lucky moment. I didn't come to "
                                     'this idea after only one day. Other people who know him/her would '
                                     "probably say the same. That's why I think he/she is a creative person.",
                         'gainEn': ''},
             '擅长做手工的人': {'num': 2,
                         'title': '擅长做手工的人',
                         'group': 'A\u3000会动手的朋友',
                         'direction': '同一位会做手工的朋友：她常做卡片、纸花或简单布袋；材料仍是纸、布和简单工具。',
                         'studentTip': '示范用「一位会动手的朋友」，学生换成自己真正会动手的朋友，不要全班背同一个假名字。',
                         'alsoUsed': '有创造力的朋友；擅长做手工的人；送朋友的礼物；和朋友度过的愉快夜晚；印象深刻的聚会；喜欢拜访但不想住的家',
                         'openingEn': "I'd like to talk about a person who is good at making things by hand.",
                         'openingZh': '',
                         'cues': [{'cue': 'Who this person is',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': "She's a friend of mine from university, and we were "
                                                      'in the same class.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'We met during a group project, and she was the one '
                                                      'who made all the little paper models for our '
                                                      'presentation.',
                                                'zh': ''}]},
                                  {'cue': 'What he/she makes',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'She often makes greeting cards, paper flowers, and '
                                                      'simple fabric bags.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'For example, last month she made a birthday card with '
                                                      'a pop-up flower inside, and she also sewed a small '
                                                      'bag from old cloth.',
                                                'zh': ''}]},
                                  {'cue': 'What materials or technologies he/she uses',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'She uses coloured paper, leftover fabric, glue, '
                                                      'scissors, and other simple hand tools.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': "She doesn't use any fancy machines, and she doesn't "
                                                      'even use a bicycle for her work. She just keeps a '
                                                      'small box with her basic tools.',
                                                'zh': ''}]},
                                  {'cue': 'And why you think this person is good at making things by hand',
                                   'qtype': '观点',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': "I think she's good at making things by hand because "
                                                      'she practises often and can finish a small piece '
                                                      'neatly.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': 'She also knows how to use simple materials well, and '
                                                      'this is usual for her, not just a one-time thing.',
                                                'zh': ''}]}],
                         'spiritNum': 7,
                         'spiritSub': '',
                         'spiritNote': '第 7 类，约 30 秒',
                         'spiritZhSteps': ['我这样看，是因为他平时就是这样，不是只有一次',
                                           '从他做事的方式能看出来，不像做给别人看；在日常小事里也显得很自然',
                                           '时间久了这点一直在，不是碰运气，也不是看了一天就下的判断；认识他的人多半也会这么说',
                                           '所以我才觉得她擅长做手工'],
                         'spiritEn': 'I think so because this is how he/she usually is, not just once. You '
                                     "can see it in the way he/she does things, and it doesn't feel like a "
                                     'show for other people. It comes across as something completely '
                                     'natural, even in small everyday situations. Over time, that same '
                                     "quality keeps showing up, so it isn't a lucky moment. I didn't come to "
                                     'this idea after only one day. Other people who know him/her would '
                                     "probably say the same. That's why I think he/she is good at making "
                                     'things by hand.',
                         'gainEn': ''},
             '送朋友的礼物': {'num': 3,
                        'title': '送朋友的礼物',
                        'group': 'A\u3000会动手的朋友',
                        'direction': '同一位会动手的朋友；礼物选她真正会用的纸、布或工具。认识大约两年，认识多久只一句。',
                        'studentTip': '示范用「一位会动手的朋友」，学生换成自己真正会动手的朋友，不要全班背同一个假名字。礼物必须是纸/布/工具类材料，不是黄色自行车。',
                        'alsoUsed': '有创造力的朋友；擅长做手工的人；送朋友的礼物；和朋友度过的愉快夜晚；印象深刻的聚会；喜欢拜访但不想住的家',
                        'openingEn': "I'd like to talk about a gift I would like to buy for a friend.",
                        'openingZh': '',
                        'cues': [{'cue': 'How you knew your friend',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'I knew her from university, and we were in the same '
                                                     'class.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': 'We sat next to each other in one of our courses, and '
                                                     'we started talking because she was always making '
                                                     'little paper things during breaks. She would cut and '
                                                     'fold them right on the desk.',
                                               'zh': ''}]},
                                 {'cue': 'How long you have known him/her',
                                  'qtype': '事实陈述／频次',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': "I've known her for about two years.",
                                               'zh': ''}]},
                                 {'cue': 'How you would choose a gift for him/her',
                                  'qtype': '行为习惯',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'First, I would think about the materials or tools she '
                                                     'actually uses, and then I would go to a stationery or '
                                                     'craft shop.',
                                               'zh': ''},
                                              {'k': '时间线+行为描述',
                                               'en': 'After that, I would pick better paper, some nice '
                                                     'fabric, or a tool she keeps needing, not something '
                                                     'that only looks cute. I would check the shelves and '
                                                     'compare a few options before I pay.',
                                               'zh': ''}]},
                                 {'cue': 'And explain why you would choose that gift for him/her',
                                  'qtype': '观点',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'I would choose that gift because she would really use '
                                                     'it for her cards, paper flowers, or simple bags.',
                                               'zh': ''},
                                              {'k': '原因',
                                               'en': 'It would not just sit in a drawer, and she would get '
                                                     'good use out of it every week. So the gift would fit '
                                                     'what she already does.',
                                               'zh': ''}]}],
                        'spiritNum': 8,
                        'spiritSub': '8A',
                        'spiritNote': '8A，约 30 秒',
                        'spiritZhSteps': ['我选这个，是因为它真的适合，也真的有用，不是只图一时好看',
                                          '长期也重要，不会很快被忘掉；几个月甚至几年后价值还在',
                                          '跟别的比，还是这个更说得通；别的选择也有优点，但都没有这个合适',
                                          '所以我会这样选'],
                        'spiritEn': 'I would go with this because it actually fits the situation, and it '
                                    'would be useful, not just something that looks good at first. I also '
                                    "think it matters in the long run, so it wouldn't be forgotten after a "
                                    'short time. The value should still be there months or even years later. '
                                    'When I compare it with other options, this one still makes more sense '
                                    'to me. Other choices have good points, but none of them feels as right '
                                    "as this one. That's why I would choose it.",
                        'gainEn': ''},
             '和朋友度过的愉快夜晚': {'num': 4,
                            'title': '和朋友度过的愉快夜晚',
                            'group': 'A\u3000会动手的朋友',
                            'direction': '和同一位会动手的朋友，在她家里度过的一场生日晚上：一起吃饭、看她做了一点小手工、再聊一会儿。',
                            'studentTip': '示范用「一位会动手的朋友」，学生换成自己真正会动手的朋友，不要全班背同一个假名字。',
                            'alsoUsed': '有创造力的朋友；擅长做手工的人；送朋友的礼物；和朋友度过的愉快夜晚；印象深刻的聚会；喜欢拜访但不想住的家',
                            'openingEn': "I'd like to talk about an enjoyable evening I spent with a friend.",
                            'openingZh': '',
                            'cues': [{'cue': 'When and where it was',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'It was one evening at her place, on her birthday.',
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': 'I remember the date because it was her birthday '
                                                         'evening at her place. She had invited a few of us '
                                                         'over.',
                                                   'zh': ''}]},
                                     {'cue': 'What you did',
                                      'qtype': '行为习惯',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'We had a simple meal, then I watched her make a '
                                                         'small paper piece, and after that we talked for a '
                                                         'while.',
                                                   'zh': ''},
                                                  {'k': '时间线+行为描述',
                                                   'en': 'The meal was just pasta and salad, nothing fancy. '
                                                         'She showed us how she folded the paper into a '
                                                         'little flower, and we sat around her table and '
                                                         'chatted.',
                                                   'zh': ''}]},
                                     {'cue': 'Who you spent the evening with',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'I spent the evening with this same friend and a '
                                                         'few other classmates.',
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': 'There were about four of us from the same course. '
                                                         'We all knew each other from class, so it was easy '
                                                         'to talk.',
                                                   'zh': ''}]},
                                     {'cue': 'And explain why it was enjoyable',
                                      'qtype': '喜好',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'It was enjoyable because it was relaxed and not '
                                                         'rushed, and we could talk and see her making '
                                                         'something.',
                                                   'zh': ''},
                                                  {'k': '原因',
                                                   'en': "I liked that we weren't in a hurry and could just "
                                                         'watch her hands move. It was warm and unhurried, '
                                                         'not a big formal party.',
                                                   'zh': ''}]}],
                            'spiritNum': 1,
                            'spiritSub': '',
                            'spiritNote': '第 1 类，约 30 秒',
                            'spiritZhSteps': ['喜欢这里',
                                              '一到就放松，能暂时忘掉平时的压力，也不用赶',
                                              '离开时这感觉还在，已经想再来；忙的时候想起来也会心情变好',
                                              '所以我喜欢，还想再去'],
                            'spiritEn': "I really like it. Whenever I'm there, I feel relaxed, and I can "
                                        "forget about my usual stress for a while. I don't have to rush, and "
                                        'my mind feels clearer than it does on a normal day. When I leave, I '
                                        'already want to go again, because that easy feeling stays with me '
                                        'for a bit. Even on a busy day, just thinking about it can put me in '
                                        "a better mood and make me smile. That's why I enjoy it, and that's "
                                        "why I'd like to go back.",
                            'gainEn': ''},
             '印象深刻的聚会': {'num': 5,
                         'title': '印象深刻的聚会',
                         'group': 'A\u3000会动手的朋友',
                         'direction': '同一场生日聚会：在她家里，为她过生日；来的人不多。人数这一问只一句。',
                         'studentTip': '示范用「一位会动手的朋友」，学生换成自己真正会动手的朋友，不要全班背同一个假名字。',
                         'alsoUsed': '有创造力的朋友；擅长做手工的人；送朋友的礼物；和朋友度过的愉快夜晚；印象深刻的聚会；喜欢拜访但不想住的家',
                         'openingEn': "I'd like to talk about a party that impressed me.",
                         'openingZh': '',
                         'cues': [{'cue': 'When and where it was held',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'It was held at her place, one evening on her '
                                                      'birthday.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'I know because I was there, and it was her birthday '
                                                      'evening at her place. Her flat was small but cosy, so '
                                                      'we all fit around one table easily.',
                                                'zh': ''}]},
                                  {'cue': 'What the party was held for',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'The party was held for her birthday.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': "She didn't want a big thing, so she asked a few of us "
                                                      'to come over. We brought some snacks and a card, and '
                                                      'she put them out on the table. We stayed for a few '
                                                      'hours and talked around the table.',
                                                'zh': ''}]},
                                  {'cue': 'How many people attended it',
                                   'qtype': '事实陈述／频次',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'Only a few classmates attended it.',
                                                'zh': ''}]},
                                  {'cue': 'And explain why it impressed you a lot',
                                   'qtype': '喜好',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'It impressed me because it was small and warm, she '
                                                      'made a little handmade decoration, and people talked '
                                                      'rather than just taking photos.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': 'She had made a small paper decoration for the table, '
                                                      'and we all sat around and chatted. Nobody was on '
                                                      'their phone much, so the whole evening felt personal '
                                                      'and calm, not like a big formal party.',
                                                'zh': ''}]}],
                         'spiritNum': 1,
                         'spiritSub': '',
                         'spiritNote': '第 1 类／换词版，约 30 秒',
                         'spiritZhSteps': ['喜欢这里',
                                           '一到就放松，能暂时忘掉平时的压力，也不用赶',
                                           '离开时这感觉还在，已经想再来；忙的时候想起来也会心情变好',
                                           '所以这件事才让我印象深刻'],
                         'spiritEn': "I really like it. Whenever I'm there, I feel relaxed, and I can forget "
                                     "about my usual stress for a while. I don't have to rush, and my mind "
                                     'feels clearer than it does on a normal day. When I leave, I already '
                                     'want to go again, because that easy feeling stays with me for a bit. '
                                     'Even on a busy day, just thinking about it can put me in a better mood '
                                     "and make me smile. That's why it impressed me.",
                         'gainEn': ''},
             '喜欢拜访但不想住的家': {'num': 6,
                            'title': '喜欢拜访但不想住的家',
                            'group': 'A\u3000会动手的朋友',
                            'direction': '同一位朋友的家：喜欢去是因为暖和、她常在做手工；不想住是因为地方小、晚上吵、离课远。',
                            'studentTip': '示范用「一位会动手的朋友」，学生换成自己真正会动手的朋友，不要全班背同一个假名字。这是她的住处，学生换成自己真正会去、但不想长住的那一家。',
                            'alsoUsed': '有创造力的朋友；擅长做手工的人；送朋友的礼物；和朋友度过的愉快夜晚；印象深刻的聚会；喜欢拜访但不想住的家',
                            'openingEn': "I'd like to talk about a home I like to visit but would not like "
                                         'to live in.',
                            'openingZh': '',
                            'cues': [{'cue': 'Where it is',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': "It's her home, not far from a busy street, in a "
                                                         "rented flat near some shops, but it's a bit far "
                                                         'from my classes.',
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': 'I usually get there by bus, and the ride takes '
                                                         'about half an hour because traffic is often slow.',
                                                   'zh': ''}]},
                                     {'cue': 'What it is like',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': "It's warm, but quite small, and she often has "
                                                         'craft materials on the table.',
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': 'When I walk in, I often see paper, glue and bits '
                                                         "of cloth spread out, because she's usually making "
                                                         'something.',
                                                   'zh': ''}]},
                                     {'cue': 'Why you like to visit it',
                                      'qtype': '喜好',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'I like to visit because it feels warm, and she is '
                                                         'often making something by hand, so a short visit '
                                                         'is pleasant.',
                                                   'zh': ''},
                                                  {'k': '原因',
                                                   'en': 'I enjoy watching her work on a small project, and '
                                                         'we chat while she cuts and glues things.',
                                                   'zh': ''}]},
                                     {'cue': 'And explain why you would not like to live there',
                                      'qtype': '观点',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': "I wouldn't like to live there because it's small, "
                                                         'noisy at night, and far from my classes.',
                                                   'zh': ''},
                                                  {'k': '原因',
                                                   'en': 'The flat is too cramped for daily life, traffic '
                                                         'and neighbours keep me awake, and the long trip '
                                                         'would make daily study hard.',
                                                   'zh': ''}]}],
                            'spiritNum': 4,
                            'spiritSub': '',
                            'spiritNote': '第 4 类／换词版，约 30 秒',
                            'spiritZhSteps': ['不想住，因为不适合日常',
                                              '短住可以，长住就放松不了，也难按自己的方式做事；大概很快就会想念平时的生活节奏',
                                              '住几天也会一直觉得不对劲；一开始无所谓的小事也会开始让我难受',
                                              '所以我喜欢去，但不想住'],
                            'spiritEn': "I wouldn't like to live there because it doesn't feel comfortable "
                                        'for daily life. A short visit is fine, but if I stayed there, I '
                                        "don't think I could really relax or get things done in my own way. "
                                        "I'd probably miss my usual routine quite quickly. I'd keep feeling "
                                        "it wasn't quite right for me, even after a few days. Small things "
                                        "that seem fine at first would start to bother me. That's why I like "
                                        "to visit, but I wouldn't like to live there.",
                            'gainEn': ''},
             '有健康习惯和作息的人': {'num': 7,
                            'title': '有健康习惯和作息的人',
                            'group': 'B\u3000家里长辈',
                            'direction': '同一位家里长辈（示范奶奶）：作息规律，常常早睡早起，还保持走路和按时吃饭。',
                            'studentTip': '示范用奶奶，学生换成自家长辈。节庆食物示范饺子，必须改成家里真正会做的。不要再堆生意、外语、医生、运动员。',
                            'alsoUsed': '有健康习惯和作息的人；喜欢在家/花园种植物的人；有条理的人；尊敬的比你年长的人；特别场合的食物',
                            'openingEn': "I'd like to talk about a person who has a healthy lifestyle and a "
                                         'regular routine.',
                            'openingZh': '',
                            'cues': [{'cue': 'Who this person is',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答', 'en': 'She is my grandma.', 'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': 'She lives in a small house in my hometown, and I '
                                                         'usually see her when I visit my parents on '
                                                         "weekends. She's been in that same house for a long "
                                                         'time, so I know her daily habits pretty well.',
                                                   'zh': ''}]},
                                     {'cue': 'How you got to know each other',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'I have known her since I was a child.',
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': 'I used to stay at her place during school '
                                                         "holidays, so I've seen her daily habits for many "
                                                         "years. That's how I picked up on how regular she "
                                                         'is.',
                                                   'zh': ''}]},
                                     {'cue': 'What he/she does to keep this lifestyle',
                                      'qtype': '行为习惯',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'She goes to bed and gets up at regular times, '
                                                         'takes a short walk, and eats meals at regular '
                                                         'hours.',
                                                   'zh': ''},
                                                  {'k': '时间线+行为描述',
                                                   'en': 'Every morning she walks around the neighbourhood '
                                                         'for about twenty minutes, and she always has lunch '
                                                         "at noon and dinner at six. Then she's in bed by "
                                                         'around ten, and she gets up early even on '
                                                         'weekends.',
                                                   'zh': ''}]},
                                     {'cue': 'And explain how you feel about him/her',
                                      'qtype': '喜好',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'I really respect her routine and I look up to her.',
                                                   'zh': ''},
                                                  {'k': '原因',
                                                   'en': 'I feel she takes good care of herself, and that '
                                                         'makes me want to keep a regular schedule too.',
                                                   'zh': ''}]}],
                            'spiritNum': 2,
                            'spiritSub': '',
                            'spiritNote': '第 2 类，约 30 秒',
                            'spiritZhSteps': ['佩服他，也感激他对我的帮助',
                                              '觉得能认识他很幸运，不只是某一刻，而是他待人的方式；遇到难处时他也总是耐心、和善',
                                              '现在还记得从他那儿学到的，仍然看得上他；有时我也会试着学他那样做',
                                              '这就是我对他的感觉'],
                            'spiritEn': "I really admire him/her, and I'm grateful for what he/she did for "
                                        'me. When I think about this person, I feel I was lucky to meet '
                                        'him/her, not just because of one moment, but because of the way '
                                        'he/she treats people. He/she is always patient and kind, even when '
                                        'things get difficult. I still look up to him/her, and I often '
                                        'remember the things I learned from this person. Sometimes I try to '
                                        "follow that example in my own life. That's how I feel about "
                                        'him/her.',
                            'gainEn': ''},
             '喜欢在家/花园种植物的人': {'num': 8,
                              'title': '喜欢在家/花园种植物的人',
                              'group': 'B\u3000家里长辈',
                              'direction': '同一位奶奶：在家或院子里种花或菜；尾问是她为什么爱种，不是我的心情。',
                              'studentTip': '示范用奶奶，学生换成自家长辈。节庆食物示范饺子，必须改成家里真正会做的。不要再堆生意、外语、医生、运动员。',
                              'alsoUsed': '有健康习惯和作息的人；喜欢在家/花园种植物的人；有条理的人；尊敬的比你年长的人；特别场合的食物',
                              'openingEn': "I'd like to talk about a person who likes growing plants at "
                                           'home.',
                              'openingZh': '',
                              'cues': [{'cue': 'Who this person is',
                                        'qtype': '事实陈述',
                                        'p1Steps': [{'k': '正面回答',
                                                     'en': 'This person is my grandma.',
                                                     'zh': ''},
                                                    {'k': '来源或举例',
                                                     'en': 'She lives in a small house with a little garden, '
                                                           'and I visit her quite often, so I see her plants '
                                                           'all the time.',
                                                     'zh': ''}]},
                                       {'cue': 'What plants he/she grows',
                                        'qtype': '事实陈述',
                                        'p1Steps': [{'k': '正面回答',
                                                     'en': 'She grows some easy flowers and a few vegetables '
                                                           'in pots or in a small garden at home.',
                                                     'zh': ''},
                                                    {'k': '来源或举例',
                                                     'en': 'For example, she has a few pots of flowers on '
                                                           'the windowsill and some tomatoes and herbs in '
                                                           'the garden.',
                                                     'zh': ''}]},
                                       {'cue': 'How he/she grows the plants',
                                        'qtype': '行为习惯',
                                        'p1Steps': [{'k': '正面回答',
                                                     'en': 'She waters them regularly, checks the leaves, '
                                                           'and keeps the pots in order.',
                                                     'zh': ''},
                                                    {'k': '时间线+行为描述',
                                                     'en': 'Every morning she walks around with a small '
                                                           'watering can, then she looks at each plant and '
                                                           "moves the pots if they need more sun. She's "
                                                           'really organised about it.',
                                                     'zh': ''}]},
                                       {'cue': 'And explain why he/she loves growing plants',
                                        'qtype': '观点',
                                        'p1Steps': [{'k': '正面回答',
                                                     'en': 'She loves growing plants because it gives her '
                                                           'something regular to do, and she likes seeing '
                                                           'them grow.',
                                                     'zh': ''},
                                                    {'k': '原因',
                                                     'en': 'It also fits her quiet daily routine, so she can '
                                                           'enjoy it without any stress.',
                                                     'zh': ''}]}],
                              'spiritNum': 7,
                              'spiritSub': '',
                              'spiritNote': '第 7 类，约 30 秒',
                              'spiritZhSteps': ['我这样看，是因为他平时就是这样，不是只有一次',
                                                '从他做事的方式能看出来，不像做给别人看；在日常小事里也显得很自然',
                                                '时间久了这点一直在，不是碰运气，也不是看了一天就下的判断；认识他的人多半也会这么说',
                                                '所以我才觉得她爱种植物'],
                              'spiritEn': 'I think so because this is how he/she usually is, not just once. '
                                          "You can see it in the way he/she does things, and it doesn't feel "
                                          'like a show for other people. It comes across as something '
                                          'completely natural, even in small everyday situations. Over time, '
                                          "that same quality keeps showing up, so it isn't a lucky moment. I "
                                          "didn't come to this idea after only one day. Other people who "
                                          "know him/her would probably say the same. That's why I think "
                                          'he/she loves growing plants.',
                              'gainEn': ''},
             '有条理的人': {'num': 9,
                       'title': '有条理的人',
                       'group': 'B\u3000家里长辈',
                       'direction': '同一位奶奶：东西放固定位置，种植用具和日常物品都有条理；尾问是为什么这对她重要，不是我的心情。',
                       'studentTip': '示范用奶奶，学生换成自家长辈。节庆食物示范饺子，必须改成家里真正会做的。不要再堆生意、外语、医生、运动员。',
                       'alsoUsed': '有健康习惯和作息的人；喜欢在家/花园种植物的人；有条理的人；尊敬的比你年长的人；特别场合的食物',
                       'openingEn': "I'd like to talk about a person who is organised.",
                       'openingZh': '',
                       'cues': [{'cue': 'Who this person is',
                                 'qtype': '事实陈述',
                                 'p1Steps': [{'k': '正面回答', 'en': 'This person is my grandma.', 'zh': ''},
                                             {'k': '来源或举例',
                                              'en': "She's in her seventies and lives nearby, so I see her "
                                                    "quite often. She's been like this for as long as I can "
                                                    'remember.',
                                              'zh': ''}]},
                                {'cue': 'What this person usually does to stay organized',
                                 'qtype': '行为习惯',
                                 'p1Steps': [{'k': '正面回答',
                                              'en': 'She keeps things in fixed places, writes simple lists, '
                                                    'and puts tools and everyday items back after use.',
                                              'zh': ''},
                                             {'k': '时间线+行为描述',
                                              'en': 'For example, after she finishes gardening, she cleans '
                                                    'her tools and hangs them on the same hook. Then she '
                                                    'checks her list for the next day and gets her things '
                                                    'ready.',
                                              'zh': ''}]},
                                {'cue': 'In what situations you have noticed this quality',
                                 'qtype': '事实陈述',
                                 'p1Steps': [{'k': '正面回答',
                                              'en': 'When I visit, I can see her kitchen, her plant tools '
                                                    'and her daily things are all in order.',
                                              'zh': ''},
                                             {'k': '来源或举例',
                                              'en': 'Also, when she prepares for a family occasion, she has '
                                                    'everything planned and ready well before time. She '
                                                    "doesn't rush around at the last minute.",
                                              'zh': ''}]},
                                {'cue': 'And explain why you think being organized is important to him/her',
                                 'qtype': '观点',
                                 'p1Steps': [{'k': '正面回答',
                                              'en': 'Being organised is important to her because it helps '
                                                    'her keep her routine and look after her plants, and she '
                                                    "doesn't like wasting time looking for things.",
                                              'zh': ''},
                                             {'k': '原因',
                                              'en': "So for her, it's just a practical way to make life "
                                                    'easier. She says it saves her a lot of trouble.',
                                              'zh': ''}]}],
                       'spiritNum': 7,
                       'spiritSub': '',
                       'spiritNote': '第 7 类，约 30 秒',
                       'spiritZhSteps': ['我这样看，是因为他平时就是这样，不是只有一次',
                                         '从他做事的方式能看出来，不像做给别人看；在日常小事里也显得很自然',
                                         '时间久了这点一直在，不是碰运气，也不是看了一天就下的判断；认识他的人多半也会这么说',
                                         '所以我才觉得条理对她很重要'],
                       'spiritEn': 'I think so because this is how he/she usually is, not just once. You can '
                                   "see it in the way he/she does things, and it doesn't feel like a show "
                                   'for other people. It comes across as something completely natural, even '
                                   'in small everyday situations. Over time, that same quality keeps showing '
                                   "up, so it isn't a lucky moment. I didn't come to this idea after only "
                                   'one day. Other people who know him/her would probably say the same. '
                                   "That's why I think being organized is important to him/her.",
                       'gainEn': ''},
             '尊敬的比你年长的人': {'num': 10,
                           'title': '尊敬的比你年长的人',
                           'group': 'B\u3000家里长辈',
                           'direction': '同一位奶奶：一起做的事可以是吃饭、散步，或看她打理植物；说尊敬，不要改口成学历史或生意成功。',
                           'studentTip': '示范用奶奶，学生换成自家长辈。节庆食物示范饺子，必须改成家里真正会做的。不要再堆生意、外语、医生、运动员。',
                           'alsoUsed': '有健康习惯和作息的人；喜欢在家/花园种植物的人；有条理的人；尊敬的比你年长的人；特别场合的食物',
                           'openingEn': "I'd like to talk about an older person I respect.",
                           'openingZh': '',
                           'cues': [{'cue': 'Who this person is',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答', 'en': "She's my grandma.", 'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': "She lives close by, and she's the one who often "
                                                        'keeps the family together.',
                                                  'zh': ''}]},
                                    {'cue': 'How you knew this person',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答', 'en': "I've known her all my life.", 'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': "I didn't really meet her the usual way, because "
                                                        "she's my grandma. I grew up seeing her at family "
                                                        "meals and on ordinary days, so she's just always "
                                                        'been there.',
                                                  'zh': ''}]},
                                    {'cue': 'What kinds of things you like to do together',
                                     'qtype': '行为习惯',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'We like to have a family meal together, take a '
                                                        'short walk, or just watch her look after her '
                                                        'plants.',
                                                  'zh': ''},
                                                 {'k': '时间线+行为描述',
                                                  'en': "Usually on weekends, after we eat, she'll check her "
                                                        "plants on the balcony, and I'll sit with her and "
                                                        "chat. Then we might go for a short walk, and she'll "
                                                        'tell me little stories about the old days.',
                                                  'zh': ''}]},
                                    {'cue': 'and explain how you feel about this person',
                                     'qtype': '喜好',
                                     'p1Steps': [{'k': '正面回答', 'en': 'I really respect her.', 'zh': ''},
                                                 {'k': '原因',
                                                  'en': "She's patient and kind, and she never complains, so "
                                                        'I feel lucky to have her in my family. She always '
                                                        "puts others first, and that's why I look up to her.",
                                                  'zh': ''}]}],
                           'spiritNum': 2,
                           'spiritSub': '',
                           'spiritNote': '第 2 类，约 30 秒',
                           'spiritZhSteps': ['佩服他，也感激他对我的帮助',
                                             '觉得能认识他很幸运，不只是某一刻，而是他待人的方式；遇到难处时他也总是耐心、和善',
                                             '现在还记得从他那儿学到的，仍然看得上他；有时我也会试着学他那样做',
                                             '这就是我对他的感觉'],
                           'spiritEn': "I really admire him/her, and I'm grateful for what he/she did for "
                                       'me. When I think about this person, I feel I was lucky to meet '
                                       'him/her, not just because of one moment, but because of the way '
                                       'he/she treats people. He/she is always patient and kind, even when '
                                       'things get difficult. I still look up to him/her, and I often '
                                       'remember the things I learned from this person. Sometimes I try to '
                                       "follow that example in my own life. That's how I feel about him/her.",
                           'gainEn': ''},
             '特别场合的食物': {'num': 11,
                         'title': '特别场合的食物',
                         'group': 'B\u3000家里长辈',
                         'direction': '特别场合的食物示范饺子，多在家里过节或团圆时包、煮；说人们为什么吃，不要改成我的心情。',
                         'studentTip': '示范饺子，必须改成家里真正会做的节庆食物。和同一家长辈、同一类家庭场合有关，但不要发明全班统一的节庆名。',
                         'alsoUsed': '有健康习惯和作息的人；喜欢在家/花园种植物的人；有条理的人；尊敬的比你年长的人；特别场合的食物',
                         'openingEn': "I'd like to talk about a kind of food people eat on a special "
                                      'occasion.',
                         'openingZh': '',
                         'cues': [{'cue': 'What it is',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答', 'en': "It's dumplings.", 'zh': ''},
                                               {'k': '来源或举例',
                                                'en': "They're a common food in my family, and we usually "
                                                      'have them during festivals or family get-togethers. A '
                                                      'lot of families I know do the same thing.',
                                                'zh': ''}]},
                                  {'cue': 'What the special event/occasion is',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'The special occasion is a family festival or a family '
                                                      'get-together at home.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'For example, during the Spring Festival or when '
                                                      'relatives come over, we always make dumplings '
                                                      "together. It's never a restaurant thing for us.",
                                                'zh': ''}]},
                                  {'cue': 'How it is cooked/made',
                                   'qtype': '行为习惯',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'Family members make the filling, wrap the dumplings, '
                                                      'and then boil or steam them.',
                                                'zh': ''},
                                               {'k': '时间线+行为描述',
                                                'en': 'First, everyone sits around the table and wraps them, '
                                                      'then we cook them in a big pot, and after that we eat '
                                                      "them hot. People chat while they wrap, so it doesn't "
                                                      'feel long.',
                                                'zh': ''}]},
                                  {'cue': 'And explain why people eat it on that special occasion/event',
                                   'qtype': '观点',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'People eat them on that occasion because it fits the '
                                                      "family event, it's a food they always have at that "
                                                      'time, and it means something to the family.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': "So it's not just about the taste; it's about keeping "
                                                      'the tradition and being together.',
                                                'zh': ''}]}],
                         'spiritNum': 8,
                         'spiritSub': '8B',
                         'spiritNote': '8B，约 30 秒',
                         'spiritZhSteps': ['他们这样做，是因为这对他们有意义，也适合那个场合',
                                           '不是随便做的，人们有理由在意；背后往往有和他们生活或价值观相关的东西',
                                           '这么看就很自然，也不难理解；换作同样的处境，很多人也会有同感',
                                           '所以人们才会关心'],
                         'spiritEn': 'I think they do it because it means something to them, and it fits '
                                     "that situation or that occasion. It isn't just a random choice; people "
                                     'have a reason to care about it. There is usually something behind it '
                                     'that connects with their own lives or values. When you look at it that '
                                     "way, it feels natural that they would do this, and it isn't hard to "
                                     'understand. In the same position, I think many people would feel the '
                                     "same way. That's why people care about it.",
                         'gainEn': ''},
             '印象深刻的课程': {'num': 12,
                         'title': '印象深刻的课程',
                         'group': 'C\u3000学习日常',
                         'direction': '同一段学习生活里一门让我印象深的课：课上有练习和小组展示；跳过文件故障。科目不要写死。',
                         'studentTip': '示范设备写成「电脑或平板」，学生换成自己的设备；科目不要写死，换成留学生自己的课。',
                         'alsoUsed': '在团队中工作；教你新技能的人；重要决定；对结果开心的重要决定；长久目标/抱负',
                         'openingEn': "I'd like to talk about a course that impressed me a lot.",
                         'openingZh': '',
                         'cues': [{'cue': 'What the course was about',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'It was one of my courses this term, and the main '
                                                      'focus was on practical skills.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': "For example, we didn't just read about things; we "
                                                      'actually did them in class.',
                                                'zh': ''}]},
                                  {'cue': 'Where you took the course',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I took it at my school, in a normal classroom on '
                                                      'campus.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'The room had tables we could move around, so group '
                                                      'work was easy.',
                                                'zh': ''}]},
                                  {'cue': 'What you did during the course',
                                   'qtype': '行为习惯',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'During the course, we did in-class practice and a '
                                                      'group presentation.',
                                                'zh': ''},
                                               {'k': '时间线+行为描述',
                                                'en': 'First, the teacher explained something short, and '
                                                      'then we practised it right away with a partner. After '
                                                      'that, we worked in groups on a presentation and '
                                                      'showed it to the class.',
                                                'zh': ''}]},
                                  {'cue': 'And explain why it impressed you a lot',
                                   'qtype': '喜好',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'It impressed me a lot because I could actually '
                                                      'practise, and the group work made me stay with the '
                                                      'course, not just listen.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': 'I felt really involved in every class.',
                                                'zh': ''}]}],
                         'spiritNum': 1,
                         'spiritSub': '',
                         'spiritNote': '第 1 类／换词版，约 30 秒',
                         'spiritZhSteps': ['喜欢这里',
                                           '一到就放松，能暂时忘掉平时的压力，也不用赶',
                                           '离开时这感觉还在，已经想再来；忙的时候想起来也会心情变好',
                                           '所以这件事才让我印象深刻'],
                         'spiritEn': "I really like it. Whenever I'm there, I feel relaxed, and I can forget "
                                     "about my usual stress for a while. I don't have to rush, and my mind "
                                     'feels clearer than it does on a normal day. When I leave, I already '
                                     'want to go again, because that easy feeling stays with me for a bit. '
                                     'Even on a busy day, just thinking about it can put me in a better mood '
                                     "and make me smile. That's why it impressed me.",
                         'gainEn': 'After that, I felt I could handle this kind of thing a bit better. I '
                                   'became more careful, and I also learned to deal with it instead of just '
                                   "getting stuck. That's what I got from this experience."},
             '节约时间的方法/改变': {'num': 13,
                            'title': '节约时间的方法/改变',
                            'group': 'C\u3000学习日常',
                            'direction': '把笔记和待办放进电脑或平板里，后来知道要备份；刚开始不熟，会存错。第二小问的口说正文只用 I use / I keep / I '
                                         'check，不要把题干里的动词原样念进答案。',
                            'studentTip': '示范设备写成「电脑或平板」，学生换成自己的设备；科目不要写死，换成留学生自己的课。',
                            'alsoUsed': '节约时间的方法/改变；不会用的科技产品；遇到的科技问题',
                            'openingEn': "I'd like to talk about a way that helps me save time.",
                            'openingZh': '',
                            'cues': [{'cue': 'What it is',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'I keep my notes and to-do lists on a computer or '
                                                         'tablet, so I can find them quickly, and later I '
                                                         'also learned to keep a backup.',
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': 'I keep one folder for each course.',
                                                   'zh': ''}]},
                                     {'cue': 'How you implement it',
                                      'qtype': '行为习惯',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'I type notes in after class, I keep a simple to-do '
                                                         'list, and I check it before I start work.',
                                                   'zh': ''},
                                                  {'k': '时间线+行为描述',
                                                   'en': 'I add notes and copy a backup.',
                                                   'zh': ''}]},
                                     {'cue': 'How difficult it is',
                                      'qtype': '对比或选边',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'At first it was not easy, because I was not used '
                                                         'to it and I sometimes saved things in the wrong '
                                                         'place.',
                                                   'zh': ''},
                                                  {'k': '原因或特点',
                                                   'en': 'I had to learn how to name files properly and '
                                                         'where to put them.',
                                                   'zh': ''}]},
                                     {'cue': 'And explain how you feel about the way/change',
                                      'qtype': '喜好',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'Now it saves me time, though I had to get used to '
                                                         'it.',
                                                   'zh': ''},
                                                  {'k': '原因',
                                                   'en': "I can find things faster now, and I don't have to "
                                                         'search through paper notes. That makes my day feel '
                                                         'less rushed.',
                                                   'zh': ''}]}],
                            'spiritNum': 3,
                            'spiritSub': '',
                            'spiritNote': '第 3 类，约 30 秒',
                            'spiritZhSteps': ['对结果满意，觉得值得',
                                              '以前挺担心，不确定能不能成；有时甚至想过要不要放弃',
                                              '现在踏实了，不后悔花的时间；看到现在的样子，终于能放松下来享受结果',
                                              '回看也觉得这件事做对了'],
                            'spiritEn': "I'm happy with the result. It felt worth it. I used to worry about "
                                        "it a lot, and I wasn't sure it would work out. There were times "
                                        'when I wondered if I should just give up. Now I feel more settled, '
                                        "and I don't regret the time I spent on it. Looking at where things "
                                        'are today, I can finally relax and enjoy the outcome. When I look '
                                        "back, I can see it was the right thing to do. That's how I feel "
                                        'about it.',
                            'gainEn': 'After that, I felt I could handle this kind of thing a bit better. I '
                                      'became more careful, and I also learned to deal with it instead of '
                                      "just getting stuck. That's what I got from this experience."},
             '不会用的科技产品': {'num': 14,
                          'title': '不会用的科技产品',
                          'group': 'C\u3000学习日常',
                          'direction': '同一台电脑或平板：以前只用手机，后来几周后会做幻灯片。',
                          'studentTip': '示范设备写成「电脑或平板」，学生换成自己的设备；科目不要写死，换成留学生自己的课。',
                          'alsoUsed': '节约时间的方法/改变；不会用的科技产品；遇到的科技问题',
                          'openingEn': "I'd like to talk about a piece of technology I didn't know how to "
                                       'use at first.',
                          'openingZh': '',
                          'cues': [{'cue': 'What it was',
                                    'qtype': '事实陈述',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': 'It was a computer or tablet I needed for coursework.',
                                                 'zh': ''},
                                                {'k': '来源或举例',
                                                 'en': 'I needed it for a course, and before that I only had '
                                                       'a phone.',
                                                 'zh': ''}]},
                                   {'cue': 'Why you didn’t know how to use it',
                                    'qtype': '观点',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': "I didn't know how to use it because I had only used "
                                                       'a phone before.',
                                                 'zh': ''},
                                                {'k': '原因',
                                                 'en': 'On my phone I could chat, watch videos and open '
                                                       "simple files, but I couldn't make slides or keep "
                                                       'folders in order.',
                                                 'zh': ''}]},
                                   {'cue': 'Whether you learned to use it at last',
                                    'qtype': '对比或选边',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': 'Yes, I learned to use it at last.',
                                                 'zh': ''},
                                                {'k': '原因或特点',
                                                 'en': 'I learned step by step, and after a few weeks I '
                                                       'could make slides.',
                                                 'zh': ''}]},
                                   {'cue': 'And explain how you felt about it',
                                    'qtype': '喜好',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': 'At the time I felt stuck and a bit helpless.',
                                                 'zh': ''},
                                                {'k': '原因',
                                                 'en': 'Later I felt better when I could finish a simple '
                                                       'slide.',
                                                 'zh': ''}]}],
                          'spiritNum': 4,
                          'spiritSub': '',
                          'spiritNote': '第 4 类，约 30 秒',
                          'spiritZhSteps': ['当时又着急又无奈',
                                            '觉得自己该能处理好，可就是做不到，反而更急；越试越紧张',
                                            '不知道还要卡多久，只想快点结束；那时很难专心做别的事',
                                            '后来好一点，但还记得当时有多卡住'],
                          'spiritEn': 'At the time I felt quite frustrated, and a bit helpless. I kept '
                                      "thinking I should be able to handle it, but I just couldn't, and that "
                                      'made me more anxious. The more I tried, the more nervous I became. I '
                                      "didn't know how long it would take, so I just wanted the situation to "
                                      'be over. It was hard to focus on anything else at that point. Later I '
                                      "felt a bit better, but I still remember how stuck I was. That's how I "
                                      'felt about it.',
                          'gainEn': 'After that, I felt I could handle this kind of thing a bit better. I '
                                    'became more careful, and I also learned to deal with it instead of just '
                                    "getting stuck. That's what I got from this experience."},
             '遇到的科技问题': {'num': 15,
                         'title': '遇到的科技问题',
                         'group': 'C\u3000学习日常',
                         'direction': '同一设备上的一次文件问题：重启后还是不行，后来用了小组文件夹里的备份。尾问先把解决过程说完。',
                         'studentTip': '示范设备写成「电脑或平板」，学生换成自己的设备；科目不要写死，换成留学生自己的课。',
                         'alsoUsed': '节约时间的方法/改变；不会用的科技产品；遇到的科技问题',
                         'openingEn': "I'd like to talk about a time I had a problem with technology.",
                         'openingZh': '',
                         'cues': [{'cue': 'What the problem was',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'The problem was that a coursework file on my computer '
                                                      'or tablet would not open properly.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'It seemed broken when I needed it for a group '
                                                      'presentation.',
                                                'zh': ''}]},
                                  {'cue': 'When and where you faced it',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I faced it one afternoon at home, before the group '
                                                      'work was due.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'I was working on my part of the presentation and '
                                                      'needed that file to check my notes.',
                                                'zh': ''}]},
                                  {'cue': 'How challenging it was',
                                   'qtype': '对比或选边',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'It was quite hard at that moment.',
                                                'zh': ''},
                                               {'k': '原因或特点',
                                                'en': 'Restarting did not help, and time was tight because '
                                                      'the group work was due soon.',
                                                'zh': ''}]},
                                  {'cue': 'And explain how you solved it',
                                   'qtype': '行为习惯',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I restarted first, but it still did not work.',
                                                'zh': ''},
                                               {'k': '时间线+行为描述',
                                                'en': 'So I asked a group member, used the backup in the '
                                                      'group folder, then could go on.',
                                                'zh': ''}]}],
                         'spiritNum': 4,
                         'spiritSub': '',
                         'spiritNote': '第 4 类，约 30 秒。先把解决过程说完；本段接在「怎么解决」之后，不能用来替换解决过程',
                         'spiritZhSteps': ['当时又着急又无奈',
                                           '觉得自己该能处理好，可就是做不到，反而更急；越试越紧张',
                                           '不知道还要卡多久，只想快点结束；那时很难专心做别的事',
                                           '后来好一点，但还记得当时有多卡住'],
                         'spiritEn': 'At the time I felt quite frustrated, and a bit helpless. I kept '
                                     "thinking I should be able to handle it, but I just couldn't, and that "
                                     'made me more anxious. The more I tried, the more nervous I became. I '
                                     "didn't know how long it would take, so I just wanted the situation to "
                                     'be over. It was hard to focus on anything else at that point. Later I '
                                     "felt a bit better, but I still remember how stuck I was. That's how I "
                                     'felt about it.',
                         'gainEn': 'After that, I felt I could handle this kind of thing a bit better. I '
                                   'became more careful, and I also learned to deal with it instead of just '
                                   "getting stuck. That's what I got from this experience."},
             '在团队中工作': {'num': 16,
                        'title': '在团队中工作',
                        'group': 'C\u3000学习日常',
                        'direction': '同一门课的小组作业：选题不统一、有人交得晚；不要用文件打不开顶替小组问题。',
                        'studentTip': '示范设备写成「电脑或平板」，学生换成自己的设备；科目不要写死，换成留学生自己的课。',
                        'alsoUsed': '印象深刻的课程；教你新技能的人',
                        'openingEn': "I'd like to talk about a time I worked in a group.",
                        'openingZh': '',
                        'cues': [{'cue': 'What you did',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'We had to do a group presentation for one of my '
                                                     'courses.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': 'We met after class to put the slides together.',
                                               'zh': ''}]},
                                 {'cue': 'Who you worked with',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'I worked with a few classmates from that course.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': "We didn't know each other very well at first. So we "
                                                     'just split the work.',
                                               'zh': ''}]},
                                 {'cue': 'What problems you faced',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': "We didn't agree on the topic at first, and someone "
                                                     'handed in their part late.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': "We didn't agree at first, then one person sent slides "
                                                     'late.',
                                               'zh': ''}]},
                                 {'cue': 'And explain why you worked in the group',
                                  'qtype': '观点',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'I worked in the group because it was part of the '
                                                     'course, and we needed different people to finish '
                                                     'different parts.',
                                               'zh': ''},
                                              {'k': '原因',
                                               'en': "Working alone wouldn't have met the task, because the "
                                                     'teacher wanted us to show we could work as a team.',
                                               'zh': ''}]}],
                        'spiritNum': 8,
                        'spiritSub': '8A',
                        'spiritNote': '8A／换词版，约 30 秒',
                        'spiritZhSteps': ['我选这个，是因为它真的适合，也真的有用，不是只图一时好看',
                                          '长期也重要，不会很快被忘掉；几个月甚至几年后价值还在',
                                          '跟别的比，还是这个更说得通；别的选择也有优点，但都没有这个合适',
                                          '所以我才会在这个小组里做'],
                        'spiritEn': 'I would go with this because it actually fits the situation, and it '
                                    'would be useful, not just something that looks good at first. I also '
                                    "think it matters in the long run, so it wouldn't be forgotten after a "
                                    'short time. The value should still be there months or even years later. '
                                    'When I compare it with other options, this one still makes more sense '
                                    'to me. Other choices have good points, but none of them feels as right '
                                    "as this one. That's why I worked in the group.",
                        'gainEn': 'After that, I felt I could handle this kind of thing a bit better. I '
                                  'became more careful, and I also learned to deal with it instead of just '
                                  "getting stuck. That's what I got from this experience."},
             '重要决定': {'num': 17,
                      'title': '重要决定',
                      'group': 'C\u3000学习日常',
                      'direction': '同一方向的重要决定：把这门课学好，不想学习只停在考试上；犹豫过，和父母、老师谈过。',
                      'studentTip': '示范设备写成「电脑或平板」，学生换成自己的设备；科目不要写死，换成留学生自己的课。决定和长久目标同一方向（更感兴趣、也更实际）。',
                      'alsoUsed': '重要决定；对结果开心的重要决定；长久目标/抱负',
                      'openingEn': "I'd like to talk about an important decision I made.",
                      'openingZh': '',
                      'cues': [{'cue': 'What the decision was',
                                'qtype': '事实陈述',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I decided to take this course seriously and really learn '
                                                   'it, not only study for the exam.',
                                             'zh': ''},
                                            {'k': '来源或举例',
                                             'en': 'The subject seemed more useful that way, and also more '
                                                   'practical for later.',
                                             'zh': ''}]},
                               {'cue': 'How you made your decision',
                                'qtype': '行为习惯',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I hesitated at first, and I talked with my parents and a '
                                                   'teacher before I decided.',
                                             'zh': ''},
                                            {'k': '时间线+行为描述',
                                             'en': 'I asked them what they thought, then I made my choice.',
                                             'zh': ''}]},
                               {'cue': 'What the results of the decision were',
                                'qtype': '事实陈述',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I started to spend more regular time on the course, and '
                                                   'I was clearer about what to do.',
                                             'zh': ''},
                                            {'k': '来源或举例',
                                             'en': "It wasn't suddenly perfect, but I did a little each day "
                                                   'instead of cramming.',
                                             'zh': ''}]},
                               {'cue': 'And explain why it was important',
                                'qtype': '观点',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'It was important because it changed how I used my study '
                                                   'time, and it is also linked to my longer goal.',
                                             'zh': ''},
                                            {'k': '原因',
                                             'en': 'Before, I studied only for tests, but now I plan my time '
                                                   'around learning.',
                                             'zh': ''}]}],
                      'spiritNum': 8,
                      'spiritSub': '8A',
                      'spiritNote': '8A／换词版，约 30 秒',
                      'spiritZhSteps': ['我选这个，是因为它真的适合，也真的有用，不是只图一时好看',
                                        '长期也重要，不会很快被忘掉；几个月甚至几年后价值还在',
                                        '跟别的比，还是这个更说得通；别的选择也有优点，但都没有这个合适',
                                        '所以这件事才重要'],
                      'spiritEn': 'I would go with this because it actually fits the situation, and it would '
                                  'be useful, not just something that looks good at first. I also think it '
                                  "matters in the long run, so it wouldn't be forgotten after a short time. "
                                  'The value should still be there months or even years later. When I '
                                  'compare it with other options, this one still makes more sense to me. '
                                  'Other choices have good points, but none of them feels as right as this '
                                  "one. That's why it was important.",
                      'gainEn': 'After that, I felt I could handle this kind of thing a bit better. I became '
                                'more careful, and I also learned to deal with it instead of just getting '
                                "stuck. That's what I got from this experience."},
             '对结果开心的重要决定': {'num': 18,
                            'title': '对结果开心的重要决定',
                            'group': 'C\u3000学习日常',
                            'direction': '同一决定：把课学好，不只为了考试；做过选择时并不容易，后来对结果是开心的。',
                            'studentTip': '示范设备写成「电脑或平板」，学生换成自己的设备；科目不要写死，换成留学生自己的课。与「重要决定」「长久目标」同一方向，但按本题小问分步说。',
                            'alsoUsed': '重要决定；对结果开心的重要决定；长久目标/抱负',
                            'openingEn': "I'd like to talk about an important decision I was happy with.",
                            'openingZh': '',
                            'cues': [{'cue': 'What the decision was',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'The decision was to take my course seriously, not '
                                                         'just study for exams.',
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': 'So I started to focus on understanding the ideas, '
                                                         'not only on passing. That meant more time on the '
                                                         'parts I found hard.',
                                                   'zh': ''}]},
                                     {'cue': 'Why you made the decision',
                                      'qtype': '观点',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'I made it because I wanted to be more interested '
                                                         'in what I was learning and also more practical.',
                                                   'zh': ''},
                                                  {'k': '原因',
                                                   'en': "I didn't want my learning to stop at the exam, so "
                                                         'I went deeper.',
                                                   'zh': ''}]},
                                     {'cue': 'How easy it was for you to make the decision',
                                      'qtype': '对比或选边',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'It was not very easy for me to make the decision.',
                                                   'zh': ''},
                                                  {'k': '原因或特点',
                                                   'en': 'I hesitated for a while and talked with my parents '
                                                         'and a teacher. They helped me see it was worth it.',
                                                   'zh': ''}]},
                                     {'cue': 'And explain why you were happy with the result',
                                      'qtype': '喜好',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'I was happy with the result because I could see I '
                                                         "was learning in a more useful way, and I didn't "
                                                         'regret the time.',
                                                   'zh': ''},
                                                  {'k': '原因',
                                                   'en': 'I felt proud that I kept going even when it was '
                                                         'hard.',
                                                   'zh': ''}]}],
                            'spiritNum': 3,
                            'spiritSub': '',
                            'spiritNote': '第 3 类，约 30 秒',
                            'spiritZhSteps': ['对结果满意，觉得值得',
                                              '以前挺担心，不确定能不能成；有时甚至想过要不要放弃',
                                              '现在踏实了，不后悔花的时间；看到现在的样子，终于能放松下来享受结果',
                                              '回看也觉得这件事做对了'],
                            'spiritEn': "I'm happy with the result. It felt worth it. I used to worry about "
                                        "it a lot, and I wasn't sure it would work out. There were times "
                                        'when I wondered if I should just give up. Now I feel more settled, '
                                        "and I don't regret the time I spent on it. Looking at where things "
                                        'are today, I can finally relax and enjoy the outcome. When I look '
                                        "back, I can see it was the right thing to do. That's how I feel "
                                        'about it.',
                            'gainEn': 'After that, I felt I could handle this kind of thing a bit better. I '
                                      'became more careful, and I also learned to deal with it instead of '
                                      "just getting stuck. That's what I got from this experience."},
             '长久目标/抱负': {'num': 19,
                         'title': '长久目标/抱负',
                         'group': 'C\u3000学习日常',
                         'direction': '同一方向的长久目标：把课学好，不想学习只停在考试上。有这个目标多久只一句。',
                         'studentTip': '示范设备写成「电脑或平板」，学生换成自己的设备；科目不要写死，换成留学生自己的课。与两道决定题同一方向。',
                         'alsoUsed': '重要决定；对结果开心的重要决定；长久目标/抱负',
                         'openingEn': "I'd like to talk about a long-term goal I have.",
                         'openingZh': '',
                         'cues': [{'cue': 'How long you have had this goal/ambition',
                                   'qtype': '事实陈述／频次',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': "I've had this goal for about a year, since I started "
                                                      'this stage of study.',
                                                'zh': ''}]},
                                  {'cue': 'What it is',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'The goal is to really learn my course well and not '
                                                      'let my learning stop at exams.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': "For me, it's more interesting and also more "
                                                      'practical. I want to use what I learn, not just '
                                                      'memorize it.',
                                                'zh': ''}]},
                                  {'cue': 'How you will achieve it',
                                   'qtype': '行为习惯',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I keep regular notes, I review after class, and I ask '
                                                      "the teacher when I'm stuck.",
                                                'zh': ''},
                                               {'k': '时间线+行为描述',
                                                'en': 'After each class, I spend ten minutes going over my '
                                                      'notes. Then, if something is unclear, I ask the '
                                                      'teacher the next day.',
                                                'zh': ''}]},
                                  {'cue': 'And explain why you set it',
                                   'qtype': '观点',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I set it because it fits what I want to do now, and '
                                                      'it will still matter later, not just for one test.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': 'So I keep working on it because I know it will help '
                                                      'me in the future.',
                                                'zh': ''}]}],
                         'spiritNum': 8,
                         'spiritSub': '8A',
                         'spiritNote': '8A／换词版，约 30 秒',
                         'spiritZhSteps': ['我选这个，是因为它真的适合，也真的有用，不是只图一时好看',
                                           '长期也重要，不会很快被忘掉；几个月甚至几年后价值还在',
                                           '跟别的比，还是这个更说得通；别的选择也有优点，但都没有这个合适',
                                           '所以我才定了这个目标'],
                         'spiritEn': 'I would go with this because it actually fits the situation, and it '
                                     'would be useful, not just something that looks good at first. I also '
                                     "think it matters in the long run, so it wouldn't be forgotten after a "
                                     'short time. The value should still be there months or even years '
                                     'later. When I compare it with other options, this one still makes more '
                                     'sense to me. Other choices have good points, but none of them feels as '
                                     "right as this one. That's why I set this goal.",
                         'gainEn': 'After that, I felt I could handle this kind of thing a bit better. I '
                                   'became more careful, and I also learned to deal with it instead of just '
                                   "getting stuck. That's what I got from this experience."},
             '教你新技能的人': {'num': 20,
                         'title': '教你新技能的人',
                         'group': 'C\u3000学习日常',
                         'direction': '教新技能的人默认是这门课上的老师：先示范步骤，我们再练习。只有学生最想讲教自己骑车的那个人，才改挂发小组。',
                         'studentTip': '示范用组 C 这位课上的老师，学生可换成自己真正教过自己新技能的人。不要写死老师姓名。',
                         'alsoUsed': '印象深刻的课程；在团队中工作',
                         'openingEn': "I'd like to talk about a person who taught me a new skill.",
                         'openingZh': '',
                         'cues': [{'cue': 'Who this person was',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'The person was one of my teachers this term.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'She teaches one of my courses, and I see her twice a '
                                                      'week.',
                                                'zh': ''}]},
                                  {'cue': 'What the skill was',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'The skill was how to make a clear slide for a short '
                                                      'presentation.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'We had to prepare a slide for a group talk, so she '
                                                      'showed us a simple layout.',
                                                'zh': ''}]},
                                  {'cue': 'How you learned it',
                                   'qtype': '行为习惯',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'She showed the steps first, then we practised in '
                                                      'class, and I tried it again after class.',
                                                'zh': ''},
                                               {'k': '时间线+行为描述',
                                                'en': 'First she demonstrated on the screen, then we made '
                                                      'one slide, and after that I made another one at home.',
                                                'zh': ''}]},
                                  {'cue': 'And explain how you felt about this person',
                                   'qtype': '喜好',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I felt a lot of respect for her because she was '
                                                      'patient and explained things clearly.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': "I'm thankful she went step by step, and I still use "
                                                      'that layout now.',
                                                'zh': ''}]}],
                         'spiritNum': 2,
                         'spiritSub': '',
                         'spiritNote': '第 2 类，约 30 秒',
                         'spiritZhSteps': ['佩服他，也感激他对我的帮助',
                                           '觉得能认识他很幸运，不只是某一刻，而是他待人的方式；遇到难处时他也总是耐心、和善',
                                           '现在还记得从他那儿学到的，仍然看得上他；有时我也会试着学他那样做',
                                           '这就是我对他的感觉'],
                         'spiritEn': "I really admire him/her, and I'm grateful for what he/she did for me. "
                                     'When I think about this person, I feel I was lucky to meet him/her, '
                                     'not just because of one moment, but because of the way he/she treats '
                                     'people. He/she is always patient and kind, even when things get '
                                     'difficult. I still look up to him/her, and I often remember the things '
                                     'I learned from this person. Sometimes I try to follow that example in '
                                     "my own life. That's how I feel about him/her.",
                         'gainEn': 'After that, I felt I could handle this kind of thing a bit better. I '
                                   'became more careful, and I also learned to deal with it instead of just '
                                   "getting stuck. That's what I got from this experience."},
             '喜欢的公共建筑': {'num': 21,
                         'title': '喜欢的公共建筑',
                         'group': 'D\u3000居住与日常',
                         'direction': '现在住的城市市中心的公共图书馆：周末去学习或借书。不要和拥挤/嘈杂、高楼、无聊地方写成同一个地点。',
                         'studentTip': '城市名留给学生，不要全班背同一座死城市。示范，学生换成自己的事实。学生换成自己真正喜欢去的公共建筑。',
                         'alsoUsed': '本题与「拥挤地方」「嘈杂地」「高建筑」「无聊地方」不要写成同一地点。',
                         'openingEn': "I'd like to talk about a public building I enjoy visiting.",
                         'openingZh': '',
                         'cues': [{'cue': 'Where it is',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': "It's a public library in the city centre of the city "
                                                      'I live in now.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': "It's easy to get to because several buses stop right "
                                                      "outside, and it's near the main shopping street.",
                                                'zh': ''}]},
                                  {'cue': 'How you knew it',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'A classmate told me about it when I said I needed a '
                                                      'quiet place to study.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'She goes there most weekends, so she gave me the '
                                                      'address and said I should try it.',
                                                'zh': ''}]},
                                  {'cue': 'What it looks like',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': "It's a large, bright building with a big reading area "
                                                      'and shelves of books.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': "The windows are huge, so there's a lot of natural "
                                                      'light, and there are long tables where people can sit '
                                                      'and work.',
                                                'zh': ''}]},
                                  {'cue': 'And explain why you enjoy visiting it',
                                   'qtype': '喜好',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I enjoy visiting because I go at weekends to study or '
                                                      "borrow books, and it's quieter than my room.",
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': "At home there's always noise from the street or my "
                                                      'neighbours, but in the library everyone is quiet, so '
                                                      'I can focus for hours.',
                                                'zh': ''}]}],
                         'spiritNum': 1,
                         'spiritSub': '',
                         'spiritNote': '第 1 类，约 30 秒',
                         'spiritZhSteps': ['喜欢这里（这座市中心公共图书馆）',
                                           '一到就放松，能暂时忘掉平时的压力，也不用赶',
                                           '离开时这感觉还在，已经想再来；忙的时候想起来也会心情变好',
                                           '所以我喜欢，还想再去'],
                         'spiritEn': "I really like it. Whenever I'm there, I feel relaxed, and I can forget "
                                     "about my usual stress for a while. I don't have to rush, and my mind "
                                     'feels clearer than it does on a normal day. When I leave, I already '
                                     'want to go again, because that easy feeling stays with me for a bit. '
                                     'Even on a busy day, just thinking about it can put me in a better mood '
                                     "and make me smile. That's why I enjoy it, and that's why I'd like to "
                                     'go back.',
                         'gainEn': ''},
             '拥挤地方': {'num': 22,
                      'title': '拥挤地方',
                      'group': 'D\u3000居住与日常',
                      'direction': '同一个热闹商圈或地铁站附近：人多、走得慢。不要写成图书馆。本题有 5 个小问，写满。',
                      'studentTip': '城市名留给学生，不要全班背同一座死城市。示范，学生换成自己的事实。学生换成自己真正去过的热闹商圈或车站附近。',
                      'alsoUsed': '嘈杂地（同一热闹商圈或地铁站附近）',
                      'openingEn': "I'd like to talk about a crowded place I have been to.",
                      'openingZh': '',
                      'cues': [{'cue': 'Where it was',
                                'qtype': '事实陈述',
                                'p1Steps': [{'k': '正面回答',
                                             'en': "It's a busy shopping area near a metro station in the "
                                                   'city I live in now.',
                                             'zh': ''},
                                            {'k': '来源或举例',
                                             'en': 'There are lots of shops, food stalls, and exits all '
                                                   'close together. I pass through it when I change trains.',
                                             'zh': ''}]},
                               {'cue': 'When you went there',
                                'qtype': '事实陈述',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I went there one weekend when I needed to go through '
                                                   'that area.',
                                             'zh': ''},
                                            {'k': '来源或举例',
                                             'en': 'I usually avoid it on weekends, but that day I had to '
                                                   'pick up a few things. It was already packed by midday.',
                                             'zh': ''}]},
                               {'cue': 'Who you went there with',
                                'qtype': '事实陈述',
                                'p1Steps': [{'k': '正面回答', 'en': 'I was on my own that time.', 'zh': ''},
                                            {'k': '来源或举例',
                                             'en': 'A classmate almost came with me, but she had to finish '
                                                   'some work. So I went by myself.',
                                             'zh': ''}]},
                               {'cue': 'What you did there',
                                'qtype': '行为习惯',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I walked through the main street and bought a small '
                                                   'snack on the way.',
                                             'zh': ''},
                                            {'k': '时间线+行为描述',
                                             'en': 'Then I moved toward the station and changed trains. I '
                                                   'had to go slowly because people were everywhere.',
                                             'zh': ''}]},
                               {'cue': 'And how you felt about it',
                                'qtype': '喜好',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I felt stuck and a bit tired, and I just wanted to get '
                                                   'out.',
                                             'zh': ''},
                                            {'k': '原因',
                                             'en': "The crowd moved so slowly that I couldn't walk at my own "
                                                   'pace. I kept checking the time and looking for the '
                                                   'quickest exit.',
                                             'zh': ''}]}],
                      'spiritNum': 4,
                      'spiritSub': '',
                      'spiritNote': '第 4 类，约 30 秒',
                      'spiritZhSteps': ['当时又着急又无奈',
                                        '觉得自己该能处理好，可就是做不到，反而更急；越试越紧张',
                                        '不知道还要卡多久，只想快点结束；那时很难专心做别的事',
                                        '后来好一点，但还记得当时有多卡住'],
                      'spiritEn': 'At the time I felt quite frustrated, and a bit helpless. I kept thinking '
                                  "I should be able to handle it, but I just couldn't, and that made me more "
                                  "anxious. The more I tried, the more nervous I became. I didn't know how "
                                  'long it would take, so I just wanted the situation to be over. It was '
                                  'hard to focus on anything else at that point. Later I felt a bit better, '
                                  "but I still remember how stuck I was. That's how I felt about it.",
                      'gainEn': ''},
             '嘈杂地': {'num': 23,
                     'title': '嘈杂地',
                     'group': 'D\u3000居住与日常',
                     'direction': '与拥挤地方同一热闹商圈或地铁站附近。尾问是为什么觉得吵，不要收成不舒服。',
                     'studentTip': '城市名留给学生，不要全班背同一座死城市。示范，学生换成自己的事实。',
                     'alsoUsed': '拥挤地方（同一地点）',
                     'openingEn': "I'd like to talk about a noisy place.",
                     'openingZh': '',
                     'cues': [{'cue': 'Where it is',
                               'qtype': '事实陈述',
                               'p1Steps': [{'k': '正面回答',
                                            'en': "It's the same busy shopping area near a station in the "
                                                  'city I live in now.',
                                            'zh': ''},
                                           {'k': '来源或举例',
                                            'en': 'There are shops, food places, and a lot of foot traffic '
                                                  'all in one spot. The station entrance is right next to '
                                                  'the main street.',
                                            'zh': ''}]},
                              {'cue': 'When you went there',
                               'qtype': '事实陈述',
                               'p1Steps': [{'k': '正面回答',
                                            'en': 'I go there when I need to shop or change trains, usually '
                                                  'on weekends or after class.',
                                            'zh': ''},
                                           {'k': '来源或举例',
                                            'en': "I don't go there just to hang out. It's more of a place I "
                                                  'pass through to get things done.',
                                            'zh': ''}]},
                              {'cue': 'What you did there',
                               'qtype': '行为习惯',
                               'p1Steps': [{'k': '正面回答',
                                            'en': 'I walk through the area, and sometimes I wait or buy '
                                                  'something small.',
                                            'zh': ''},
                                           {'k': '时间线+行为描述',
                                            'en': 'First I check what I need, then I move toward the '
                                                  'station. After that I find a quieter spot to wait if I '
                                                  'can.',
                                            'zh': ''}]},
                              {'cue': 'And explain why you feel it’s a noisy place',
                               'qtype': '观点',
                               'p1Steps': [{'k': '正面回答',
                                            'en': "I feel it's noisy because people are talking, and there's "
                                                  'traffic and station broadcasts almost all the time.',
                                            'zh': ''},
                                           {'k': '原因',
                                            'en': "It's not just a short burst of sound; it goes on and on. "
                                                  "So it's really hard to ignore, even if you're just "
                                                  'passing through.',
                                            'zh': ''}]}],
                     'spiritNum': 7,
                     'spiritSub': '',
                     'spiritNote': '第 7 类／换词版，约 30 秒',
                     'spiritZhSteps': ['我觉得吵，是因为声音几乎一直有，不是一下子',
                                       '人声车声都在，想专心做别的也难忽略；有时得提高嗓门才能和人说话',
                                       '声音停不下来，这个地方静不下来，过一会儿最先注意到的就是吵；待久了会有点累',
                                       '所以我觉得这里吵'],
                     'spiritEn': "I think it's noisy because the sound is almost always there, not just for "
                                 "a moment. You can hear people and traffic, and it's hard to ignore, even "
                                 'if you try to focus on something else. Sometimes I have to raise my voice '
                                 "to talk to someone. The noise doesn't really stop, so the place never "
                                 'feels quiet. After a while, that is the first thing you notice. Staying '
                                 "too long can make me feel tired. That's why I feel it's a noisy place.",
                     'gainEn': ''},
             '浪费时间的活动': {'num': 24,
                         'title': '浪费时间的活动',
                         'group': 'D\u3000居住与日常',
                         'direction': '累了还会刷一会儿短视频。不要和「有趣视频」写成同一条；这是浪费时间，不是推荐某条有趣内容。',
                         'studentTip': '示范，学生换成自己确实会浪费一点时间做的事，不要编成学习方法。',
                         'alsoUsed': '本题单独用（不要和有趣视频混成同一题）',
                         'openingEn': "I'd like to talk about an activity I think is a waste of time.",
                         'openingZh': '',
                         'cues': [{'cue': 'What it is',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': "It's scrolling short videos on my phone when I'm "
                                                      'already tired.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': "I don't plan it, it just happens. I open the app and "
                                                      'keep going without thinking.',
                                                'zh': ''}]},
                                  {'cue': 'When you usually do it',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'Usually in the evening, or when I take a break and '
                                                      'then stay longer than I planned.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'For example, I sit down for five minutes after '
                                                      "dinner, and suddenly it's much later. It often "
                                                      'happens on the sofa or in bed.',
                                                'zh': ''}]},
                                  {'cue': 'Why you do it',
                                   'qtype': '观点',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': "Because it's easy to open, and I tell myself I'll "
                                                      'only watch for a few minutes.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': "The app is right there on my phone, so I don't need "
                                                      'to decide anything. And I believe the few minutes '
                                                      'thing every time.',
                                                'zh': ''}]},
                                  {'cue': 'And explain why you think it is a waste of time',
                                   'qtype': '观点',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': "I'm not really learning or relaxing well, and time "
                                                      "goes by, and I often feel it wasn't worth it.",
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': "So I stop and think, why did I do that? It's just a "
                                                      'waste of time.',
                                                'zh': ''}]}],
                         'spiritNum': 5,
                         'spiritSub': '',
                         'spiritNote': '第 5 类，约 30 秒',
                         'spiritZhSteps': ['觉得无聊，不想再来一次',
                                           '老看时间，感觉没完没了，其实时间并没有那么长；没什么能吸引我，注意力老是跑掉',
                                           '满脑子想做别的，只想快点结束；更想待在能真正享受的地方',
                                           '事后也觉得不值，所以不喜欢'],
                         'spiritEn': "I'm often bored, and I wouldn't really want to do this again. I keep "
                                     "looking at the time, and it feels like it's going on forever, even "
                                     "when it isn't actually that long. Nothing really holds my attention, "
                                     "so my mind keeps wandering. I start thinking about other things I'd "
                                     "rather do, and I just want it to be over. I'd much rather be somewhere "
                                     "I can actually enjoy myself. Afterwards I usually feel it wasn't worth "
                                     "my time. That's why I don't really like it.",
                         'gainEn': ''},
             '喜欢或不喜欢的高建筑': {'num': 25,
                            'title': '喜欢或不喜欢的高建筑',
                            'group': 'D\u3000居住与日常',
                            'direction': '默认不太喜欢一栋高办公楼：样子呆板，在下面走会觉得压得慌。学生也可改成喜欢并改挂第 1 类。',
                            'studentTip': '城市名留给学生，不要全班背同一座死城市。示范，学生换成自己的事实。默认按「不太喜欢」来示范。若学生真正喜欢某栋高楼，可改成喜欢并改挂第 '
                                          '1 类，不要两套一起背。',
                            'alsoUsed': '本题单独用（不要和图书馆、热闹商圈写成同一栋楼）',
                            'openingEn': "I'd like to talk about a tall building I don't really like.",
                            'openingZh': '',
                            'cues': [{'cue': 'What it is used for',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': "It's a tall office building, so it's used for "
                                                         'offices and companies.',
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': "It's not a library and not a shopping mall. People "
                                                         "go there for work, not for fun, so it's busy on "
                                                         'weekdays and quiet at the weekend.',
                                                   'zh': ''}]},
                                     {'cue': 'Where it is',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': "It's in a business area of the city I live in now.",
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': 'That area has a lot of offices and not many homes. '
                                                         'I pass it when I go to that part of town, and '
                                                         "there's always traffic around it.",
                                                   'zh': ''}]},
                                     {'cue': 'What it looks like',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': "It's very tall, with glass walls, and it looks a "
                                                         'bit plain and cold from the street.',
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': "The glass just reflects the sky, so there's not "
                                                         "much to look at. From below, it's just a big grey "
                                                         'shape, and it looks the same on every side.',
                                                   'zh': ''}]},
                                     {'cue': 'And explain why you like/dislike it',
                                      'qtype': '喜好',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': "I don't really like standing under it because it "
                                                         'feels heavy and not friendly.',
                                                   'zh': ''},
                                                  {'k': '原因',
                                                   'en': "I wouldn't go there unless I had to. It just makes "
                                                         'me feel a bit small and uncomfortable.',
                                                   'zh': ''}]}],
                            'spiritNum': 5,
                            'spiritSub': '',
                            'spiritNote': '第 5 类，约 30 秒',
                            'spiritZhSteps': ['觉得无聊，不想再来一次',
                                              '老看时间，感觉没完没了，其实时间并没有那么长；没什么能吸引我，注意力老是跑掉',
                                              '满脑子想做别的，只想快点结束；更想待在能真正享受的地方',
                                              '事后也觉得不值，所以不喜欢'],
                            'spiritEn': "I'm often bored, and I wouldn't really want to do this again. I "
                                        "keep looking at the time, and it feels like it's going on forever, "
                                        "even when it isn't actually that long. Nothing really holds my "
                                        'attention, so my mind keeps wandering. I start thinking about other '
                                        "things I'd rather do, and I just want it to be over. I'd much "
                                        'rather be somewhere I can actually enjoy myself. Afterwards I '
                                        "usually feel it wasn't worth my time. That's why I don't really "
                                        'like it.',
                            'gainEn': ''},
             '不喜欢的短途旅行': {'num': 26,
                          'title': '不喜欢的短途旅行',
                          'group': 'D\u3000居住与日常',
                          'direction': '定期坐火车约 1.5–2 '
                                       '小时去附近小城看爷爷奶奶，多在周六早上走；因为家人希望去看，不是为玩。火车挤、慢、无聊。这是出城短途，不是日常通勤。',
                          'studentTip': '学生换成自己真正定期要走、但不怎么喜欢的短途（看家人或其他真实理由）。不要写成通勤。城市名留给学生。',
                          'alsoUsed': '早起经历（复用这次周六早起赶火车，但不要把早起写进长辈组或出行组的默认故事）',
                          'openingEn': "I'd like to talk about a short trip I often take but do not like.",
                          'openingZh': '',
                          'cues': [{'cue': 'Where you go',
                                    'qtype': '事实陈述',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': 'I go to a nearby town to visit my grandparents.',
                                                 'zh': ''},
                                                {'k': '来源或举例',
                                                 'en': "It's about one and a half to two hours by train, so "
                                                       "it's a trip out of the city, not my daily commute.",
                                                 'zh': ''}]},
                                   {'cue': 'When you go there',
                                    'qtype': '事实陈述',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': 'I usually go on weekends, mostly on Saturday '
                                                       'mornings, and I leave around seven or eight.',
                                                 'zh': ''},
                                                {'k': '来源或举例',
                                                 'en': 'I leave early so I can get there before lunch. If my '
                                                       'family asks me to come more often, I may go twice a '
                                                       'month.',
                                                 'zh': ''}]},
                                   {'cue': 'Why you go there',
                                    'qtype': '观点',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': 'I go because my family wants me to visit my '
                                                       'grandparents.',
                                                 'zh': ''},
                                                {'k': '原因',
                                                 'en': "It's not because I want a trip for fun, and I "
                                                       "wouldn't pick it myself. They just expect me to show "
                                                       'up and spend some time with them, so I go along with '
                                                       'it.',
                                                 'zh': ''}]},
                                   {'cue': 'And explain why you do not like the trip',
                                    'qtype': '喜好',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': "I don't like the trip because the train is crowded, "
                                                       'slow and boring.',
                                                 'zh': ''},
                                                {'k': '原因',
                                                 'en': 'I often have to stand, and the ride feels really '
                                                       "long because there's nothing to look at. I just feel "
                                                       'tired by the time I get there.',
                                                 'zh': ''}]}],
                          'spiritNum': 5,
                          'spiritSub': '',
                          'spiritNote': '第 5 类，约 30 秒',
                          'spiritZhSteps': ['觉得无聊，不想再来一次',
                                            '老看时间，感觉没完没了，其实时间并没有那么长；没什么能吸引我，注意力老是跑掉',
                                            '满脑子想做别的，只想快点结束；更想待在能真正享受的地方',
                                            '事后也觉得不值，所以不喜欢'],
                          'spiritEn': "I'm often bored, and I wouldn't really want to do this again. I keep "
                                      "looking at the time, and it feels like it's going on forever, even "
                                      "when it isn't actually that long. Nothing really holds my attention, "
                                      "so my mind keeps wandering. I start thinking about other things I'd "
                                      "rather do, and I just want it to be over. I'd much rather be "
                                      'somewhere I can actually enjoy myself. Afterwards I usually feel it '
                                      "wasn't worth my time. That's why I don't really like it.",
                          'gainEn': ''},
             '想再去一次的城市': {'num': 27,
                          'title': '想再去一次的城市',
                          'group': 'E\u3000一次出行',
                          'direction': '一次真实去过、还想再去的城或地方。两道旅行题说成同一趟，不要拆成两次，不要写死城市名。',
                          'studentTip': '示范用「一座我去过的城市」，学生换成自己真正去过、还想再去的地方，不要全班背同一座死城市。',
                          'alsoUsed': '推荐旅行过的地方（同一趟出行）',
                          'openingEn': "I'd like to talk about a city I would like to visit again.",
                          'openingZh': '',
                          'cues': [{'cue': 'When you visited it',
                                    'qtype': '事实陈述',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': 'I visited it last year, during a holiday.',
                                                 'zh': ''},
                                                {'k': '来源或举例',
                                                 'en': 'It was a trip I really took, and I stayed for a few '
                                                       'days. I went with a friend of mine, and we kept it '
                                                       'simple.',
                                                 'zh': ''}]},
                                   {'cue': 'What you did there',
                                    'qtype': '行为习惯',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': 'I walked around a public area and visited one or two '
                                                       'places, like a park and a small museum.',
                                                 'zh': ''},
                                                {'k': '时间线+行为描述',
                                                 'en': 'After that, I also tried some local food at a small '
                                                       "place near the river. I didn't plan too much, so I "
                                                       'just took my time and looked around.',
                                                 'zh': ''}]},
                                   {'cue': 'What it was like',
                                    'qtype': '事实陈述',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': "It wasn't too rushed, and there were things to see "
                                                       'and walk through.',
                                                 'zh': ''},
                                                {'k': '来源或举例',
                                                 'en': 'The streets were quieter than my daily city, and '
                                                       "people weren't in a hurry. I could just wander "
                                                       'around and stop when I wanted.',
                                                 'zh': ''}]},
                                   {'cue': 'And explain why you would like to visit it again',
                                    'qtype': '喜好',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': "I'd like to visit it again because I didn't see "
                                                       'everything.',
                                                 'zh': ''},
                                                {'k': '原因',
                                                 'en': "And I liked the easy feeling of being there, so I'd "
                                                       "love to go back and explore more. It's a place I'd "
                                                       'happily return to.',
                                                 'zh': ''}]}],
                          'spiritNum': 1,
                          'spiritSub': '',
                          'spiritNote': '第 1 类，约 30 秒',
                          'spiritZhSteps': ['喜欢这里',
                                            '一到就放松，能暂时忘掉平时的压力，也不用赶',
                                            '离开时这感觉还在，已经想再来；忙的时候想起来也会心情变好',
                                            '所以我喜欢，还想再去'],
                          'spiritEn': "I really like it. Whenever I'm there, I feel relaxed, and I can "
                                      "forget about my usual stress for a while. I don't have to rush, and "
                                      'my mind feels clearer than it does on a normal day. When I leave, I '
                                      'already want to go again, because that easy feeling stays with me for '
                                      'a bit. Even on a busy day, just thinking about it can put me in a '
                                      "better mood and make me smile. That's why I enjoy it, and that's why "
                                      "I'd like to go back.",
                          'gainEn': ''},
             '推荐旅行过的地方': {'num': 28,
                          'title': '推荐旅行过的地方',
                          'group': 'E\u3000一次出行',
                          'direction': "与「想再去一次的城市」同一趟出行。结尾精神段换 That's why I would recommend it to others.",
                          'studentTip': '学生换成自己真正去过、愿意推荐的地方，不要写死城市名。',
                          'alsoUsed': '想再去一次的城市（同一趟出行）',
                          'openingEn': "I'd like to talk about a place I have travelled to and would "
                                       'recommend to others.',
                          'openingZh': '',
                          'cues': [{'cue': 'What it is',
                                    'qtype': '事实陈述',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': "It's a city I visited, not my hometown.",
                                                 'zh': ''},
                                                {'k': '来源或举例',
                                                 'en': 'I went there on a short trip, and it was the same '
                                                       'trip where I spent a few days just walking around.',
                                                 'zh': ''}]},
                                   {'cue': 'Where it is',
                                    'qtype': '事实陈述',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': "It's a city I travelled to, and it's not a made-up "
                                                       'famous capital.',
                                                 'zh': ''},
                                                {'k': '来源或举例',
                                                 'en': "I found it through a friend's suggestion, and I "
                                                       'checked it on a map before I went.',
                                                 'zh': ''}]},
                                   {'cue': 'What you saw and did there',
                                    'qtype': '行为习惯',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': 'I walked around a lot, saw a park or public place, '
                                                       'and tried some local food.',
                                                 'zh': ''},
                                                {'k': '时间线+行为描述',
                                                 'en': 'First I walked through the streets, then I sat in a '
                                                       'park for a while, and after that I had a simple meal '
                                                       'at a small local place.',
                                                 'zh': ''}]},
                                   {'cue': 'And explain why you would like to recommend it to others',
                                    'qtype': '观点',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': "I'd recommend it because it's not too hard to walk "
                                                       'around, and a short trip there feels worthwhile.',
                                                 'zh': ''},
                                                {'k': '原因',
                                                 'en': "You don't need to plan too much, and you can see the "
                                                       "main things in a day or two. That's why I would "
                                                       'recommend it to others.',
                                                 'zh': ''}]}],
                          'spiritNum': 1,
                          'spiritSub': '',
                          'spiritNote': '第 1 类／换词版，约 30 秒',
                          'spiritZhSteps': ['喜欢这里',
                                            '一到就放松，能暂时忘掉平时的压力，也不用赶',
                                            '离开时这感觉还在，已经想再来；忙的时候想起来也会心情变好',
                                            '所以我愿意把它推荐给别人'],
                          'spiritEn': "I really like it. Whenever I'm there, I feel relaxed, and I can "
                                      "forget about my usual stress for a while. I don't have to rush, and "
                                      'my mind feels clearer than it does on a normal day. When I leave, I '
                                      'already want to go again, because that easy feeling stays with me for '
                                      'a bit. Even on a busy day, just thinking about it can put me in a '
                                      "better mood and make me smile. That's why I would recommend it to "
                                      'others.',
                          'gainEn': ''},
             '发小': {'num': 29,
                    'title': '发小',
                    'group': 'F\u3000发小与骑车',
                    'direction': '同一位发小：从小一起玩，常在公园或小区附近骑车、走走。不要和组 A 那位后来认识的会动手的朋友混成一个人。',
                    'studentTip': '示范用「一位发小」，学生换成自己真正的发小。不认识就不要编。不要写死假名字。',
                    'alsoUsed': '小时候学到的新技能；喜欢的城市自然之地',
                    'openingEn': "I'd like to talk about a friend from my childhood.",
                    'openingZh': '',
                    'cues': [{'cue': 'Who he/she is',
                              'qtype': '事实陈述',
                              'p1Steps': [{'k': '正面回答', 'en': "He's a childhood friend of mine.", 'zh': ''},
                                          {'k': '来源或举例',
                                           'en': "We grew up in the same area, and I've known him since we "
                                                 "were kids. He's one of the people I've known the longest, "
                                                 'and we still keep in touch now and then.',
                                           'zh': ''}]},
                             {'cue': 'Where and how you met each other',
                              'qtype': '事实陈述',
                              'p1Steps': [{'k': '正面回答',
                                           'en': 'We met as children, in the same neighbourhood or at the '
                                                 'same primary school.',
                                           'zh': ''},
                                          {'k': '来源或举例',
                                           'en': 'We often played outside after school, and our parents knew '
                                                 "each other a bit. That's how we started spending time "
                                                 'together, because we lived close and saw each other almost '
                                                 'every day.',
                                           'zh': ''}]},
                             {'cue': 'What you often did together',
                              'qtype': '行为习惯',
                              'p1Steps': [{'k': '正面回答',
                                           'en': 'We often rode bikes, walked in a nearby park, or played '
                                                 'simple games.',
                                           'zh': ''},
                                          {'k': '时间线+行为描述',
                                           'en': "After school we'd ride around the neighbourhood, then walk "
                                                 'to the park, and sometimes we just played games outside '
                                                 'until it got dark. It was simple stuff, but we did it '
                                                 'almost every day.',
                                           'zh': ''}]},
                             {'cue': 'And explain what made you like him/her',
                              'qtype': '喜好',
                              'p1Steps': [{'k': '正面回答',
                                           'en': "I like him because we've known each other for a long time, "
                                                 "and it's easy to spend time together.",
                                           'zh': ''},
                                          {'k': '原因',
                                           'en': "We don't need to plan much, and we can just meet and talk. "
                                                 'It feels comfortable to have a friend like that.',
                                           'zh': ''}]}],
                    'spiritNum': 2,
                    'spiritSub': '',
                    'spiritNote': '第 2 类，约 30 秒',
                    'spiritZhSteps': ['佩服他，也感激他对我的帮助',
                                      '觉得能认识他很幸运，不只是某一刻，而是他待人的方式；遇到难处时他也总是耐心、和善',
                                      '现在还记得从他那儿学到的，仍然看得上他；有时我也会试着学他那样做',
                                      '这就是我对他的感觉'],
                    'spiritEn': "I really admire him/her, and I'm grateful for what he/she did for me. When "
                                'I think about this person, I feel I was lucky to meet him/her, not just '
                                'because of one moment, but because of the way he/she treats people. He/she '
                                'is always patient and kind, even when things get difficult. I still look up '
                                'to him/her, and I often remember the things I learned from this person. '
                                "Sometimes I try to follow that example in my own life. That's how I feel "
                                'about him/her.',
                    'gainEn': ''},
             '小时候学到的新技能': {'num': 30,
                           'title': '小时候学到的新技能',
                           'group': 'F\u3000发小与骑车',
                           'direction': '小时候在公园或小区学会骑自行车；可与发小常在一起练。自行车不是礼物，也不是丢失物品。',
                           'studentTip': '技能示范用学骑车，学生可换成童年真正学会的那项。谁教的可以是家长或当时在场的人，不要写死假名字。',
                           'alsoUsed': '发小；喜欢的城市自然之地',
                           'openingEn': "I'd like to talk about a new skill I learned when I was a child.",
                           'openingZh': '',
                           'cues': [{'cue': 'What the skill was',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'The skill was learning to ride a bicycle.',
                                                  'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': 'I was maybe six or seven, and my bike was a small '
                                                        'one with training wheels at first.',
                                                  'zh': ''}]},
                                    {'cue': 'Who taught you this skill',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答', 'en': 'My dad taught me.', 'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': 'He would hold the back of the seat and run along '
                                                        'with me. He kept saying to look ahead, not down.',
                                                  'zh': ''}]},
                                    {'cue': 'How you learned it',
                                     'qtype': '行为习惯',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'I practised in a park near my home, a little at a '
                                                        'time.',
                                                  'zh': ''},
                                                 {'k': '时间线+行为描述',
                                                  'en': 'At first I just walked the bike and sat on it. Then '
                                                        'I tried pedalling while my dad held on, and after a '
                                                        'few weeks I could go a short way alone.',
                                                  'zh': ''}]},
                                    {'cue': 'And explain how you felt about learning the skill',
                                     'qtype': '喜好',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'At first I was nervous, but later I felt pleased I '
                                                        'could do it.',
                                                  'zh': ''},
                                                 {'k': '原因',
                                                  'en': 'I was scared of falling, so I went slowly. Once I '
                                                        'could ride on my own, I felt really happy.',
                                                  'zh': ''}]}],
                           'spiritNum': 3,
                           'spiritSub': '',
                           'spiritNote': '第 3 类，约 30 秒',
                           'spiritZhSteps': ['对结果满意，觉得值得',
                                             '以前挺担心，不确定能不能成；有时甚至想过要不要放弃',
                                             '现在踏实了，不后悔花的时间；看到现在的样子，终于能放松下来享受结果',
                                             '回看也觉得这件事做对了'],
                           'spiritEn': "I'm happy with the result. It felt worth it. I used to worry about "
                                       "it a lot, and I wasn't sure it would work out. There were times when "
                                       'I wondered if I should just give up. Now I feel more settled, and I '
                                       "don't regret the time I spent on it. Looking at where things are "
                                       'today, I can finally relax and enjoy the outcome. When I look back, '
                                       "I can see it was the right thing to do. That's how I feel about it.",
                           'gainEn': 'After that, I felt I could handle this kind of thing a bit better. I '
                                     'became more careful, and I also learned to deal with it instead of '
                                     "just getting stuck. That's what I got from this experience."},
             '喜欢的城市自然之地': {'num': 31,
                           'title': '喜欢的城市自然之地',
                           'group': 'F\u3000发小与骑车',
                           'direction': '常去的城市公园：和发小或家人去走走、有时骑车。多久去一次只一句。本题有 5 个小问，写满。',
                           'studentTip': '城市名留给学生，不要全班背同一座死城市。示范，学生换成自己的事实。学生换成自己真正喜欢去的城市自然之地，不要写死公园名。',
                           'alsoUsed': '发小；小时候学到的新技能',
                           'openingEn': "I'd like to talk about a natural place in a city that I enjoy "
                                        'visiting.',
                           'openingZh': '',
                           'cues': [{'cue': 'Where it is',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': "It's a park in the city I live in now, not far from "
                                                        'my flat.',
                                                  'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': "It's a local park that people in the neighbourhood "
                                                        "use, so it's easy to get to. I can walk there in "
                                                        'about ten minutes.',
                                                  'zh': ''}]},
                                    {'cue': 'What it is like',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'It has a lot of trees, a path for walking, and some '
                                                        'open space.',
                                                  'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': "It's not too formal, so people can just sit on the "
                                                        'grass. There are a few benches too.',
                                                  'zh': ''}]},
                                    {'cue': 'How often you go there',
                                     'qtype': '事实陈述／频次',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'I go there about once a week, usually when I have a '
                                                        'free afternoon.',
                                                  'zh': ''}]},
                                    {'cue': 'Who you often go there with',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'I often go with a childhood friend, or sometimes '
                                                        'with a family member.',
                                                  'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': 'My friend lives nearby, so we meet at the gate and '
                                                        'walk around. When my family visits, I take them '
                                                        'there too.',
                                                  'zh': ''}]},
                                    {'cue': 'And explain why you enjoy visiting there',
                                     'qtype': '喜好',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'I enjoy it because I can walk or ride slowly, and '
                                                        'it feels quieter than the street.',
                                                  'zh': ''},
                                                 {'k': '原因',
                                                  'en': "The trees block a lot of the traffic noise, so it's "
                                                        "a good place to relax. I like that it's simple and "
                                                        'close to home.',
                                                  'zh': ''}]}],
                           'spiritNum': 1,
                           'spiritSub': '',
                           'spiritNote': '第 1 类，约 30 秒',
                           'spiritZhSteps': ['喜欢这里',
                                             '一到就放松，能暂时忘掉平时的压力，也不用赶',
                                             '离开时这感觉还在，已经想再来；忙的时候想起来也会心情变好',
                                             '所以我喜欢，还想再去'],
                           'spiritEn': "I really like it. Whenever I'm there, I feel relaxed, and I can "
                                       "forget about my usual stress for a while. I don't have to rush, and "
                                       'my mind feels clearer than it does on a normal day. When I leave, I '
                                       'already want to go again, because that easy feeling stays with me '
                                       'for a bit. Even on a busy day, just thinking about it can put me in '
                                       "a better mood and make me smile. That's why I enjoy it, and that's "
                                       "why I'd like to go back.",
                           'gainEn': ''},
             '一见且想继续了解的人': {'num': 32,
                            'title': '一见且想继续了解的人',
                            'group': 'G\u3000人物卡',
                            'direction': '最近一次活动、讲座或课上只见过一面的人。不要用组 A 朋友或组 F 发小。',
                            'studentTip': '示范用「最近一次讲座/活动/课上只见过一面的人」。不认识就不要编，不要编假名字。',
                            'alsoUsed': '本题单独用',
                            'openingEn': "I'd like to talk about a person I met once and would like to know "
                                         'more about.',
                            'openingZh': '',
                            'cues': [{'cue': 'Who he/she is',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': "He's someone I met at a talk recently.",
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': 'I was at a talk about study habits on campus, and '
                                                         'he was sitting in the row in front of me. We only '
                                                         'chatted for a short time before the next speaker '
                                                         'started.',
                                                   'zh': ''}]},
                                     {'cue': 'When you met him/her',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'I met him at that talk, just a few weeks ago.',
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': 'It was a campus event in the evening, and we '
                                                         'talked for maybe five minutes during the break. '
                                                         "After that, we didn't really keep in touch.",
                                                   'zh': ''}]},
                                     {'cue': 'Why you want to know more about him/her',
                                      'qtype': '观点',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'I want to know more because he asked clear '
                                                         'questions and spoke in a thoughtful way about the '
                                                         'topic.',
                                                   'zh': ''},
                                                  {'k': '原因',
                                                   'en': "He didn't just repeat what the speaker said; he "
                                                         'asked about the reasons behind it. And since we '
                                                         "only had a short chat, I'd like to hear more of "
                                                         'his ideas.',
                                                   'zh': ''}]},
                                     {'cue': 'And explain how you feel about him/her',
                                      'qtype': '喜好',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'I have a good first impression, but it was only '
                                                         'one meeting.',
                                                   'zh': ''},
                                                  {'k': '原因',
                                                   'en': "So I'm curious to see if he's like that in a "
                                                         'longer conversation.',
                                                   'zh': ''}]}],
                            'spiritNum': 2,
                            'spiritSub': '',
                            'spiritNote': '第 2 类，约 30 秒',
                            'spiritZhSteps': ['佩服他，也感激他对我的帮助',
                                              '觉得能认识他很幸运，不只是某一刻，而是他待人的方式；遇到难处时他也总是耐心、和善',
                                              '现在还记得从他那儿学到的，仍然看得上他；有时我也会试着学他那样做',
                                              '这就是我对他的感觉'],
                            'spiritEn': "I really admire him/her, and I'm grateful for what he/she did for "
                                        'me. When I think about this person, I feel I was lucky to meet '
                                        'him/her, not just because of one moment, but because of the way '
                                        'he/she treats people. He/she is always patient and kind, even when '
                                        'things get difficult. I still look up to him/her, and I often '
                                        'remember the things I learned from this person. Sometimes I try to '
                                        "follow that example in my own life. That's how I feel about "
                                        'him/her.',
                            'gainEn': ''},
             '学习并喜欢历史的人': {'num': 33,
                           'title': '学习并喜欢历史的人',
                           'group': 'G\u3000人物卡',
                           'direction': '另填一个真的在学、真的喜欢历史的人；不要把看新闻说成研究历史，也不要默认挂到奶奶。',
                           'studentTip': '学生换成自己认识的、真正在学并喜欢历史的人。不认识就不要编，不要编假名字。',
                           'alsoUsed': '本题单独用',
                           'openingEn': "I'd like to talk about a person who studies and loves history.",
                           'openingZh': '',
                           'cues': [{'cue': 'Who this person is',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': "He's a classmate of mine who really studies "
                                                        'history.',
                                                  'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': "We're in the same course this term, and he's the "
                                                        'one who always brings up historical examples in '
                                                        "class. He's not just someone who watches the news; "
                                                        'he actually reads and takes notes.',
                                                  'zh': ''}]},
                                    {'cue': 'How he/she learns history',
                                     'qtype': '行为习惯',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'He learns history by reading history books and '
                                                        'course materials, taking notes, and sometimes '
                                                        'watching a history programme.',
                                                  'zh': ''},
                                                 {'k': '时间线+行为描述',
                                                  'en': 'Every week, he goes through a chapter and writes '
                                                        'down key dates and names. Then he checks a '
                                                        'documentary or a programme to see the same period '
                                                        'from another angle.',
                                                  'zh': ''}]},
                                    {'cue': 'Why he/she loves history',
                                     'qtype': '观点',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'He loves history because he likes to understand how '
                                                        'things happened and enjoys finding the story behind '
                                                        'a period.',
                                                  'zh': ''},
                                                 {'k': '原因',
                                                  'en': 'He often says that dates alone are boring, but the '
                                                        'reasons and the people make it interesting. So he '
                                                        'reads until he can explain the story in his own '
                                                        'words.',
                                                  'zh': ''}]},
                                    {'cue': 'And explain how you feel about him/her',
                                     'qtype': '喜好',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'I respect this interest because it takes real '
                                                        'effort to study history this way.',
                                                  'zh': ''},
                                                 {'k': '原因',
                                                  'en': "He doesn't just repeat facts; he tries to "
                                                        'understand them.',
                                                  'zh': ''}]}],
                           'spiritNum': 2,
                           'spiritSub': '',
                           'spiritNote': '第 2 类，约 30 秒',
                           'spiritZhSteps': ['佩服他，也感激他对我的帮助',
                                             '觉得能认识他很幸运，不只是某一刻，而是他待人的方式；遇到难处时他也总是耐心、和善',
                                             '现在还记得从他那儿学到的，仍然看得上他；有时我也会试着学他那样做',
                                             '这就是我对他的感觉'],
                           'spiritEn': "I really admire him/her, and I'm grateful for what he/she did for "
                                       'me. When I think about this person, I feel I was lucky to meet '
                                       'him/her, not just because of one moment, but because of the way '
                                       'he/she treats people. He/she is always patient and kind, even when '
                                       'things get difficult. I still look up to him/her, and I often '
                                       'remember the things I learned from this person. Sometimes I try to '
                                       "follow that example in my own life. That's how I feel about him/her.",
                           'gainEn': ''},
             '喜欢拍照的人': {'num': 34,
                        'title': '喜欢拍照的人',
                        'group': 'G\u3000人物卡',
                        'direction': '另卡：一位喜欢拍照的同学或朋友，常拍校园、街道或日常景物。不要把组 A 朋友改口成爱拍照。',
                        'studentTip': '学生换成自己认识的、真正喜欢拍照的人。不认识就不要编。',
                        'alsoUsed': '本题单独用',
                        'openingEn': "I'd like to talk about a person who likes taking photos.",
                        'openingZh': '',
                        'cues': [{'cue': 'Who the person is',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'This person is a classmate of mine who really enjoys '
                                                     'taking photos.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': "He's not a close friend from childhood or anything "
                                                     'like that. I just know him from one of my classes, and '
                                                     'he often brings a small camera or uses his phone to '
                                                     'take pictures.',
                                               'zh': ''}]},
                                 {'cue': 'When and how you got to know him/her',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'I got to know him in the same class we both take, and '
                                                     'also through a campus club.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': 'We started talking because we were in the same group '
                                                     'for a project. After that, I saw him at the club '
                                                     "meetings, and we'd chat about random stuff.",
                                               'zh': ''}]},
                                 {'cue': 'Where he/she takes photos',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'He takes photos on campus, in the street, or at '
                                                     'ordinary places like the bus stop or the park.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': "He doesn't wait for a big trip or a special event. He "
                                                     'just shoots whatever catches his eye during the day, '
                                                     'like trees, buildings, or people walking by.',
                                               'zh': ''}]},
                                 {'cue': 'And explain how you feel about him/her',
                                  'qtype': '喜好',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'I like the way this person notices small things.',
                                               'zh': ''},
                                              {'k': '原因',
                                               'en': "It makes me slow down and look around more when I'm "
                                                     'with him.',
                                               'zh': ''}]}],
                        'spiritNum': 2,
                        'spiritSub': '',
                        'spiritNote': '第 2 类，约 30 秒',
                        'spiritZhSteps': ['佩服他，也感激他对我的帮助',
                                          '觉得能认识他很幸运，不只是某一刻，而是他待人的方式；遇到难处时他也总是耐心、和善',
                                          '现在还记得从他那儿学到的，仍然看得上他；有时我也会试着学他那样做',
                                          '这就是我对他的感觉'],
                        'spiritEn': "I really admire him/her, and I'm grateful for what he/she did for me. "
                                    'When I think about this person, I feel I was lucky to meet him/her, not '
                                    'just because of one moment, but because of the way he/she treats '
                                    'people. He/she is always patient and kind, even when things get '
                                    'difficult. I still look up to him/her, and I often remember the things '
                                    'I learned from this person. Sometimes I try to follow that example in '
                                    "my own life. That's how I feel about him/her.",
                        'gainEn': ''},
             '快乐人士': {'num': 35,
                      'title': '快乐人士',
                      'group': 'G\u3000人物卡',
                      'direction': '另卡：一位平时就比较开朗的同学或室友。不要临时给组 A 朋友加上「特别快乐」。尾问是为什么觉得他快乐，不是我的心情。',
                      'studentTip': '学生换成自己认识的、确实显得快乐的人。人不快乐就不要编。',
                      'alsoUsed': '本题单独用',
                      'openingEn': "I'd like to talk about a happy person I know.",
                      'openingZh': '',
                      'cues': [{'cue': 'Who this person is',
                                'qtype': '事实陈述',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'This person is a roommate of mine from the place where I '
                                                   'live now.',
                                             'zh': ''},
                                            {'k': '来源或举例',
                                             'en': "We share the same flat, so I see him every day. He's not "
                                                   'a family member, just someone I live with.',
                                             'zh': ''}]},
                               {'cue': 'What he/she is like',
                                'qtype': '事实陈述',
                                'p1Steps': [{'k': '正面回答',
                                             'en': "He's really easy to talk to, often greets people, and "
                                                   "doesn't stay upset for long.",
                                             'zh': ''},
                                            {'k': '来源或举例',
                                             'en': "For example, if something goes wrong, he'll complain for "
                                                   'a minute and then move on. He always says hi to everyone '
                                                   'in the hallway.',
                                             'zh': ''}]},
                               {'cue': 'How he/she shows happiness',
                                'qtype': '行为习惯',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'He shows happiness by smiling a lot, talking in a light '
                                                   'way, and joining simple plans.',
                                             'zh': ''},
                                            {'k': '时间线+行为描述',
                                             'en': "In the morning, he'll smile and say something funny "
                                                   'about the weather. Then in the evening, if someone '
                                                   "suggests cooking together, he's always up for it.",
                                             'zh': ''}]},
                               {'cue': 'And explain why you think he/she is a happy person',
                                'qtype': '观点',
                                'p1Steps': [{'k': '正面回答',
                                             'en': "I think he's a happy person because that's just how he "
                                                   'usually is, not only at a party or a special event.',
                                             'zh': ''},
                                            {'k': '原因',
                                             'en': "He's like that on normal days too, even when he has a "
                                                   'lot of work. So it feels like his natural way of being.',
                                             'zh': ''}]}],
                      'spiritNum': 7,
                      'spiritSub': '',
                      'spiritNote': '第 7 类，约 30 秒',
                      'spiritZhSteps': ['我这样看，是因为他平时就是这样，不是只有一次',
                                        '从他做事的方式能看出来，不像做给别人看；在日常小事里也显得很自然',
                                        '时间久了这点一直在，不是碰运气，也不是看了一天就下的判断；认识他的人多半也会这么说',
                                        '所以我才觉得他是个快乐的人'],
                      'spiritEn': 'I think so because this is how he/she usually is, not just once. You can '
                                  "see it in the way he/she does things, and it doesn't feel like a show for "
                                  'other people. It comes across as something completely natural, even in '
                                  'small everyday situations. Over time, that same quality keeps showing up, '
                                  "so it isn't a lucky moment. I didn't come to this idea after only one "
                                  "day. Other people who know him/her would probably say the same. That's "
                                  'why I think he/she is a happy person.',
                      'gainEn': ''},
             '受欢迎的人': {'num': 36,
                       'title': '受欢迎的人',
                       'group': 'G\u3000人物卡',
                       'direction': '另卡：一位常被同学找、人缘好的人，比如课代表或社团里常出面的人。不要和快乐人士、组 A 朋友写成同一人。',
                       'studentTip': '学生换成自己认识的、确实受欢迎的人。不够像就不要编。',
                       'alsoUsed': '本题单独用',
                       'openingEn': "I'd like to talk about a popular person I know.",
                       'openingZh': '',
                       'cues': [{'cue': 'Who this person is',
                                 'qtype': '事实陈述',
                                 'p1Steps': [{'k': '正面回答',
                                              'en': "This person is a classmate of mine, and she's like a "
                                                    "class representative, or someone who's very active in a "
                                                    'club.',
                                              'zh': ''},
                                             {'k': '来源或举例',
                                              'en': 'I got to know her through a club we both joined last '
                                                    "year, and we've been in a few of the same classes since "
                                                    'then.',
                                              'zh': ''}]},
                                {'cue': 'What kind of person he or she is',
                                 'qtype': '事实陈述',
                                 'p1Steps': [{'k': '正面回答',
                                              'en': "She's really helpful and easy to talk to, and she "
                                                    'always remembers to include people who might otherwise '
                                                    'be left out.',
                                              'zh': ''},
                                             {'k': '来源或举例',
                                              'en': "If someone new joins the group, she'll be the first to "
                                                    'say hi and make them feel welcome.',
                                              'zh': ''}]},
                                {'cue': 'When you see him/her normally',
                                 'qtype': '事实陈述',
                                 'p1Steps': [{'k': '正面回答',
                                              'en': 'I normally see her in class, after class, and at club '
                                                    'meetings.',
                                              'zh': ''},
                                             {'k': '来源或举例',
                                              'en': 'During the week I often run into her after lectures, '
                                                    'when a few classmates stay behind to talk. At club '
                                                    "meetings she's usually there early, and she helps set "
                                                    'things up.',
                                              'zh': ''}]},
                                {'cue': 'And explain why you think this person is popular',
                                 'qtype': '观点',
                                 'p1Steps': [{'k': '正面回答',
                                              'en': "I think she's popular because people often go to her "
                                                    'for help or just to chat, and this happens over time, '
                                                    'not just once.',
                                              'zh': ''},
                                             {'k': '原因',
                                              'en': "She's reliable, so more and more people trust her and "
                                                    'enjoy being around her.',
                                              'zh': ''}]}],
                       'spiritNum': 7,
                       'spiritSub': '',
                       'spiritNote': '第 7 类，约 30 秒',
                       'spiritZhSteps': ['我这样看，是因为他平时就是这样，不是只有一次',
                                         '从他做事的方式能看出来，不像做给别人看；在日常小事里也显得很自然',
                                         '时间久了这点一直在，不是碰运气，也不是看了一天就下的判断；认识他的人多半也会这么说',
                                         '所以我才觉得这个人受欢迎'],
                       'spiritEn': 'I think so because this is how he/she usually is, not just once. You can '
                                   "see it in the way he/she does things, and it doesn't feel like a show "
                                   'for other people. It comes across as something completely natural, even '
                                   'in small everyday situations. Over time, that same quality keeps showing '
                                   "up, so it isn't a lucky moment. I didn't come to this idea after only "
                                   'one day. Other people who know him/her would probably say the same. '
                                   "That's why I think this person is popular.",
                       'gainEn': ''},
             '做困难事情并成功的人': {'num': 37,
                            'title': '做困难事情并成功的人',
                            'group': 'G\u3000人物卡',
                            'direction': '另卡：一个人做了件不容易的事并做成了，例如补考过一门很难的课，或坚持练完一场校园跑。不要堆到医生/生意/运动员同一人身上。',
                            'studentTip': '学生换成自己认识的、确实做成过一件难事的人。不认识就不要编。',
                            'alsoUsed': '本题单独用',
                            'openingEn': "I'd like to talk about a person who did a difficult thing and was "
                                         'successful.',
                            'openingZh': '',
                            'cues': [{'cue': 'Who this person is',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': "This person is a classmate of mine, and I've known "
                                                         'him since we started the same course.',
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': "We're not super close, but we've worked on a "
                                                         'couple of group projects together, so I know him '
                                                         'fairly well.',
                                                   'zh': ''}]},
                                     {'cue': 'What difficult thing this person did',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'He had to retake a really hard course that he '
                                                         'failed the first time, and he finally passed it '
                                                         'after months of hard work.',
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': 'He told me he spent almost every evening reviewing '
                                                         'the material and doing practice questions, and he '
                                                         'even got a tutor for a while.',
                                                   'zh': ''}]},
                                     {'cue': 'Why this person was successful',
                                      'qtype': '观点',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'I think he was successful because he kept '
                                                         "reviewing and practising, and he didn't stop after "
                                                         'the first failure.',
                                                   'zh': ''},
                                                  {'k': '原因',
                                                   'en': 'He treated the retake as a fresh start and stayed '
                                                         'consistent, which made a big difference in the '
                                                         'end.',
                                                   'zh': ''}]},
                                     {'cue': 'And explain how you feel about this person',
                                      'qtype': '喜好',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'I really respect him for not giving up, and it '
                                                         'makes me feel that sticking with something '
                                                         'difficult is worth it.',
                                                   'zh': ''},
                                                  {'k': '原因',
                                                   'en': "It's inspiring to see someone turn a failure into "
                                                         'a success like that.',
                                                   'zh': ''}]}],
                            'spiritNum': 2,
                            'spiritSub': '',
                            'spiritNote': '第 2 类，约 30 秒',
                            'spiritZhSteps': ['佩服他，也感激他对我的帮助',
                                              '觉得能认识他很幸运，不只是某一刻，而是他待人的方式；遇到难处时他也总是耐心、和善',
                                              '现在还记得从他那儿学到的，仍然看得上他；有时我也会试着学他那样做',
                                              '这就是我对他的感觉'],
                            'spiritEn': "I really admire him/her, and I'm grateful for what he/she did for "
                                        'me. When I think about this person, I feel I was lucky to meet '
                                        'him/her, not just because of one moment, but because of the way '
                                        'he/she treats people. He/she is always patient and kind, even when '
                                        'things get difficult. I still look up to him/her, and I often '
                                        'remember the things I learned from this person. Sometimes I try to '
                                        "follow that example in my own life. That's how I feel about "
                                        'him/her.',
                            'gainEn': ''},
             '擅长学习和说语言的人': {'num': 38,
                            'title': '擅长学习和说语言的人',
                            'group': 'G\u3000人物卡',
                            'direction': '另卡：一位擅长学习和说语言的人，会两三种语言，靠每天短时间练习。不要堆到奶奶或组 A 朋友身上。',
                            'studentTip': '学生换成自己认识的、真正擅长学语言和说语言的人。不认识就不要编。',
                            'alsoUsed': '本题单独用',
                            'openingEn': "I'd like to talk about a person who is good at learning and "
                                         'speaking languages.',
                            'openingZh': '',
                            'cues': [{'cue': 'How you got to know him/her',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'I got to know him because we were classmates at '
                                                         'school.',
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': 'We sat near each other in one of our courses, so '
                                                         "we talked quite a lot during breaks. That's how I "
                                                         'first noticed he was picking up new words really '
                                                         'fast, even back then.',
                                                   'zh': ''}]},
                                     {'cue': 'How he/she learns a new language',
                                      'qtype': '行为习惯',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'He learns by doing short daily practice and '
                                                         'repeating useful sentences.',
                                                   'zh': ''},
                                                  {'k': '时间线+行为描述',
                                                   'en': 'Every day he spends maybe ten or fifteen minutes '
                                                         'going over a few phrases, and then he actually '
                                                         'uses them in class or with people around him. So '
                                                         "he's not just memorizing, he's speaking from day "
                                                         "one, and that's why it sticks.",
                                                   'zh': ''}]},
                                     {'cue': 'What languages he/she can speak',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'He can speak two or three languages.',
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': "It's his first language, then English, and one "
                                                         "more that he's been working on for a while. I've "
                                                         'heard him switch between them pretty smoothly, and '
                                                         "he doesn't seem to get stuck much.",
                                                   'zh': ''}]},
                                     {'cue': 'And explain how you feel about him/her',
                                      'qtype': '喜好',
                                      'p1Steps': [{'k': '正面回答', 'en': 'I look up to this habit.', 'zh': ''},
                                                  {'k': '原因',
                                                   'en': 'I like how he keeps it small and steady instead of '
                                                         "cramming everything at once. That's something I'd "
                                                         'like to copy, because it looks easy to start.',
                                                   'zh': ''}]}],
                            'spiritNum': 2,
                            'spiritSub': '',
                            'spiritNote': '第 2 类，约 30 秒',
                            'spiritZhSteps': ['佩服他，也感激他对我的帮助',
                                              '觉得能认识他很幸运，不只是某一刻，而是他待人的方式；遇到难处时他也总是耐心、和善',
                                              '现在还记得从他那儿学到的，仍然看得上他；有时我也会试着学他那样做',
                                              '这就是我对他的感觉'],
                            'spiritEn': "I really admire him/her, and I'm grateful for what he/she did for "
                                        'me. When I think about this person, I feel I was lucky to meet '
                                        'him/her, not just because of one moment, but because of the way '
                                        'he/she treats people. He/she is always patient and kind, even when '
                                        'things get difficult. I still look up to him/her, and I often '
                                        'remember the things I learned from this person. Sometimes I try to '
                                        "follow that example in my own life. That's how I feel about "
                                        'him/her.',
                            'gainEn': ''},
             '想从事医疗行业的人': {'num': 39,
                           'title': '想从事医疗行业的人',
                           'group': 'G\u3000人物卡',
                           'direction': '另卡：一位想从事医疗行业的同学或亲友。尾问是他/她为什么想选这份工作，不要改成我的心情。',
                           'studentTip': '学生换成自己认识的、真正想做医疗工作的人。不认识就不要编。不要挂收获。',
                           'alsoUsed': '本题单独用',
                           'openingEn': "I'd like to talk about a person who would like to work in the "
                                        'medical field.',
                           'openingZh': '',
                           'cues': [{'cue': 'When you knew him/her',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': "I've known her for a few years because she's a "
                                                        'classmate of mine.',
                                                  'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': "We've taken a couple of courses together, so I've "
                                                        'heard her talk about her plans more than once. '
                                                        "She's the kind of person who brings it up in normal "
                                                        'conversation, not just in class.',
                                                  'zh': ''}]},
                                    {'cue': 'When he/she started to think about that',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'She started to think about it after she visited a '
                                                        'clinic with a family member.',
                                                  'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': 'She told me that seeing how the staff helped people '
                                                        'made her curious. After that, she began looking '
                                                        'into what the job actually involves, and she asked '
                                                        'a lot of questions about it.',
                                                  'zh': ''}]},
                                    {'cue': 'What he/she would like to do',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'She would like to become a nurse.',
                                                  'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': "She's been checking what courses she needs and "
                                                        'talking to people who already do that kind of work. '
                                                        "So she's taking it seriously, and she's already "
                                                        'planning which subjects to focus on next year.',
                                                  'zh': ''}]},
                                    {'cue': 'And explain why he/she would like to choose this career',
                                     'qtype': '观点',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'She wants to help people who are ill, and she feels '
                                                        'the work is meaningful.',
                                                  'zh': ''},
                                                 {'k': '原因',
                                                  'en': "For her, it's not just a job; it's a way to do "
                                                        "something useful every day. That's why she's set on "
                                                        'this career.',
                                                  'zh': ''}]}],
                           'spiritNum': 8,
                           'spiritSub': '8B',
                           'spiritNote': '8B，约 30 秒',
                           'spiritZhSteps': ['他们这样做，是因为这对他们有意义，也适合那个场合',
                                             '不是随便做的，人们有理由在意；背后往往有和他们生活或价值观相关的东西',
                                             '这么看就很自然，也不难理解；换作同样的处境，很多人也会有同感',
                                             '所以人们才会关心'],
                           'spiritEn': 'I think they do it because it means something to them, and it fits '
                                       "that situation or that occasion. It isn't just a random choice; "
                                       'people have a reason to care about it. There is usually something '
                                       'behind it that connects with their own lives or values. When you '
                                       'look at it that way, it feels natural that they would do this, and '
                                       "it isn't hard to understand. In the same position, I think many "
                                       "people would feel the same way. That's why people care about it.",
                           'gainEn': ''},
             '拥有成功商业的人': {'num': 40,
                          'title': '拥有成功商业的人',
                          'group': 'G\u3000人物卡',
                          'direction': '另卡：一位经营小生意的人，例如熟人家的小店。尾问是为什么觉得生意成功，不要保证效果。本题有 5 个小问，写满。',
                          'studentTip': '学生换成自己认识的、真正在做生意的人。不认识就不要编。不要和医生、运动员、学语言的人堆成同一人。',
                          'alsoUsed': '本题单独用',
                          'openingEn': "I'd like to talk about a person who has a successful business.",
                          'openingZh': '',
                          'cues': [{'cue': 'Who this person is',
                                    'qtype': '事实陈述',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': 'The person is a family friend of ours, and he runs a '
                                                       'small shop in my neighbourhood.',
                                                 'zh': ''},
                                                {'k': '来源或举例',
                                                 'en': "We've known him for years because he's close to my "
                                                       'parents.',
                                                 'zh': ''}]},
                                   {'cue': 'How you got to know him/her',
                                    'qtype': '事实陈述',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': 'I got to know him through my family, since my '
                                                       'parents have been shopping at his shop for a long '
                                                       'time.',
                                                 'zh': ''},
                                                {'k': '来源或举例',
                                                 'en': "Sometimes I go with them, so I've talked to him a "
                                                       'few times.',
                                                 'zh': ''}]},
                                   {'cue': 'Why and how he/she started the business',
                                    'qtype': '行为习惯',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': 'He started the business in a small way, because he '
                                                       'saw that people nearby needed a grocery shop that '
                                                       'stayed open later.',
                                                 'zh': ''},
                                                {'k': '时间线+行为描述',
                                                 'en': 'At first he just sold a few basic things, but then '
                                                       'he learned by doing it day after day and slowly '
                                                       'added more stock.',
                                                 'zh': ''}]},
                                   {'cue': 'What business he/she does',
                                    'qtype': '事实陈述',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': 'He runs a small local grocery shop, the kind that '
                                                       'sells everyday things like rice, oil, snacks and '
                                                       'drinks.',
                                                 'zh': ''},
                                                {'k': '来源或举例',
                                                 'en': "It's just a simple shop on our street, and he's "
                                                       'there almost every day.',
                                                 'zh': ''}]},
                                   {'cue': 'And explain why you think the business is successful',
                                    'qtype': '观点',
                                    'p1Steps': [{'k': '正面回答',
                                                 'en': "I think it's successful because he has regular "
                                                       "customers and he's careful about quality and opening "
                                                       'hours.',
                                                 'zh': ''},
                                                {'k': '原因',
                                                 'en': 'People trust him, so they keep coming back, and for '
                                                       'now it works well.',
                                                 'zh': ''}]}],
                          'spiritNum': 7,
                          'spiritSub': '',
                          'spiritNote': '第 7 类，约 30 秒',
                          'spiritZhSteps': ['我这样看，是因为他平时就是这样，不是只有一次',
                                            '从他做事的方式能看出来，不像做给别人看；在日常小事里也显得很自然',
                                            '时间久了这点一直在，不是碰运气，也不是看了一天就下的判断；认识他的人多半也会这么说',
                                            '所以我才觉得这门生意是成功的'],
                          'spiritEn': 'I think so because this is how he/she usually is, not just once. You '
                                      "can see it in the way he/she does things, and it doesn't feel like a "
                                      'show for other people. It comes across as something completely '
                                      'natural, even in small everyday situations. Over time, that same '
                                      "quality keeps showing up, so it isn't a lucky moment. I didn't come "
                                      'to this idea after only one day. Other people who know him/her would '
                                      "probably say the same. That's why I think the business is successful.",
                          'gainEn': ''},
             '钦佩的运动员': {'num': 41,
                        'title': '钦佩的运动员',
                        'group': 'G\u3000人物卡',
                        'direction': '一位学生真正了解的运动员（通称即可）。不要默认「现场看过他比赛」。本题有 5 个小问，写满。',
                        'studentTip': '示范用「一项我关注的运动里、一位我真正了解的运动员」，学生换成自己确实了解的人，不要编假名字，也不要假装现场看过。',
                        'alsoUsed': '本题单独用（只有真的现场看过这位运动员，才可和现场体育赛事共用；本示范默认分开）',
                        'openingEn': "I'd like to talk about an athlete I admire.",
                        'openingZh': '',
                        'cues': [{'cue': 'Who he/she is',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': "He's a well-known player in a sport I follow, and I "
                                                     'often watch his matches on TV or online.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': "I don't know him personally, but I've seen many of his "
                                                     'games and some interviews.',
                                               'zh': ''}]},
                                 {'cue': 'What you know about him/her',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': "I know quite a bit about his career because I've "
                                                     'followed some of his matches and interviews over the '
                                                     'years.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': "For example, I've read reports about his training "
                                                     'routine and how he prepares for big games.',
                                               'zh': ''}]},
                                 {'cue': 'What he/she is like in real life',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'From interviews and public reports, he seems calm and '
                                                     "hard-working, and he doesn't show off.",
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': "I've never met him, so I only know this from "
                                                     'interviews and what reporters write.',
                                               'zh': ''}]},
                                 {'cue': 'What achievement he/she has made',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': "He has won a major title in his sport, and he's also "
                                                     'known for a record that stood for a long time.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': 'I remember a well-known match where he played really '
                                                     'well under pressure, and that result is still talked '
                                                     'about.',
                                               'zh': ''}]},
                                 {'cue': 'And explain why you admire him/her',
                                  'qtype': '喜好',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'I admire him because of the training he puts in and '
                                                     'the way he deals with pressure.',
                                               'zh': ''},
                                              {'k': '原因',
                                               'en': "He stays calm even when things go wrong, and that's "
                                                     'something I find really impressive.',
                                               'zh': ''}]}],
                        'spiritNum': 2,
                        'spiritSub': '',
                        'spiritNote': '第 2 类，约 30 秒',
                        'spiritZhSteps': ['佩服他，也感激他对我的帮助',
                                          '觉得能认识他很幸运，不只是某一刻，而是他待人的方式；遇到难处时他也总是耐心、和善',
                                          '现在还记得从他那儿学到的，仍然看得上他；有时我也会试着学他那样做',
                                          '这就是我对他的感觉'],
                        'spiritEn': "I really admire him/her, and I'm grateful for what he/she did for me. "
                                    'When I think about this person, I feel I was lucky to meet him/her, not '
                                    'just because of one moment, but because of the way he/she treats '
                                    'people. He/she is always patient and kind, even when things get '
                                    'difficult. I still look up to him/her, and I often remember the things '
                                    'I learned from this person. Sometimes I try to follow that example in '
                                    "my own life. That's how I feel about him/her.",
                        'gainEn': ''},
             '喜欢的现场体育赛事': {'num': 42,
                           'title': '喜欢的现场体育赛事',
                           'group': 'G\u3000人物卡',
                           'direction': '一场学生能说的真实看过的比赛（现场或赛场），例如校园球赛或本地赛事。本示范默认不和「钦佩的运动员」共用。',
                           'studentTip': '学生换成自己真正现场或在赛场看过的比赛。没有看过就不要编。不要写死城市名或必须是国际大赛。',
                           'alsoUsed': '本题单独用（本示范默认与钦佩的运动员分开）',
                           'openingEn': "I'd like to talk about a live sports event I liked.",
                           'openingZh': '',
                           'cues': [{'cue': 'What it was',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'It was a real football match I watched at my school '
                                                        'field.',
                                                  'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': 'It was a proper game between two classes, with real '
                                                        'players and a referee. I was standing right by the '
                                                        'side of the field, so I could see everything '
                                                        'clearly.',
                                                  'zh': ''}]},
                                    {'cue': 'When and where you watched it',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'I watched it on a Saturday afternoon during a '
                                                        'school sports event.',
                                                  'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': 'It was at our school field, and the whole place was '
                                                        'packed with students and a few parents. The game '
                                                        'started around two and went on for about an hour.',
                                                  'zh': ''}]},
                                    {'cue': 'Who you watched it with',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'I watched it with a classmate of mine.',
                                                  'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': 'We stood together near the goal and kept cheering '
                                                        'for our friends on the team. He knew some of the '
                                                        'players, so he told me who was who.',
                                                  'zh': ''}]},
                                    {'cue': 'And explain why you liked it',
                                     'qtype': '喜好',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'I liked it because the atmosphere was really '
                                                        'lively.',
                                                  'zh': ''},
                                                 {'k': '原因',
                                                  'en': 'People were shouting and clapping, and every goal '
                                                        'made the crowd go wild. It was way more exciting '
                                                        'than watching alone at home on my phone. I felt '
                                                        'really happy and caught up in the energy of the '
                                                        'crowd.',
                                                  'zh': ''}]}],
                           'spiritNum': 1,
                           'spiritSub': '',
                           'spiritNote': '第 1 类，约 30 秒',
                           'spiritZhSteps': ['喜欢这里',
                                             '一到就放松，能暂时忘掉平时的压力，也不用赶',
                                             '离开时这感觉还在，已经想再来；忙的时候想起来也会心情变好',
                                             '所以我喜欢，还想再去'],
                           'spiritEn': "I really like it. Whenever I'm there, I feel relaxed, and I can "
                                       "forget about my usual stress for a while. I don't have to rush, and "
                                       'my mind feels clearer than it does on a normal day. When I leave, I '
                                       'already want to go again, because that easy feeling stays with me '
                                       'for a bit. Even on a busy day, just thinking about it can put me in '
                                       "a better mood and make me smile. That's why I enjoy it, and that's "
                                       "why I'd like to go back.",
                           'gainEn': ''},
             '公共场所丢物品': {'num': 43,
                         'title': '公共场所丢物品',
                         'group': 'H\u3000经历卡',
                         'direction': '一次真实的公共场合丢失：例如在商场或公共食堂丢了水杯或卡套。不要编进通勤，不要写丢自行车。怎么找先定短过程。',
                         'studentTip': '没有真实经历就不要编。本处只给示范方向，学生必须换成自己真实丢过、找过的一次。不要写死物品名到全班只背这一个。',
                         'alsoUsed': '本题单独用',
                         'openingEn': "I'd like to talk about a time I lost something in a public place.",
                         'openingZh': '',
                         'cues': [{'cue': 'What you lost',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答', 'en': 'I lost my water bottle.', 'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'It was just an ordinary metal bottle, nothing fancy, '
                                                      'but I used it every day. I had it with me because I '
                                                      'was out for the afternoon.',
                                                'zh': ''}]},
                                  {'cue': 'When and where you lost it',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I lost it on a Saturday afternoon at a shopping mall '
                                                      'near my home.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'I was sitting in the food court having a drink, and I '
                                                      'left the bottle on the table when I got up. I only '
                                                      'realized it was missing about ten minutes later.',
                                                'zh': ''}]},
                                  {'cue': 'What you did to find it',
                                   'qtype': '行为习惯',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'First, I went back to the table where I was sitting.',
                                                'zh': ''},
                                               {'k': '时间线+行为描述',
                                                'en': 'Then I asked a staff member at the food court if '
                                                      'anyone had handed it in. After that, I checked the '
                                                      'lost-and-found desk near the main entrance, and they '
                                                      'had it there.',
                                                'zh': ''}]},
                                  {'cue': 'And explain how you felt about it',
                                   'qtype': '喜好',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'At the time I felt anxious and a bit helpless.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': 'I kept thinking I would have to buy a new one, and I '
                                                      "didn't like that feeling. So when I got it back at "
                                                      'the service desk, I felt really relieved.',
                                                'zh': ''}]}],
                         'spiritNum': 4,
                         'spiritSub': '',
                         'spiritNote': '第 4 类，约 30 秒',
                         'spiritZhSteps': ['当时又着急又无奈',
                                           '觉得自己该能处理好，可就是做不到，反而更急；越试越紧张',
                                           '不知道还要卡多久，只想快点结束；那时很难专心做别的事',
                                           '后来好一点，但还记得当时有多卡住'],
                         'spiritEn': 'At the time I felt quite frustrated, and a bit helpless. I kept '
                                     "thinking I should be able to handle it, but I just couldn't, and that "
                                     'made me more anxious. The more I tried, the more nervous I became. I '
                                     "didn't know how long it would take, so I just wanted the situation to "
                                     'be over. It was hard to focus on anything else at that point. Later I '
                                     "felt a bit better, but I still remember how stuck I was. That's how I "
                                     'felt about it.',
                         'gainEn': ''},
             '听不感兴趣的话': {'num': 44,
                         'title': '听不感兴趣的话',
                         'group': 'H\u3000经历卡',
                         'direction': '一次听不太感兴趣的话：例如一次必须参加的讲座或说明，内容偏长、和我关系不大。不要写进开心的聚会，也不要把奶奶只写成烦人的说教。',
                         'studentTip': '学生换成自己真实听过、当时并不感兴趣、但又接着听的一次。没有就不要编。不要挂收获。',
                         'alsoUsed': '本题单独用',
                         'openingEn': "I'd like to talk about a time I listened to something I was not "
                                      'interested in.',
                         'openingZh': '',
                         'cues': [{'cue': 'Who the person was',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'The person was a staff member giving a long '
                                                      'introduction at a required campus talk.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'I think he was from one of the student services '
                                                      'offices. He stood at the front with a slide show and '
                                                      'spoke for almost an hour.',
                                                'zh': ''}]},
                                  {'cue': 'What he/she talked about',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'He talked about a service that I did not really care '
                                                      'about.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'It was a general talk about how to use some online '
                                                      'tools and resources. The topic was not close to my '
                                                      'life at all, so I switched off pretty quickly.',
                                                'zh': ''}]},
                                  {'cue': 'Why you kept listening',
                                   'qtype': '观点',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I kept listening because it was required for one of '
                                                      'my courses.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': 'We had to sign in at the start, and the attendance '
                                                      "was checked. So I couldn't just leave, and it would "
                                                      'have been rude to walk out in the middle.',
                                                'zh': ''}]},
                                  {'cue': 'And explain how you felt about the experience',
                                   'qtype': '喜好',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I felt stuck and a bit bored, and I just wanted it to '
                                                      'be over.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': 'I kept checking the time on my phone and counting the '
                                                      'minutes. I was glad when it finally ended.',
                                                'zh': ''}]}],
                         'spiritNum': 4,
                         'spiritSub': '',
                         'spiritNote': '第 4 类，约 30 秒',
                         'spiritZhSteps': ['当时又着急又无奈',
                                           '觉得自己该能处理好，可就是做不到，反而更急；越试越紧张',
                                           '不知道还要卡多久，只想快点结束；那时很难专心做别的事',
                                           '后来好一点，但还记得当时有多卡住'],
                         'spiritEn': 'At the time I felt quite frustrated, and a bit helpless. I kept '
                                     "thinking I should be able to handle it, but I just couldn't, and that "
                                     'made me more anxious. The more I tried, the more nervous I became. I '
                                     "didn't know how long it would take, so I just wanted the situation to "
                                     'be over. It was hard to focus on anything else at that point. Later I '
                                     "felt a bit better, but I still remember how stuck I was. That's how I "
                                     'felt about it.',
                         'gainEn': ''},
             '很久没收到回复的信息': {'num': 45,
                            'title': '很久没收到回复的信息',
                            'group': 'H\u3000经历卡',
                            'direction': '给同学发过一条需要回复的信息（例如问小组进度或借笔记），等了约一周才收到一句很短的回复。先定最后回没回：本示范定为最后收到了。',
                            'studentTip': '学生换成自己真实等过很久的一次，并先定最后回没回。没有就不要编。不要挂收获。',
                            'alsoUsed': '本题单独用',
                            'openingEn': "I'd like to talk about a message I sent and did not get a reply to "
                                         'for a long time.',
                            'openingZh': '',
                            'cues': [{'cue': 'Who you sent it to',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'I sent it to a classmate of mine.',
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': 'We were in the same group for a course project. I '
                                                         'had his number from a group chat, so I just sent '
                                                         'him a quick message.',
                                                   'zh': ''}]},
                                     {'cue': 'What the message/email was about',
                                      'qtype': '事实陈述',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'The message was about borrowing his notes from a '
                                                         'lecture I missed.',
                                                   'zh': ''},
                                                  {'k': '来源或举例',
                                                   'en': 'I asked if he could send me a photo of his notes '
                                                         'or tell me what I missed. It was a simple request, '
                                                         'and I thought he would reply quickly.',
                                                   'zh': ''}]},
                                     {'cue': 'Whether you finally received the reply',
                                      'qtype': '对比或选边',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'Yes, I finally received the reply after about a '
                                                         'week.',
                                                   'zh': ''},
                                                  {'k': '原因或特点',
                                                   'en': 'It was a very short message, just a few words '
                                                         'saying he was busy and would send the notes later.',
                                                   'zh': ''}]},
                                     {'cue': 'And explain how you felt about the experience',
                                      'qtype': '喜好',
                                      'p1Steps': [{'k': '正面回答',
                                                   'en': 'While I was waiting, I felt anxious and a bit '
                                                         'helpless.',
                                                   'zh': ''},
                                                  {'k': '原因',
                                                   'en': 'I needed the reply to go on with the work, and I '
                                                         "didn't want to keep asking. So I just kept "
                                                         'checking my phone and hoping he would answer.',
                                                   'zh': ''}]}],
                            'spiritNum': 4,
                            'spiritSub': '',
                            'spiritNote': '第 4 类，约 30 秒',
                            'spiritZhSteps': ['当时又着急又无奈',
                                              '觉得自己该能处理好，可就是做不到，反而更急；越试越紧张',
                                              '不知道还要卡多久，只想快点结束；那时很难专心做别的事',
                                              '后来好一点，但还记得当时有多卡住'],
                            'spiritEn': 'At the time I felt quite frustrated, and a bit helpless. I kept '
                                        "thinking I should be able to handle it, but I just couldn't, and "
                                        'that made me more anxious. The more I tried, the more nervous I '
                                        "became. I didn't know how long it would take, so I just wanted the "
                                        'situation to be over. It was hard to focus on anything else at that '
                                        'point. Later I felt a bit better, but I still remember how stuck I '
                                        "was. That's how I felt about it.",
                            'gainEn': ''},
             '帮助他人': {'num': 46,
                      'title': '帮助他人',
                      'group': 'H\u3000经历卡',
                      'direction': '一次具体帮忙：例如在校园里帮同学搬东西，或帮不熟路的人找到教学楼。不是万能支教故事。示范默认另卡，不硬挂组 A。',
                      'studentTip': '只有确实帮过才说。示范给一次普通、具体的帮忙，学生换成自己真实的一次。不要编成宏大支教。',
                      'alsoUsed': '本题单独用',
                      'openingEn': "I'd like to talk about a time I helped someone.",
                      'openingZh': '',
                      'cues': [{'cue': 'Where you helped him/her',
                                'qtype': '事实陈述',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I helped a classmate on campus, near one of the teaching '
                                                   'buildings.',
                                             'zh': ''},
                                            {'k': '来源或举例',
                                             'en': 'I was just outside the entrance, on my way to class, and '
                                                   'I saw him.',
                                             'zh': ''}]},
                               {'cue': 'Why you helped',
                                'qtype': '观点',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I helped because he was carrying a heavy box of books '
                                                   'and looked like he was struggling.',
                                             'zh': ''},
                                            {'k': '原因',
                                             'en': 'He had to get them to a room on the second floor and '
                                                   "couldn't manage alone. So I offered to take one side.",
                                             'zh': ''}]},
                               {'cue': 'How you helped',
                                'qtype': '行为习惯',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I carried part of the load with him up the stairs.',
                                             'zh': ''},
                                            {'k': '时间线+行为描述',
                                             'en': 'I carried one end, we walked up, put it down, and he '
                                                   'said thanks.',
                                             'zh': ''}]},
                               {'cue': 'And explain how you felt about it',
                                'qtype': '喜好',
                                'p1Steps': [{'k': '正面回答',
                                             'en': "I was glad I could help, and it didn't take long, but it "
                                                   'was useful.',
                                             'zh': ''},
                                            {'k': '原因',
                                             'en': 'It felt good to make his day a bit easier.',
                                             'zh': ''}]}],
                      'spiritNum': 3,
                      'spiritSub': '',
                      'spiritNote': '第 3 类，约 30 秒',
                      'spiritZhSteps': ['对结果满意，觉得值得',
                                        '以前挺担心，不确定能不能成；有时甚至想过要不要放弃',
                                        '现在踏实了，不后悔花的时间；看到现在的样子，终于能放松下来享受结果',
                                        '回看也觉得这件事做对了'],
                      'spiritEn': "I'm happy with the result. It felt worth it. I used to worry about it a "
                                  "lot, and I wasn't sure it would work out. There were times when I "
                                  "wondered if I should just give up. Now I feel more settled, and I don't "
                                  'regret the time I spent on it. Looking at where things are today, I can '
                                  'finally relax and enjoy the outcome. When I look back, I can see it was '
                                  "the right thing to do. That's how I feel about it.",
                      'gainEn': 'After that, I felt I could handle this kind of thing a bit better. I became '
                                'more careful, and I also learned to deal with it instead of just getting '
                                "stuck. That's what I got from this experience."},
             '攒钱买特别物品': {'num': 47,
                         'title': '攒钱买特别物品',
                         'group': 'H\u3000经历卡',
                         'direction': '为买一件自己真正要用的特别物品而攒钱，示范一件结实的书包（或同类学习用品）。不要和组 A 的礼物材料绑死。可与好的购物服务写成同一次购物。',
                         'studentTip': '学生换成自己真正攒过钱去买的那件东西。不要写死品牌。',
                         'alsoUsed': '好的购物服务（若能写成同一次购物）',
                         'openingEn': "I'd like to talk about a special thing I saved money to buy.",
                         'openingZh': '',
                         'cues': [{'cue': 'What the special thing was',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'It was a sturdy backpack I needed for daily study and '
                                                      'short trips.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'I got it from a shop near my place.',
                                                'zh': ''}]},
                                  {'cue': 'Why you wanted to buy it',
                                   'qtype': '观点',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I wanted it because my old bag was worn out, and I '
                                                      'needed one that could hold my books and last longer.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': 'The old one had a broken zip, and things kept falling '
                                                      'out. So I saved for a stronger one.',
                                                'zh': ''}]},
                                  {'cue': 'How you saved money for it',
                                   'qtype': '行为习惯',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I cut down on small takeaway drinks and snacks for a '
                                                      'period, and I put that money aside until I had '
                                                      'enough.',
                                                'zh': ''},
                                               {'k': '时间线+行为描述',
                                                'en': 'I kept skipping small drinks and setting the money '
                                                      'aside.',
                                                'zh': ''}]},
                                  {'cue': 'And explain how you felt after buying it',
                                   'qtype': '喜好',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I felt it was worth it, because I use it almost every '
                                                      'day.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': 'It still looks good and holds everything I need.',
                                                'zh': ''}]}],
                         'spiritNum': 3,
                         'spiritSub': '',
                         'spiritNote': '第 3 类，约 30 秒',
                         'spiritZhSteps': ['对结果满意，觉得值得',
                                           '以前挺担心，不确定能不能成；有时甚至想过要不要放弃',
                                           '现在踏实了，不后悔花的时间；看到现在的样子，终于能放松下来享受结果',
                                           '回看也觉得这件事做对了'],
                         'spiritEn': "I'm happy with the result. It felt worth it. I used to worry about it "
                                     "a lot, and I wasn't sure it would work out. There were times when I "
                                     'wondered if I should just give up. Now I feel more settled, and I '
                                     "don't regret the time I spent on it. Looking at where things are "
                                     'today, I can finally relax and enjoy the outcome. When I look back, I '
                                     "can see it was the right thing to do. That's how I feel about it.",
                         'gainEn': 'After that, I felt I could handle this kind of thing a bit better. I '
                                   'became more careful, and I also learned to deal with it instead of just '
                                   "getting stuck. That's what I got from this experience."},
             '好的购物服务': {'num': 48,
                        'title': '好的购物服务',
                        'group': 'H\u3000经历卡',
                        'direction': '与攒钱题同一件书包、同一家店：店员帮我比较尺寸、看拉链和背带，服务清楚、不催。不要和组 A 礼物材料绑死。',
                        'studentTip': '学生换成自己真正遇到过的一次好的购物服务；若和攒钱是同一件物品，可共用。不要写死店名、城市名。',
                        'alsoUsed': '攒钱买特别物品（同一次购物）',
                        'openingEn': "I'd like to talk about a time I received good service in a shop.",
                        'openingZh': '',
                        'cues': [{'cue': 'Where the shop/store/company is',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'It was a shop in the city I live in now, a bag shop '
                                                     'that also sells a few everyday things.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': 'I found it because I was looking for a backpack, and a '
                                                     'friend of mine said the staff there were helpful.',
                                               'zh': ''}]},
                                 {'cue': 'When you went to the shop/store/company',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'I went there on the day I finally bought the backpack '
                                                     'I had saved for.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': 'I had been saving for a few months, so I went in the '
                                                     'afternoon when I had enough money.',
                                               'zh': ''}]},
                                 {'cue': 'What service you received from the staff',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'The staff helped me compare sizes, checked the zipper '
                                                     'and the straps, and did not rush me.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': 'They put two bags side by side and showed me the '
                                                     'difference, then they opened and closed the zipper a '
                                                     'few times to check it.',
                                               'zh': ''}]},
                                 {'cue': 'And explain how you felt about the service',
                                  'qtype': '喜好',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'I felt the service was careful and useful, and I left '
                                                     'with the right bag.',
                                               'zh': ''},
                                              {'k': '原因',
                                               'en': 'I liked that they took time to explain things, so I '
                                                     "didn't feel pushed to buy quickly.",
                                               'zh': ''}]}],
                        'spiritNum': 3,
                        'spiritSub': '',
                        'spiritNote': '第 3 类，约 30 秒',
                        'spiritZhSteps': ['对结果满意，觉得值得',
                                          '以前挺担心，不确定能不能成；有时甚至想过要不要放弃',
                                          '现在踏实了，不后悔花的时间；看到现在的样子，终于能放松下来享受结果',
                                          '回看也觉得这件事做对了'],
                        'spiritEn': "I'm happy with the result. It felt worth it. I used to worry about it a "
                                    "lot, and I wasn't sure it would work out. There were times when I "
                                    "wondered if I should just give up. Now I feel more settled, and I don't "
                                    'regret the time I spent on it. Looking at where things are today, I can '
                                    'finally relax and enjoy the outcome. When I look back, I can see it was '
                                    "the right thing to do. That's how I feel about it.",
                        'gainEn': ''},
             '近期改变': {'num': 49,
                      'title': '近期改变',
                      'group': 'H\u3000经历卡',
                      'direction': '一次确实正向、但不是组 C 节约时间那件事的小改变：示范晚饭后开始走一小段路。',
                      'studentTip': '学生换成自己近期真正做过、且方向是正向的小改变。不要写成把笔记放进设备里那件事，也不要写成不正向的改变。',
                      'alsoUsed': '改变重要想法（若看法变化与「短走也算锻炼」有关，可有条件共用，但仍按本题小问说）',
                      'openingEn': "I'd like to talk about a change I made recently.",
                      'openingZh': '',
                      'cues': [{'cue': 'What the change was',
                                'qtype': '事实陈述',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I started taking a short walk after dinner.',
                                             'zh': ''},
                                            {'k': '来源或举例',
                                             'en': "It's a simple thing, but it's different from how I used "
                                                   'to spend my evenings.',
                                             'zh': ''}]},
                               {'cue': 'What caused the change',
                                'qtype': '观点',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I often sat too long in the evening and felt tired, and '
                                                   'a family member suggested a short walk.',
                                             'zh': ''},
                                            {'k': '原因',
                                             'en': 'They said even ten minutes outside might help me feel '
                                                   "less sleepy, so I thought I'd try it.",
                                             'zh': ''}]},
                               {'cue': 'What you did for the change',
                                'qtype': '行为习惯',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I began to go out for about 15 to 20 minutes after '
                                                   'dinner, on a path near where I live, a few times a week.',
                                             'zh': ''},
                                            {'k': '时间线+行为描述',
                                             'en': 'At first I only went twice a week, then after a couple '
                                                   'of weeks I started going more often.',
                                             'zh': ''}]},
                               {'cue': 'And explain how you feel about the change',
                                'qtype': '喜好',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'It is a small change, but I feel better and I want to '
                                                   'keep it.',
                                             'zh': ''},
                                            {'k': '原因',
                                             'en': "I sleep a bit better, and I like that it doesn't take "
                                                   'much time.',
                                             'zh': ''}]}],
                      'spiritNum': 3,
                      'spiritSub': '',
                      'spiritNote': '第 3 类，约 30 秒',
                      'spiritZhSteps': ['对结果满意，觉得值得',
                                        '以前挺担心，不确定能不能成；有时甚至想过要不要放弃',
                                        '现在踏实了，不后悔花的时间；看到现在的样子，终于能放松下来享受结果',
                                        '回看也觉得这件事做对了'],
                      'spiritEn': "I'm happy with the result. It felt worth it. I used to worry about it a "
                                  "lot, and I wasn't sure it would work out. There were times when I "
                                  "wondered if I should just give up. Now I feel more settled, and I don't "
                                  'regret the time I spent on it. Looking at where things are today, I can '
                                  'finally relax and enjoy the outcome. When I look back, I can see it was '
                                  "the right thing to do. That's how I feel about it.",
                      'gainEn': 'After that, I felt I could handle this kind of thing a bit better. I became '
                                'more careful, and I also learned to deal with it instead of just getting '
                                "stuck. That's what I got from this experience."},
             '近期改变的计划': {'num': 50,
                         'title': '近期改变的计划',
                         'group': 'H\u3000经历卡',
                         'direction': '近期改变的计划：本来周日和同学去看展览或看电影，后来家里临时需要我留下，只能改计划。不要写成组 E 那趟出行。当时是无奈的。',
                         'studentTip': '学生换成自己真正改过的一次计划。不要写成那趟还想再去的旅行。',
                         'alsoUsed': '本题单独用',
                         'openingEn': "I'd like to talk about a time I had to change my plan recently.",
                         'openingZh': '',
                         'cues': [{'cue': 'When this happened',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'It happened one recent weekend, on a Sunday.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': "I remember the day because I'd already checked the "
                                                      'opening times of a museum near my place. My classmate '
                                                      'and I had agreed to meet in the afternoon.',
                                                'zh': ''}]},
                                  {'cue': 'What made you change the plan',
                                   'qtype': '观点',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I had planned to go to a museum or a cinema with a '
                                                      'classmate, but my family needed me to stay at home '
                                                      'and help.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': 'So I had to change the plan. Nobody was angry, but '
                                                      'the timing was bad, because everything was already '
                                                      'set for that afternoon.',
                                                'zh': ''}]},
                                  {'cue': 'What the new plan was',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I stayed in and helped at home, and I told my '
                                                      'classmate we would find another day.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'I sent her a quick message that morning so she '
                                                      "wouldn't wait for me. Then I spent the afternoon "
                                                      'helping my family, and we agreed to look at another '
                                                      'weekend.',
                                                'zh': ''}]},
                                  {'cue': 'And how you felt about the change',
                                   'qtype': '喜好',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'At the time I felt frustrated and a bit helpless.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': "I'd already planned the whole day, so it was hard to "
                                                      'drop it. I knew staying home was right, but I still '
                                                      'felt a bit stuck.',
                                                'zh': ''}]}],
                         'spiritNum': 4,
                         'spiritSub': '',
                         'spiritNote': '第 4 类，约 30 秒',
                         'spiritZhSteps': ['当时又着急又无奈',
                                           '觉得自己该能处理好，可就是做不到，反而更急；越试越紧张',
                                           '不知道还要卡多久，只想快点结束；那时很难专心做别的事',
                                           '后来好一点，但还记得当时有多卡住'],
                         'spiritEn': 'At the time I felt quite frustrated, and a bit helpless. I kept '
                                     "thinking I should be able to handle it, but I just couldn't, and that "
                                     'made me more anxious. The more I tried, the more nervous I became. I '
                                     "didn't know how long it would take, so I just wanted the situation to "
                                     'be over. It was hard to focus on anything else at that point. Later I '
                                     "felt a bit better, but I still remember how stuck I was. That's how I "
                                     'felt about it.',
                         'gainEn': ''},
             '改变重要想法': {'num': 51,
                        'title': '改变重要想法',
                        'group': 'H\u3000经历卡',
                        'direction': '改变过一个重要想法：以前觉得每天走一小段不算锻炼，只有去健身房才算；后来试了晚饭后短走，才改了这个看法。不要默认塞进组 C 的学习决定。',
                        'studentTip': '学生换成自己真正改过的重要想法。不要写成「把课学好、不只为考试」那件事，除非那真是学生自己的看法变化。',
                        'alsoUsed': '近期改变（晚饭后短走；看法题仍要按本题小问说）',
                        'openingEn': "I'd like to talk about a time I changed an important opinion.",
                        'openingZh': '',
                        'cues': [{'cue': 'When you changed your opinion',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'It happened recently, after I had tried evening walks '
                                                     'for a few weeks.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': 'A friend suggested it, so I tried it after dinner, and '
                                                     'then my view started to change.',
                                               'zh': ''}]},
                                 {'cue': 'What the original opinion was',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'I used to think a short daily walk was useless, and '
                                                     'only a gym session counted as real exercise.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': 'I picked that idea up from people around me who talked '
                                                     'about the gym.',
                                               'zh': ''}]},
                                 {'cue': 'Why you changed it',
                                  'qtype': '观点',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'After evening walks I was less tired, so my old idea '
                                                     'was too narrow.',
                                               'zh': ''},
                                              {'k': '原因',
                                               'en': 'It fit into my day and I could stick with it.',
                                               'zh': ''}]},
                                 {'cue': 'And explain how you felt about the experience',
                                  'qtype': '喜好',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'I was glad I changed my mind, and I did not feel I had '
                                                     'wasted the time.',
                                               'zh': ''},
                                              {'k': '原因',
                                               'en': 'It was a small change, but it made my evenings feel '
                                                     'better.',
                                               'zh': ''}]}],
                        'spiritNum': 3,
                        'spiritSub': '',
                        'spiritNote': '第 3 类，约 30 秒',
                        'spiritZhSteps': ['对结果满意，觉得值得',
                                          '以前挺担心，不确定能不能成；有时甚至想过要不要放弃',
                                          '现在踏实了，不后悔花的时间；看到现在的样子，终于能放松下来享受结果',
                                          '回看也觉得这件事做对了'],
                        'spiritEn': "I'm happy with the result. It felt worth it. I used to worry about it a "
                                    "lot, and I wasn't sure it would work out. There were times when I "
                                    "wondered if I should just give up. Now I feel more settled, and I don't "
                                    'regret the time I spent on it. Looking at where things are today, I can '
                                    'finally relax and enjoy the outcome. When I look back, I can see it was '
                                    "the right thing to do. That's how I feel about it.",
                        'gainEn': 'After that, I felt I could handle this kind of thing a bit better. I '
                                  'became more careful, and I also learned to deal with it instead of just '
                                  "getting stuck. That's what I got from this experience."},
             '早起经历': {'num': 52,
                      'title': '早起经历',
                      'group': 'H\u3000经历卡',
                      'direction': '复用「不喜欢的短途旅行」那次周六早起赶火车看家人。不要把早起写进组 B 或组 E 的默认故事。',
                      'studentTip': '学生若没有这次早起，就换成自己真实为某一件事早起的一次。本示范挂到看家人的短途卡。',
                      'alsoUsed': '不喜欢的短途旅行（同一趟周六早起赶火车）',
                      'openingEn': "I'd like to talk about a time I got up early.",
                      'openingZh': '',
                      'cues': [{'cue': 'When it was',
                                'qtype': '事实陈述',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'It was a Saturday morning, when I had to take the early '
                                                   'train to visit my grandparents in a nearby town.',
                                             'zh': ''},
                                            {'k': '来源或举例',
                                             'en': "That was the same short trip I didn't really enjoy. I "
                                                   'remember it was still dark outside when I left my room.',
                                             'zh': ''}]},
                               {'cue': 'What you did',
                                'qtype': '行为习惯',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I got up around six, got ready quickly, and went to the '
                                                   'station.',
                                             'zh': ''},
                                            {'k': '时间线+行为描述',
                                             'en': "I didn't have much time, so I just washed my face, put "
                                                   'on some clothes, and grabbed my bag. Then I walked to '
                                                   'the station and waited for the train.',
                                             'zh': ''}]},
                               {'cue': 'Why you got up early',
                                'qtype': '观点',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I needed to catch that train so I could arrive before '
                                                   'lunch.',
                                             'zh': ''},
                                            {'k': '原因',
                                             'en': 'My family wanted me to visit, and the next train would '
                                                   'have been too late. So I had no choice but to get up '
                                                   'early.',
                                             'zh': ''}]},
                               {'cue': 'And how you felt about it',
                                'qtype': '喜好',
                                'p1Steps': [{'k': '正面回答', 'en': 'I felt tired and a bit helpless.', 'zh': ''},
                                            {'k': '原因',
                                             'en': 'Because it was so early and I would rather have stayed '
                                                   "in bed. I just wanted to sleep more, but I couldn't.",
                                             'zh': ''}]}],
                      'spiritNum': 4,
                      'spiritSub': '',
                      'spiritNote': '第 4 类，约 30 秒',
                      'spiritZhSteps': ['当时又着急又无奈',
                                        '觉得自己该能处理好，可就是做不到，反而更急；越试越紧张',
                                        '不知道还要卡多久，只想快点结束；那时很难专心做别的事',
                                        '后来好一点，但还记得当时有多卡住'],
                      'spiritEn': 'At the time I felt quite frustrated, and a bit helpless. I kept thinking '
                                  "I should be able to handle it, but I just couldn't, and that made me more "
                                  "anxious. The more I tried, the more nervous I became. I didn't know how "
                                  'long it would take, so I just wanted the situation to be over. It was '
                                  'hard to focus on anything else at that point. Later I felt a bit better, '
                                  "but I still remember how stuck I was. That's how I felt about it.",
                      'gainEn': ''},
             '去过的无聊地方': {'num': 53,
                         'title': '去过的无聊地方',
                         'group': 'H\u3000经历卡',
                         'direction': '去过的无聊地方：不能是喜欢的图书馆，也不能是组 F 的公园。示范一家和家人去过的大型家具或家居市场，走很久却没什么可做。',
                         'studentTip': '学生换成自己真正去过、觉得无聊的地方。不要写成图书馆或常去的公园。不要挂收获。',
                         'alsoUsed': '本题单独用',
                         'openingEn': "I'd like to talk about a boring place I have been to.",
                         'openingZh': '',
                         'cues': [{'cue': 'Where it is',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'It was a large furniture or home-goods market.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'I went there with a family member. It was a big '
                                                      'warehouse-style place with lots of sofas and tables, '
                                                      'and the whole space felt huge and a bit empty.',
                                                'zh': ''}]},
                                  {'cue': 'Who you went there with',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I went there with a family member.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'We went together because they needed to look for '
                                                      'something for the house. I just tagged along, and I '
                                                      "didn't really have anything of my own to buy.",
                                                'zh': ''}]},
                                  {'cue': 'What you did there',
                                   'qtype': '行为习惯',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'We walked around for a long time, looked at things I '
                                                      'did not need, and I mostly waited.',
                                                'zh': ''},
                                               {'k': '时间线+行为描述',
                                                'en': 'After that, we went through different sections, and I '
                                                      'just followed and looked at the same kind of stuff. '
                                                      'Then I sat on a sofa and waited while they kept '
                                                      'looking, and that part felt really long.',
                                                'zh': ''}]},
                                  {'cue': 'And explain why you think it is a boring place',
                                   'qtype': '观点',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I think it is boring because there was little for me '
                                                      'to do, and time felt slow.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': 'I would not really want to go again. It was just not '
                                                      'interesting for me.',
                                                'zh': ''}]}],
                         'spiritNum': 5,
                         'spiritSub': '',
                         'spiritNote': '第 5 类，约 30 秒',
                         'spiritZhSteps': ['觉得无聊，不想再来一次',
                                           '老看时间，感觉没完没了，其实时间并没有那么长；没什么能吸引我，注意力老是跑掉',
                                           '满脑子想做别的，只想快点结束；更想待在能真正享受的地方',
                                           '事后也觉得不值，所以不喜欢'],
                         'spiritEn': "I'm often bored, and I wouldn't really want to do this again. I keep "
                                     "looking at the time, and it feels like it's going on forever, even "
                                     "when it isn't actually that long. Nothing really holds my attention, "
                                     "so my mind keeps wandering. I start thinking about other things I'd "
                                     "rather do, and I just want it to be over. I'd much rather be somewhere "
                                     "I can actually enjoy myself. Afterwards I usually feel it wasn't worth "
                                     "my time. That's why I don't really like it.",
                         'gainEn': ''},
             '读起来开心的书': {'num': 54,
                         'title': '读起来开心的书',
                         'group': 'I\u3000作品卡',
                         'direction': '一本读起来开心的书：示范一本关于日常生活或校园生活的故事书。不要往没有动物的书里硬加动物；默认与下一题不是同一本。',
                         'studentTip': '书名用通称即可，学生换成自己真正读过、读起来开心的书，不要全班背同一本死书名。',
                         'alsoUsed': '本题单独用（默认与「包含动物的故事或书」不是同一本）',
                         'openingEn': "I'd like to talk about a book that made me happy.",
                         'openingZh': '',
                         'cues': [{'cue': 'What kind of book it was',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'It was a story book, a novel about everyday school '
                                                      'life.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'I found it on a shelf in our classroom, and the cover '
                                                      "looked simple and friendly. It's not a famous book, "
                                                      'just a story about ordinary days.',
                                                'zh': ''}]},
                                  {'cue': 'What it was about',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'It was about a young person dealing with normal days, '
                                                      'friends and family, in a warm and simple way.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'The story follows small events like going to class, '
                                                      'eating with family, and talking with friends. There '
                                                      'are no big dramas, just quiet moments that feel real.',
                                                'zh': ''}]},
                                  {'cue': 'Why you read it',
                                   'qtype': '观点',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I read it because a classmate recommended it to me.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': 'She said it was light and easy, and I wanted '
                                                      'something relaxing after a busy week. So I borrowed '
                                                      'it from her and started reading that evening.',
                                                'zh': ''}]},
                                  {'cue': 'And explain why it made you happy',
                                   'qtype': '喜好',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'It made me happy because it was easy to follow and it '
                                                      'felt warm, not heavy.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': 'I could read a few pages and feel calm, and the '
                                                      "simple style kept me smiling. I didn't have to think "
                                                      'too hard, and that was exactly what I needed.',
                                                'zh': ''}]}],
                         'spiritNum': 1,
                         'spiritSub': '',
                         'spiritNote': '第 1 类，约 30 秒',
                         'spiritZhSteps': ['喜欢这里',
                                           '一到就放松，能暂时忘掉平时的压力，也不用赶',
                                           '离开时这感觉还在，已经想再来；忙的时候想起来也会心情变好',
                                           '所以我喜欢，还想再去'],
                         'spiritEn': "I really like it. Whenever I'm there, I feel relaxed, and I can forget "
                                     "about my usual stress for a while. I don't have to rush, and my mind "
                                     'feels clearer than it does on a normal day. When I leave, I already '
                                     'want to go again, because that easy feeling stays with me for a bit. '
                                     'Even on a busy day, just thinking about it can put me in a better mood '
                                     "and make me smile. That's why I enjoy it, and that's why I'd like to "
                                     'go back.',
                         'gainEn': ''},
             '包含动物的故事或书': {'num': 55,
                           'title': '包含动物的故事或书',
                           'group': 'I\u3000作品卡',
                           'direction': '另一本包含动物的故事或书：示范一个关于狗或猫和主人的故事。不要和上一本硬合成一本，除非那本开心的书里真有动物。',
                           'studentTip': '学生换成自己真正读过、里面确实有动物的故事或书。没有读过就不要编。',
                           'alsoUsed': '本题单独用（默认与「读起来开心的书」不是同一本）',
                           'openingEn': "I'd like to talk about a story or a book that has animals in it.",
                           'openingZh': '',
                           'cues': [{'cue': 'What animals are in it',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'There is a dog in it, and the story is about the '
                                                        'dog and its owner.',
                                                  'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': 'The dog is a normal family pet, not a hero or '
                                                        'anything like that. It just follows the owner '
                                                        'around and shares everyday moments with them.',
                                                  'zh': ''}]},
                                    {'cue': 'What the story/book is about',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': "It's about how the dog and the owner spend ordinary "
                                                        'days, and how the dog matters to the family.',
                                                  'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': 'They go for walks, eat together, and have small '
                                                        'routines at home. The story shows the dog as part '
                                                        'of the family, not as a science topic.',
                                                  'zh': ''}]},
                                    {'cue': 'Why you read the story/book',
                                     'qtype': '观点',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'I read it because I like animal stories, and a '
                                                        'friend also said it was good.',
                                                  'zh': ''},
                                                 {'k': '原因',
                                                  'en': 'I usually enjoy stories with pets, so I picked it '
                                                        "up when I saw it. My friend's recommendation made "
                                                        'me start it sooner.',
                                                  'zh': ''}]},
                                    {'cue': 'And explain what you think of this story/book',
                                     'qtype': '喜好',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'I enjoy it because it is warm and easy to follow.',
                                                  'zh': ''},
                                                 {'k': '原因',
                                                  'en': 'The language is simple, and the story moves at a '
                                                        'gentle pace. I can read it before bed and feel '
                                                        'relaxed.',
                                                  'zh': ''}]}],
                           'spiritNum': 1,
                           'spiritSub': '',
                           'spiritNote': '第 1 类，约 30 秒',
                           'spiritZhSteps': ['喜欢这里',
                                             '一到就放松，能暂时忘掉平时的压力，也不用赶',
                                             '离开时这感觉还在，已经想再来；忙的时候想起来也会心情变好',
                                             '所以我喜欢，还想再去'],
                           'spiritEn': "I really like it. Whenever I'm there, I feel relaxed, and I can "
                                       "forget about my usual stress for a while. I don't have to rush, and "
                                       'my mind feels clearer than it does on a normal day. When I leave, I '
                                       'already want to go again, because that easy feeling stays with me '
                                       'for a bit. Even on a busy day, just thinking about it can put me in '
                                       "a better mood and make me smile. That's why I enjoy it, and that's "
                                       "why I'd like to go back.",
                           'gainEn': ''},
             '不喜欢的电影': {'num': 56,
                        'title': '不喜欢的电影',
                        'group': 'I\u3000作品卡',
                        'direction': '一部不喜欢的电影：节奏慢、情节跟不上，看完觉得不值。不要挂收获。',
                        'studentTip': '学生换成自己真正看过但不喜欢的电影。不要写死必须全班背的片名；可用通称。',
                        'alsoUsed': '本题单独用',
                        'openingEn': "I'd like to talk about a film I don't like.",
                        'openingZh': '',
                        'cues': [{'cue': 'When you watched it',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'I watched it one evening last year, during a holiday.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': 'It was a quiet night and I had some free time, so I '
                                                     'decided to put on a film. I just wanted something easy '
                                                     'to watch before bed.',
                                               'zh': ''}]},
                                 {'cue': 'Where you watched it',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'I watched it at home on a screen.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': 'I sat on the sofa with a blanket and watched it on my '
                                                     'laptop. Nobody else was in the room, so I had it all '
                                                     'to myself.',
                                               'zh': ''}]},
                                 {'cue': 'What it was about',
                                  'qtype': '事实陈述',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': 'It was a long film that was supposed to be a story '
                                                     'about people in a new place, but the plot was slow and '
                                                     'hard to follow.',
                                               'zh': ''},
                                              {'k': '来源或举例',
                                               'en': 'The story moved very slowly, and I often lost track of '
                                                     'what was happening. A few times I had to go back and '
                                                     "check what I'd missed.",
                                               'zh': ''}]},
                                 {'cue': 'And explain why don’t like it',
                                  'qtype': '喜好',
                                  'p1Steps': [{'k': '正面回答',
                                               'en': "I don't like it because it felt long and boring, and I "
                                                     'kept looking at the time.',
                                               'zh': ''},
                                              {'k': '原因',
                                               'en': "I wouldn't want to watch it again, and by the end I "
                                                     "felt it wasn't worth the time. I was just glad when it "
                                                     'finished.',
                                               'zh': ''}]}],
                        'spiritNum': 5,
                        'spiritSub': '',
                        'spiritNote': '第 5 类，约 30 秒',
                        'spiritZhSteps': ['觉得无聊，不想再来一次',
                                          '老看时间，感觉没完没了，其实时间并没有那么长；没什么能吸引我，注意力老是跑掉',
                                          '满脑子想做别的，只想快点结束；更想待在能真正享受的地方',
                                          '事后也觉得不值，所以不喜欢'],
                        'spiritEn': "I'm often bored, and I wouldn't really want to do this again. I keep "
                                    "looking at the time, and it feels like it's going on forever, even when "
                                    "it isn't actually that long. Nothing really holds my attention, so my "
                                    "mind keeps wandering. I start thinking about other things I'd rather "
                                    "do, and I just want it to be over. I'd much rather be somewhere I can "
                                    "actually enjoy myself. Afterwards I usually feel it wasn't worth my "
                                    "time. That's why I don't really like it.",
                        'gainEn': ''},
             '有趣视频': {'num': 57,
                      'title': '有趣视频',
                      'group': 'I\u3000作品卡',
                      'direction': '某一条具体的有趣视频：例如同学推荐的一条教简单家常菜的短视频。不要和「浪费时间刷短视频」混成同一题。',
                      'studentTip': '学生换成自己真正看过、觉得有趣的那一条，不要写成刷得很久的信息流。',
                      'alsoUsed': '本题单独用（不要和浪费时间的活动写成同一条）',
                      'openingEn': "I'd like to talk about an interesting video I watched.",
                      'openingZh': '',
                      'cues': [{'cue': 'When and where you watched it',
                                'qtype': '事实陈述',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I watched it one evening on my phone, at home in my '
                                                   'room.',
                                             'zh': ''},
                                            {'k': '来源或举例',
                                             'en': 'I was relaxing after dinner and scrolling through my '
                                                   'phone when I found it. It popped up in my feed, so I '
                                                   'stopped and watched the whole thing.',
                                             'zh': ''}]},
                               {'cue': 'What it is about',
                                'qtype': '事实陈述',
                                'p1Steps': [{'k': '正面回答',
                                             'en': "It's a short video where someone shows how to cook a "
                                                   'simple everyday dish, step by step.',
                                             'zh': ''},
                                            {'k': '来源或举例',
                                             'en': 'The person explains each step clearly, from preparing '
                                                   "the ingredients to the final dish. There's no fancy "
                                                   'equipment, just a normal kitchen.',
                                             'zh': ''}]},
                               {'cue': 'Why you watched it',
                                'qtype': '观点',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I watched it because a classmate recommended it, and I '
                                                   'wanted to see how the dish was made.',
                                             'zh': ''},
                                            {'k': '原因',
                                             'en': "She said it was easy to follow, so I thought I'd give it "
                                                   "a try. I'd never cooked that dish before, so I was "
                                                   'curious.',
                                             'zh': ''}]},
                               {'cue': 'And explain how you feel about it',
                                'qtype': '喜好',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I found it clear and interesting, and I would watch this '
                                                   'kind of video again.',
                                             'zh': ''},
                                            {'k': '原因',
                                             'en': 'It was useful, so I saved it to watch later. I even '
                                                   'tried the dish myself the next weekend, and it turned '
                                                   'out pretty well.',
                                             'zh': ''}]}],
                      'spiritNum': 1,
                      'spiritSub': '',
                      'spiritNote': '第 1 类，约 30 秒',
                      'spiritZhSteps': ['喜欢这里',
                                        '一到就放松，能暂时忘掉平时的压力，也不用赶',
                                        '离开时这感觉还在，已经想再来；忙的时候想起来也会心情变好',
                                        '所以我喜欢，还想再去'],
                      'spiritEn': "I really like it. Whenever I'm there, I feel relaxed, and I can forget "
                                  "about my usual stress for a while. I don't have to rush, and my mind "
                                  'feels clearer than it does on a normal day. When I leave, I already want '
                                  'to go again, because that easy feeling stays with me for a bit. Even on a '
                                  'busy day, just thinking about it can put me in a better mood and make me '
                                  "smile. That's why I enjoy it, and that's why I'd like to go back.",
                      'gainEn': ''},
             '看过的名人采访': {'num': 58,
                         'title': '看过的名人采访',
                         'group': 'I\u3000作品卡',
                         'direction': '看过的名人采访：示范一位著名运动员谈训练或日常生活的采访（通称）。与下一题默认不是同一个名人。',
                         'studentTip': '用通称，如 a well-known athlete，学生换成自己真正看过的采访对象。不要编没看过的采访内容。',
                         'alsoUsed': '本题单独用（默认与「名人出演的广告」不是同一人；同一人才只能共用人物介绍）',
                         'openingEn': "I'd like to talk about an interview with a famous person that I "
                                      'watched.',
                         'openingZh': '',
                         'cues': [{'cue': 'Who the famous person was',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'The famous person was a well-known athlete.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': "I've seen this person compete on TV a few times, so "
                                                      'when the interview popped up in my feed, I clicked on '
                                                      "it. I don't follow sports closely, but I knew the "
                                                      'face.',
                                                'zh': ''}]},
                                  {'cue': 'What the interview was about',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'The interview was mostly about training and daily '
                                                      'life.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'The athlete talked about getting up early, doing the '
                                                      'same drills again and again, and how they switch off '
                                                      'in the evening. There was also a short part about '
                                                      'handling pressure.',
                                                'zh': ''}]},
                                  {'cue': 'When and where you watched the interview',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I watched it online, one evening at home.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'I was on my phone after dinner, and the video came up '
                                                      'on a news app. I watched the whole thing on the sofa '
                                                      'with a cup of tea.',
                                                'zh': ''}]},
                                  {'cue': 'And explain how you felt about the interview',
                                   'qtype': '喜好',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I found it interesting and easy to follow, and I '
                                                      'liked hearing the person talk in a more ordinary way.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': "It didn't feel like a big performance, just someone "
                                                      "explaining their day, so I stayed until the end. I'd "
                                                      'happily watch another one like that.',
                                                'zh': ''}]}],
                         'spiritNum': 1,
                         'spiritSub': '',
                         'spiritNote': '第 1 类，约 30 秒',
                         'spiritZhSteps': ['喜欢这里',
                                           '一到就放松，能暂时忘掉平时的压力，也不用赶',
                                           '离开时这感觉还在，已经想再来；忙的时候想起来也会心情变好',
                                           '所以我喜欢，还想再去'],
                         'spiritEn': "I really like it. Whenever I'm there, I feel relaxed, and I can forget "
                                     "about my usual stress for a while. I don't have to rush, and my mind "
                                     'feels clearer than it does on a normal day. When I leave, I already '
                                     'want to go again, because that easy feeling stays with me for a bit. '
                                     'Even on a busy day, just thinking about it can put me in a better mood '
                                     "and make me smile. That's why I enjoy it, and that's why I'd like to "
                                     'go back.',
                         'gainEn': ''},
             '名人出演的广告': {'num': 59,
                         'title': '名人出演的广告',
                         'group': 'I\u3000作品卡',
                         'direction': '名人出演的广告：示范一位著名演员出演的饮料或日常用品广告。与采访题默认不是同一人。',
                         'studentTip': '用通称，如 a well-known actor，学生换成自己真正看过的广告。不要写死品牌名到像在做广告文案。',
                         'alsoUsed': '本题单独用（默认与「看过的名人采访」不是同一人）',
                         'openingEn': "I'd like to talk about an advertisement that a famous person appeared "
                                      'in.',
                         'openingZh': '',
                         'cues': [{'cue': 'Who the person is',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'The person is a well-known actor.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': "I've seen this actor in a few films, so the face is "
                                                      'very familiar to me. This is a different person from '
                                                      'the athlete in the interview I just talked about.',
                                                'zh': ''}]},
                                  {'cue': 'Where you can see it',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I can see it on TV, and also on a screen in a station '
                                                      'near my office.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'It comes on during the ad break in the evening, and '
                                                      "I've also noticed it on a big screen while I was "
                                                      'waiting for a train.',
                                                'zh': ''}]},
                                  {'cue': 'What the advertisement is about',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': "It's a short advert for a drink.",
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'The actor appears, says a few lines about how '
                                                      "refreshing it is, and then it's over. There's no big "
                                                      'story, just the person and the product.',
                                                'zh': ''}]},
                                  {'cue': 'And explain how you feel about the advertisement',
                                   'qtype': '喜好',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I remember the ad mainly because of the person, and I '
                                                      "don't mind watching it, though I know it is just an "
                                                      'advert.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': 'The actor makes it more fun than the usual ones, so I '
                                                      "don't reach for the remote.",
                                                'zh': ''}]}],
                         'spiritNum': 1,
                         'spiritSub': '',
                         'spiritNote': '第 1 类，约 30 秒',
                         'spiritZhSteps': ['喜欢这里',
                                           '一到就放松，能暂时忘掉平时的压力，也不用赶',
                                           '离开时这感觉还在，已经想再来；忙的时候想起来也会心情变好',
                                           '所以我喜欢，还想再去'],
                         'spiritEn': "I really like it. Whenever I'm there, I feel relaxed, and I can forget "
                                     "about my usual stress for a while. I don't have to rush, and my mind "
                                     'feels clearer than it does on a normal day. When I leave, I already '
                                     'want to go again, because that easy feeling stays with me for a bit. '
                                     'Even on a busy day, just thinking about it can put me in a better mood '
                                     "and make me smile. That's why I enjoy it, and that's why I'd like to "
                                     'go back.',
                         'gainEn': ''},
             '当地新闻': {'num': 60,
                      'title': '当地新闻',
                      'group': 'I\u3000作品卡',
                      'direction': '一条当地新闻：例如附近将新开或调整一条公交线路。尾问是人们为什么关心，不要改成我的心情。不要挂收获。',
                      'studentTip': '学生换成自己真正看过或听过的当地新闻。不要写死城市名。不要挂收获。',
                      'alsoUsed': '本题单独用',
                      'openingEn': "I'd like to talk about a piece of local news I saw or heard.",
                      'openingZh': '',
                      'cues': [{'cue': 'What it was about',
                                'qtype': '事实陈述',
                                'p1Steps': [{'k': '正面回答',
                                             'en': "It was about a new bus route that's going to open near "
                                                   'where I live.',
                                             'zh': ''},
                                            {'k': '来源或举例',
                                             'en': 'The route connects my neighbourhood to the town centre, '
                                                   "and it's supposed to start next month. So it's a "
                                                   'practical change for people around here.',
                                             'zh': ''}]},
                               {'cue': 'Where you saw/heard it',
                                'qtype': '事实陈述',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'I saw it on a local news page online.',
                                             'zh': ''},
                                            {'k': '来源或举例',
                                             'en': 'I check that page most mornings, and there was a short '
                                                   'article with a map of the new route. A friend of mine '
                                                   'also sent me the link.',
                                             'zh': ''}]},
                               {'cue': 'Who was involved',
                                'qtype': '事实陈述',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'Local residents were involved, and also the people who '
                                                   'run the bus service and the local office.',
                                             'zh': ''},
                                            {'k': '来源或举例',
                                             'en': 'The residents had asked for a better connection for a '
                                                   'while, and the bus company worked with the local office '
                                                   'to plan it. So it was a joint thing.',
                                             'zh': ''}]},
                               {'cue': 'And explain why people were interested in it',
                                'qtype': '观点',
                                'p1Steps': [{'k': '正面回答',
                                             'en': 'People were interested because it would change how they '
                                                   'travel every day, so they had a real reason to care.',
                                             'zh': ''},
                                            {'k': '原因',
                                             'en': 'For some, it means a shorter walk to the bus stop, and '
                                                   "for others it's about getting to work or school more "
                                                   "easily. That's why the news spread quickly.",
                                             'zh': ''}]}],
                      'spiritNum': 8,
                      'spiritSub': '8B',
                      'spiritNote': '8B，约 30 秒',
                      'spiritZhSteps': ['他们这样做，是因为这对他们有意义，也适合那个场合',
                                        '不是随便做的，人们有理由在意；背后往往有和他们生活或价值观相关的东西',
                                        '这么看就很自然，也不难理解；换作同样的处境，很多人也会有同感',
                                        '所以人们才会关心'],
                      'spiritEn': 'I think they do it because it means something to them, and it fits that '
                                  "situation or that occasion. It isn't just a random choice; people have a "
                                  'reason to care about it. There is usually something behind it that '
                                  'connects with their own lives or values. When you look at it that way, it '
                                  "feels natural that they would do this, and it isn't hard to understand. "
                                  "In the same position, I think many people would feel the same way. That's "
                                  'why people care about it.',
                      'gainEn': ''},
             '保护环境的法律': {'num': 61,
                         'title': '保护环境的法律',
                         'group': 'J\u3000说理卡',
                         'direction': '已经存在的环保法（卡 Y）：示范垃圾分类。不要保证立法效果，不要挂收获。',
                         'studentTip': '示范垃圾分类，学生可换成自己真正了解的、已经存在的环保规定。不要和希望新颁布的法写成同一条。',
                         'alsoUsed': '本题单独用（卡 Y，已有规定；不要和卡 Z、另一条希望颁布的环保规定混用）',
                         'openingEn': "I'd like to talk about a law that protects the environment.",
                         'openingZh': '',
                         'cues': [{'cue': 'What it is',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': "It's a waste-sorting rule that already exists, and it "
                                                      'asks people to separate rubbish into different bins.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'There are usually three bins: one for food waste, one '
                                                      'for recyclable things, and one for other waste. So '
                                                      "it's simple, but you have to pay attention.",
                                                'zh': ''}]},
                                  {'cue': 'How you first learned about it',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I first learned about it when I saw the bins in my '
                                                      'building, and a notice explained what goes where.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'A family member also showed me which bin to use for '
                                                      'what. So I picked it up quickly.',
                                                'zh': ''}]},
                                  {'cue': 'Who benefits from it',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'People in the community benefit, and also the people '
                                                      'who have to deal with the waste.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'If more people follow it, the place can be a bit '
                                                      'cleaner, and the waste workers have an easier job. So '
                                                      "it's good for everyone nearby.",
                                                'zh': ''}]},
                                  {'cue': 'And explain how you feel about this law',
                                   'qtype': '观点',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I think the rule is useful and necessary, even if '
                                                      "it's not always convenient.",
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': "Sometimes I'm in a hurry and it takes a few extra "
                                                      "seconds to sort things, but I still think it's worth "
                                                      'it.',
                                                'zh': ''}]}],
                         'spiritNum': 6,
                         'spiritSub': '',
                         'spiritNote': '第 6 类，约 30 秒',
                         'spiritZhSteps': ['觉得这条法有用，有必要',
                                           '不是处处方便，开始也可能不习惯，但我仍觉得重要；没有明确规定，很多人不会改变习惯',
                                           '不说能立刻解决所有问题，但会好一点；时间长了，小改变也能积累出有用的效果',
                                           '即便如此，还是需要这样的规定'],
                         'spiritEn': "I think this law is useful. It's not always convenient, and some "
                                     'people may find it hard at first, but I still think it matters. '
                                     "Without a clear rule, many people simply wouldn't change their habits. "
                                     'If more people followed it, things could be a bit better organised, '
                                     "though I don't think it would solve everything overnight. Over time, "
                                     'small changes could add up to something useful. Even so, I still think '
                                     "we need this kind of rule. That's how I feel about this law.",
                         'gainEn': ''},
             '想颁布的新法律': {'num': 62,
                         'title': '想颁布的新法律',
                         'group': 'J\u3000说理卡',
                         'direction': '希望颁布的新法（卡 Z）：外卖包装规定，减少不必要的一次性包装。有人可能欢迎，有人会觉得不方便。官方有 5 个小问，写满。不要保证效果。',
                         'studentTip': '示范外卖包装，学生可换成自己真正希望颁布的一条新法，但不能与已有垃圾分类、另一条希望颁布的环保规定写成同一条。',
                         'alsoUsed': '本题单独用（卡 Z，希望颁布的外卖包装规定）',
                         'openingEn': "I'd like to talk about a new law I would like to have.",
                         'openingZh': '',
                         'cues': [{'cue': 'What law it is',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': "It's a rule about takeaway packaging. Shops shouldn't "
                                                      'give extra plastic bags and unnecessary boxes by '
                                                      'default, and they should offer a simpler option.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'They would ask if I need a bag, not use extra '
                                                      'plastic.',
                                                'zh': ''}]},
                                  {'cue': 'What changes this law brings',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'There would be less unnecessary packaging, and people '
                                                      'might need to bring a bag or choose a simple set. It '
                                                      'may not be as convenient as before.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'Some may find it a bit annoying.',
                                                'zh': ''}]},
                                  {'cue': 'Whether this new law will be popular',
                                   'qtype': '对比或选边',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'Some people may welcome it, but some may find it '
                                                      'inconvenient.',
                                                'zh': ''},
                                               {'k': '原因或特点',
                                                'en': 'People who care about waste might like it, while '
                                                      "others might feel it's a hassle.",
                                                'zh': ''}]},
                                  {'cue': 'How you came up with the new law',
                                   'qtype': '事实陈述',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': 'I often see a lot of takeaway packaging after meals, '
                                                      'and I thought a clearer rule might help.',
                                                'zh': ''},
                                               {'k': '来源或举例',
                                                'en': 'Like leftover boxes and bags in the bin.',
                                                'zh': ''}]},
                                  {'cue': 'And explain how you feel about this new law',
                                   'qtype': '观点',
                                   'p1Steps': [{'k': '正面回答',
                                                'en': "I think this kind of rule is useful, even if it's not "
                                                      'always convenient.',
                                                'zh': ''},
                                               {'k': '原因',
                                                'en': "I'd support it, though it might be a hassle "
                                                      'sometimes.',
                                                'zh': ''}]}],
                         'spiritNum': 6,
                         'spiritSub': '',
                         'spiritNote': '第 6 类，约 30 秒',
                         'spiritZhSteps': ['觉得这条法有用，有必要',
                                           '不是处处方便，开始也可能不习惯，但我仍觉得重要；没有明确规定，很多人不会改变习惯',
                                           '不说能立刻解决所有问题，但会好一点；时间长了，小改变也能积累出有用的效果',
                                           '即便如此，还是需要这样的规定'],
                         'spiritEn': "I think this law is useful. It's not always convenient, and some "
                                     'people may find it hard at first, but I still think it matters. '
                                     "Without a clear rule, many people simply wouldn't change their habits. "
                                     'If more people followed it, things could be a bit better organised, '
                                     "though I don't think it would solve everything overnight. Over time, "
                                     'small changes could add up to something useful. Even so, I still think '
                                     "we need this kind of rule. That's how I feel about this law.",
                         'gainEn': ''},
             '想要颁布的环保法律': {'num': 63,
                           'title': '想要颁布的环保法律',
                           'group': 'J\u3000说理卡',
                           'direction': '另一条希望颁布的环保规定（不是 Y 也不是 Z）：大型超市不再免费提供很薄的塑料袋，顾客自带袋子或购买可重复使用的袋子。',
                           'studentTip': '必须另填一张希望颁布的环保规定卡，不要写成已经有的垃圾分类，也不要写成外卖包装。学生可换成自己真正希望颁布的另一条。不要保证效果，不要挂收获。',
                           'alsoUsed': '本题单独用（第三张卡，不是垃圾分类，也不是外卖包装）',
                           'openingEn': "I'd like to talk about an environmental law I would like to have.",
                           'openingZh': '',
                           'cues': [{'cue': 'What law it should be',
                                     'qtype': '事实陈述',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': "It should be a rule that large supermarkets don't "
                                                        'give out free thin plastic bags. People would bring '
                                                        'their own bag or buy a stronger reusable one.',
                                                  'zh': ''},
                                                 {'k': '来源或举例',
                                                  'en': "For example, at the checkout, they'd ask if you "
                                                        "need a bag, and you'd pay a small fee for a "
                                                        'reusable one.',
                                                  'zh': ''}]},
                                    {'cue': 'Why people should follow the law',
                                     'qtype': '观点',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'People should follow it because it could cut down '
                                                        'on bags that are used only once and then thrown '
                                                        "away. It's a small daily change, not a promise to "
                                                        'fix all pollution.',
                                                  'zh': ''},
                                                 {'k': '原因',
                                                  'en': "So every time we shop, we'd make a tiny choice that "
                                                        'adds up over time.',
                                                  'zh': ''}]},
                                    {'cue': 'Whether the law will be popular',
                                     'qtype': '对比或选边',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'Some people may accept it, especially if they '
                                                        'already carry a bag, but others may find it '
                                                        'inconvenient at first.',
                                                  'zh': ''},
                                                 {'k': '原因或特点',
                                                  'en': 'People who plan their shopping might not mind, '
                                                        'while those who shop on the way home might need '
                                                        'time to get used to it.',
                                                  'zh': ''}]},
                                    {'cue': 'And explain how you feel about this law',
                                     'qtype': '观点',
                                     'p1Steps': [{'k': '正面回答',
                                                  'en': 'I think we need this kind of rule, even though it '
                                                        "wouldn't solve everything overnight.",
                                                  'zh': ''},
                                                 {'k': '原因',
                                                  'en': "It's a simple step that's easy to follow, and I'd "
                                                        'be glad to see it happen.',
                                                  'zh': ''}]}],
                           'spiritNum': 6,
                           'spiritSub': '',
                           'spiritNote': '第 6 类，约 30 秒',
                           'spiritZhSteps': ['觉得这条法有用，有必要',
                                             '不是处处方便，开始也可能不习惯，但我仍觉得重要；没有明确规定，很多人不会改变习惯',
                                             '不说能立刻解决所有问题，但会好一点；时间长了，小改变也能积累出有用的效果',
                                             '即便如此，还是需要这样的规定'],
                           'spiritEn': "I think this law is useful. It's not always convenient, and some "
                                       'people may find it hard at first, but I still think it matters. '
                                       "Without a clear rule, many people simply wouldn't change their "
                                       'habits. If more people followed it, things could be a bit better '
                                       "organised, though I don't think it would solve everything overnight. "
                                       'Over time, small changes could add up to something useful. Even so, '
                                       "I still think we need this kind of rule. That's how I feel about "
                                       'this law.',
                           'gainEn': ''}}}
