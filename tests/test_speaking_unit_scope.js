/**
 * 口语闯关单元：学习/测试只打开本单元题目、素材或句型，不摊开整科。
 */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const root = path.join(__dirname, '..');
const appJs = fs.readFileSync(path.join(root, 'sources/kouyulianxi/app.js'), 'utf8');
const p2Js = fs.readFileSync(path.join(root, 'sources/kouyulianxi/p2-app.js'), 'utf8');
const complexHtml = fs.readFileSync(path.join(root, 'sources/kouyulianxi/complex-sentences.html'), 'utf8');
const progressJs = fs.readFileSync(path.join(root, 'sources/v2-progress/progress.js'), 'utf8');
const studentJs = fs.readFileSync(path.join(root, 'sources/tinglidanciceshi/js/student.js'), 'utf8');
const demoJs = fs.readFileSync(path.join(root, 'sources/v2-progress/demo_data.js'), 'utf8');
const kouyuHtml = fs.readFileSync(path.join(root, 'sources/kouyulianxi/index.html'), 'utf8');

assert.match(appJs, /readTaskQuestionKeys\(/);
assert.match(appJs, /questionInTaskScope\(/);
assert.match(appJs, /scopedQuestionPositions\(/);
assert.match(appJs, /params\.get\('keys'\)/);
assert.match(appJs, /params\.get\('content_ref'\)/);
assert.match(appJs, /speakingP1KeysFromUnitId/);
assert.match(appJs, /historyInTaskScope/);
assert.match(appJs, /params\.get\('p1'\) === 'complex'/);
assert.match(p2Js, /speaking_p1_u\\d\+/);
assert.match(p2Js, /readTaskMaterial\(/);
assert.match(p2Js, /taskMaterial/);
assert.match(p2Js, /unitScopeKind\(/);
assert.match(p2Js, /speaking-unit-complex/);
assert.match(p2Js, /本单元 \$\{this\.taskTo - this\.taskFrom \+ 1\} 题/);
assert.match(complexHtml, /function taskLocked\(/);
assert.match(progressJs, /ref\.questionKeys/);
assert.match(progressJs, /out\.keys = ref\.questionKeys\.join/);
assert.match(progressJs, /ref\.materialId/);
assert.match(studentJs, /function speakingUnitTestUrl\(/);
assert.match(studentJs, /function speakingContentRefForUnits\(/);
assert.match(studentJs, /out\.keys = ref\.questionKeys\.join/);
assert.match(studentJs, /rawModuleType/);
assert.match(studentJs, /part=p1&p1test=1/);
assert.match(progressJs, /speakingScoped/);
assert.match(demoJs, /part=p1&p1test=1/);
assert.match(kouyuHtml, /p1-test\.js\?v=20261228p1test/);
assert.match(demoJs, /function speakingP1Scope\(/);
assert.match(demoJs, /keys=' \+ p1\.questionKeys/);
assert.match(kouyuHtml, /app\.js\?v=20261224p1scope/);
assert.match(kouyuHtml, /p2-app\.js\?v=20261228complex/);

const p1ctx = {};
vm.createContext(p1ctx);
vm.runInContext(
  fs.readFileSync(path.join(root, 'sources/kouyulianxi/p1-data.js'), 'utf8') + '\nthis.P1_DATA = P1_DATA;',
  p1ctx
);
const keys = [];
p1ctx.P1_DATA.categories.forEach((cat) => {
  cat.questions.forEach((q) => keys.push(cat.id + ':' + q.id));
});
assert.equal(keys.length, 174);
assert.deepEqual(keys.slice(0, 10), [
  'shishi:1', 'shishi:2', 'shishi:3', 'shishi:4', 'shishi:5',
  'shishi:6', 'shishi:7', 'shishi:8', 'shishi:9', 'shishi:10'
]);
assert.deepEqual(keys.slice(170), ['duibi:8', 'duibi:9', 'duibi:10', 'duibi:11']);

const Demo = require('../sources/v2-progress/demo_data.js');
const raw = Demo.create(Date.now());
const p1Items = raw.plan_items.filter((it) => it.item_type === 'study' && it.module_type === 'speaking_p1');
assert.equal(p1Items.length, 18);
assert.deepEqual(Array.from(p1Items[0].content_ref.questionKeys), keys.slice(0, 10));
assert.equal(p1Items[0].content_ref.scope_total, 10);
assert.match(p1Items[0].study_url, /keys=shishi:1,shishi:2/);
assert.deepEqual(Array.from(p1Items[17].content_ref.questionKeys), keys.slice(170));
assert.equal(p1Items[17].content_ref.scope_total, 4);

const anchorCtx = {};
vm.createContext(anchorCtx);
vm.runInContext(
  fs.readFileSync(path.join(root, 'sources/kouyulianxi/p2-anchors-data.js'), 'utf8') + '\nthis.bank = P2_ANCHOR_BANK;',
  anchorCtx
);
const packs = Array.from(anchorCtx.bank.packs);
const mats = raw.plan_items.filter((it) => it.item_type === 'study' && it.module_type === 'speaking_p2_material');
assert.deepEqual(mats.map((it) => it.content_ref.materialId), packs.map((p) => p.id));
assert.deepEqual(mats.map((it) => it.unit_title), packs.map((p) => p.name));
mats.forEach((it) => assert.ok(it.study_url.endsWith('material=' + it.content_ref.materialId)));

const applyLast = raw.plan_items.filter((it) => it.item_type === 'study' && it.module_type === 'speaking_p2_apply').pop();
assert.deepEqual(Array.from(applyLast.content_ref.questionIndexes), [60, 61, 62]);
assert.equal(applyLast.content_ref.from, 60);
assert.equal(applyLast.content_ref.to, 62);

function extractFn(src, name) {
  const start = src.indexOf('function ' + name + '(');
  assert.ok(start >= 0, name + ' missing');
  let i = src.indexOf('{', start);
  let depth = 0;
  for (; i < src.length; i++) {
    if (src[i] === '{') depth++;
    else if (src[i] === '}') {
      depth--;
      if (depth === 0) return src.slice(start, i + 1);
    }
  }
  throw new Error('unclosed ' + name);
}

function extractMethod(src, name) {
  const start = src.indexOf('    ' + name + '(');
  assert.ok(start >= 0, name + ' missing');
  let i = src.indexOf('{', start);
  let depth = 0;
  for (; i < src.length; i++) {
    if (src[i] === '{') depth++;
    else if (src[i] === '}') {
      depth--;
      if (depth === 0) return src.slice(start, i + 1);
    }
  }
  throw new Error('unclosed ' + name);
}

const helperSrc = [
  'function normalizeModuleType(moduleType) {',
  "  const map = { speaking_p1: 'speaking', speaking_p2: 'speaking', speaking_p3: 'speaking' };",
  "  return map[moduleType] || moduleType || 'dictation';",
  '}',
  extractFn(studentJs, 'speakingP1AllKeys'),
  extractFn(studentJs, 'speakingP1KeysForUnit'),
  extractFn(studentJs, 'inferContentRefFromUnitId'),
  extractFn(studentJs, 'speakingContentRefForUnits'),
  extractFn(studentJs, 'speakingUnitTestUrl'),
  extractFn(studentJs, 'contentRefToQueryParams')
].join('\n');
const helperCtx = {};
vm.createContext(helperCtx);
vm.runInContext(helperSrc + '\nthis.api = { inferContentRefFromUnitId, speakingUnitTestUrl, contentRefToQueryParams, speakingP1KeysForUnit, speakingContentRefForUnits };', helperCtx);

assert.deepEqual(Array.from(helperCtx.api.speakingP1KeysForUnit(1)), keys.slice(0, 10));
assert.deepEqual(Array.from(helperCtx.api.inferContentRefFromUnitId('speaking_p1_u01', 'speaking_p1').questionKeys), keys.slice(0, 10));
assert.equal(helperCtx.api.inferContentRefFromUnitId('speaking_complex_pattern_p1', 'speaking_complex').kind, 'pattern');
assert.equal(helperCtx.api.inferContentRefFromUnitId('speaking_complex_pattern_p1', 'speaking_complex').id, 'p1');
assert.equal(helperCtx.api.inferContentRefFromUnitId('speaking_p2_mat_spirit-1', 'speaking_p2_material').materialId, 'spirit-1');
const p1Params = helperCtx.api.contentRefToQueryParams({ questionKeys: keys.slice(0, 10), scope_total: 10 });
assert.equal(p1Params.keys, keys.slice(0, 10).join(','));
const matParams = helperCtx.api.contentRefToQueryParams({ materialId: 'spirit-1', scope_total: 1 });
assert.equal(matParams.material, 'spirit-1');
assert.match(
  helperCtx.api.speakingUnitTestUrl('speaking_p1', { questionKeys: keys.slice(0, 10) }, 'speaking_p1_u01'),
  /part=p1&p1test=1/
);
const stageRef = helperCtx.api.speakingContentRefForUnits(
  'speaking_p1',
  ['speaking_p1_u01', 'speaking_p1_u02', 'speaking_p1_u03'],
  null
);
assert.deepEqual(Array.from(stageRef.questionKeys), keys.slice(0, 30));
assert.equal(stageRef.scope_total, 30);
const unitRef = helperCtx.api.speakingContentRefForUnits('speaking_p1', ['speaking_p1_u02'], null);
assert.deepEqual(Array.from(unitRef.questionKeys), keys.slice(10, 20));
assert.match(
  helperCtx.api.speakingUnitTestUrl('speaking_complex', { kind: 'pattern', id: 'p1' }, 'speaking_complex_pattern_p1'),
  /complex-sentences\.html\?complextest=1&.*kind=pattern&id=p1/
);
const complexItems = raw.plan_items.filter((it) => it.item_type === 'study' && it.module_type === 'speaking_complex');
const complexNames = Array.from(complexHtml.matchAll(/id:"[pa]\d+", name:"([^"]+)"/g), (m) => '复合句 · ' + m[1]);
assert.equal(complexNames.length, 17);
assert.deepEqual(complexItems.map((it) => it.unit_title), complexNames);

const scopeCtx = { window: { location: { search: '' } }, URLSearchParams };
vm.createContext(scopeCtx);
vm.runInContext(
  'class ScopeProbe {\n' +
  extractMethod(appJs, 'speakingP1KeysFromUnitId') + '\n' +
  extractMethod(appJs, 'readTaskQuestionKeys') + '\n' +
  '}\nthis.ScopeProbe = ScopeProbe;',
  scopeCtx
);
function keysFor(search) {
  scopeCtx.window.location.search = search;
  return Array.from(new scopeCtx.ScopeProbe().readTaskQuestionKeys());
}
assert.deepEqual(keysFor('?part=p1&unit_id=speaking_p1_u08'), keys.slice(70, 80));
assert.deepEqual(
  keysFor('?part=p1&content_ref=' + encodeURIComponent(JSON.stringify({ questionKeys: keys.slice(70, 80) }))),
  keys.slice(70, 80)
);
assert.deepEqual(keysFor('?part=p1&keys=' + keys.slice(0, 10).join(',')), keys.slice(0, 10));
assert.deepEqual(keysFor('?part=p1'), []);

console.log('speaking unit scope ok');
