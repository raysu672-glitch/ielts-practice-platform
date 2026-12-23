/** 阅读匹配题交互：乱序匹配点选，段落/人名匹配拖拽。 */

export type MatchOption = {
  code: string
  label: string
  store: string
}

const ROMAN = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix', 'x', 'xi', 'xii', 'xiii', 'xiv', 'xv']

function clean(s: string) {
  return s.replace(/\u00a0/g, ' ').replace(/\s+/g, ' ').trim()
}

function textOf(el: Element | null | undefined) {
  return clean(el?.textContent || '')
}

export function isReadingPaper(root: Element) {
  return (
    root.classList.contains('single-read-content') ||
    !!root.querySelector('.single-read-content') ||
    /reading passage/i.test(root.textContent || '')
  )
}

function sectionsOf(root: Element): Element[][] {
  const heads = [...root.querySelectorAll('.st-c2')]
  return heads.map((head) => {
    const nodes: Element[] = []
    let n = head.nextElementSibling
    while (n && !n.classList.contains('st-c2')) {
      nodes.push(n)
      n = n.nextElementSibling
    }
    return nodes
  })
}

function instructionOf(nodes: Element[]) {
  return nodes
    .filter((n) => n.classList.contains('st-c'))
    .map((n) => textOf(n))
    .join(' ')
}

function bodyNodes(nodes: Element[]) {
  return nodes.filter((n) => !n.classList.contains('st-c'))
}

function textInputsOf(nodes: Element[]): HTMLInputElement[] {
  const out: HTMLInputElement[] = []
  for (const n of nodes) {
    const list = n.matches('input[data-question-num]')
      ? [n as HTMLInputElement]
      : [...n.querySelectorAll<HTMLInputElement>('input[data-question-num]')]
    for (const inp of list) {
      const type = (inp.getAttribute('type') || 'text').toLowerCase()
      if (type === 'text') out.push(inp)
    }
  }
  return out
}

function normalizeDash(s: string) {
  return s.replace(/[–—]/g, '-')
}

export function letterRange(instr: string): string[] {
  const t = normalizeDash(instr)
  const m =
    t.match(/(?:paragraphs?|sections?)\s*,?\s*(?:labelled\s+|labeled\s+)?A\s*-\s*([A-Za-z])\b/i) ||
    t.match(/\bA\s*-\s*([A-Za-z])\b/)
  if (m) {
    let end = m[1]
    if (end === 'l') end = 'I'
    end = end.toUpperCase()
    if (/^[A-Z]$/.test(end) && end >= 'A') {
      const letters: string[] = []
      for (let c = 65; c <= end.charCodeAt(0); c++) letters.push(String.fromCharCode(c))
      return letters
    }
  }
  const listed = [...t.matchAll(/\b([A-Z])\b(?=\s*(?:,|or\b))/g)].map((x) => x[1].toUpperCase())
  const orLast = t.match(/\bor\s+([A-Z])\b/i)
  if (listed[0] === 'A' && orLast) {
    const end = orLast[1].toUpperCase()
    const letters: string[] = []
    for (let c = 65; c <= end.charCodeAt(0); c++) letters.push(String.fromCharCode(c))
    return letters
  }
  return []
}

function romanFromLetter(code: string) {
  const i = code.toUpperCase().charCodeAt(0) - 65
  return ROMAN[i] || code
}

function isInfoInstruction(instr: string) {
  const t = instr.toLowerCase()
  return /which (paragraph|section)s? contains/.test(t) || /which of the (paragraphs|sections)/.test(t)
}

function isHeadingInstruction(instr: string) {
  return /heading/i.test(instr) && /list of headings|correct headings?|suitable heading/i.test(instr)
}

function isFeatureInstruction(instr: string) {
  const t = instr.toLowerCase()
  if (isInfoInstruction(instr)) return false
  return /\bmatch\b/.test(t) || /\bclassify\b/.test(t) || /correct ending/.test(t)
}

