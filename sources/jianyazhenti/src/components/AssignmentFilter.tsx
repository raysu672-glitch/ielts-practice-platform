import { useMemo, useState } from 'react'
import type { Assignment } from '../lib/assignments'
import {
  ASSIGNMENT_PAGE_SIZE,
  DEFAULT_ASSIGNMENT_FILTER,
  filterAssignments,
  type AssignmentDueFilter,
  type AssignmentFilterState,
  type AssignmentStatusFilter,
  type AssignmentTimeFilter,
} from '../lib/assignmentFilter'

const STATUS_OPTIONS: Array<[AssignmentStatusFilter, string]> = [
  ['all', '全部'],
  ['pending', '未交齐'],
  ['done', '已交齐'],
]

const TIME_OPTIONS: Array<[AssignmentTimeFilter, string]> = [
  ['all', '全部'],
  ['7d', '近 7 天'],
  ['30d', '近 30 天'],
]

const DUE_OPTIONS: Array<[AssignmentDueFilter, string]> = [
  ['all', '全部'],
  ['tomorrow', '明天到期'],
  ['overdue', '已逾期'],
]

export function useAssignmentFilter<T extends Assignment>(
  items: T[],
  studentNames: Record<string, string>,
  scope: string,
) {
  const [filter, setFilter] = useState<AssignmentFilterState>(DEFAULT_ASSIGNMENT_FILTER)
  const pageKey = `${scope}|${filter.query}|${filter.status}|${filter.time}|${filter.due}`
  const [page, setPage] = useState({ key: pageKey, limit: ASSIGNMENT_PAGE_SIZE })
  const limit = page.key === pageKey ? page.limit : ASSIGNMENT_PAGE_SIZE
  const matched = useMemo(
    () => filterAssignments(items, filter, studentNames),
    [items, filter, studentNames],
  )
  const shown = matched.slice(0, limit)
  const active =
    Boolean(filter.query.trim()) ||
    filter.status !== 'all' ||
    filter.time !== 'all' ||
    filter.due !== 'all'
  return {
    filter,
    setFilter,
    matched,
    shown,
    active,
    remaining: matched.length - shown.length,
    loadMore: () => setPage({ key: pageKey, limit: limit + ASSIGNMENT_PAGE_SIZE }),
    countLabel: active ? `${matched.length} / ${items.length} 份` : `${items.length} 份`,
  }
}

export function AssignmentFilterBar({
  filter,
  onChange,
}: {
  filter: AssignmentFilterState
  onChange: (next: AssignmentFilterState) => void
}) {
  return (
    <div className="teacher-filters pack-filters asg-filter">
      <input
        type="search"
        className="asg-filter-search"
        value={filter.query}
        onChange={(e) => onChange({ ...filter, query: e.target.value })}
        placeholder="搜索作业名称、题号（如 C16 T1 P1）、学生姓名或学号"
        aria-label="搜索已布置作业"
      />
      <div className="asg-filter-groups">
        <div className="filter-row">
          <span className="filter-label">状态</span>
          <div className="book-switch">
            {STATUS_OPTIONS.map(([value, label]) => (
              <button
                key={value}
                type="button"
                aria-pressed={filter.status === value}
                className={`book-chip ${filter.status === value ? 'active' : ''}`}
                onClick={() => onChange({ ...filter, status: value })}
              >
                {label}
              </button>
            ))}
          </div>
        </div>
        <div className="filter-row">
          <span className="filter-label">时间</span>
          <div className="book-switch">
            {TIME_OPTIONS.map(([value, label]) => (
              <button
                key={value}
                type="button"
                aria-pressed={filter.time === value}
                className={`book-chip ${filter.time === value ? 'active' : ''}`}
                onClick={() => onChange({ ...filter, time: value })}
              >
                {label}
              </button>
            ))}
          </div>
        </div>
        <div className="filter-row">
          <span className="filter-label">截止</span>
          <div className="book-switch">
            {DUE_OPTIONS.map(([value, label]) => (
              <button
                key={value}
                type="button"
                aria-pressed={filter.due === value}
                className={`book-chip ${filter.due === value ? 'active' : ''}`}
                onClick={() => onChange({ ...filter, due: value })}
              >
                {label}
              </button>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}

export function AssignmentFilterEmpty({ onReset }: { onReset: () => void }) {
  return (
    <p className="empty-hint">
      没有符合条件的作业。
      <button type="button" className="btn-text" onClick={onReset}>
        清除筛选
      </button>
    </p>
  )
}

export function AssignmentLoadMore({ remaining, onMore }: { remaining: number; onMore: () => void }) {
  if (remaining <= 0) return null
  return (
    <div className="asg-load-more">
      <button type="button" className="btn ghost" onClick={onMore}>
        加载更多（还有 {remaining} 份）
      </button>
    </div>
  )
}
