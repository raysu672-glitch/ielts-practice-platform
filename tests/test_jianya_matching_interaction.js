/**
 * 阅读匹配题：乱序匹配点选网格；段落/人名匹配拖拽选项。
 */
const assert = require('assert')
const fs = require('fs')
const path = require('path')
const Module = require('module')

let JSDOM
try {
  JSDOM = require('jsdom').JSDOM
} catch {
  try {
    JSDOM = require('../sources/jianyazhenti/node_modules/jsdom').JSDOM
  } catch {
    console.log('test_jianya_matching_interaction.js skip (no jsdom)')
    process.exit(0)
  }
}

let ts
try {
  ts = require('typescript')
} catch {
  try {
    ts = require('../sources/jianyazhenti/node_modules/typescript')
  } catch {
    console.log('test_jianya_matching_interaction.js skip (no typescript)')
    process.exit(0)
  }
}

function loadTs(file) {
  const text = fs.readFileSync(file, 'utf8')
  const transpiled = ts.transpileModule(text, {
    compilerOptions: {
      module: ts.ModuleKind.CommonJS,
      target: ts.ScriptTarget.ES2020,
      esModuleInterop: true,
    },
    fileName: file,
  }).outputText
  const mod = new Module(file)
  mod.filename = file
  mod.paths = Module._nodeModulePaths(path.dirname(file))
  const orig = mod.require.bind(mod)
  mod.require = (id) => {
    if (id.startsWith('.')) {
      const resolved = path.resolve(path.dirname(file), id)
      if (fs.existsSync(resolved + '.ts')) return loadTs(resolved + '.ts')
    }
    return orig(id)
  }
  mod._compile(transpiled, file)
  return mod.exports
}

const lib = path.join(__dirname, '..', 'sources', 'jianyazhenti', 'src', 'lib')
const { normalizePaperHtml } = loadTs(path.join(lib, 'normalizePaper.ts'))
const { gradePart } = loadTs(path.join(lib, 'grade.ts'))

const dom = new JSDOM('<!doctype html><html><body></body></html>')
global.DOMParser = dom.window.DOMParser
global.Node = dom.window.Node

function parse(html) {
  const wrap = new JSDOM(`<div id="root">${normalizePaperHtml(html)}</div>`)
  return wrap.window.document.getElementById('root')
}

function input(n) {
  return `<div class="qt-g flex_item"><div class="qt-g2">${n}</div><div>statement ${n}</div><input class="answer" data-question-num="${n}" type="text" placeholder="answers here"/></div>`
}

function bank(title, rows) {
  return `<div class="qt-d"><div class="qt-d2">${title}</div>${rows
    .map(([code, label]) => `<div class="qt-d3"><span>${code}</span>${label}</div>`)
    .join('')}</div>`
}

const reading = `<div class="single-read-content">
<p class="st-c2">Questions14 - 15</p>
<div class="st-c">Reading Passage 2 has three paragraphs, A-C. Which paragraph contains the following information? Write the correct letter, A-C, in boxes 14-15 on your answer sheet.</div>
${input(14)}${input(15)}
<p class="st-c2">Questions16 - 17</p>
<div class="st-c">Choose the correct heading for paragraphs A-B from the list of headings below. Write the correct number, A-C, in boxes 16-17 on your answer sheet.</div>
${input(16)}${input(17)}
${bank('List of Headings', [['A', 'First heading'], ['B', 'Second heading'], ['C', 'Third heading']])}
<p class="st-c2">Questions18 - 19</p>
<div class="st-c">Look at the following findings and the list of researchers below. Match each finding with the correct researcher, A-C.</div>
${input(18)}${input(19)}
${bank('List of Researchers', [['A', 'Markus Heinrichs'], ['B', 'Simone Shamay'], ['C', 'Jennifer Bartz']])}
<p class="st-c2">Questions20 - 21</p>
<div class="st-c">Complete the summary below. Choose ONE WORD ONLY from the passage for each answer.</div>
${input(20)}${input(21)}
</div>`

const root = parse(reading)
const q = (n) => root.querySelector(`input[data-question-num="${n}"]`)

assert.ok(q(14).closest('.mi-grid'), 'which-paragraph matching should be a click grid')
assert.equal(q(14).getAttribute('type'), 'radio')
assert.equal(root.querySelectorAll('.mi-grid input[data-question-num="14"]').length, 3)

assert.ok(q(16).closest('.mi-drop'), 'heading matching should be a drop slot')
const headingBank = root.querySelector(`.mi-bank[data-mi-group="${q(16).closest('.mi-drop').dataset.miGroup}"]`)
assert.ok(headingBank, 'heading bank should exist')
assert.deepStrictEqual(
  [...headingBank.querySelectorAll('.mi-chip')].map((c) => c.dataset.miCode),
  ['i', 'ii', 'iii'],
)

assert.ok(q(18).closest('.mi-drop'), 'researcher matching should be a drop slot')
const researcherBank = root.querySelector(`.mi-bank[data-mi-group="${q(18).closest('.mi-drop').dataset.miGroup}"]`)
assert.deepStrictEqual(
  [...researcherBank.querySelectorAll('.mi-chip')].map((c) => c.textContent),
  ['A. Markus Heinrichs', 'B. Simone Shamay', 'C. Jennifer Bartz'],
)

assert.ok(!q(20).closest('.mi-drop') && !q(20).closest('.mi-grid'), 'summary completion stays typed')

const listening = reading.replace('single-read-content', 'single-listen-content').replace(/Reading Passage/g, 'Listening')
const listenRoot = parse(listening)
assert.equal(listenRoot.querySelectorAll('.mi-grid, .mi-drop').length, 0, 'listening matching is unchanged')

const part = {
  sId: 1,
  subject: 'reading',
  paperHtml: reading,
  questions: [14, 16].map((number) => ({ number })),
}
const graded = gradePart(part, { 14: 'A', 16: 'B' }, { sId: 1, answers: { 14: 'I', 16: 'ii' } })
assert.equal(graded.items[0].status, 'wrong', 'letter A must not equal paragraph I outside headings')
assert.equal(graded.items[1].status, 'correct', 'heading letter B should match roman ii')
const gradedRoman = gradePart(part, { 16: 'ii' }, { sId: 1, answers: { 16: 'ii' } })
assert.equal(gradedRoman.items[1].status, 'correct')

const dataDir = path.join(__dirname, '..', 'sources', 'jianyazhenti', 'exam-data')
if (fs.existsSync(path.join(dataDir, 'academic13', 'reading', '626.json'))) {
  const paper = JSON.parse(fs.readFileSync(path.join(dataDir, 'academic13', 'reading', '626.json'), 'utf8'))
  const live = parse(paper.paperHtml)
  assert.ok(live.querySelector('input[data-question-num="14"]').closest('.mi-grid'))
  assert.ok(live.querySelector('input[data-question-num="18"]').closest('.mi-drop'))
  assert.ok(!live.querySelector('input[data-question-num="21"]').closest('.mi-drop'))
}

console.log('test_jianya_matching_interaction.js ok')