function isBankInstruction(instr: string) {
  const t = instr.toLowerCase()
  return /list of (words|phrases|responses)/.test(t) || /from the box/.test(t) || /move the correct/.test(t)
}

function reusable(instr: string) {
  return /more than once/i.test(instr)
}

function linedText(el: Element): string {
  let out = ''
  const walk = (node: Node) => {
    if (node.nodeType === 3) {
      out += node.nodeValue || ''
      return
    }
    if (node.nodeType !== 1) return
    const eln = node as Element
    const tag = eln.tagName
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') {
      out += '\n'
      return
    }
    if (tag === 'IMG') return
    const block = /^(BR|P|DIV|TR|LI|SECTION|H[1-6]|TD|TH|TABLE|TBODY|UL|OL)$/.test(tag)
    if (block) out += '\n'
    eln.childNodes.forEach(walk)
    if (block) out += '\n'
  }
  walk(el)
  return out
    .replace(/\u00a0/g, ' ')
    .split('\n')
    .map((s) => s.replace(/[ \t]+/g, ' ').trim())
    .filter(Boolean)
    .join('\n')
}

function parseQtD(bank: Element): MatchOption[] {
  const rows = [...bank.querySelectorAll('.qt-d3')]
  const opts: MatchOption[] = []
  for (const row of rows) {
    const mark = row.querySelector(':scope > span')
    const code = clean(mark?.textContent || '')
    if (!code) return []
    const clone = row.cloneNode(true) as Element
    clone.querySelector(':scope > span')?.remove()
    const label = clean(clone.textContent || '')
    if (!label) return []
    opts.push({ code, label, store: code })
  }
  return opts
}

function parseLines(text: string): MatchOption[] {
  const lines = text.split('\n').map(clean).filter(Boolean)
  const opts: MatchOption[] = []
  for (const line of lines) {
    if (/^(list of|example)\b/i.test(line)) continue
    const marks: { idx: number; code: string }[] = []
    const re = /(^|\s)([A-Z])(?=(?:\s*[.、:：)])|\s|[A-Z])/g
    let m: RegExpExecArray | null
    while ((m = re.exec(line))) {
      marks.push({ idx: m.index + m[1].length, code: m[2] })
    }
    let pieces = [line]
    if (marks.length >= 2 && marks[0].idx === 0) {
      const consecutive = marks.every(
        (mk, i) => i === 0 || mk.code.charCodeAt(0) === marks[i - 1].code.charCodeAt(0) + 1,
      )
      if (consecutive) {
        pieces = marks.map((mk, i) =>
          line.slice(mk.idx, i + 1 < marks.length ? marks[i + 1].idx : line.length).trim(),
        )
      }
    }
    for (const piece of pieces) {
      const mm = piece.match(/^([A-Z])(?:\s*[.、:：)]\s*|\s+|(?=[A-Z]))(.+)$/)
      if (mm) {
        const label = clean(mm[2])
        if (label) opts.push({ code: mm[1], label, store: mm[1] })
        continue
      }
      const roman = piece.match(/^(i{1,3}|iv|vi{0,3}|ix|x|xi{0,3}|xiv|xv)\s*[.、:：)]?\s+(.+)$/i)
      if (roman && ROMAN.includes(roman[1].toLowerCase())) {
        opts.push({ code: roman[1].toLowerCase(), label: clean(roman[2]), store: roman[1].toLowerCase() })
        continue
      }
      if (!opts.length) continue
      if (/^\d{1,2}\b/.test(piece)) continue
      const last = opts[opts.length - 1]
      if (!/^(list of|example)\b/i.test(piece) && piece.length < 180) {
        last.label = clean(`${last.label} ${piece}`)
      }
    }
  }
  return opts
}

