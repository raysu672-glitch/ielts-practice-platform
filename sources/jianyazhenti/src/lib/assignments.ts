import type { PackSubject } from '../types'
import type { GradeResult } from './grade'

export const DEFAULT_STUDENT_ID = 'local'

export interface PartRef {
  bookId: number
  subject: PackSubject
  sId: number
  testNo: number
  sPart: number
  label: string
  questionCount: number
  prompt?: string
  task?: string
  lesson?: number
  pattern?: string
  examMeta?: string
  tips?: string
}

export interface AssignmentPack {
  id: string
  title: string
  subject: PackSubject
  description?: string
  parts: PartRef[]
  builtin?: boolean
  createdAt?: string
  createdBy?: string
  fromAdmin?: boolean
}

export interface Assignment {
  id: string
  title: string
  subject: PackSubject
  parts: PartRef[]
  createdAt: string
  assignedAt?: string
  dueAt?: string
  packId?: string
  assignedCount?: number
  submittedCount?: number
  studentIds?: string[]
  comment?: string
  reviewedAt?: string
  mySubmittedParts?: number
  myTotalParts?: number
  myStatus?: 'missing' | 'partial' | 'submitted'
}

export interface WritingErrorItem {
  id: string
  category: string
  sentenceIndex: number
  matchedText: string
  question: string
  hints: string[]
  explanation: string
  corrected: string
}

export interface WritingCorrection {
  errors: WritingErrorItem[]
  count: number
  checkedAt: string
  originalEssay: string
  aiFailed?: boolean
  aiMessage?: string
}

export interface AssignmentSubmission {
  assignmentId: string
  studentId: string
  bookId: number
  subject: PackSubject
  sId: number
  status: 'submitted'
  answers: Record<string, string>
  correction?: WritingCorrection
  correct: number
  total: number
  wrong: number
  blank: number
  pct: number
  submittedAt: string
}

type ApiEnvelope<T> = { data?: T; error?: { message?: string } | null }

async function api<T>(url: string, init?: RequestInit): Promise<T> {
  const headers = new Headers(init?.headers || {})
  if (init?.body && !headers.has('Content-Type')) {
    headers.set('Content-Type', 'application/json')
  }
  const r = await fetch(url, {
    credentials: 'include',
    ...init,
    headers,
  })
  const body = (await r.json().catch(() => ({}))) as ApiEnvelope<T>
  if (!r.ok || body.error) {
    throw new Error((body.error && body.error.message) || `请求失败 ${r.status}`)
  }
  return body.data as T
}

function partKey(bookId: number, subject: string, sId: number) {
  return `${bookId}:${subject}:${sId}`
}

export async function loadBuiltinPacks(): Promise<AssignmentPack[]> {
  const packs = await listAllPacks()
  return packs.filter((p) => p.builtin)
}

export async function listAllPacks(): Promise<AssignmentPack[]> {
  return api<AssignmentPack[]>('/api/jianya/packs')
}

export async function getPack(id: string): Promise<AssignmentPack | null> {
  const packs = await listAllPacks()
  return packs.find((p) => p.id === id) || null
}

export async function createPack(input: {
  title: string
  subject: PackSubject
  description?: string
  parts: PartRef[]
}): Promise<AssignmentPack> {
  return api<AssignmentPack>('/api/jianya/packs', {
    method: 'POST',
    body: JSON.stringify(input),
  })
}

export async function deletePack(id: string): Promise<void> {
  await api<{ ok: boolean }>(`/api/jianya/packs/${encodeURIComponent(id)}`, { method: 'DELETE' })
}

export function packQuestionCount(pack: AssignmentPack) {
  return pack.parts.reduce((s, p) => s + (p.questionCount || 0), 0)
}

export function examPackTitle(parts: Array<Pick<PartRef, 'bookId' | 'testNo' | 'sPart'>>) {
  const rows: Array<[number, number, number]> = []
  const seen = new Set<string>()
  for (const part of parts || []) {
    const book = Number(part.bookId)
    const test = Number(part.testNo)
    const sPart = Number(part.sPart)
    const key = `${book}:${test}:${sPart}`
    if (!book || !test || !sPart || seen.has(key)) continue
    seen.add(key)
    rows.push([book, test, sPart])
  }
  const groups: string[] = []
  for (let i = 0; i < rows.length; ) {
    const [book, test, start] = rows[i]
    let end = start
    let j = i + 1
    while (j < rows.length && rows[j][0] === book && rows[j][1] === test && rows[j][2] === end + 1) {
      end = rows[j][2]
      j += 1
    }
    groups.push(start === end ? `C${book} T${test} P${start}` : `C${book} T${test} P${start}-${end}`)
    i = j
  }
  return groups.join(' · ')
}

