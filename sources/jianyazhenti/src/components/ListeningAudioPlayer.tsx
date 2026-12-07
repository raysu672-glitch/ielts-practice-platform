import { useEffect, useRef, useState, type ChangeEvent } from 'react'
import AudioSpeedControls from './AudioSpeedControls'
import {
  applyListeningSpeed,
  loadListeningSpeed,
  saveListeningSpeed,
  type ListeningSpeed,
} from '../lib/audioSpeed'

type Props = {
  src: string
}

function formatTime(sec: number) {
  if (!Number.isFinite(sec) || sec < 0) return '0:00'
  const m = Math.floor(sec / 60)
  const s = Math.floor(sec % 60)
  return `${m}:${String(s).padStart(2, '0')}`
}

/** 自建听力播放条（含 1.1 倍速菜单），不用浏览器原生 controls，避免调速冲突没声。 */
export default function ListeningAudioPlayer({ src }: Props) {
  const audioRef = useRef<HTMLAudioElement | null>(null)
  const [speed, setSpeed] = useState<ListeningSpeed>(() => loadListeningSpeed())
  const [playing, setPlaying] = useState(false)
  const [current, setCurrent] = useState(0)
  const [duration, setDuration] = useState(0)

  useEffect(() => {
    const audio = audioRef.current
    if (!audio) return
    applyListeningSpeed(audio, speed)
  }, [speed, src])

  useEffect(() => {
    const audio = audioRef.current
    if (!audio) return
    const onTime = () => setCurrent(audio.currentTime || 0)
    const onMeta = () => {
      setDuration(audio.duration || 0)
      applyListeningSpeed(audio, speed)
    }
    const onPlay = () => setPlaying(true)
    const onPause = () => setPlaying(false)
    const onEnded = () => setPlaying(false)
    audio.addEventListener('timeupdate', onTime)
    audio.addEventListener('loadedmetadata', onMeta)
    audio.addEventListener('durationchange', onMeta)
    audio.addEventListener('play', onPlay)
    audio.addEventListener('pause', onPause)
    audio.addEventListener('ended', onEnded)
    return () => {
      audio.removeEventListener('timeupdate', onTime)
      audio.removeEventListener('loadedmetadata', onMeta)
      audio.removeEventListener('durationchange', onMeta)
      audio.removeEventListener('play', onPlay)
      audio.removeEventListener('pause', onPause)
      audio.removeEventListener('ended', onEnded)
    }
  }, [src, speed])

  const toggle = () => {
    const audio = audioRef.current
    if (!audio) return
    if (audio.paused) {
      applyListeningSpeed(audio, speed)
      void audio.play().catch(() => {})
    } else {
      audio.pause()
    }
  }

  const onSeek = (e: ChangeEvent<HTMLInputElement>) => {
    const audio = audioRef.current
    if (!audio) return
    const next = Number(e.target.value)
    if (!Number.isFinite(next)) return
    audio.currentTime = next
    setCurrent(next)
  }

  const onSpeed = (next: ListeningSpeed) => {
    const saved = saveListeningSpeed(next)
    setSpeed(saved)
    const audio = audioRef.current
    if (!audio) return
    const wasPlaying = !audio.paused
    applyListeningSpeed(audio, saved)
    // 部分浏览器改 rate 后会停；正在播则立刻续播
    if (wasPlaying && audio.paused) {
      void audio.play().catch(() => {})
    }
  }

  return (
    <div className="listening-player">
      <audio ref={audioRef} preload="metadata" src={src} />
      <button
        type="button"
        className="listening-player-play"
        aria-label={playing ? '暂停' : '播放'}
        onClick={toggle}
      >
        {playing ? '❚❚' : '▶'}
      </button>
      <span className="listening-player-time">
        {formatTime(current)} / {formatTime(duration)}
      </span>
      <input
        className="listening-player-seek"
        type="range"
        min={0}
        max={duration || 0}
        step={0.1}
        value={Math.min(current, duration || 0)}
        aria-label="进度"
        onChange={onSeek}
      />
      <AudioSpeedControls value={speed} onChange={onSpeed} />
    </div>
  )
}