function isSequence(opts: MatchOption[]) {
  if (opts.length < 2) return false
  const codes = opts.map((o) => o.code)
  if (codes[0].toUpperCase() === 'A') {
    return codes.every((c, i) => c.toUpperCase() === String.fromCharCode(65 + i))
  }
  if (codes[0].toLowerCase() === 'i') {
    return codes.every((c, i) => c.toLowerCase() === ROMAN[i])
  }
  return false
}

type Bank = { el: Element; options: MatchOption[]; title: string; synthetic?: boolean }

function bankTitle(el: Element) {
  const titleEl = [...el.querySelectorAll('.qt-d2, *')].find((x) => {
    const t = textOf(x)
    return /^list of\b/i.test(t) && t.length < 48
  })
  return titleEl ? textOf(titleEl).replace(/[:：]$/, '') : ''
}

function docMarker(el: Element) {
  const mark = el.ownerDocument.createElement('div')
  mark.textContent = '\u0001'
  return mark
}

function findBank(nodes: Element[]): Bank | null {
  const body = bodyNodes(nodes)
  const candidates: Bank[] = []
  for (const node of body) {
    const els = [node, ...node.querySelectorAll('*')]
    for (const el of els) {
      if (el.querySelector('input[data-question-num]')) continue
      if (el.classList.contains('qt-d')) {
        const opts = parseQtD(el)
        if (isSequence(opts)) candidates.push({ el, options: opts, title: bankTitle(el) })
        continue
      }
      if (el.closest('.qt-d')) continue
      if (!/^(TABLE|P|DIV|SECTION|UL|OL)$/.test(el.tagName)) continue
      const opts = parseLines(linedText(el))
      if (!isSequence(opts)) continue
      candidates.push({ el, options: opts, title: bankTitle(el) })
    }
  }
  if (!candidates.length) {
    // 选项各自成段：从整组正文里找连续字母选项
    for (const node of body) {
      if (node.querySelector('input[data-question-num]') && !node.matches('.rd-d')) continue
      const opts = parseLines(linedText(node))
      if (isSequence(opts) && !node.querySelector('input[data-question-num]')) {
        candidates.push({ el: node, options: opts, title: bankTitle(node) })
      }
    }
  }
  if (!candidates.length) {
    // 选项和题目混在同一容器里：只取第一个题号输入之前的文字
    for (const node of body) {
      const clone = node.cloneNode(true) as Element
      clone.querySelectorAll('table').forEach((t) => t.replaceWith(docMarker(clone)))
      const lines = linedText(clone).split('\n')
      const before: string[] = []
      for (const line of lines) {
        if (line === '\u0001') break
        if (/^\d{1,2}[.)]?\s/.test(line) || /^\d{1,2}$/.test(line)) break
        before.push(line)
      }
      const opts = parseLines(before.join('\n'))
      if (isSequence(opts)) {
        candidates.push({ el: node, options: opts, title: bankTitle(node), synthetic: true })
      }
    }
  }
  if (!candidates.length) return null
  candidates.sort((a, b) => {
    if (b.options.length !== a.options.length) return b.options.length - a.options.length
    return a.el.querySelectorAll('*').length - b.el.querySelectorAll('*').length
  })
  return candidates[0]
}

function makeRadio(src: HTMLInputElement, value: string) {
  const input = src.cloneNode(false) as HTMLInputElement
  input.setAttribute('type', 'radio')
  input.setAttribute('value', value)
  input.removeAttribute('placeholder')
  input.removeAttribute('style')
  input.className = 'mi-radio'
  input.setAttribute('name', `mi-${src.getAttribute('data-question-num') || ''}`)
  input.removeAttribute('checked')
  return input
}

