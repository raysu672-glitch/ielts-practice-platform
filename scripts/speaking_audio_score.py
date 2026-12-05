"""口语练习评分：评分请求带着原音，按这段录音打分。

DeepSeek 对话接口（/anthropic/v1/messages，deepseek-flash）不接受音频，
把文件塞进 /api/ai/messages 会被丢掉或直接 400，模型只能看见文字稿。
所以练习评分不走 /api/p4/transcribe，也不再把原音留在浏览器里。

一次 POST /api/speaking/score 带上原音后：
1. 录音写入 data/speaking_recordings/，48 小时后删除；
2. 服务端用打分包里的原音 PCM 听发音。只有这段波形可靠，才给 PR 整档和正式总分；
3. 同一请求里对保留下来的原音取学生原话（DeepSeek ASR，不是浏览器再打一趟 p4）。
   FC / LR / GRA 的「」引用来自这次听音。文字模型改不了已经按原音定下的 PR。
"""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Optional

from ai_config import ai_settings
from speaking_recordings import (
    RETENTION_HOURS,
    cleanup_expired,
    connect,
    save_recording,
)

ROOT = Path(__file__).resolve().parents[1]
LISTEN_CLI = ROOT / "scripts" / "speaking_listen_cli.js"
MAX_AUDIO_BYTES = 32 * 1024 * 1024

TranscribeFn = Callable[..., str]
CompleteFn = Callable[[str, str], str]


def looks_like_wav(audio_bytes: bytes) -> bool:
    return len(audio_bytes) >= 44 and audio_bytes[:4] == b"RIFF" and audio_bytes[8:12] == b"WAVE"


def audio_to_wav_bytes(audio_bytes: bytes, filename: str) -> Optional[bytes]:
    if not audio_bytes:
        return None
    if looks_like_wav(audio_bytes):
        return audio_bytes
    if not shutil.which("ffmpeg"):
        return None
    suffix = Path(filename or "recording.webm").suffix or ".webm"
    if len(suffix) > 8 or any(ch not in ".abcdefghijklmnopqrstuvwxyz0123456789" for ch in suffix.lower()):
        suffix = ".webm"
    src_path: Optional[Path] = None
    dst_path: Optional[Path] = None
    try:
        from deepseek_asr import convert_to_wav16

        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as src:
            src.write(audio_bytes)
            src_path = Path(src.name)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as dst:
            dst_path = Path(dst.name)
        convert_to_wav16(src_path, dst_path)
        return dst_path.read_bytes()
    except Exception:
        return None
    finally:
        for path in (src_path, dst_path):
            if path is None:
                continue
            try:
                path.unlink(missing_ok=True)
            except OSError:
                pass


def engine_call(payload: dict[str, Any]) -> dict[str, Any]:
    proc = subprocess.run(
        ["node", str(LISTEN_CLI)],
        input=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=60,
        check=False,
    )
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", "replace")[:400]
        raise RuntimeError(err or "speaking listen failed")
    return json.loads(proc.stdout.decode("utf-8"))


def listen_wav_bytes(wav_bytes: bytes) -> dict[str, Any]:
    if not wav_bytes:
        return {"reliable": False, "heard": False, "reason": "decode_failed", "band": None}
    wav_path: Optional[Path] = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
            tmp.write(wav_bytes)
            wav_path = Path(tmp.name)
        heard = engine_call({"op": "listen", "wav_path": str(wav_path)})
        if not isinstance(heard, dict):
            raise RuntimeError("listen result is not an object")
        return heard
    finally:
        if wav_path is not None:
            try:
                wav_path.unlink(missing_ok=True)
            except OSError:
                pass


def capture_heard_words(wav_bytes: bytes, *, api_key: str = "", base_url: str = "") -> str:
    """这次评分听原音时记下的学生原话。文件仍留在 48 小时目录里。"""
    if not wav_bytes:
        return ""
    settings = ai_settings()
    key = (api_key or settings.get("api_key") or "").strip()
    base = (base_url or settings.get("base_url") or "").strip()
    if not key:
        return ""
    try:
        from deepseek_asr import transcribe_audio_bytes

        payload = transcribe_audio_bytes(
            wav_bytes,
            filename="heard.wav",
            reference_text="practice",
            api_key=key,
            base_url=base,
        )
    except Exception:
        return ""
    return str(payload.get("text") or payload.get("recognizedText") or "").strip()


def _extract_model_text(data: dict[str, Any]) -> str:
    content = data.get("content")
    if isinstance(content, list) and content and isinstance(content[0], dict):
        text = content[0].get("text")
        if isinstance(text, str) and text.strip():
            return text
    choices = data.get("choices")
    if isinstance(choices, list) and choices:
        message = choices[0].get("message") if isinstance(choices[0], dict) else None
        if isinstance(message, dict) and isinstance(message.get("content"), str):
            return message["content"]
    for key in ("output", "text", "result"):
        if isinstance(data.get(key), str) and data[key].strip():
            return str(data[key])
    return ""


