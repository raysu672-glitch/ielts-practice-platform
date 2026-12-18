import { useEffect, useRef, useState } from 'react'
import {
  LISTENING_SPEEDS,
  formatListeningSpeed,
  type ListeningSpeed,
} from '../lib/audioSpeed'

type Props = {
  value: ListeningSpeed
  onChange: (speed: ListeningSpeed) => void
}

/** 倍速下拉：正常 / 1.1 / 1.25 / 1.5 / 1.75 / 2 */
export default function AudioSpeedControls({ value, onChange }: Props) {
  const [open, setOpen] = useState(false)
  const rootRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    if (!open) return
    const onDoc = (e: MouseEvent) => {
      if (!rootRef.current?.contains(e.target as Node)) setOpen(false)
    }
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setOpen(false)
    }
    document.addEventListener('mousedown', onDoc)
    document.addEventListener('keydown', onKey)
    return () => {
      document.removeEventListener('mousedown', onDoc)
      document.removeEventListener('keydown', onKey)
    }
  }, [open])

  return (
    <div className="audio-speed-menu" ref={rootRef}>
      <button
        type="button"
        className="audio-speed-trigger"
        aria-haspopup="listbox"
        aria-expanded={open}
        title="播放倍速"
        onClick={() => setOpen((v) => !v)}
      >
        {formatListeningSpeed(value)}
      </button>
      {open && (
        <ul className="audio-speed-list" role="listbox" aria-label="播放倍速">
          {LISTENING_SPEEDS.map((s) => {
            const active = Math.abs(value - s) < 0.001
            return (
              <li key={s} role="option" aria-selected={active}>
                <button
                  type="button"
                  className={`audio-speed-option${active ? ' is-active' : ''}`}
                  onClick={() => {
                    onChange(s)
                    setOpen(false)
                  }}
                >
                  <span>{formatListeningSpeed(s)}</span>
                  {active ? <span className="audio-speed-check" aria-hidden>✓</span> : null}
                </button>
              </li>
            )
          })}
        </ul>
      )}
    </div>
  )
}