function buildInfoGrid(doc: Document, nodes: Element[], letters: string[]) {
  const inputs = textInputsOf(nodes)
  if (!inputs.length || letters.length < 2) return false
  const rows = inputs.map((inp) => inp.closest('.qt-g')).filter((x): x is Element => !!x)
  if (rows.length !== inputs.length) return false

  const table = doc.createElement('table')
  table.className = 'mi-grid'
  const thead = doc.createElement('thead')
  const hr = doc.createElement('tr')
  hr.appendChild(doc.createElement('th'))
  for (const letter of letters) {
    const th = doc.createElement('th')
    th.textContent = letter
    hr.appendChild(th)
  }
  thead.appendChild(hr)
  table.appendChild(thead)
  const tbody = doc.createElement('tbody')

  rows.forEach((row, idx) => {
    const inp = inputs[idx]
    const num = inp.getAttribute('data-question-num') || ''
    const tr = doc.createElement('tr')
    const stem = doc.createElement('td')
    stem.className = 'mi-grid-stem'
    const numSpan = doc.createElement('span')
    numSpan.className = 'mi-grid-num'
    numSpan.textContent = clean(row.querySelector('.qt-g2')?.textContent || num)
    const body = doc.createElement('span')
    body.className = 'mi-grid-text'
    const clone = row.cloneNode(true) as Element
    clone.querySelectorAll('input, .qt-g2').forEach((x) => x.remove())
    body.textContent = textOf(clone)
    stem.append(numSpan, doc.createTextNode(' '), body)
    tr.appendChild(stem)
    for (const letter of letters) {
      const td = doc.createElement('td')
      td.className = 'mi-grid-cell'
      const label = doc.createElement('label')
      label.className = 'mi-grid-hit'
      const radio = makeRadio(inp, letter)
      radio.setAttribute('aria-label', `${num} ${letter}`)
      label.appendChild(radio)
      td.appendChild(label)
      tr.appendChild(td)
    }
    tbody.appendChild(tr)
  })
  table.appendChild(tbody)

  const wrap = doc.createElement('div')
  wrap.className = 'mi-grid-wrap'
  wrap.appendChild(table)
  const first = rows[0]
  first.parentElement?.insertBefore(wrap, first)
  rows.forEach((row) => row.remove())
  return true
}

function stripInlineOptions(container: Element, options: MatchOption[]) {
  const codes = new Set(options.map((o) => o.code.toUpperCase()))
  const remove: Node[] = []
  for (const child of [...container.childNodes]) {
    if (child.nodeType !== 1) continue
    const el = child as Element
    if (el.matches('table, .mi-bank') || el.querySelector('table, input[data-question-num]')) break
    const t = textOf(el)
    const m = t.match(/^([A-Z])(?:\s*[.、:：)]\s*|\s+)(.+)$/)
    if (m && codes.has(m[1].toUpperCase())) {
      remove.push(el)
      const next = el.nextSibling
      if (next && next.nodeType === 1 && (next as Element).tagName === 'BR') remove.push(next)
    }
  }
  remove.forEach((n) => n.parentNode?.removeChild(n))
}

function chipText(opt: MatchOption) {
  return opt.label ? `${opt.code}. ${opt.label}` : opt.code
}