def complete_with_model(system: str, user: str) -> str:
    """文字模型只写 FC/LR/GRA 和引用。它看不到音频，也不能改 PR。"""
    settings = ai_settings()
    if not settings.get("api_key"):
        return ""
    body: dict[str, Any] = {
        "model": settings["model"],
        "max_tokens": 4000,
        "temperature": 0.3,
        "messages": [{"role": "user", "content": user}],
    }
    if system:
        body["system"] = system
    raw = json.dumps(body, ensure_ascii=False).encode("utf-8")
    target = settings["base_url"].rstrip("/") + "/anthropic/v1/messages"
    req = urllib.request.Request(
        target,
        data=raw,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "x-api-key": settings["api_key"],
            "anthropic-version": "2023-06-01",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode("utf-8", "replace"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError):
        return ""
    if not isinstance(data, dict):
        return ""
    return _extract_model_text(data).strip()


def _part_label(part: str) -> str:
    if part == "p2":
        return "Part 2"
    if part == "p3":
        return "Part 3"
    return "Part 1"


def _word_count(text: str) -> int:
    return len([w for w in str(text or "").split() if w])


def score_practice_audio(
    *,
    db_path: Path,
    audio_dir: Path,
    owner_role: str,
    owner_id: str,
    audio_bytes: Optional[bytes],
    filename: str = "recording.webm",
    mime: str = "application/octet-stream",
    meta: Optional[dict[str, Any]] = None,
    transcribe: Optional[TranscribeFn] = None,
    complete_fn: Optional[CompleteFn] = None,
    now: Optional[datetime] = None,
) -> dict[str, Any]:
    """按这次请求里的原音评分。客户端另附的文字稿不会被读入。"""
    info = meta or {}
    part = str(info.get("part") or "p1").strip().lower()
    if part not in ("p1", "p2", "p3"):
        part = "p1"
    question = str(info.get("question") or "").strip()[:500]
    category = str(info.get("category") or "").strip()[:120]
    try:
        duration_s = float(info.get("duration_s") or 0)
    except (TypeError, ValueError):
        duration_s = 0.0
    if duration_s < 0:
        duration_s = 0.0

    cleanup_expired(db_path, audio_dir, now)

    recording = None
    payload = audio_bytes or b""
    if len(payload) > MAX_AUDIO_BYTES:
        raise ValueError("录音超过 32MB")
    if len(payload) >= 1000:
        with connect(db_path) as conn:
            recording = save_recording(
                conn,
                audio_dir,
                owner_role=owner_role,
                owner_id=owner_id,
                audio_bytes=payload,
                filename=filename,
                mime=mime,
                part=part,
                question_text=question,
                now=now,
            )

    wav = audio_to_wav_bytes(payload, filename) if len(payload) >= 1000 else None
    if wav:
        original = listen_wav_bytes(wav)
    elif payload:
        original = {"reliable": False, "heard": False, "reason": "decode_failed", "band": None}
    else:
        original = {"reliable": False, "heard": False, "reason": "no_audio", "band": None}

    reliable = bool(original.get("reliable") and original.get("heard") and original.get("band") is not None)
    asr_text = ""
    if wav and reliable:
        hear = transcribe or capture_heard_words
        asr_text = str(hear(wav) or "").strip()
    restored = {"text": asr_text, "restored": False, "marks": [], "note": ""}
    if reliable:
        restored = engine_call({
            "op": "restore",
            "transcript": asr_text,
            "audio": original,
        })
    scoring_text = str(restored.get("text") or asr_text).strip()

    if not duration_s and original.get("duration_s"):
        try:
            duration_s = float(original.get("duration_s") or 0)
        except (TypeError, ValueError):
            duration_s = 0.0
    words = _word_count(scoring_text)
    wpm = round(words / (duration_s / 60.0)) if duration_s > 0 and words else 0
    label = _part_label(part)
    prompt_opts = {
        "mode": "practice",
        "listeningConditions": "transcript_only",
        "hasOriginalAudio": len(payload) >= 1000,
        "originalAudio": original,
        "material": f"仅 {label} 练习作答",
        "topics": question,
        "studentLabel": "练习考生",
        "transcript": scoring_text,
        "metrics": {
            "total_words": words,
            "total_duration_s": round(duration_s, 2) if duration_s else None,
            "wpm": wpm,
            "long_pause_count": original.get("long_pause_count"),
            "filler_count": None,
            "has_word_timestamps": False,
        },
        "questionBlock": "\n".join(
            [
                f"材料范围：仅 {label}（单题练习，分数代表性有限，不是完整三部分模考）",
                f"题目：{question}" if question else "",
                f"话题：{category}" if category else "",
            ]
        ).strip(),
    }
    prompted = engine_call({"op": "prompt", "opts": prompt_opts})
    complete = complete_fn or complete_with_model
    model_text = complete(str(prompted.get("system") or ""), str(prompted.get("user") or ""))
    context = {
        "listeningConditions": "transcript_only",
        "hasOriginalAudio": len(payload) >= 1000,
        "originalAudio": original,
        "material": prompt_opts["material"],
        "topics": question,
        "studentLabel": "练习考生",
        "transcript": scoring_text,
        "observations": str(restored.get("note") or ""),
    }
    packed = engine_call({"op": "report", "ai_text": model_text, "context": context})
    view = packed.get("view") if isinstance(packed.get("view"), dict) else {}
    report = packed.get("report") if isinstance(packed.get("report"), dict) else {}
    view["transcript"] = scoring_text
    return {
        "recording": recording,
        "retention_hours": RETENTION_HOURS,
        "reliable_audio": reliable,
        "asr_transcript": asr_text,
        "heard_transcript": scoring_text,
        "audio_restored": bool(restored.get("restored")),
        "restored_marks": restored.get("marks") or [],
        "heard_via": "scoring_listen" if scoring_text else "",
        "original_audio": original,
        "model_refined": bool(str(model_text or "").strip()),
        "view": view,
        "report": report,
        "html": packed.get("html") or "",
    }
