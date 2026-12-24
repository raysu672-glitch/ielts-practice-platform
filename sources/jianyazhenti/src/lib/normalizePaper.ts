import { layoutReadingMatching } from './matchingInteraction'

/** 规范化原站题干 HTML，兼容听力单选/多选与阅读判断题。 */
export const NORMALIZE_VERSION = 10

/** 判断题短标签：原站常把 value 和旁边文案写成同一词，必须按短选项渲染，否则会显示成 YESYES。 */
const SHORT_OPTION_LABEL = /^(TRUE|FALSE|YES|NO|NOT GIVEN|T|F|NG|Y|N)$/i

function stripLayoutStyles(root: Element) {
  root.querySelectorAll('[style]').forEach((node) => {
    const el = node as HTMLElement
    const pos = el.style.position
    if (pos === 'absolute' || pos === 'fixed') {
      el.style.removeProperty('position')
      el.style.removeProperty('top')
      el.style.removeProperty('left')
      el.style.removeProperty('right')
      el.style.removeProperty('bottom')
    }
    if (el.style.width === '100%') el.style.removeProperty('width')
  })

  root.querySelectorAll('#canvas_test').forEach((canvas) => {
    canvas.removeAttribute('style')
    canvas.removeAttribute('v-else')
    canvas.classList.add('paper-body')
    const parent = canvas.parentElement
    if (!parent) return
    while (canvas.firstChild) parent.insertBefore(canvas.firstChild, canvas)
    canvas.remove()
  })

  root.querySelectorAll('*').forEach((n) => {
    ;[...n.attributes].forEach((attr) => {
      const name = attr.name
      if (name.startsWith('v-') || name.startsWith(':') || name.startsWith('@')) {
        n.removeAttribute(name)
      }
    })
  })
}

function groupPaperSections(root: Element) {
  const doc = root.ownerDocument
  const blocks = [...root.children]
  root.innerHTML = ''

  let section: HTMLElement | null = null

  const flushSection = () => {
    if (section) {
      root.appendChild(section)
      section = null
    }
  }

  blocks.forEach((node) => {
    if (node.classList.contains('st-c2')) {
      flushSection()
      section = doc.createElement('div')
      section.className = 'paper-section'
      section.appendChild(node)
      return
    }

    // 同一题组直到下一题号标题：匹配题选项盒、题干表、无 class 包裹层都留在 section 里
    if (section) {
      section.appendChild(node)
      return
    }

    root.appendChild(node)
  })

  flushSection()
}

function optionRows(block: Element): Element[] {
  const direct = [...block.querySelectorAll(':scope > .qt-c')]
  if (direct.length) return direct
  // 阅读题常把 .qt-c 包在 display:flex 容器里
  return [...block.querySelectorAll('.qt-c')].filter(
    (row) => row.querySelector('input[type="radio"], input[type="checkbox"]'),
  )
}

function optionText(row: Element): string {
  let text = ''
  row.querySelectorAll(':scope > div').forEach((d) => {
    if (
      d.classList.contains('answer-radio') ||
      d.classList.contains('answer-checkbox') ||
      d.querySelector('input')
    ) {
      return
    }
    const t = d.textContent?.trim() || ''
    if (t) text = t
  })
  if (text) return text
  // 兜底：去掉控件与字母后的剩余文案
  const clone = row.cloneNode(true) as Element
  clone.querySelectorAll('input, .answer-radio, .answer-checkbox, strong, img').forEach((n) => n.remove())
  return clone.textContent?.replace(/\s+/g, ' ').trim() || ''
}

