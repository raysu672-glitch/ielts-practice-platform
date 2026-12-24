/** 阅读正文排版：字母单独成行，同一段落里被拆开的句子重新接成连续文本。 */

export type PassageParagraph = {
  name?: string | null
  html?: string | null
  text?: string | null
}

export type PassageRenderBlock = {
  label: string
  paragraphs: string[]
}

const TAG_RE = /<[^>]+>/g
const SENTENCE_END_RE = /(?:[.!?。？！]|…|\.\.\.)["'”’)\]]*$/

export function escapePassageText(s: string) {
  return s
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
}

export function paragraphBody(p: PassageParagraph): string {
  const html = (p.html || '').trim()
  if (html) return html
  const text = (p.text || '').trim()
  return text ? escapePassageText(text) : ''
}

function plainText(html: string) {
  return html
    .replace(/[\u200b\u200c\u200d\ufeff]/g, '')
    .replace(/<br\s*\/?>/gi, '\n')
    .replace(TAG_RE, ' ')
    .replace(/&nbsp;/gi, ' ')
    .replace(/\s+/g, ' ')
    .trim()
}

function isImageOnly(html: string) {
  return /<img\b/i.test(html) && !plainText(html)
}

function isAttribution(html: string) {
  return /(?:^|\n)\s*--\S/.test(html.replace(/<br\s*\/?>/gi, '\n'))
}

function isTableRow(html: string) {
  if (/<table\b/i.test(html)) return true
  const text = plainText(html)
  const runs = text.match(/_{3,}/g) || []
  if (!runs.length) return false
  if (/^_{3,}/.test(text)) return true
  const underscores = (text.match(/_/g) || []).length
  return runs.length >= 2 && underscores >= 8 && !/[.!?]$/.test(text)
}

function isFootnote(html: string) {
  const text = plainText(html)
  if (/^\*{1,3}\s*\S/.test(text) || /^[①-⑳]/.test(text)) return true
  if (/^\d+[.)]?\s+\S.{0,80}:\s+\S/.test(text)) return true
  const glossary = text.match(
    /^([A-Z][A-Za-z'’\-]*(?:\s+[A-Z][A-Za-z'’\-]*){0,3}):\s+([a-z].+)$/,
  )
  if (!glossary) return false
  if (/[?]$/.test(text)) return false
  return true
}

function footnoteKey(html: string) {
  return plainText(html).replace(/[.:]\s*$/, '')
}

function endsWithSentence(text: string) {
  const trimmed = text.replace(/[\s"'”’)\]]+$/g, '')
  return SENTENCE_END_RE.test(trimmed)
}

function isHeading(html: string) {
  const text = plainText(html)
  if (!text || text.length > 48) return false
  if (endsWithSentence(text)) return false
  if (/[.!?。？！…]/.test(text)) return false
  if (/<img\b/i.test(html)) return false
  return true
}

function joinHtml(parts: string[]) {
  return parts.reduce((acc, cur) => {
    const next = cur.trim()
    if (!next) return acc
    if (!acc) return next
    if (/\s$/.test(acc) || /^\s/.test(next)) return acc + next
    return `${acc} ${next}`
  }, '')
}

function flushJoined(parts: string[], out: string[]) {
  const joined = joinHtml(parts)
  if (joined) out.push(joined)
  parts.length = 0
}

function paragraphsFromParts(parts: string[]) {
  const out: string[] = []
  const buf: string[] = []
  for (const raw of parts) {
    const html = raw.trim()
    if (!html) continue
    if (
      isHeading(html) ||
      isImageOnly(html) ||
      isAttribution(html) ||
      isFootnote(html) ||
      isTableRow(html)
    ) {
      flushJoined(buf, out)
      if (isFootnote(html) && out.length && footnoteKey(out[out.length - 1]) === footnoteKey(html)) {
        continue
      }
      if (isTableRow(html) && out.length && isTableRow(out[out.length - 1])) {
        out[out.length - 1] = `${out[out.length - 1]}<br>${html}`
        continue
      }
      out.push(html)
      continue
    }
    buf.push(html.replace(/(?:<br\s*\/?>\s*)+$/i, ''))
  }
  flushJoined(buf, out)
  return out
}

export function buildPassageBlocks(paragraphs: PassageParagraph[] | undefined): PassageRenderBlock[] {
  const blocks: PassageRenderBlock[] = []
  let label = ''
  let parts: string[] = []

  const flush = () => {
    const rendered = paragraphsFromParts(parts)
    if (!label && !rendered.length) {
      parts = []
      return
    }
    blocks.push({ label, paragraphs: rendered })
    label = ''
    parts = []
  }

  const seen = new Set<string>()
  for (const para of paragraphs || []) {
    const nextLabel = (para.name || '').trim()
    const body = paragraphBody(para)
    if (!nextLabel && !body) continue
    const key = plainText(body)
    if (key.length >= 40 && seen.has(key)) continue
    if (key) seen.add(key)
    if (nextLabel) {
      flush()
      label = nextLabel
      if (body) parts.push(body)
      continue
    }
    parts.push(body)
  }
  flush()
  return blocks
}
