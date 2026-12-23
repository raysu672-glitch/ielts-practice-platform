/**
 * 阅读同义替换：闯关单元测试必须覆盖与学习页相同的整单元同义词组。
 * 学习页每个单元 10 组（第 23 单元 5 组），测试页不能把 unit 当成单个组号。
 */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const studyHtml = fs.readFileSync(
  path.join(__dirname, '../sources/tongyitihuan/index.html'),
  'utf8'
);
const testHtml = fs.readFileSync(
  path.join(__dirname, '../sources/tongyitihuanceshi/index.html'),
  'utf8'
);

function extractGroups(html) {
  const start = html.indexOf('const ALL_GROUPS = [');
  assert.ok(start >= 0, '页面应包含 ALL_GROUPS');
  const end = html.indexOf('];', start);
  const literal = html.slice(start + 'const ALL_GROUPS = '.length, end + 1);
  return Function('"use strict"; return (' + literal + ');')();
}

function studySet(groups, setId) {
  const setSize = 10;
  const startIdx = (setId - 1) * setSize;
  const endIdx = Math.min(startIdx + setSize, groups.length);
  return groups.slice(startIdx, endIdx);
}

const studyGroups = extractGroups(studyHtml);
const testGroups = extractGroups(testHtml);
assert.equal(studyGroups.length, testGroups.length);
assert.deepEqual(studyGroups[4], ['digit', 'finger', 'toe']);

assert.match(studyHtml, /function getGroupSet\(setId\)/);
assert.match(testHtml, /function groupIndicesForReadingSet\(setId\)/);
assert.doesNotMatch(testHtml, /indices = \[unitNo - 1\]/);
assert.match(testHtml, /本单元 · ' \+ activeGroups\.length \+ ' 组/);

const setFn = testHtml.match(/function groupIndicesForReadingSet\(setId\) \{[\s\S]*?\n\}/);
assert.ok(setFn, '测试页应提供按单元取组的函数');
const groupIndicesForReadingSet = Function(
  'ALL_GROUPS',
  '"use strict"; ' + setFn[0] + '; return groupIndicesForReadingSet;'
)(testGroups);

for (const setId of [1, 5, 23]) {
  const learned = studySet(studyGroups, setId);
  const testedIdx = groupIndicesForReadingSet(setId);
  const tested = testedIdx.map((i) => testGroups[i]);
  assert.equal(learned.length, setId === 23 ? 5 : 10, '单元 ' + setId + ' 学习组数');
  assert.equal(tested.length, learned.length, '单元 ' + setId + ' 测试组数应与学习一致');
  assert.deepEqual(tested, learned, '单元 ' + setId + ' 测试内容应与学习同一批组');
}

assert.deepEqual(studyGroups[4], ['digit', 'finger', 'toe']);
assert.equal(groupIndicesForReadingSet(1).includes(4), true, 'digit/finger/toe 属于第 1 单元');
assert.equal(groupIndicesForReadingSet(5).includes(4), false, '第 5 单元不应再只抽到第 5 组');
assert.deepEqual(groupIndicesForReadingSet(5), [40, 41, 42, 43, 44, 45, 46, 47, 48, 49]);
assert.equal(groupIndicesForReadingSet(1).length, 10);
assert.equal(groupIndicesForReadingSet(0), null);

console.log('test_reading_synonym_unit_scope.js ok');
