/*
 * 交互演示用的示例数据（不是任何学生的真实进度）。
 *
 * 结构与 /api/v2/progress/me 完全相同，交给同一个 progress_model.js 推导；
 * 演示里假设「新版已有单元级测试」（每个单元一次测试），另保留一段旧式多单元阶段测，
 * 用来展示「折算政策待定」的样子。
 */
(function (root, factory) {
    if (typeof module === 'object' && module.exports) {
        module.exports = factory();
    } else {
        root.V2ProgressDemo = factory();
    }
}(typeof self !== 'undefined' ? self : this, function () {
    'use strict';

    var DAY = 24 * 60 * 60 * 1000;

    var SUBJECTS = [
        { mt: 'dictation', name: '听力1000词', units: ["第1组", "第2组", "第3组", "第4组", "第5组", "第6组", "第7组", "第8组", "第9组", "第10组", "第11组", "第12组", "第13组", "第14组", "第15组", "第16组", "第17组", "第18组", "第19组", "第20组", "第21组", "第22组", "第23组", "第24组", "第25组", "第26组", "第27组", "第28组", "第29组", "第30组", "第31组", "第32组", "第33组", "第34组", "第35组", "第36组", "第37组", "第38组", "第39组", "第40组", "第41组", "第42组", "第43组", "第44组", "第45组", "第46组", "第47组", "第48组"] },
        { mt: 'listening_basic', name: '听力基础词汇', units: ["第1组", "第2组", "第3组", "第4组", "第5组", "第6组", "第7组", "第8组", "第9组", "第10组", "第11组", "第12组", "第13组", "第14组", "第15组", "第16组", "第17组", "第18组", "第19组", "第20组", "第21组", "第22组", "第23组", "第24组", "第25组", "第26组", "第27组", "第28组", "第29组", "第30组", "第31组", "第32组", "第33组", "第34组", "第35组", "第36组", "第37组", "第38组", "第39组", "第40组", "第41组"] },
        { mt: 'listening_synonym', name: '听力同义替换', units: ["第1单元 · 题1-5", "第2单元 · 题6-10", "第3单元 · 题11-15", "第4单元 · 题16-20", "第5单元 · 题21-25", "第6单元 · 题26-30", "第7单元 · 题31-35", "第8单元 · 题36-40", "第9单元 · 题41-45", "第10单元 · 题46-50", "第11单元 · 题51-55", "第12单元 · 题56-60", "第13单元 · 题61-65", "第14单元 · 题66-70", "第15单元 · 题71-75", "第16单元 · 题76-80", "第17单元 · 题81-85", "第18单元 · 题86-90", "第19单元 · 题91-95", "第20单元 · 题96-100", "第21单元 · 题101-105", "第22单元 · 题106-110", "第23单元 · 题111-115", "第24单元 · 题116-120"] },
        { mt: 'listening_p4_speed', name: '听力跟读', units: ["P1 · C4T1S1 · 学校出行", "P1 · C4T2S1 · 学生住宿", "P1 · C4T3S1 · 合租搬家", "P1 · C4T4S1 · 假期安排", "P1 · C5T1S1 · 旅行咨询", "P1 · C5T2S1 · 大学图书馆", "P1 · C5T3S1 · 旅馆咨询", "P1 · C5T4S1 · 住宿登记", "P1 · C6T1S1 · 体育中心", "P1 · C6T2S1 · 博物馆参观", "P1 · C6T3S1 · 开银行账户", "P1 · C6T4S1 · 会议预订", "P4 · C4T1S4 · 城市景观", "P4 · C4T2S4 · 儿童语言", "P4 · C4T3S4 · 鲨鱼", "P4 · C4T4S4 · 斯特拉迪瓦里小提琴", "P4 · C5T1S4 · 职业态度", "P4 · C5T2S4 · 绿色产品", "P4 · C5T3S4 · 电影研究", "P4 · C5T4S4 · 南极", "P4 · C6T1S4 · 气候与冰", "P4 · C6T2S4 · 伊卡洛斯与飞行", "P4 · C6T3S4 · 地图史", "P4 · C6T4S4 · 亚洲狮"] },
        { mt: 'reading_synonym', name: '阅读同义替换', units: ["单元1 · 入门基础篇", "单元2 · 学术核心篇", "单元3 · 阅读高频篇", "单元4 · 动词进阶篇", "单元5 · 形容词扩展篇", "单元6 · 名词辨析篇", "单元7 · 副词强化篇", "单元8 · 因果逻辑篇", "单元9 · 对比转折篇", "单元10 · 程度修饰篇", "单元11 · 时间序列篇", "单元12 · 数量比例篇", "单元13 · 情感态度篇", "单元14 · 科技学术篇", "单元15 · 环境生态篇", "单元16 · 社会文化篇", "单元17 · 经济商业篇", "单元18 · 教育学习篇", "单元19 · 健康医疗篇", "单元20 · 法律政治篇", "单元21 · 艺术媒体篇", "单元22 · 自然科学篇", "单元23 · 综合提升篇"] },
        { mt: 'sentence', name: '长难句分析', units: ["第1单元 · 句1-5", "第2单元 · 句6-10", "第3单元 · 句11-15", "第4单元 · 句16-20", "第5单元 · 句21-25", "第6单元 · 句26-30", "第7单元 · 句31-35", "第8单元 · 句36-40", "第9单元 · 句41-45", "第10单元 · 句46-50", "第11单元 · 句51-55", "第12单元 · 句56-60"] },
        { mt: 'writing_phrase', name: '写作词伙', units: ["基础必背 · 1-10", "基础必背 · 11-20", "小作文词伙一 · 1-10", "小作文词伙一 · 11-20", "小作文词伙二 · 1-10", "小作文词伙二 · 11-20", "小作文词伙三 · 1-10", "小作文词伙三 · 11-20", "暴力犯罪类 · 1-10", "暴力犯罪类 · 11-20", "家庭旅游类 · 1-10", "家庭旅游类 · 11-20", "健康饮食类 · 1-10", "健康饮食类 · 11-20", "媒体广告类 · 1-10", "媒体广告类 · 11-20", "能源环保类 · 1-10", "能源环保类 · 11-20", "品格教育类 · 1-10", "品格教育类 · 11-20", "人文历史类 · 1-10", "人文历史类 · 11-20", "商业职场类 · 1-10", "商业职场类 · 11-20", "网络科技类 · 1-10", "网络科技类 · 11-20", "政府社会类 · 1-10", "政府社会类 · 11-18"] },
        { mt: 'writing_translate', name: '写作句子翻译', units: ["网络科技类 · 5句 · #1", "网络科技类 · 5句 · #2", "网络科技类 · 5句 · #3", "健康饮食类 · 4句", "媒体商业类 · 5句", "文史音艺类 · 6句", "体育奥运类 · 7句", "政府社会类 · 5句 · #8", "政府社会类 · 5句 · #9", "政府社会类 · 5句 · #10", "政府社会类 · 5句 · #11", "政府社会类 · 5句 · #12", "政府社会类 · 5句 · #13", "政府社会类 · 5句 · #14", "政府社会类 · 5句 · #15", "政府社会类 · 3句", "城市交通类 · 7句", "教育学习类 · 5句 · #18", "教育学习类 · 5句 · #19", "教育学习类 · 5句 · #20", "教育学习类 · 5句 · #21", "教育学习类 · 5句 · #22", "教育学习类 · 2句"] },
        { mt: 'speaking_p1', name: '口语P1', units: ["P1 第1单元 · 10题", "P1 第2单元 · 10题", "P1 第3单元 · 10题", "P1 第4单元 · 10题", "P1 第5单元 · 10题", "P1 第6单元 · 10题", "P1 第7单元 · 10题", "P1 第8单元 · 10题", "P1 第9单元 · 10题", "P1 第10单元 · 10题", "P1 第11单元 · 10题", "P1 第12单元 · 10题", "P1 第13单元 · 10题", "P1 第14单元 · 10题", "P1 第15单元 · 10题", "P1 第16单元 · 10题", "P1 第17单元 · 10题", "P1 第18单元 · 4题"] },
        { mt: 'speaking_complex', name: '口语复合句', units: ["复合句 · 形式主语", "复合句 · 形式宾语", "复合句 · 主谓宾宾补", "复合句 · 高级原因", "复合句 · 非限定从句", "复合句 · 目的状语", "复合句 · 被动语态", "复合句 · I am a big fan of", "复合句 · I am crazy about", "复合句 · I am fond of", "复合句 · I am keen on", "复合句 · for the reason that", "复合句 · Since（既然）", "复合句 · Whenever（每当）", "复合句 · As long as（只要）", "复合句 · can be seen as", "复合句 · is regarded as"] },
        { mt: 'speaking_p2_material', name: '口语P2素材', units: ["喜欢、放松、还想再来", "佩服、感激、有好感", "满意、放心、觉得值得", "着急、卡住、无奈", "无聊、失望、不想再来", "支持、觉得有必要（只用于法律题）", "为什么觉得是这样（判断，不是心情）", "为什么这样选 / 为什么这样做（理由）", "可选：一句能力收获"] },
        { mt: 'speaking_p2_apply', name: '口语P2套题', units: ["P2套题 第1单元 · 5题", "P2套题 第2单元 · 5题", "P2套题 第3单元 · 5题", "P2套题 第4单元 · 5题", "P2套题 第5单元 · 5题", "P2套题 第6单元 · 5题", "P2套题 第7单元 · 5题", "P2套题 第8单元 · 5题", "P2套题 第9单元 · 5题", "P2套题 第10单元 · 5题", "P2套题 第11单元 · 5题", "P2套题 第12单元 · 5题", "P2套题 第13单元 · 3题"] },
    ];

    // 每科每段 3 个单元；阅读同义替换第 1 段保留旧式「一次测 3 单元」阶段测。
    var LEGACY_STAGE = { mt: 'reading_synonym', stage: 0 };

    // 与平台 modules.js / seed 同路径的真实测试页（演示按钮直达）
    var MODULE_TEST_URLS = {
        dictation: '',
        listening_basic: '',
        reading_synonym: '/tongyitihuanceshi/index.html?v=20261223synset',
        listening_synonym: '/daanjutingxieceshi/index.html?v=20261215wb',
        sentence: '/changnanjuceshi/index.html?v=20261215wb',
        writing_phrase: '/xiezuocihuoceshi/index.html?v=20260920phrasealt',
        writing_translate: '/juzifanyixinceshi/index.html?v=20260920grade',
        listening_p4_speed: '/P4genduceshi/index.html',
        speaking_p1: '/kouyulianxi/index.html?build=20261228p1test&part=p1&p1test=1',
        speaking_complex: '/kouyulianxi/complex-sentences.html?complextest=1&cv=20261228complex',
        speaking_p2_material: '/kouyulianxi/index.html?part=p2&mode=memorize&p2test=1',
        speaking_p2_apply: '/kouyulianxi/index.html?part=p2&mode=apply&p2applytest=1'
    };

    /** 按科目与单元序号生成真实学习页 URL（相对 tinglidanciceshi/ 或站点根） */
    function demoStudyUrl(mt, unitIndex) {
        var n = unitIndex + 1;
        if (mt === 'dictation') return 'listening.html?group=' + unitIndex;
        if (mt === 'listening_basic') return 'listening_basic.html?group=' + unitIndex;
        if (mt === 'listening_synonym') {
            var a = unitIndex * 5 + 1;
            return '../daanjutingxie/index.html?v=20261124listen4&startId=' + a + '&endId=' + (a + 4);
        }
        if (mt === 'reading_synonym') {
            return '../tongyitihuan/index.html?v=20261215preview&unit=' + n;
        }
        if (mt === 'sentence') {
            var s = unitIndex * 5 + 1;
            return '../changnanju/index.html?from=' + s + '&to=' + (s + 4);
        }
        if (mt === 'writing_phrase') {
            var phrase = writingPhraseScope(unitIndex);
            return '../xiezuocihuo/index.html?v=20260920phrasealt&categoryId=' +
                encodeURIComponent(phrase.categoryId) + '&from=' + phrase.from + '&to=' + phrase.to;
        }
        if (mt === 'writing_translate') {
            var tr = writingTranslateScope(unitIndex);
            return '../juzifanyixin/index.html?category=' + encodeURIComponent(tr.category) +
                '&ids=' + tr.itemIds.join(',');
        }
        if (mt === 'listening_p4_speed') return '../P4gendu/index.html';
        if (mt === 'speaking_p1') {
            var p1 = speakingP1Scope(unitIndex);
            return '/kouyulianxi/index.html?part=p1&keys=' + p1.questionKeys.join(',');
        }
        if (mt === 'speaking_complex') {
            return unitIndex < 7
                ? '/kouyulianxi/index.html?part=p1&p1=complex&kind=pattern&id=p' + (unitIndex + 1)
                : '/kouyulianxi/index.html?part=p1&p1=complex&kind=adv&id=a' + (unitIndex - 6);
        }
        if (mt === 'speaking_p2_material') {
            return '/kouyulianxi/index.html?part=p2&mode=memorize&material=' + speakingP2MaterialId(unitIndex);
        }
        if (mt === 'speaking_p2_apply') {
            var apply = speakingP2ApplyScope(unitIndex);
            return '/kouyulianxi/index.html?part=p2&mode=apply&from=' + apply.from + '&to=' + apply.to;
        }
        return '';
    }

    /** 与 task_api seed 同口径的单元内容范围，供测试页按单元抽题 */
    function demoContentRef(mt, unitIndex) {
        var n = unitIndex + 1;
        if (mt === 'dictation') return { groupIndex: unitIndex, scope_total: 20 };
        if (mt === 'listening_basic') return { groupIndex: unitIndex, scope_total: 50 };
        if (mt === 'listening_synonym') {
            var a = unitIndex * 5 + 1;
            var ids = [a, a + 1, a + 2, a + 3, a + 4];
            return { questionIds: ids, startId: a, endId: a + 4, scope_total: 5 };
        }
        if (mt === 'reading_synonym') {
            return { setId: n, scope_total: n === 23 ? 5 : 10 };
        }
        if (mt === 'sentence') {
            var s = unitIndex * 5 + 1;
            return { sentenceNums: [s, s + 1, s + 2, s + 3, s + 4], scope_total: 5 };
        }
        if (mt === 'speaking_p1') return speakingP1Scope(unitIndex);
        if (mt === 'speaking_complex') {
            return unitIndex < 7
                ? { kind: 'pattern', id: 'p' + (unitIndex + 1), scope_total: 10 }
                : { kind: 'adv', id: 'a' + (unitIndex - 6), scope_total: 10 };
        }
        if (mt === 'speaking_p2_material') {
            return { materialId: speakingP2MaterialId(unitIndex), scope_total: 1 };
        }
        if (mt === 'speaking_p2_apply') return speakingP2ApplyScope(unitIndex);
        if (mt === 'writing_phrase') return writingPhraseScope(unitIndex);
        if (mt === 'writing_translate') return writingTranslateScope(unitIndex);
        return { scope_total: 1 };
    }

    /** 与当前 P1 题库一致：每 10 题一组，最后一组 4 题 */
    function speakingP1Scope(unitIndex) {
        var cats = [['shishi', 89], ['xihao', 45], ['xingwei', 14], ['guandian', 15], ['duibi', 11]];
        var keys = [];
        cats.forEach(function (row) {
            for (var i = 1; i <= row[1]; i++) keys.push(row[0] + ':' + i);
        });
        var chunk = keys.slice(unitIndex * 10, unitIndex * 10 + 10);
        return { questionKeys: chunk, scope_total: chunk.length };
    }

    /** 与 p2-anchors-data.js 现行背素材一致 */
    function speakingP2MaterialId(unitIndex) {
        return unitIndex < 8 ? 'spirit-' + (unitIndex + 1) : 'spirit-gain';
    }

    function speakingP2ApplyScope(unitIndex) {
        var from = unitIndex * 5;
        var to = Math.min(62, from + 4);
        var indexes = [];
        for (var i = from; i <= to; i++) indexes.push(i);
        return { questionIndexes: indexes, from: from, to: to, scope_total: indexes.length };
    }

    /** 与 task_api 词伙切分一致：每类 10 个一组，政府社会类最后一组 8 个 */
    function writingPhraseScope(unitIndex) {
        var cats = [
            ['__foundation__', 20],
            ['小作文词伙一', 20], ['小作文词伙二', 20], ['小作文词伙三', 20],
            ['暴力犯罪类', 20], ['家庭旅游类', 20], ['健康饮食类', 20],
            ['媒体广告类', 20], ['能源环保类', 20], ['品格教育类', 20],
            ['人文历史类', 20], ['商业职场类', 20], ['网络科技类', 20],
            ['政府社会类', 18]
        ];
        var left = unitIndex;
        for (var i = 0; i < cats.length; i++) {
            var total = cats[i][1];
            var units = Math.ceil(total / 10);
            if (left < units) {
                var from = left * 10 + 1;
                var to = Math.min(total, from + 9);
                var indexes = [];
                for (var k = from - 1; k < to; k++) indexes.push(k);
                return {
                    categoryId: cats[i][0],
                    itemIndexes: indexes,
                    from: from,
                    to: to,
                    scope_total: to - from + 1
                };
            }
            left -= units;
        }
        return { scope_total: 1 };
    }

    /** 与 task_api 翻译切分一致：超过 10 句按 5 句一组 */
    function writingTranslateScope(unitIndex) {
        var chunks = [
            ['网络科技类', [1, 2, 3, 4, 5]],
            ['网络科技类', [6, 7, 8, 9, 10]],
            ['网络科技类', [11, 12, 13, 14, 15]],
            ['健康饮食类', [16, 17, 18, 19]],
            ['媒体商业类', [20, 21, 22, 23, 24]],
            ['文史音艺类', [25, 26, 27, 28, 29, 30]],
            ['体育奥运类', [31, 32, 33, 34, 35, 36, 37]],
            ['政府社会类', [38, 39, 40, 41, 42]],
            ['政府社会类', [43, 44, 45, 46, 47]],
            ['政府社会类', [48, 49, 50, 51, 52]],
            ['政府社会类', [53, 54, 55, 56, 57]],
            ['政府社会类', [58, 59, 60, 61, 62]],
            ['政府社会类', [63, 64, 65, 66, 67]],
            ['政府社会类', [68, 69, 70, 71, 72]],
            ['政府社会类', [73, 74, 75, 76, 77]],
            ['政府社会类', [78, 79, 80]],
            ['城市交通类', [81, 82, 83, 84, 85, 86, 87]],
            ['教育学习类', [88, 89, 90, 91, 92]],
            ['教育学习类', [93, 94, 95, 96, 97]],
            ['教育学习类', [98, 99, 100, 101, 102]],
            ['教育学习类', [103, 104, 105, 106, 107]],
            ['教育学习类', [108, 109, 110, 111, 112]],
            ['教育学习类', [113, 114]]
        ];
        var row = chunks[unitIndex] || chunks[0];
        return {
            category: row[0],
            itemIds: row[1].slice(),
            itemIndexes: row[1].map(function (_, i) { return i; }),
            scope_total: row[1].length
        };
    }

    function iso(ms) { return new Date(ms).toISOString(); }

    function create(nowMs) {
        var now = typeof nowMs === 'number' ? nowMs : Date.now();
        var items = [];
        var attempts = [];
        var names = {};
        var id = 1;
        var attemptId = 1;
        var sort = 0;

        // 分散在各科的 37 个已过关单元（单元序号从 1 起）
        var history = {
            dictation: [1, 2, 3, 8, 15],
            listening_basic: [1, 4, 9, 20],
            listening_synonym: [1, 2, 3],
            listening_p4_speed: [2, 7, 14],
            reading_synonym: [4, 8, 12],
            sentence: [1, 5, 9],
            writing_phrase: [2, 6, 11],
            writing_translate: [1, 4, 10],
            speaking_p1: [1, 3, 7],
            speaking_complex: [2, 5, 8],
            speaking_p2_material: [1, 4],
            speaking_p2_apply: [1, 3]
        };
        var passedSoFar = 0;

        SUBJECTS.forEach(function (s) {
            names[s.mt] = s.name;
            var unitIds = s.units.map(function (_, i) { return s.mt + '_u' + String(i + 1).padStart(2, '0'); });
            for (var start = 0; start < unitIds.length; start += 3) {
                var chunk = unitIds.slice(start, start + 3);
                var stageIdx = start / 3;
                chunk.forEach(function (uid, k) {
                    var unitIndex = start + k;
                    items.push({
                        id: id++, sort_order: sort++, item_type: 'study', unit_id: uid,
                        unit_title: s.units[unitIndex], unit_no: unitIndex + 1, module_type: s.mt,
                        test_unit_ids: [], test_title: '', status: 'pending',
                        study_completed: history[s.mt].indexOf(unitIndex + 1) >= 0 ||
                            history[s.mt].indexOf(unitIndex) >= 0, test_passed: false,
                        study_url: demoStudyUrl(s.mt, unitIndex),
                        content_ref: demoContentRef(s.mt, unitIndex)
                    });
                });
                var legacy = s.mt === LEGACY_STAGE.mt && stageIdx === LEGACY_STAGE.stage;
                if (chunk.length > 1) {
                    items.push({
                        id: id++, sort_order: sort++, item_type: 'test', unit_id: null, unit_title: null,
                        unit_no: null, module_type: s.mt, test_unit_ids: chunk,
                        test_title: s.name + ' U' + (start + 1) + '–U' + (start + chunk.length) + ' 阶段测',
                        status: 'pending', study_completed: false, test_passed: false
                    });
                }
                if (!legacy) {
                    chunk.forEach(function (uid, k) {
                        var unitIndex = start + k;
                        items.push({
                            id: id++, sort_order: sort++, item_type: 'test', unit_id: null, unit_title: null,
                            unit_no: null, module_type: s.mt, test_unit_ids: [uid],
                            test_title: s.name + ' U' + (unitIndex + 1) + ' 单元测试',
                            status: 'pending', study_completed: false, test_passed: false
                        });
                    });
                }
            }
            if (s.mt === LEGACY_STAGE.mt) {
                attempts.push({
                    id: attemptId++, module_type: s.mt, test_title: s.name + ' U1–U3 阶段测',
                    score: 84, threshold: 80, passed: true, at: iso(now - 3 * DAY)
                });
            }
            history[s.mt].forEach(function (no, i) {
                // 越早过关越可能在褪色
                var daysAgo = (passedSoFar++ * 5) % 9 + .3;
                if (s.mt === 'listening_synonym' && no === 3) daysAgo = 5;
                attempts.push({
                    id: attemptId++, module_type: s.mt, test_title: s.name + ' U' + no + ' 单元测试',
                    score: 84 + (i % 3) * 4, threshold: 80, passed: true, at: iso(now - daysAgo * DAY)
                });
            });
        });

        // 一次早期失败再通过的真实感记录
        attempts.push({
            id: attemptId++, module_type: 'listening_synonym', test_title: '听力同义替换 U3 单元测试',
            score: 70, threshold: 80, passed: false, at: iso(now - 6 * DAY)
        });

        // 与平台达标标准表同口径：目标 6.5 → 取 score_6_5 一档
        var pass_thresholds = {
            dictation: 80,
            listening_basic: 80,
            listening_synonym: 80,
            listening_p4_speed: 70,
            reading_synonym: 80,
            sentence: 80,
            writing_phrase: 70,
            writing_translate: 70,
            speaking_p1: 80,
            speaking_complex: 80,
            speaking_p2_material: 80,
            speaking_p2_apply: 80
        };

        return {
            source: 'demo',
            server_time: iso(now),
            student: { id: 'demo', name: '示例学生', target_score: 6.5 },
            module_names: names,
            module_test_urls: MODULE_TEST_URLS,
            pass_thresholds: pass_thresholds,
            plan_items: items,
            test_attempts: attempts,
            plan_meta: { applied_at: iso(now - 40 * DAY), draft_pending: false }
        };
    }

    function nextAttemptId(raw) {
        return raw.test_attempts.reduce(function (m, a) { return Math.max(m, a.id || 0); }, 0) + 1;
    }

    // 有单元测试就考单元测试；没有（旧式段）就考覆盖它的阶段测
    function testFor(raw, unitId) {
        var single = raw.plan_items.filter(function (it) {
            return it.item_type === 'test' && it.test_unit_ids.length === 1 && it.test_unit_ids[0] === unitId;
        })[0];
        if (single) return single;
        return raw.plan_items.filter(function (it) {
            return it.item_type === 'test' && it.test_unit_ids.indexOf(unitId) >= 0;
        })[0] || null;
    }

    function addAttempt(raw, unitId, passed, nowMs) {
        var t = testFor(raw, unitId);
        if (!t) return null;
        var a = {
            id: nextAttemptId(raw), module_type: t.module_type, test_title: t.test_title,
            score: passed ? 88 : 64, threshold: 80, passed: passed, at: new Date(nowMs).toISOString()
        };
        raw.test_attempts.push(a);
        raw.server_time = a.at;
        return a;
    }

    function addUnits(raw, moduleType, count, nowMs) {
        var maxSort = raw.plan_items.reduce(function (m, it) { return Math.max(m, it.sort_order); }, 0);
        var maxId = raw.plan_items.reduce(function (m, it) { return Math.max(m, it.id); }, 0);
        var existing = raw.plan_items.filter(function (it) {
            return it.item_type === 'study' && it.module_type === moduleType;
        }).length;
        var name = raw.module_names[moduleType] || moduleType;
        var added = [];
        for (var i = 0; i < count; i++) {
            var no = existing + i + 1;
            var uid = moduleType + '_u' + String(no).padStart(2, '0');
            raw.plan_items.push({
                id: ++maxId, sort_order: ++maxSort, item_type: 'study', unit_id: uid,
                unit_title: '第' + no + '单元（助教新增）', unit_no: no, module_type: moduleType,
                test_unit_ids: [], test_title: '', status: 'pending', study_completed: false, test_passed: false,
                study_url: demoStudyUrl(moduleType, no - 1),
                content_ref: demoContentRef(moduleType, no - 1)
            });
            raw.plan_items.push({
                id: ++maxId, sort_order: ++maxSort, item_type: 'test', unit_id: null, unit_title: null,
                unit_no: null, module_type: moduleType, test_unit_ids: [uid],
                test_title: name + ' U' + no + ' 单元测试', status: 'pending', study_completed: false, test_passed: false
            });
            added.push(uid);
        }
        raw.plan_meta = { applied_at: new Date(nowMs).toISOString(), draft_pending: false };
        raw.server_time = new Date(nowMs).toISOString();
        return added;
    }

    return { create: create, addAttempt: addAttempt, addUnits: addUnits, DAY: DAY };
}));
