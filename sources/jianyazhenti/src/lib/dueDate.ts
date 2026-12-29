import type { Assignment } from './assignments'

function ymd(d: Date) {
  const m = String(d.getMonth() + 1).padStart(2, '0')
  const day = String(d.getDate()).padStart(2, '0')
  return `${d.getFullYear()}-${m}-${day}`
}

export function todayDate() {
  return ymd(new Date())
}

export function defaultDueDate() {
  const d = new Date()
  d.setDate(d.getDate() + 7)
  return ymd(d)
}

export function formatDueDate(value?: string) {
  const m = /^(\d{4})-(\d{2})-(\d{2})/.exec(value || '')
  if (!m) return ''
  return new Date(Number(m[1]), Number(m[2]) - 1, Number(m[3])).toLocaleDateString('zh-CN')
}

export function formatStampDate(value?: string) {
  const d = new Date(value || '')
  if (!value || Number.isNaN(d.getTime())) return ''
  return d.toLocaleDateString('zh-CN')
}

export function formatStampTime(value?: string) {
  const d = new Date(value || '')
  if (!value || Number.isNaN(d.getTime())) return ''
  const hh = String(d.getHours()).padStart(2, '0')
  const mm = String(d.getMinutes()).padStart(2, '0')
  return `${d.toLocaleDateString('zh-CN')} ${hh}:${mm}`
}

export function isOverdue(value?: string) {
  return Boolean(value) && String(value).slice(0, 10) < todayDate()
}

export function isLate(due?: string, submittedAt?: string) {
  const d = new Date(submittedAt || '')
  if (!due || !submittedAt || Number.isNaN(d.getTime())) return false
  return ymd(d) > due.slice(0, 10)
}

export function assignmentDueLabel(a: Pick<Assignment, 'dueAt'>) {
  const due = formatDueDate(a.dueAt)
  return due ? `截止 ${due}` : ''
}