export function normalizePaperHtml(html: string): string {
  const doc = new DOMParser().parseFromString(`<div id="root">${html}</div>`, 'text/html')
  const root = doc.getElementById('root')
  if (!root) return html

  root.querySelectorAll('.qt-a').forEach((block) => {
    const stem = block.querySelector('.qt-b')
    const rows = optionRows(block)
    const embedded = rows.filter((row) =>
      row.querySelector('input[type="radio"], input[type="checkbox"]'),
    )

    // 听力 / 阅读：选项行内部自带 input + 字母/文案
    if (embedded.length) {
      const shortLabels = embedded.every((row) => {
        const t = optionText(row)
        if (!t || SHORT_OPTION_LABEL.test(t)) return true
        const input = row.querySelector<HTMLInputElement>(
          'input[type="radio"], input[type="checkbox"]',
        )
        const value = (input?.value || '').trim()
        return !!value && t.toUpperCase() === value.toUpperCase()
      })
      const opts = doc.createElement('div')
      opts.className = shortLabels ? 'opt-row' : 'opt-list'

      embedded.forEach((row) => {
        const input = row.querySelector<HTMLInputElement>(
          'input[type="radio"], input[type="checkbox"]',
        )
        if (!input) return
        const letter =
          row.querySelector(':scope > strong')?.textContent?.trim() ||
          row.querySelector('strong')?.textContent?.trim() ||
          ''
        const text = optionText(row) || letter || input.value || ''
        const label = doc.createElement('label')
        label.className = shortLabels ? 'opt-label' : 'opt-label opt-block'
        const clone = input.cloneNode(true) as HTMLInputElement
        clone.removeAttribute('style')
        const countEl = row.querySelector('[data-count]')
        const count = countEl?.getAttribute('data-count')
        if (count) label.dataset.count = count
        if (stem) {
          const m = stem.textContent?.match(/(\d+)\s*[-–]\s*(\d+)/)
          if (m) {
            label.dataset.qStart = m[1]
            label.dataset.qEnd = m[2]
          }
        }
        label.appendChild(clone)
        if (shortLabels) {
          label.append(` ${text}`)
        } else {
          const cap = doc.createElement('span')
          cap.className = 'opt-cap'
          cap.textContent = letter || input.value || ''
          label.appendChild(cap)
          const body = doc.createElement('span')
          body.className = 'opt-text'
          body.textContent = text
          label.appendChild(body)
        }
        opts.appendChild(label)
      })

      const stemClone = stem ? (stem.cloneNode(true) as HTMLElement) : null
      block.innerHTML = ''
      if (stemClone) block.appendChild(stemClone)
      block.appendChild(opts)
      return
    }

    // 旧阅读结构：.qt-c 文案在前，.answer-radio 在后
    const radios = [...block.querySelectorAll<HTMLInputElement>('input[type="radio"]')]
    if (!radios.length) return
    const opts = doc.createElement('div')
    opts.className = 'opt-row'
    radios.forEach((radio) => {
      const wrap = radio.closest('.answer-radio') || radio.parentElement
      let labelText = radio.value || ''
      const prev = wrap?.previousElementSibling
      if (prev && prev.classList.contains('qt-c')) {
        labelText = prev.textContent?.trim() || labelText
        prev.remove()
      }
      const label = doc.createElement('label')
      label.className = 'opt-label'
      const clone = radio.cloneNode(true) as HTMLInputElement
      clone.removeAttribute('style')
      label.appendChild(clone)
      label.append(` ${labelText}`)
      opts.appendChild(label)
      wrap?.remove()
    })
    ;[...block.querySelectorAll('.answer-radio, .qt-c')].forEach((n) => n.remove())
    const stemNode = stem ? (stem.cloneNode(true) as HTMLElement) : null
    block.innerHTML = ''
    if (stemNode) block.appendChild(stemNode)
    block.appendChild(opts)
  })

  root.querySelectorAll<HTMLInputElement>('input.answer, input[data-question-num]').forEach((inp) => {
    inp.removeAttribute('readonly')
    inp.removeAttribute('disabled')
  })

  root.querySelectorAll('.answer-radio > div:empty, .answer-checkbox > img').forEach((n) => n.remove())

  stripLayoutStyles(root)
  groupPaperSections(root)
  layoutMatchingBlocks(root)
  layoutReadingMatching(root)

  return root.innerHTML
}

function isIgnorableMatchNode(node: Element): boolean {
  if (node.tagName === 'BR') return true
  if (node.tagName === 'P' && !(node.textContent || '').replace(/\s+/g, '')) {
    return !node.querySelector('input, table, img')
  }
  return false
}

