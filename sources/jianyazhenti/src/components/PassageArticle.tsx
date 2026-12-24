import { useEffect, useRef } from 'react'
import { buildPassageBlocks, escapePassageText } from '../lib/passageLayout'
import type { PartData } from '../types'

type Passage = NonNullable<NonNullable<PartData['passage']>['passages']>[number]

/**
 * 文章只挂载一次 DOM，避免答题时 React 重渲染清掉划词高亮。
 */
export default function PassageArticle({
  passage,
  resetKey,
}: {
  passage: Passage
  resetKey: string
}) {
  const ref = useRef<HTMLElement>(null)

  useEffect(() => {
    const el = ref.current
    if (!el) return
    const parts: string[] = []
    if (passage.title) {
      parts.push(`<h1 class="passage-title">${escapePassageText(passage.title)}</h1>`)
    }
    if (passage.subtitle) {
      parts.push(`<p class="passage-sub">${escapePassageText(passage.subtitle)}</p>`)
    }
    buildPassageBlocks(passage.paragraphs).forEach((block) => {
      const labelHtml = block.label
        ? `<div class="passage-label">${escapePassageText(block.label)}</div>`
        : ''
      const bodyHtml = block.paragraphs
        .map((html) => `<div class="passage-html">${html}</div>`)
        .join('')
      if (!labelHtml && !bodyHtml) return
      parts.push(
        `<div class="passage-block${block.label ? ' has-label' : ''}">${labelHtml}${bodyHtml}</div>`,
      )
    })
    el.innerHTML = parts.join('')
    return () => {
      el.innerHTML = ''
    }
  }, [passage, resetKey])

  return <article className="passage-article" ref={ref} data-highlight-scope="passage" />
}