export function examPackCode(
  subject: string,
  parts: Array<Pick<PartRef, 'bookId' | 'testNo' | 'sPart'>> | undefined,
) {
  if (subject !== 'listening' && subject !== 'reading') return ''
  return examPackTitle(parts || [])
}

export async function listAssignments(): Promise<Assignment[]> {
  return api<Assignment[]>('/api/jianya/assignments')
}

export async function listMyAssignments(): Promise<Assignment[]> {
  return api<Assignment[]>('/api/jianya/me/assignments')
}

export interface TeacherStudent {
  student_id: string
  name: string
  status?: string
}

export async function listTeacherStudents(): Promise<TeacherStudent[]> {
  const rows = await api<TeacherStudent[]>('/api/teacher/students')
  return (rows || []).filter((row) => (row.status || 'active') === 'active')
}

export interface RosterStudent {
  studentId: string
  name: string
  status: 'submitted' | 'partial' | 'missing'
  submittedParts: number
  totalParts: number
  submittedAt: string
  assignedAt?: string
  comment: string
  reviewedAt: string
}

export interface AssignmentRoster {
  assignmentId: string
  dueAt?: string
  assignedCount: number
  submittedCount: number
  students: RosterStudent[]
}

export async function getRoster(assignmentId: string): Promise<AssignmentRoster> {
  return api<AssignmentRoster>(
    `/api/jianya/assignments/${encodeURIComponent(assignmentId)}/roster`,
  )
}

export async function addRecipients(
  assignmentId: string,
  studentIds: string[],
): Promise<AssignmentRoster> {
  return api<AssignmentRoster>(
    `/api/jianya/assignments/${encodeURIComponent(assignmentId)}/recipients`,
    {
      method: 'POST',
      body: JSON.stringify({ studentIds }),
    },
  )
}

export async function updateAssignmentDue(
  assignmentId: string,
  dueAt: string,
): Promise<AssignmentRoster> {
  return api<AssignmentRoster>(
    `/api/jianya/assignments/${encodeURIComponent(assignmentId)}/due`,
    {
      method: 'POST',
      body: JSON.stringify({ dueAt }),
    },
  )
}

export async function saveReview(
  assignmentId: string,
  studentId: string,
  comment: string,
): Promise<{ comment: string; updatedAt: string }> {
  return api<{ comment: string; updatedAt: string }>(
    `/api/jianya/assignments/${encodeURIComponent(assignmentId)}/reviews`,
    {
      method: 'PUT',
      body: JSON.stringify({ studentId, comment }),
    },
  )
}

export async function listMySubmissions(): Promise<
  (AssignmentSubmission & { assignmentTitle?: string; sPart?: number; label?: string })[]
> {
  try {
    return await api<
      (AssignmentSubmission & { assignmentTitle?: string; sPart?: number; label?: string })[]
    >('/api/jianya/me/submissions')
  } catch {
    const assignments = await listMyAssignments().catch(() => [])
    const nested = await Promise.all(
      assignments.map(async (assignment) => {
        const rows = await listSubmissions(assignment.id).catch(() => [])
        return rows.map((row) => {
          const part = assignment.parts.find(
            (p) => p.bookId === row.bookId && p.subject === row.subject && p.sId === row.sId,
          )
          return {
            ...row,
            assignmentTitle: assignment.title,
            sPart: part?.sPart || 0,
            label: part?.label || '',
          }
        })
      }),
    )
    return nested.flat()
  }
}

export async function getAssignment(id: string): Promise<Assignment | null> {
  try {
    return await api<Assignment>(`/api/jianya/assignments/${encodeURIComponent(id)}`)
  } catch {
    return null
  }
}

export async function createAssignment(input: {
  title: string
  subject: PackSubject
  parts: PartRef[]
  packId?: string
  studentIds: string[]
  dueAt: string
}): Promise<Assignment> {
  return api<Assignment>('/api/jianya/assignments', {
    method: 'POST',
    body: JSON.stringify(input),
  })
}

export async function publishFromPacks(
  packs: AssignmentPack[],
  titlePrefix = '',
  studentIds: string[] = [],
  dueAt = '',
): Promise<Assignment[]> {
  if (!packs.length) throw new Error('请至少选择一个作业包')
  if (!studentIds.length) throw new Error('请至少选择一名学生')
  return api<Assignment[]>('/api/jianya/assignments/publish-packs', {
    method: 'POST',
    body: JSON.stringify({
      packIds: packs.map((p) => p.id),
      titlePrefix,
      studentIds,
      dueAt,
    }),
  })
}

export async function deleteAssignment(id: string): Promise<void> {
  await api<{ ok: boolean }>(`/api/jianya/assignments/${encodeURIComponent(id)}`, {
    method: 'DELETE',
  })
}

