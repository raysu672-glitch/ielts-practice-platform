const assert = require('node:assert/strict');
const Model = require('../sources/v2-progress/progress_model.js');
const Demo = require('../sources/v2-progress/demo_data.js');

const DAY = Model.DAY_MS;
const T0 = Date.parse('2026-11-01T02:00:00.000Z');

function item(id, type, extra) {
    return Object.assign({
        id, sort_order: id, item_type: type, unit_id: null, unit_title: null, module_type: 'dictation',
        test_unit_ids: [], test_title: '', status: 'pending', study_completed: false, test_passed: false,
    }, extra);
}

function rawFacts(attempts) {
    return {
        source: 'platform_db',
        server_time: new Date(T0).toISOString(),
        student: { id: 's1', name: '测试' },
        module_names: { dictation: '听力1000词', sentence: '长难句分析' },
        plan_items: [
            item(1, 'study', { unit_id: 'd1', unit_title: '第1组', study_completed: true }),
            item(2, 'test', { test_unit_ids: ['d1'], test_title: 'U1 单元测试' }),
            item(3, 'study', { unit_id: 'd2', unit_title: '第2组' }),
            item(4, 'study', { unit_id: 'd3', unit_title: '第3组' }),
            item(5, 'test', { test_unit_ids: ['d2', 'd3'], test_title: 'U2–U3 阶段测' }),
            item(6, 'study', { unit_id: 's1', unit_title: '句1-5', module_type: 'sentence', study_completed: true }),
        ],
        test_attempts: attempts,
    };
}

function attempt(id, title, passed, at, score) {
    return { id, module_type: 'dictation', test_title: title, score: score || (passed ? 90 : 60), threshold: 80, passed, at: new Date(at).toISOString() };
}

// 演示数据应带 content_ref，供测试页按单元抽题
const demoView = Model.build(Demo.create(T0), T0);
assert.equal(demoView.unitById.dictation_u01.contentRef.groupIndex, 0);
assert.equal(demoView.unitById.listening_synonym_u03.contentRef.startId, 11);
assert.equal(demoView.unitById.listening_synonym_u03.contentRef.endId, 15);
assert.equal(demoView.unitById.writing_phrase_u02.contentRef.categoryId, '__foundation__');
assert.equal(demoView.unitById.writing_phrase_u02.contentRef.from, 11);
assert.equal(demoView.unitById.writing_phrase_u02.contentRef.to, 20);
assert.equal(demoView.unitById.writing_phrase_u02.contentRef.scope_total, 10);
assert.match(demoView.unitById.writing_phrase_u02.studyUrl, /categoryId=__foundation__/);
assert.match(demoView.unitById.writing_phrase_u02.studyUrl, /from=11/);
assert.match(demoView.unitById.writing_phrase_u02.studyUrl, /to=20/);
assert.deepEqual(demoView.unitById.writing_translate_u01.contentRef.itemIds, [1, 2, 3, 4, 5]);

// 学完打勾不算过关；没有任何测试记录时路程为 0
let v = Model.build(rawFacts([]), T0);
assert.equal(v.route.total, 4);
assert.equal(v.route.passed, 0);
assert.equal(v.route.studiedOnly, 2);
assert.equal(v.unitById.d1.route, 'open');
assert.equal(v.subjects.length, 2);
assert.equal(v.subjects[0].stages.length, 2);
assert.equal(v.subjects[1].stages[0].noStageTest, true);
assert.equal(v.unitById.d1.hasUnitTest, true);
assert.equal(v.unitById.d2.hasUnitTest, false);
assert.equal(v.unitById.d1.lastScore, null);

const failedOnly = Model.build(rawFacts([
    attempt(1, 'U1 单元测试', false, T0, 70)
]), T0);
assert.equal(failedOnly.unitById.d1.route, 'open');
assert.equal(failedOnly.unitById.d1.lastScore, 70);
assert.equal(failedOnly.unitById.d1.lastThreshold, 80);
assert.equal(failedOnly.route.passed, 0);

// 一单元一测：过关线挂在单元上；多单元阶段测达标仍是 pending，不算单格过关
const withThr = rawFacts([]);
withThr.pass_thresholds = { dictation: 80, sentence: 80 };
withThr.student.target_score = 6.5;
let vt = Model.build(withThr, T0);
assert.equal(vt.unitById.d1.passThreshold, 80);
assert.equal(vt.unitById.s1.passThreshold, 80);
vt = Model.build(rawFacts([
    attempt(1, 'U2–U3 阶段测', true, T0 - DAY)
]), T0);
assert.equal(vt.unitById.d2.route, 'pending');
assert.equal(vt.unitById.d3.route, 'pending');
assert.equal(vt.route.passed, 0);

