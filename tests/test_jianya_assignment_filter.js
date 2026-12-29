/**
 * 教师端已布置作业列表：搜索、状态、时间筛选。
 */
const assert = require('assert')
const fs = require('fs')
const path = require('path')
const Module = require('module')

let ts
try {
  ts = require('typescript')
} catch {
  try {
    ts = require('../sources/jianyazhenti/node_modules/typescript')
  } catch {
    console.log('test_jianya_assignment_filter.js skip (no typescript)')
    process.exit(0)
  }
}

const file = path.join(__dirname, '..', 'sources', 'jianyazhenti', 'src', 'lib', 'assignmentFilter.ts')
const out = ts.transpileModule(fs.readFileSync(file, 'utf8'), {
  compilerOptions: { module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2020 },
  fileName: file,
}).outputText
const mod = new Module(file)
mod.filename = file
mod._compile(out, file)
const { filterAssignments, DEFAULT_ASSIGNMENT_FILTER, assignmentDateLabel } = mod.exports

const now = Date.parse('2026-12-28T06:00:00Z')
const part = (bookId, testNo, sPart) => ({ bookId, testNo, sPart, label: `C${bookId} Test ${testNo} Part ${sPart}` })
const items = [
  {
    id: 'a1',
    title: '测试阅读作业包',
    subject: 'reading',
    parts: [part(16, 1, 1), part(16, 2, 1)],
    createdAt: '2026-12-27T06:00:00Z',
    assignedCount: 2,
    submittedCount: 1,
    studentIds: ['2025001', '2099014'],
  },
  {
    id: 'a2',
    title: '整套 Test 3',
    subject: 'reading',
    parts: [part(21, 3, 1), part(21, 3, 2), part(21, 3, 3)],
    createdAt: '2026-12-10T06:00:00Z',
    assignedCount: 1,
    submittedCount: 1,
    studentIds: ['2099001'],
  },
  {
    id: 'a3',
    title: '旧作业',
    subject: 'reading',
    parts: [part(1, 1, 1)],
    createdAt: '2026-09-07T04:36:45Z',
    assignedCount: 1,
    submittedCount: 0,
    studentIds: ['2099007'],
  },
]
const names = { 2025001: '张三', 2099001: '李四' }
const ids = (patch) =>
  filterAssignments(items, { ...DEFAULT_ASSIGNMENT_FILTER, ...patch }, names, now).map((a) => a.id)

assert.deepStrictEqual(ids({}), ['a1', 'a2', 'a3'])
assert.deepStrictEqual(ids({ query: '测试阅读' }), ['a1'])
assert.deepStrictEqual(ids({ query: 'C16 T1 P1' }), ['a1'])
assert.deepStrictEqual(ids({ query: 'c21t3p2' }), ['a2'])
assert.deepStrictEqual(ids({ query: 'C1' }), ['a3'])
assert.deepStrictEqual(ids({ query: '李四' }), ['a2'])
assert.deepStrictEqual(ids({ query: '2099007' }), ['a3'])
assert.deepStrictEqual(ids({ status: 'done' }), ['a2'])
assert.deepStrictEqual(ids({ status: 'pending' }), ['a1', 'a3'])
assert.deepStrictEqual(ids({ time: '7d' }), ['a1'])
assert.deepStrictEqual(ids({ time: '30d' }), ['a1', 'a2'])
assert.deepStrictEqual(ids({ query: '不存在' }), [])

const localNow = new Date(2026, 11, 31, 10).getTime()
const dueItems = [
  { ...items[0], id: 'd1', dueAt: '2027-01-01' },
  { ...items[0], id: 'd2', dueAt: '2026-12-30' },
  { ...items[0], id: 'd3', dueAt: '2026-12-31' },
  { ...items[1], id: 'd4', dueAt: '2026-12-30' },
  { ...items[0], id: 'd5', dueAt: '' },
]
const dueIds = (due) =>
  filterAssignments(dueItems, { ...DEFAULT_ASSIGNMENT_FILTER, due }, names, localNow).map((a) => a.id)
assert.deepStrictEqual(dueIds('tomorrow'), ['d1'])
assert.deepStrictEqual(dueIds('overdue'), ['d2'])
assert.strictEqual(dueIds('all').length, 5)
assert.equal(assignmentDateLabel(''), '')
assert.match(assignmentDateLabel('2026-09-07T04:36:45Z'), /^2026\/9\/7$/)

console.log('test_jianya_assignment_filter.js ok')