export async function loadAssignmentAnswers(
  assignmentId: string,
  bookId: number,
  subject: PackSubject,
  sId: number,
): Promise<Record<string, string>> {
  const q = new URLSearchParams({
    assignment_id: assignmentId,
    book_id: String(bookId),
    subject,
    s_id: String(sId),
  })
  return api<Record<string, string>>(`/api/jianya/drafts?${q.toString()}`)
}

export async function saveAssignmentAnswers(
  assignmentId: string,
  bookId: number,
  subject: PackSubject,
  sId: number,
  answers: AssignmentSubmission['answers'],
): Promise<void> {
  await api<Record<string, string>>('/api/jianya/drafts', {
    method: 'PUT',
    body: JSON.stringify({
      assignmentId,
      bookId,
      subject,
      sId,
      answers,
    }),
  })
}

export async function getSubmission(
  assignmentId: string,
  bookId: number,
  subject: PackSubject,
  sId: number,
  studentId?: string,
): Promise<AssignmentSubmission | null> {
  const list = await listSubmissions(assignmentId, studentId)
  return (
    list.find(
      (s) => s.bookId === bookId && s.subject === subject && s.sId === sId,
    ) || null
  )
}

export async function listSubmissions(
  assignmentId: string,
  studentId?: string,
): Promise<AssignmentSubmission[]> {
  const q = studentId ? `?student_id=${encodeURIComponent(studentId)}` : ''
  return api<AssignmentSubmission[]>(
    `/api/jianya/assignments/${encodeURIComponent(assignmentId)}/submissions${q}`,
  )
}

export function isPartSubmitted(
  submissions: AssignmentSubmission[],
  bookId: number,
  subject: PackSubject,
  sId: number,
) {
  return submissions.some((s) => s.bookId === bookId && s.subject === subject && s.sId === sId)
}

export async function saveSubmission(input: {
  assignmentId: string
  bookId: number
  subject: PackSubject
  sId: number
  answers: Record<string, string>
  correction?: WritingCorrection
  graded: GradeResult
}): Promise<AssignmentSubmission> {
  const pct = input.graded.total
    ? Math.round((input.graded.correct / input.graded.total) * 100)
    : 0
  return api<AssignmentSubmission>('/api/jianya/submissions', {
    method: 'POST',
    body: JSON.stringify({
      assignmentId: input.assignmentId,
      bookId: input.bookId,
      subject: input.subject,
      sId: input.sId,
      answers: input.answers,
      correction: input.correction,
      graded: input.graded,
      pct,
    }),
  })
}

type GrammarCheckEnvelope = {
  success?: boolean
  message?: string
  data?: Array<{
    id?: string
    category?: string
    sentenceIndex?: number
    matchedText?: string
    question?: string
    hints?: string[]
    explanation?: string
    corrected?: string
  }>
  meta?: { aiFailed?: boolean; aiMessage?: string }
}

export async function checkWritingGrammar(essay: string): Promise<{
  errors: WritingErrorItem[]
  aiFailed: boolean
  aiMessage: string
}> {
  const r = await fetch('/api/writing/grammar-check', {
    method: 'POST',
    credentials: 'include',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ essay, existingErrors: [] }),
  })
  const body = (await r.json().catch(() => ({}))) as GrammarCheckEnvelope
  if (!r.ok) {
    throw new Error(body.message || `批改服务错误 ${r.status}`)
  }
  const rows = Array.isArray(body.data) ? body.data : []
  const errors: WritingErrorItem[] = rows.map((row, idx) => ({
    id: String(row.id ?? `err-${idx}`),
    category: String(row.category ?? '语法错误'),
    sentenceIndex: Number.isFinite(row.sentenceIndex) ? Number(row.sentenceIndex) : 0,
    matchedText: String(row.matchedText ?? ''),
    question: String(row.question ?? ''),
    hints: Array.isArray(row.hints) ? row.hints.map((h) => String(h)) : [],
    explanation: String(row.explanation ?? ''),
    corrected: String(row.corrected ?? ''),
  }))
  return {
    errors,
    aiFailed: Boolean(body.meta?.aiFailed),
    aiMessage: String(body.meta?.aiMessage ?? ''),
  }
}

export function assignmentPartPath(
  assignmentId: string,
  part: Pick<PartRef, 'bookId' | 'subject' | 'sId'>,
  review = false,
  extra?: Record<string, string>,
) {
  const q = new URLSearchParams({ assignment: assignmentId })
  if (review) q.set('review', '1')
  if (extra) {
    for (const [key, value] of Object.entries(extra)) {
      if (value) q.set(key, value)
    }
  }
  return `/exam/${part.bookId}/${part.subject}/${part.sId}?${q.toString()}`
}

export function partRefId(part: Pick<PartRef, 'bookId' | 'subject' | 'sId'>) {
  return partKey(part.bookId, part.subject, part.sId)
}