// 阶段 = 旧清单的多单元阶段测；同时有单元测试的单元仍留在该段里
const mixed = rawFacts([]);
mixed.plan_items.push(item(8, 'test', { test_unit_ids: ['d2'], test_title: 'U2 单元测试' }));
const mv = Model.build(mixed, T0);
assert.equal(mv.subjects[0].stages.length, 2);
assert.deepEqual(mv.subjects[0].stages[1].unitIds, ['d2', 'd3']);
assert.equal(mv.subjects[0].stages[1].withUnitTest, 1);

// 单单元测试达标 → 过关；多单元阶段测达标 → 待定，不计入路程
const passes = [
    attempt(1, 'U1 单元测试', true, T0),
    attempt(2, 'U2–U3 阶段测', true, T0),
];
v = Model.build(rawFacts(passes), T0);
assert.equal(v.unitById.d1.route, 'passed');
assert.equal(v.unitById.d2.route, 'pending');
assert.equal(v.unitById.d3.route, 'pending');
assert.equal(v.route.passed, 1);
assert.equal(v.route.pending, 2);
assert.equal(v.subjects[0].stages[0].complete, true);
assert.equal(v.unitById.d1.mastery.state, 'strong');
assert.equal(v.unitById.d2.mastery.value, null);

// 遗忘：时间过去 → 掌握度下降进入复习，但路程不变
const later = Model.build(rawFacts(passes), T0 + 20 * DAY);
assert.equal(later.route.passed, 1);
assert.equal(later.unitById.d1.mastery.state, 'review');
assert.ok(later.unitById.d1.mastery.value < Model.MASTERY.reviewBelow);
assert.equal(later.reviewQueue[0].unitId, 'd1');
let changes = Model.diff(v, later);
assert.deepEqual(changes.dropped, ['d1']);
assert.deepEqual(changes.passed, []);

// 复测通过 → 掌握度恢复且稳定期变长
const retest = passes.concat([attempt(3, 'U1 单元测试', true, T0 + 20 * DAY)]);
const restored = Model.build(rawFacts(retest), T0 + 20 * DAY);
assert.equal(restored.unitById.d1.mastery.state, 'strong');
assert.ok(restored.unitById.d1.mastery.stabilityDays > Model.MASTERY.initialStabilityDays);
assert.deepEqual(Model.diff(later, restored).restored, ['d1']);

// 复测未过 → 掌握度压低，但路程仍保留
const failed = passes.concat([attempt(3, 'U1 单元测试', false, T0 + DAY)]);
const afterFail = Model.build(rawFacts(failed), T0 + DAY);
assert.equal(afterFail.unitById.d1.route, 'passed');
assert.equal(afterFail.unitById.d1.mastery.retestFailed, true);
assert.equal(afterFail.unitById.d1.mastery.state, 'review');
assert.equal(afterFail.route.passed, 1);

// 计划里 test_passed 被重置（重新应用清单）时，以测试记录为准，路程不倒退
const resetRaw = rawFacts(passes);
resetRaw.plan_items.forEach((it) => { it.test_passed = false; });
assert.equal(Model.build(resetRaw, T0).route.passed, 1);

// 新过关在 diff 中被识别；下一关指向还能动手、且能单独测过的单元
const before = Model.build(rawFacts([]), T0);
const after = Model.build(rawFacts([attempt(1, 'U1 单元测试', true, T0)]), T0);
assert.deepEqual(Model.diff(before, after).passed, ['d1']);
assert.equal(after.nextMilestone.nextUnitId, 'd2');
assert.equal(after.nextMilestone.multiUnitTest, true);

// 旧阶段测已达标的格子是待定，不再拿来当目标
const pendingRaw = rawFacts([
    attempt(1, 'U1 单元测试', true, T0),
    attempt(2, 'U2–U3 阶段测', true, T0 - DAY),
]);
const pendingView = Model.build(pendingRaw, T0);
assert.equal(pendingView.unitById.d2.route, 'pending');
assert.equal(pendingView.nextMilestone.nextUnitId, 's1');

// 缩短路线不会改变历史测试的覆盖范围，更不会多送一关或一枚徽章。
pendingRaw.plan_items = pendingRaw.plan_items.filter(it => it.unit_id !== 'd3');
const shorter = Model.build(pendingRaw, T0);
assert.equal(shorter.unitById.d2.route, 'pending');
assert.equal(shorter.unitById.d2.evidence.coveredCount, 2);
assert.equal(shorter.unitById.d2.hasUnitTest, false);
assert.equal(shorter.badges.earned, pendingView.badges.earned);
assert.equal(shorter.route.passed, pendingView.route.passed);