function wrapMatchSplit(
  doc: Document,
  parent: Element,
  leftNodes: Element[],
  rightNodes: Element[],
) {
  const split = doc.createElement('div')
  split.className = 'match-split'
  const left = doc.createElement('div')
  left.className = 'match-pane match-questions'
  const right = doc.createElement('div')
  right.className = 'match-pane match-options'
  const anchor = leftNodes[0] || rightNodes[0]
  parent.insertBefore(split, anchor)
  leftNodes.forEach((n) => left.appendChild(n))
  rightNodes.forEach((n) => right.appendChild(n))
  split.appendChild(left)
  split.appendChild(right)
}

function layoutQtMatching(container: Element) {
  const doc = container.ownerDocument
  for (;;) {
    const kids = [...container.children]
    const i = kids.findIndex((node) => node.classList.contains('qt-d'))
    if (i < 0) return
    const node = kids[i]
    const leftNodes: Element[] = []
    let j = i + 1
    if (kids[j]?.classList.contains('qt-f')) {
      leftNodes.push(kids[j])
      j += 1
    }
    if (
      kids[j]?.classList.contains('qt-topic') &&
      kids[j].querySelector('.qt-g, input[data-question-num]')
    ) {
      leftNodes.push(kids[j])
    } else {
      while (kids[j]?.classList.contains('qt-g')) {
        leftNodes.push(kids[j])
        j += 1
      }
    }
    if (!leftNodes.length) return
    wrapMatchSplit(doc, container, leftNodes, [node])
  }
}

function tableLooksLikeOptionBox(table: Element): boolean {
  if (table.querySelector('input, textarea, select')) return false
  const text = (table.textContent || '').replace(/\s+/g, ' ')
  if (text.length < 8 || text.length > 2500) return false
  return /(?:^|\s)A(?:\s|[.、:：)])/.test(` ${text} `) && /(?:^|\s)B(?:\s|[.、:：)])/.test(` ${text} `)
}

function tableLooksLikeMatchQuestions(table: Element): boolean {
  return table.querySelectorAll('input[data-question-num]').length >= 3
}

function layoutTableMatching(container: Element) {
  const doc = container.ownerDocument
  const kids = [...container.children]
  for (let i = 0; i < kids.length; i++) {
    const node = kids[i]
    if (node.classList.contains('match-split')) continue

    // 同一包裹层里：选项表在前、题目表在后
    if (node.tagName !== 'TABLE') {
      const inner = [...node.children].filter((c) => !isIgnorableMatchNode(c))
      const tables = inner.filter((c) => c.tagName === 'TABLE')
      if (
        tables.length === 2 &&
        tableLooksLikeOptionBox(tables[0]) &&
        tableLooksLikeMatchQuestions(tables[1])
      ) {
        wrapMatchSplit(doc, node, [tables[1]], [tables[0]])
        continue
      }
    }

    if (node.tagName === 'TABLE' && tableLooksLikeOptionBox(node)) {
      let k = i + 1
      while (k < kids.length && isIgnorableMatchNode(kids[k])) k += 1
      const next = kids[k]
      if (next?.tagName === 'TABLE' && tableLooksLikeMatchQuestions(next)) {
        wrapMatchSplit(doc, container, [next], [node])
      }
    }
  }
}

function layoutMatchingBlocks(root: Element) {
  const containers: Element[] = [root, ...root.querySelectorAll('.paper-section, .paper-body')]
  containers.forEach((box) => {
    layoutQtMatching(box)
    layoutTableMatching(box)
    ;[...box.children].forEach((child) => {
      if (child.classList.contains('match-split') || child.classList.contains('paper-section')) return
      layoutTableMatching(child)
    })
  })

  root.querySelectorAll<HTMLElement>('.match-split table').forEach((table) => {
    table.style.removeProperty('width')
    table.style.removeProperty('max-width')
    table.style.removeProperty('margin')
    table.removeAttribute('width')
  })

  root.querySelectorAll<HTMLInputElement>('.match-questions input[data-question-num], .qt-g input[data-question-num]').forEach((inp) => {
    const num = inp.getAttribute('data-question-num')
    if (num && (!inp.placeholder || inp.placeholder === 'answers here')) {
      inp.placeholder = num
    }
  })
}
