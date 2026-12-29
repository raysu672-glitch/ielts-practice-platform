import type { Assignment } from './assignments'

export const ASSIGNMENT_PAGE_SIZE = 10

export type AssignmentStatusFilter = 'all' | 'pending' | 'done'
export type AssignmentTimeFilter = 'all' | '7d' | '30d'
export type AssignmentDueFilter = 'all' | 'tomorrow' | 'overdue'

export interface AssignmentFilterState {
  query: string
  status: AssignmentStatusFilter
  time: AssignmentTimeFilter
  due: AssignmentDueFilter
}

export const DEFAULT_ASSIGNMENT_FILTER: AssignmentFilterState = {
  query: '',
  status: 'all',
  time: 'all',
  due: 'all',
}

function localDay(now: number, offset = 0) {
  const d = new Date(now)
  d.setDate(d.getDate() + offset)
  const m = String(d.getMonth() + 1).padStart(2, '0')
  const day = String(d.getDate()).padStart(2, '0')
  return `${d.getFullYear()}-${m}-${day}`
}

const DAY_MS = 24 * 60 * 60 * 1000

function compact(value: string) {
  return value.toLowerCase().replace(/[\s·\-_/]+/g, '')
}

export function isAssignmentDone(a: Assignment) {
  const assigned = a.assignedCount || 0
  return assigned > 0 && (a.submittedCount || 0) >= assigned
}

export function assignmentDateLabel(createdAt: string) {
  const d = new Date(createdAt)
  if (!createdAt || Number.isNaN(d.getTime())) return ''
  return d.toLocaleDateString('zh-CN')
}

function matchesCode(a: Assignment, q: string): boolean | null {
  const m = q.match(/^c(\d+)(?:t(\d+))?(?:p(\d+)(?:-(\d+))?)?$/)
  if (!m) return null
  if (a.subject !== 'listening' && a.subject !== 'reading') return false
  const book = Number(m[1])
  const test = m[2] ? Number(m[2]) : 0
  const from = m[3] ? Number(m[3]) : 0
  const to = m[4] ? Number(m[4]) : from
  return (a.parts || []).some((p) => {
    if (Number(p.bookId) !== book) return false
    if (test && Number(p.testNo) !== test) return false
    if (from) {
      const n = Number(p.sPart)
      if (n < from || n > to) return false
    }
    return true
  })
}

export function matchesAssignmentQuery(
  a: Assignment,
  query: string,
  studentNames: Record<string, string> = {},
) {
  const raw = query.trim().toLowerCase()
  if (!raw) return true
  const code = matchesCode(a, raw.replace(/\s+/g, ''))
  if (code !== null) return code
  const q = compact(raw)
  if (!q) return true
  const fields = [a.title, a.id]
  for (const id of a.studentIds || []) {
    fields.push(id, studentNames[id] || '')
  }
  for (const p of a.parts || []) fields.push(p.label || '')
  return fields.some((f) => f && compact(String(f)).includes(q))
}

export function filterAssignments<T extends Assignment>(
  items: T[],
  filter: AssignmentFilterState,
  studentNames: Record<string, string> = {},
  now = Date.now(),
): T[] {
  const span = filter.time === '7d' ? 7 * DAY_MS : filter.time === '30d' ? 30 * DAY_MS : 0
  const today = localDay(now)
  const tomorrow = localDay(now, 1)
  return items.filter((a) => {
    if (filter.due && filter.due !== 'all') {
      const due = (a.dueAt || '').slice(0, 10)
      if (!due || isAssignmentDone(a)) return false
      if (filter.due === 'tomorrow' ? due !== tomorrow : due >= today) return false
    }
    if (filter.status !== 'all') {
      const done = isAssignmentDone(a)
      if (filter.status === 'done' ? !done : done) return false
    }
    if (span) {
      const t = new Date(a.createdAt).getTime()
      if (Number.isNaN(t) || now - t > span) return false
    }
    return matchesAssignmentQuery(a, filter.query, studentNames)
  })
}