// 阶段测所覆盖的单元被别的单元隔开，仍共用一枚段徽章。
const split = rawFacts([attempt(1, 'U1 单元测试', true, T0)]);
split.plan_items[4].test_unit_ids = ['d1', 'd3'];
const grouped = Model.build(split, T0);
assert.deepEqual(grouped.subjects[0].stages[0].unitIds, ['d1', 'd3']);
assert.equal(grouped.subjects[0].stages.length, 2);
assert.equal(grouped.badges.earned, 0);
split.plan_items.push(item(7, 'test', {test_unit_ids: ['d3'], test_title: 'U3 单元测试'}));
split.test_attempts.push(attempt(2, 'U3 单元测试', true, T0));
const finished = Model.build(split, T0);
assert.equal(finished.badges.earned, 1);
split.test_attempts.push(attempt(3, 'U3 单元测试', false, T0 + DAY));
assert.equal(Model.build(split, T0 + DAY).badges.earned, 1);

// 能单独测过的格子优先于更靠前、但只有阶段测的格子
const withLater = rawFacts([attempt(1, 'U1 单元测试', true, T0)]);
withLater.plan_items.push(item(9, 'study', { unit_id: 'd4', unit_title: '第4组' }));
withLater.plan_items.push(item(10, 'test', { test_unit_ids: ['d4'], test_title: 'U4 单元测试' }));
assert.equal(Model.build(withLater, T0).nextMilestone.nextUnitId, 'd4');

// 清单变更：新增单元 → 重算并报告变化
const grown = rawFacts(passes);
grown.plan_items.push(item(7, 'study', { unit_id: 'd4', unit_title: '第4组' }));
changes = Model.diff(v, Model.build(grown, T0));
assert.deepEqual(changes.plan.added, ['d4']);
assert.equal(changes.plan.totalBefore, 4);
assert.equal(changes.plan.totalAfter, 5);

// 演示数据走同一套模型：过关后三层同步增加
const demoNow = T0;
const demoRaw = Demo.create(demoNow);
const d0 = Model.build(demoRaw, demoNow);
const target = d0.nextMilestone.nextUnitId;
const subj0 = d0.subjects.find((s) => s.moduleType === d0.unitById[target].moduleType);
Demo.addAttempt(demoRaw, target, true, demoNow + 60000);
const d1 = Model.build(demoRaw, demoNow + 60000);
const subj1 = d1.subjects.find((s) => s.moduleType === subj0.moduleType);
assert.equal(d1.unitById[target].route, 'passed');
assert.equal(subj1.passed, subj0.passed + 1);
assert.equal(d1.route.passed, d0.route.passed + 1);
assert.deepEqual(Model.diff(d0, d1).passed, [target]);

// 单元区：按技能分区，区内板块顺序跟 ZONES 定义一致；关数、徽章与科目汇总一致
assert.deepEqual(d0.zones.map((z) => z.key), ['listening', 'reading', 'writing', 'speaking']);
assert.deepEqual(d0.zones[0].subjects.map((s) => s.moduleType), [
    'dictation', 'listening_basic', 'listening_synonym', 'listening_p4_speed'
]);
assert.deepEqual(d0.zones[1].subjects.map((s) => s.moduleType), ['reading_synonym', 'sentence']);
assert.deepEqual(d0.zones[2].subjects.map((s) => s.moduleType), ['writing_phrase', 'writing_translate']);
assert.deepEqual(d0.zones[3].subjects.map((s) => s.moduleType), [
    'speaking_p1', 'speaking_complex', 'speaking_p2_material', 'speaking_p2_apply'
]);
assert.equal(d0.zones.reduce((n, z) => n + z.total, 0), d0.route.total);
assert.equal(d0.zones.reduce((n, z) => n + z.passed, 0), d0.route.passed);
const stageCount = d0.subjects.reduce((n, s) => n + s.stages.length, 0);
const stageDone = d0.subjects.reduce((n, s) => n + s.stages.filter((st) => st.complete).length, 0);
assert.equal(d0.badges.total, stageCount);
assert.equal(d0.badges.earned, stageDone);
assert.ok(d0.badges.earned >= 2);
assert.equal(d0.route.passed, 37);
assert.ok(d0.subjects.every((s) => s.passed > 0));
assert.equal(d0.units[0].unitNo, 1);

