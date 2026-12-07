/** 剑雅听力播放倍速（含 1.1，对齐机考常用档） */

export const LISTENING_SPEEDS = [1, 1.1, 1.25, 1.5, 1.75, 2] as const
export type ListeningSpeed = (typeof LISTENING_SPEEDS)[number]

const STORAGE_KEY = 'jianya_listening_speed'

export function normalizeListeningSpeed(raw: unknown): ListeningSpeed {
  const n = Number(raw)
  if (!Number.isFinite(n)) return 1
  for (const s of LISTENING_SPEEDS) {
    if (Math.abs(s - n) < 0.001) return s
  }
  return 1
}

export function formatListeningSpeed(speed: ListeningSpeed): string {
  return Math.abs(speed - 1) < 0.001 ? '正常' : String(speed)
}

export function loadListeningSpeed(): ListeningSpeed {
  try {
    return normalizeListeningSpeed(localStorage.getItem(STORAGE_KEY))
  } catch {
    return 1
  }
}

export function saveListeningSpeed(speed: ListeningSpeed): ListeningSpeed {
  const n = normalizeListeningSpeed(speed)
  try {
    localStorage.setItem(STORAGE_KEY, String(n))
  } catch {
    /* ignore */
  }
  return n
}

/** 只改倍速，不 pause / load，避免调速后没声音。 */
export function applyListeningSpeed(
  audio: HTMLAudioElement | null | undefined,
  speed: ListeningSpeed,
) {
  if (!audio) return
  const rate = normalizeListeningSpeed(speed)
  try {
    audio.defaultPlaybackRate = rate
    audio.playbackRate = rate
  } catch {
    /* ignore */
  }
}
