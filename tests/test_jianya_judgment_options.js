/**
 * 阅读判断题选项：YES/NO/TRUE/FALSE/NOT GIVEN 只显示一次；选择题仍保留字母+原文。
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
    console.log('test_jianya_judgment_options.js skip (no jsdom)')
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
    console.log('test_jianya_judgment_options.js skip (no typescript)')
    process.exit(0)
  }
}

const srcPath = path.join(
  __dirname,
  '..',
  'sources',
  'jianyazhenti',
  'src',
  'lib',
  'normalizePaper.ts',
)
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

const { normalizePaperHtml, NORMALIZE_VERSION } = loadTs(srcPath)

const dom = new JSDOM('<!doctype html><html><body></body></html>')
global.DOMParser = dom.window.DOMParser
global.Node = dom.window.Node

assert.ok(NORMALIZE_VERSION >= 7, 'NORMALIZE_VERSION should remount papers after YES/NO fix')

function optionHtml(values) {
  const rows = values
    .map(
      ([value, text, letter]) => `<div class="qt-c flex_item">
<div class="answer-radio"><div></div><input type="radio" name="q" value="${value}"/></div>
${letter ? `<strong>${letter}</strong>` : ''}
<div style="flex:1;">${text}</div>
</div>`,
    )
    .join('')
  return `<div class="qt-a"><div class="qt-b"><strong>32</strong><div>Sample statement.</div></div><div>${rows}</div></div>`
}

function parse(html) {
  const wrap = new JSDOM(`<div id="root">${normalizePaperHtml(html)}</div>`)
  return wrap.window.document.getElementById('root')
}

function visibleText(label) {
  const clone = label.cloneNode(true)
  clone.querySelectorAll('input').forEach((n) => n.remove())
  return (clone.textContent || '').replace(/\s+/g, ' ').trim()
}

function assertShortOptions(html, expected) {
  const root = parse(html)
  const row = root.querySelector('.opt-row')
  assert.ok(row, 'judgment options should use compact opt-row')
  assert.equal(root.querySelectorAll('.opt-block, .opt-cap, .opt-text').length, 0)
  const labels = [...row.querySelectorAll('.opt-label')]
  assert.deepStrictEqual(
    labels.map((label) => visibleText(label)),
    expected,
  )
  labels.forEach((label, i) => {
    const value = expected[i]
    const hits = visibleText(label).match(new RegExp(value.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi')) || []
    assert.equal(hits.length, 1, `${value} should appear once, got ${visibleText(label)}`)
  })
}

assertShortOptions(
  optionHtml([
    ['YES', 'YES'],
    ['NO', 'NO'],
    ['NOT GIVEN', 'NOT GIVEN'],
  ]),
  ['YES', 'NO', 'NOT GIVEN'],
)

assertShortOptions(
  optionHtml([
    ['TRUE', 'TRUE'],
    ['FALSE', 'FALSE'],
    ['NOT GIVEN', 'NOT GIVEN'],
  ]),
  ['TRUE', 'FALSE', 'NOT GIVEN'],
)

{
  const root = parse(
    optionHtml([
      ['A', 'may be interested in studying art.', 'A'],
      ['B', 'can draw outlines of different objects and surfaces.', 'B'],
      ['C', 'can recognise conventions such as perspective.', 'C'],
      ['D', 'can draw accurately.', 'D'],
    ]),
  )
  assert.ok(root.querySelector('.opt-list'), 'MCQ should keep opt-list')
  const blocks = [...root.querySelectorAll('.opt-label.opt-block')]
  assert.equal(blocks.length, 4)
  assert.deepStrictEqual(
    blocks.map((label) => label.querySelector('.opt-cap')?.textContent),
    ['A', 'B', 'C', 'D'],
  )
  assert.deepStrictEqual(
    blocks.map((label) => label.querySelector('.opt-text')?.textContent),
    [
      'may be interested in studying art.',
      'can draw outlines of different objects and surfaces.',
      'can recognise conventions such as perspective.',
      'can draw accurately.',
    ],
  )
}

function scanExamData() {
  const rootDir = path.join(__dirname, '..', 'sources', 'jianyazhenti', 'exam-data')
  if (!fs.existsSync(rootDir)) {
    console.log('exam-data missing, skip reading paper scan')
    return
  }

  const books = fs.readdirSync(rootDir).filter((n) => /^academic\d+$/.test(n))
  let yn = 0
  let tf = 0
  let mcq = 0
  const problems = []

  for (const book of books) {
    const manPath = path.join(rootDir, book, 'manifest.json')
    if (!fs.existsSync(manPath)) continue
    const man = JSON.parse(fs.readFileSync(manPath, 'utf8'))
    for (const part of man.parts?.reading || []) {
      const file = path.join(rootDir, book, 'reading', `${part.sId}.json`)
      if (!fs.existsSync(file)) continue
      const data = JSON.parse(fs.readFileSync(file, 'utf8'))
      const html = data.paperHtml || ''
      if (!html) continue
      const root = parse(html)
      const labels = [...root.querySelectorAll('.opt-label')]
      if (!labels.length) continue

      const texts = labels.map((label) => visibleText(label))
      let paperYN = false
      let paperTF = false
      let paperMCQ = false

      for (const text of texts) {
        if (/\bYES YES\b/i.test(text) || /\bNO NO\b/.test(text) || /NOT GIVEN NOT GIVEN/i.test(text)) {
          problems.push(`${book}/${part.sId} duplicated ${text}`)
        }
        if (/\bTRUE TRUE\b/i.test(text) || /\bFALSE FALSE\b/i.test(text)) {
          problems.push(`${book}/${part.sId} duplicated ${text}`)
        }
      }

      for (const block of root.querySelectorAll('.qt-a')) {
        const blockLabels = [...block.querySelectorAll('.opt-label')]
        if (!blockLabels.length) continue
        const blockTexts = blockLabels.map((label) => visibleText(label))
        const inputs = [...block.querySelectorAll('input[type="radio"], input[type="checkbox"]')]
        const values = inputs.map((inp) => (inp.getAttribute('value') || '').trim())
        const isJudge =
          values.length > 0 &&
          values.every((v) => /^(YES|NO|TRUE|FALSE|NOT GIVEN|T|F|NG|Y|N|FASLE)$/i.test(v))
        const isYN = isJudge && values.some((v) => /^(YES|NO)$/i.test(v))
        const isTF = isJudge && values.some((v) => /^(TRUE|FALSE|FASLE)$/i.test(v))
        const isMCQ = values.some((v) => /^[A-D]$/i.test(v)) && block.querySelector('.opt-block')

        if (isYN) paperYN = true
        if (isTF) paperTF = true
        if (isMCQ) paperMCQ = true

        if (isJudge) {
          if (block.querySelector('.opt-block, .opt-cap')) {
            problems.push(`${book}/${part.sId} judgment still using opt-block: ${blockTexts.join(' | ')}`)
          }
          blockLabels.forEach((label, i) => {
            const shown = blockTexts[i]
            const value = values[i] || ''
            if (!shown || shown.toUpperCase() !== value.toUpperCase()) {
              problems.push(`${book}/${part.sId} judgment label ${shown} != ${value}`)
            }
          })
        }

        if (isMCQ) {
          const caps = [...block.querySelectorAll('.opt-cap')].map((n) => (n.textContent || '').trim())
          const bodies = [...block.querySelectorAll('.opt-text')].map((n) => (n.textContent || '').trim())
          if (!caps.length || caps.some((cap, i) => !bodies[i] || bodies[i] === cap)) {
            problems.push(`${book}/${part.sId} MCQ lost letter+text: ${blockTexts.slice(0, 4).join(' | ')}`)
          }
        }
      }

      if (paperYN) yn += 1
      if (paperTF) tf += 1
      if (paperMCQ) mcq += 1
    }
  }

  assert.equal(problems.length, 0, problems.slice(0, 12).join('\n'))
  console.log(`reading option scan: YES/NO papers ${yn}, TRUE/FALSE ${tf}, MCQ-like ${mcq}`)
  assert.ok(yn >= 60, `expected most YES/NO reading papers, got ${yn}`)
  assert.ok(tf >= 80, `expected most TRUE/FALSE reading papers, got ${tf}`)
}

scanExamData()
console.log('test_jianya_judgment_options.js ok')