// 错题本只认当前账号：小关计数分开，训练项计数是各小关加总
const wrongRaw = rawFacts([]);
wrongRaw.wrong_books = {
    student_id: 's1',
    modules: {
        dictation: { count: 3, untagged: 1, units: { d1: 1, d2: 1 } }
    }
};
const wrongView = Model.build(wrongRaw, T0);
assert.equal(wrongView.unitById.d1.wrongCount, 1);
assert.equal(wrongView.unitById.d2.wrongCount, 1);
assert.equal(wrongView.unitById.d3.wrongCount, 0);
assert.equal(wrongView.subjects.find((s) => s.moduleType === 'dictation').wrongCount, 3);
wrongRaw.wrong_books.student_id = 'other';
const ignored = Model.build(wrongRaw, T0);
assert.equal(ignored.unitById.d1.wrongCount, 0);
assert.equal(ignored.subjects.find((s) => s.moduleType === 'dictation').wrongCount, 0);

// 近 7 天：只数窗口内的测试；首次达标算新过关，之后的达标算复测描深
let a7 = Model.build(rawFacts([
    attempt(1, 'U1 单元测试', true, T0 - 20 * DAY),
    attempt(2, 'U1 单元测试', true, T0 - 3 * DAY),
    attempt(3, 'U2–U3 阶段测', false, T0 - 2 * DAY),
    attempt(4, 'U2–U3 阶段测', true, T0 - 1 * DAY)
]), T0).activity;
assert.equal(a7.days, 7);
assert.equal(a7.attempts, 3);
assert.equal(a7.newPasses, 0, '待定的阶段测不算新过关');
assert.equal(a7.retestPasses, 1);
a7 = Model.build(rawFacts([
    attempt(1, 'U1 单元测试', true, T0 - 5 * DAY),
    attempt(2, 'U1 单元测试', true, T0 - 3 * DAY)
]), T0).activity;
assert.equal(a7.newPasses, 1);
assert.equal(a7.retestPasses, 1);

// 全部关卡：计划外的单元也要出现；下一关仍优先指向计划里未过的单元
const catalogRaw = rawFacts([]);
catalogRaw.catalog_units = [
    { unit_id: 'd0', module_type: 'dictation', unit_no: 0, title: '第0组', content_ref: { groupIndex: 9 } },
    { unit_id: 'd1', module_type: 'dictation', unit_no: 1, title: '第1组', content_ref: { groupIndex: 0 } },
    { unit_id: 'd2', module_type: 'dictation', unit_no: 2, title: '第2组', content_ref: { groupIndex: 1 } },
    { unit_id: 'd3', module_type: 'dictation', unit_no: 3, title: '第3组', content_ref: { groupIndex: 2 } },
    { unit_id: 'd4', module_type: 'dictation', unit_no: 4, title: '第4组', content_ref: { groupIndex: 3 } },
    { unit_id: 's1', module_type: 'sentence', unit_no: 1, title: '句1-5', content_ref: { sentenceNums: [1, 2, 3, 4, 5] } },
    { unit_id: 's2', module_type: 'sentence', unit_no: 2, title: '句6-10', content_ref: { sentenceNums: [6, 7, 8, 9, 10] } }
];
const catalogView = Model.build(catalogRaw, T0);
assert.equal(catalogView.route.total, 7);
assert.equal(catalogView.unitById.d4.inPlan, false);
assert.equal(catalogView.unitById.d1.inPlan, true);
assert.equal(catalogView.unitById.d4.hasUnitTest, true);
assert.equal(catalogView.nextMilestone.nextUnitId, 'd1');
assert.deepEqual(catalogView.planUnitIds.slice().sort(), ['d1', 'd2', 'd3', 's1']);
assert.equal(catalogView.planSignature, 'd1|d2|d3|s1');

// 带单元编号的记录：计划外单元也能过关，计划内单测不重复计数
const unitRaw = Object.assign({}, catalogRaw, {
    test_attempts: [
        Object.assign(attempt(1, '第4组 背诵测试', true, T0 - DAY), { unit_id: 'd4' }),
        Object.assign(attempt(2, 'U1 单元测试', true, T0 - DAY), { unit_id: 'd1' }),
        Object.assign(attempt(3, '第0组 背诵测试', false, T0 - DAY), { unit_id: 'd0' })
    ]
});
const unitView = Model.build(unitRaw, T0);
assert.equal(unitView.unitById.d4.route, 'passed');
assert.equal(unitView.unitById.d1.route, 'passed');
assert.equal(unitView.unitById.d1.evidence.attempts.length, 1);
assert.notEqual(unitView.unitById.d0.route, 'passed');

console.log('test_v2_progress_model.js ok');