function buildDrag(doc: Document, nodes: Element[], bank: Bank, heading: boolean, canReuse: boolean) {
  const inputs = textInputsOf(bodyNodes(nodes))
  if (!inputs.length) return false
  const options = bank.options.map((opt) => {
    if (!heading) return opt
    if (/^[A-Z]$/.test(opt.code)) {
      const roman = romanFromLetter(opt.code)
      return { code: roman, label: opt.label, store: roman }
    }
    return opt
  })

  const groupId = `mi-${inputs[0].getAttribute('data-question-num') || '0'}`
  const bankEl = doc.createElement('div')
  bankEl.className = 'mi-bank'
  bankEl.dataset.miGroup = groupId
  bankEl.dataset.miReuse = canReuse ? '1' : '0'
  bankEl.dataset.miHeading = heading ? '1' : '0'
  if (bank.title) {
    const title = doc.createElement('div')
    title.className = 'mi-bank-title'
    title.textContent = bank.title
    bankEl.appendChild(title)
  }
  const list = doc.createElement('div')
  list.className = 'mi-bank-list'
  for (const opt of options) {
    const slot = doc.createElement('div')
    slot.className = 'mi-bank-slot'
    const chip = doc.createElement('button')
    chip.type = 'button'
    chip.className = 'mi-chip'
    chip.dataset.miGroup = groupId
    chip.dataset.miCode = opt.store
    chip.dataset.miLabel = chipText(opt)
    chip.textContent = chipText(opt)
    slot.appendChild(chip)
    list.appendChild(slot)
  }
  bankEl.appendChild(list)

  for (const inp of inputs) {
    const num = inp.getAttribute('data-question-num') || ''
    const slot = doc.createElement('span')
    slot.className = 'mi-drop'
    slot.dataset.miGroup = groupId
    slot.dataset.miNum = num
    if (heading) slot.dataset.miHeading = '1'
    const parent = inp.parentElement
    if (!parent) continue
    parent.insertBefore(slot, inp)
    slot.appendChild(inp)
    inp.classList.add('mi-drop-input')
    inp.placeholder = `${num}拖拽或输入选项字母`
    inp.setAttribute('data-mi-drop', groupId)
    const face = doc.createElement('span')
    face.className = 'mi-drop-face'
    face.textContent = `${num}拖拽或输入选项字母`
    slot.appendChild(face)
    const clear = doc.createElement('button')
    clear.type = 'button'
    clear.className = 'mi-drop-clear'
    clear.setAttribute('aria-label', `清除第${num}题`)
    clear.textContent = '×'
    slot.appendChild(clear)
  }

  const anchor = bank.el
  const parent = anchor.parentElement
  if (!parent) return false
  if (bank.synthetic) {
    const last = inputs[inputs.length - 1]
    const host = last.closest('.qt-g, tr, p') || last.parentElement || last
    host.parentElement?.insertBefore(bankEl, host.nextSibling)
    if (!anchor.matches('img') && !anchor.querySelector('img')) stripInlineOptions(anchor, bank.options)
  } else {
    parent.insertBefore(bankEl, anchor)
    anchor.remove()
    const last = inputs[inputs.length - 1]
    const host = last.closest('.qt-g, tr, p') || last.parentElement
    if (host?.parentElement && bankEl.parentElement) {
      const after = host.closest('table') || host
      if (after.parentElement === bankEl.parentElement && after !== bankEl) {
        after.parentElement.insertBefore(bankEl, after.nextSibling)
      }
    }
  }
  return true
}

function synthesizeFromRange(nodes: Element[], instr: string): Bank | null {
  const letters = letterRange(instr)
  if (letters.length < 2) return null
  const img = bodyNodes(nodes)
    .flatMap((n) => (n.matches('img') ? [n] : [...n.querySelectorAll('img')]))
    .find(Boolean)
  if (!img) return null
  const holder = img.closest('.qt-h') || img
  return {
    el: holder,
    synthetic: true,
    title: '',
    options: letters.map((code) => ({ code, label: '', store: code })),
  }
}

export function layoutReadingMatching(root: Element) {
  if (!isReadingPaper(root)) return
  const doc = root.ownerDocument
  for (const nodes of sectionsOf(root)) {
    const body = bodyNodes(nodes)
    const inputs = textInputsOf(body)
    if (!inputs.length) continue
    const instr = instructionOf(nodes)
    const whole = `${instr} ${body.map(textOf).join(' ')}`

    const info = isInfoInstruction(instr)
    const heading = isHeadingInstruction(instr)
    const mapLetters = /\b(map|diagram)\b/i.test(whole) && /correct letters?/i.test(whole) && !/summary|notes|flow/i.test(instr) && letterRange(whole).length >= 2
    const feature = isFeatureInstruction(whole) || mapLetters

    if (info) {
      const letters = letterRange(instr)
      if (letters.length) buildInfoGrid(doc, body, letters)
      continue
    }

    // 摘要选词的答案有时是单词本身，不纳入本次拖拽
    if (!(heading || feature)) continue

    let bank = findBank(nodes)
    if (!bank && heading) {
      const letters = letterRange(instr)
      if (letters.length && inputs.every((inp) => inp.closest('.qt-g'))) {
        buildInfoGrid(doc, body, letters)
      }
      continue
    }
    if (!bank && feature) bank = synthesizeFromRange(nodes, instr)
    if (!bank) continue
    buildDrag(doc, nodes, bank, heading, reusable(whole))
  }
}

