import { useEffect, useRef } from 'react'
import { NORMALIZE_VERSION, normalizePaperHtml } from '../lib/normalizePaper'
import { attachMatchingInteractions, syncMatchingInteractions } from '../lib/matchingInteraction'
import '../lib/matchingInteraction.css'
import type { GradeItem } from '../lib/grade'

type Props = {
  html: string
  answers: Record<string, string>
  onAnswer: (num: string, value: string) => void
  readOnly?: boolean
  reviewItems?: GradeItem[]
}

/** 题干只挂载一次，避免 React 重渲染打断输入。 */
export default function PaperHost({
  html,
  answers,
  onAnswer,
  readOnly = false,
  reviewItems,
}: Props) {
  const ref = useRef<HTMLDivElement>(null)
  const onAnswerRef = useRef(onAnswer)
  onAnswerRef.current = onAnswer

  useEffect(() => {
    const el = ref.current
    if (!el) return
    el.innerHTML = normalizePaperHtml(html)

    // 听力地图/过程图：点击放大，方便看清标注文字
    el.querySelectorAll<HTMLImageElement>(
      'img.qt-img, img.ptImg, .qt-h img, .paper-section img',
    ).forEach((img) => {
      if (img.closest('.answer-checkbox')) return
      img.classList.add('paper-zoomable')
      img.setAttribute('title', '点击放大查看')
      if (!img.alt) img.alt = '题目配图'
    })

    const openZoom = (src: string) => {
      const existing = document.querySelector('.paper-img-lightbox')
      existing?.remove()
      const overlay = document.createElement('div')
      overlay.className = 'paper-img-lightbox'
      overlay.innerHTML = `<button type="button" class="paper-img-lightbox-close" aria-label="关闭">×</button><img src="${src.replace(/"/g, '&quot;')}" alt="题目配图放大" />`
      const close = () => {
        overlay.remove()
        document.removeEventListener('keydown', onKey)
      }
      const onKey = (ev: KeyboardEvent) => {
        if (ev.key === 'Escape') close()
      }
      overlay.addEventListener('click', (ev) => {
        const t = ev.target as HTMLElement
        if (t === overlay || t.classList.contains('paper-img-lightbox-close')) close()
      })
      document.addEventListener('keydown', onKey)
      document.body.appendChild(overlay)
    }

    const onImgClick = (e: Event) => {
      const t = e.target as HTMLElement
      if (!(t instanceof HTMLImageElement) || !t.classList.contains('paper-zoomable')) return
      e.preventDefault()
      openZoom(t.currentSrc || t.src)
    }
    el.addEventListener('click', onImgClick)

    const applyMultiSelect = (label: HTMLLabelElement) => {
      const start = label.dataset.qStart
      const end = label.dataset.qEnd
      const count = Number(label.dataset.count || 0)
      if (!start || !end || count < 2) return false
      const list = label.closest('.opt-list')
      if (!list) return false
      const checked = [...list.querySelectorAll<HTMLInputElement>('input[type=checkbox]:checked')].map(
        (i) => i.value,
      )
      if (checked.length > count) {
        const boxes = [...list.querySelectorAll<HTMLInputElement>('input[type=checkbox]:checked')]
        boxes.slice(0, checked.length - count).forEach((b) => {
          b.checked = false
        })
      }
      const final = [...list.querySelectorAll<HTMLInputElement>('input[type=checkbox]:checked')].map(
        (i) => i.value,
      )
      const s = Number(start)
      const e = Number(end)
      for (let n = s; n <= e; n++) onAnswerRef.current(String(n), '')
      final.forEach((letter, idx) => {
        onAnswerRef.current(String(s + idx), letter)
      })
      return true
    }

    const handler = (e: Event) => {
      if (readOnly) {
        e.preventDefault()
        return
      }
      const t = e.target as HTMLInputElement
      if (!t || t.tagName !== 'INPUT') return
      const label = t.closest('label.opt-label') as HTMLLabelElement | null
      if (t.type === 'checkbox' && label && applyMultiSelect(label)) return
      const num = t.getAttribute('data-question-num')
      if (!num) return
      if (t.type === 'checkbox') {
        onAnswerRef.current(num, t.checked ? t.value : '')
      } else {
        onAnswerRef.current(num, t.value)
      }
    }
    el.addEventListener('input', handler)
    el.addEventListener('change', handler)
    const detachMatching = attachMatchingInteractions(el, () => readOnly)
    return () => {
      detachMatching()
      el.removeEventListener('input', handler)
      el.removeEventListener('change', handler)
      el.removeEventListener('click', onImgClick)
      document.querySelector('.paper-img-lightbox')?.remove()
      el.innerHTML = ''
    }
  }, [html, NORMALIZE_VERSION, readOnly])

  useEffect(() => {
    const el = ref.current
    if (!el) return
    el.querySelectorAll<HTMLInputElement>('input[data-question-num]').forEach((inp) => {
      const num = inp.getAttribute('data-question-num') || ''
      const val = answers[num] || ''
      if (inp.type === 'radio') {
        inp.checked = inp.value === val
      } else if (inp.type === 'checkbox') {
        const label = inp.closest('label.opt-label') as HTMLLabelElement | null
        const start = label?.dataset.qStart
        const end = label?.dataset.qEnd
        if (start && end) {
          const picked: string[] = []
          for (let n = Number(start); n <= Number(end); n++) {
            const v = answers[String(n)]
            if (v) picked.push(v)
          }
          inp.checked = picked.includes(inp.value)
        } else {
          inp.checked = val === inp.value
        }
      } else if (document.activeElement !== inp && inp.value !== val) {
        inp.value = val
      }
      if (readOnly) {
        inp.disabled = true
        inp.readOnly = true
      }
    })
    syncMatchingInteractions(el)
  }, [answers, html, readOnly])

  useEffect(() => {
    const el = ref.current
    if (!el) return
    el.querySelectorAll('.asg-review-hint').forEach((n) => n.remove())
    el.querySelectorAll('.asg-review-mark').forEach((n) => {
      n.classList.remove('asg-review-mark', 'is-correct', 'is-wrong', 'is-blank')
    })
    if (!reviewItems?.length) return

    const byNum = new Map(reviewItems.map((it) => [String(it.number), it]))
    const painted = new Set<string>()

    el.querySelectorAll<HTMLInputElement>('input[data-question-num]').forEach((inp) => {
      const num = inp.getAttribute('data-question-num') || ''
      const item = byNum.get(num)
      if (!item || painted.has(num)) return
      painted.add(num)

      // 只挂到「只含一个题号」的紧包裹（单选/判断整题着色）；
      // 多空共用 td、或多选题共用 opt-list 时挂在本题 input 后，避免 hint 挤成一团倒序。
      const wrap = inp.closest(
        '.gap, .blank, label.opt-label, .qt-a, .opt-list',
      ) as HTMLElement | null
      let host: HTMLElement = inp
      if (wrap) {
        const nums = new Set<string>()
        wrap.querySelectorAll('input[data-question-num]').forEach((n) => {
          const q = n.getAttribute('data-question-num')
          if (q) nums.add(q)
        })
        if (nums.size === 1) host = wrap
      }

      host.classList.add('asg-review-mark', `is-${item.status}`)

      // 仅错题/未答显示「你的答案」；对题只保留题面着色
      if (item.status === 'correct') return

      const hint = document.createElement('span')
      hint.className = `asg-review-hint is-${item.status}`
      const user = item.user?.trim() || '（空）'
      hint.innerHTML = `<em>你的</em> ${escapeHtml(user)} <em>· 正确</em> ${escapeHtml(item.correct || '—')}`
      host.insertAdjacentElement('afterend', hint)
    })
  }, [reviewItems, html, answers])

  return <div className="paper-html paper-host" ref={ref} data-highlight-scope="questions" />
}

function escapeHtml(s: string) {
  return s
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
}
