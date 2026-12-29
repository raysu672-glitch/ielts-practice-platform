import { useState } from 'react'
import type { RosterStudent } from '../lib/assignments'
import {
  defaultDueDate,
  formatDueDate,
  formatStampDate,
  formatStampTime,
  isLate,
  isOverdue,
  todayDate,
} from '../lib/dueDate'

export default function DuePlanner({
  value,
  onChange,
}: {
  value: string
  onChange: (value: string) => void
}) {
  return (
    <label className="field due-planner">
      <span>提交截止时间</span>
      <input
        type="date"
        required
        min={todayDate()}
        value={value}
        onChange={(e) => onChange(e.target.value)}
      />
    </label>
  )
}

export function AssignmentDueEditor({
  dueAt,
  hasPending,
  onSave,
}: {
  dueAt: string
  hasPending: boolean
  onSave: (dueAt: string) => Promise<void>
}) {
  const [editing, setEditing] = useState(false)
  const [value, setValue] = useState('')
  const [saving, setSaving] = useState(false)
  const overdue = hasPending && isOverdue(dueAt)

  const save = async () => {
    if (!value) return
    setSaving(true)
    try {
      await onSave(value)
      setEditing(false)
    } catch (e) {
      alert(e instanceof Error ? e.message : '保存失败')
    } finally {
      setSaving(false)
    }
  }

  return (
    <div className="assignment-due">
      <span>提交截止时间</span>
      {editing ? (
        <>
          <input
            type="date"
            aria-label="提交截止时间"
            value={value}
            onChange={(e) => setValue(e.target.value)}
          />
          <button type="button" className="btn-text" disabled={!value || saving} onClick={save}>
            {saving ? '保存中…' : '保存'}
          </button>
          <button type="button" className="btn-text" disabled={saving} onClick={() => setEditing(false)}>
            取消
          </button>
        </>
      ) : (
        <>
          <strong className={overdue ? 'due-overdue' : 'due-note'}>
            {dueAt ? formatDueDate(dueAt) : '未设置'}
            {overdue ? ' · 已逾期' : ''}
          </strong>
          <button
            type="button"
            className="btn-text"
            aria-label={dueAt ? '修改提交截止时间' : '设置提交截止时间'}
            onClick={() => {
              setValue(dueAt || defaultDueDate())
              setEditing(true)
            }}
          >
            {dueAt ? '修改' : '设置'}
          </button>
        </>
      )}
    </div>
  )
}

export function RosterTimes({ row, dueAt }: { row: RosterStudent; dueAt: string }) {
  const assigned = formatStampDate(row.assignedAt)
  const submitted = formatStampTime(row.submittedAt)
  const done = row.status === 'submitted'
  const late = done && isLate(dueAt, row.submittedAt)
  return (
    <span className="roster-times">
      {assigned ? `布置 ${assigned}` : ''}
      {submitted ? `${assigned ? ' · ' : ''}${done ? '提交' : '最近提交'} ${submitted}` : ''}
      {late ? <em className="due-overdue"> · 逾期提交</em> : null}
    </span>
  )
}