function bankFor(root: ParentNode, group: string) {
  return [...root.querySelectorAll<HTMLElement>('.mi-bank')].find((b) => b.dataset.miGroup === group)
}

function syncSlot(slot: HTMLElement, root: ParentNode) {
  const input = slot.querySelector<HTMLInputElement>('input.mi-drop-input')
  if (!input) return
  const group = slot.dataset.miGroup || ''
  const value = input.value.trim()
  const face = slot.querySelector<HTMLElement>('.mi-drop-face')
  const bank = bankFor(root, group)
  const chip = bank
    ? [...bank.querySelectorAll<HTMLElement>('.mi-chip')].find((c) => {
        const code = (c.dataset.miCode || '').toLowerCase()
        const v = value.toLowerCase()
        if (!v) return false
        if (code === v) return true
        if (bank.dataset.miHeading === '1' && /^[a-z]$/.test(v) && romanFromLetter(v) === code) return true
        return false
      })
    : undefined
  if (!face) return
  if (value && chip) {
    face.textContent = chip.dataset.miLabel || value
    slot.classList.add('is-filled')
  } else if (value) {
    face.textContent = value
    slot.classList.add('is-filled')
  } else {
    face.textContent = `${slot.dataset.miNum || ''}拖拽或输入选项字母`
    slot.classList.remove('is-filled')
  }
}

function refreshBank(bank: HTMLElement, root: ParentNode) {
  const group = bank.dataset.miGroup || ''
  const reuse = bank.dataset.miReuse === '1'
  const used = new Set<string>()
  root.querySelectorAll<HTMLElement>('.mi-drop').forEach((slot) => {
    if (slot.dataset.miGroup !== group) return
    const input = slot.querySelector<HTMLInputElement>('input.mi-drop-input')
    const value = (input?.value || '').trim().toLowerCase()
    if (value) used.add(value)
  })
  bank.querySelectorAll<HTMLElement>('.mi-chip').forEach((chip) => {
    const code = (chip.dataset.miCode || '').toLowerCase()
    const taken = !reuse && used.has(code)
    chip.classList.toggle('is-used', taken)
  })
}

export function syncMatchingInteractions(root: ParentNode) {
  root.querySelectorAll<HTMLElement>('.mi-drop').forEach((slot) => syncSlot(slot, root))
  root.querySelectorAll<HTMLElement>('.mi-bank').forEach((bank) => refreshBank(bank, root))
}

function commit(input: HTMLInputElement, value: string, root: ParentNode) {
  input.value = value
  input.dispatchEvent(new Event('input', { bubbles: true }))
  input.dispatchEvent(new Event('change', { bubbles: true }))
  syncMatchingInteractions(root)
}

function normalizeTyped(bank: HTMLElement | undefined, raw: string) {
  const v = raw.trim()
  if (!bank || !v) return v
  const chips = [...bank.querySelectorAll<HTMLElement>('.mi-chip')]
  const hit = chips.find((c) => (c.dataset.miCode || '').toLowerCase() === v.toLowerCase())
  if (hit) return hit.dataset.miCode || v
  if (bank.dataset.miHeading === '1' && /^[A-Za-z]$/.test(v)) {
    const roman = romanFromLetter(v)
    const romanChip = chips.find((c) => (c.dataset.miCode || '').toLowerCase() === roman)
    if (romanChip) return romanChip.dataset.miCode || roman
  }
  return v
}

export function attachMatchingInteractions(root: HTMLElement, isReadOnly: () => boolean) {
  let drag: {
    chip: HTMLElement
    ghost: HTMLElement
    startX: number
    startY: number
    moved: boolean
    fromSlot: HTMLElement | null
  } | null = null
  let armed: HTMLElement | null = null

  const clearArm = () => {
    armed?.classList.remove('is-armed')
    armed = null
  }

  const place = (slot: HTMLElement, chip: HTMLElement) => {
    const input = slot.querySelector<HTMLInputElement>('input.mi-drop-input')
    if (!input || input.disabled) return
    const code = chip.dataset.miCode || ''
    const bank = bankFor(root, slot.dataset.miGroup || '')
    if (!bank || bank.dataset.miGroup !== chip.dataset.miGroup) return
    if (bank.dataset.miReuse !== '1') {
      root.querySelectorAll<HTMLElement>('.mi-drop').forEach((other) => {
        if (other === slot || other.dataset.miGroup !== slot.dataset.miGroup) return
        const otherInput = other.querySelector<HTMLInputElement>('input.mi-drop-input')
        if (otherInput && (otherInput.value || '').toLowerCase() === code.toLowerCase()) {
          commit(otherInput, '', root)
        }
      })
    }
    commit(input, code, root)
  }

  const hitAt = (x: number, y: number, selector: string) => {
    for (const node of document.elementsFromPoint(x, y)) {
      if (node.classList.contains('mi-ghost') || node.closest('.mi-ghost')) continue
      const hit = node.closest(selector) as HTMLElement | null
      if (hit && root.contains(hit)) return hit
    }
    return null
  }

  const onPointerDown = (e: PointerEvent) => {
    if (isReadOnly() || e.button !== 0) return
    const target = e.target as HTMLElement
    let chip = target.closest?.('.mi-chip') as HTMLElement | null
    const fromSlot = target.closest?.('.mi-drop') as HTMLElement | null
    if ((!chip || !root.contains(chip)) && fromSlot && root.contains(fromSlot) && fromSlot.classList.contains('is-filled')) {
      if (target.closest?.('.mi-drop-clear')) return
      const input = fromSlot.querySelector<HTMLInputElement>('input.mi-drop-input')
      const bank = bankFor(root, fromSlot.dataset.miGroup || '')
      const value = (input?.value || '').trim().toLowerCase()
      chip =
        [...(bank?.querySelectorAll<HTMLElement>('.mi-chip') || [])].find((c) => {
          const code = (c.dataset.miCode || '').toLowerCase()
          return code === value || (bank?.dataset.miHeading === '1' && /^[a-z]$/.test(value) && romanFromLetter(value) === code)
        }) || null
    }
    if (!chip || !root.contains(chip)) return
    if (chip.classList.contains('is-used') && !(fromSlot && root.contains(fromSlot))) return
    const ghost = chip.cloneNode(true) as HTMLElement
    ghost.classList.add('mi-ghost')
    ghost.classList.remove('is-armed')
    document.body.appendChild(ghost)
    ghost.style.left = `${e.clientX + 8}px`
    ghost.style.top = `${e.clientY + 8}px`
    drag = {
      chip,
      ghost,
      startX: e.clientX,
      startY: e.clientY,
      moved: false,
      fromSlot: fromSlot && root.contains(fromSlot) ? fromSlot : null,
    }
    chip.classList.add('is-dragging')
  }

  const onPointerMove = (e: PointerEvent) => {
    if (!drag) return
    if (Math.hypot(e.clientX - drag.startX, e.clientY - drag.startY) > 4) drag.moved = true
    drag.ghost.style.left = `${e.clientX + 8}px`
    drag.ghost.style.top = `${e.clientY + 8}px`
    root.querySelectorAll('.mi-drop.is-over').forEach((n) => n.classList.remove('is-over'))
    const slot = hitAt(e.clientX, e.clientY, '.mi-drop')
    if (slot && slot.dataset.miGroup === drag.chip.dataset.miGroup) slot.classList.add('is-over')
  }

  const onPointerUp = (e: PointerEvent) => {
    if (!drag) return
    const current = drag
    drag = null
    current.ghost.remove()
    current.chip.classList.remove('is-dragging')
    root.querySelectorAll('.mi-drop.is-over').forEach((n) => n.classList.remove('is-over'))
    if (isReadOnly()) return
    const slot = hitAt(e.clientX, e.clientY, '.mi-drop')
    const bank = hitAt(e.clientX, e.clientY, '.mi-bank')
    if (current.moved) {
      clearArm()
      if (slot && root.contains(slot) && slot.dataset.miGroup === current.chip.dataset.miGroup) {
        place(slot, current.chip)
      } else if (current.fromSlot && bank && bank.dataset.miGroup === current.fromSlot.dataset.miGroup) {
        const input = current.fromSlot.querySelector<HTMLInputElement>('input.mi-drop-input')
        if (input) commit(input, '', root)
      }
      return
    }
    if (current.fromSlot) return
    if (armed === current.chip) {
      clearArm()
      return
    }
    clearArm()
    armed = current.chip
    armed.classList.add('is-armed')
  }

  const onClick = (e: MouseEvent) => {
    if (isReadOnly()) return
    const target = e.target as HTMLElement
    const clear = target.closest?.('.mi-drop-clear') as HTMLElement | null
    if (clear && root.contains(clear)) {
      e.preventDefault()
      const slot = clear.closest('.mi-drop') as HTMLElement
      const input = slot.querySelector<HTMLInputElement>('input.mi-drop-input')
      if (input) commit(input, '', root)
      clearArm()
      return
    }
    const slot = target.closest?.('.mi-drop') as HTMLElement | null
    if (slot && root.contains(slot) && armed && armed.dataset.miGroup === slot.dataset.miGroup) {
      e.preventDefault()
      place(slot, armed)
      clearArm()
    }
  }

  const onInput = (e: Event) => {
    const input = e.target as HTMLInputElement
    if (!input?.classList?.contains('mi-drop-input')) return
    const slot = input.closest('.mi-drop') as HTMLElement | null
    if (!slot) return
    const bank = bankFor(root, slot.dataset.miGroup || '')
    const typed = input.value
    const next = normalizeTyped(bank, typed)
    if (next !== typed && typed.trim()) input.value = next
    syncMatchingInteractions(root)
  }

  root.addEventListener('pointerdown', onPointerDown)
  document.addEventListener('pointermove', onPointerMove)
  document.addEventListener('pointerup', onPointerUp)
  root.addEventListener('click', onClick)
  root.addEventListener('input', onInput)
  syncMatchingInteractions(root)

  return () => {
    root.removeEventListener('pointerdown', onPointerDown)
    document.removeEventListener('pointermove', onPointerMove)
    document.removeEventListener('pointerup', onPointerUp)
    root.removeEventListener('click', onClick)
    root.removeEventListener('input', onInput)
    drag?.ghost.remove()
    drag = null
  }
}

export function inspectReadingMatching(root: Element) {
  return sectionsOf(root).map((nodes) => {
    const instr = instructionOf(nodes)
    const body = bodyNodes(nodes)
    const whole = `${instr} ${body.map(textOf).join(' ')}`
    const bank = findBank(nodes)
    return {
      head: textOf(nodes[0]?.previousElementSibling),
      instr: instr.slice(0, 180),
      info: isInfoInstruction(instr),
      heading: isHeadingInstruction(instr),
      feature: isFeatureInstruction(whole),
      bankish: isBankInstruction(instr),
      inputs: textInputsOf(body).length,
      bank: bank ? bank.options.map((o) => o.code).join(',') : '',
      title: bank?.title || '',
    }
  })
}

export { findBank, isInfoInstruction, isHeadingInstruction, isFeatureInstruction, isBankInstruction }
