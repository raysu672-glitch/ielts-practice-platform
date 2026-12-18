# -*- coding: utf-8 -*-
"""口语模考打分：硅基流动 Qwen3-Omni（可听原音）。

与平台通用 DeepSeek AI / ASR 密钥隔离，读取 SPEAKING_AI_*。
音频经 ffmpeg 转 16k 单声道，再按约 25s 连续切窗（覆盖整段录音，不跳段），
以 data:audio/mpeg;base64 传给 /chat/completions。
"""
from __future__ import annotations

import base64
import json
import os
import tempfile
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, List, Optional, Sequence, Tuple

from deepseek_asr import (
    convert_to_wav16,
    probe_duration_s,
)

CHUNK_MAX_S = float(os.environ.get("SPEAKING_OMNI_CHUNK_MAX_S", "25") or "25")
# 仅作极端保护上限（约 20 分钟）；正常路径按时长连续切满，不再均匀抽检漏听。
MAX_WINDOWS_HARD_CAP = int(os.environ.get("SPEAKING_OMNI_MAX_WINDOWS", "48") or "48")
OMNI_TIMEOUT_S = int(os.environ.get("SPEAKING_OMNI_TIMEOUT_S", "480") or "480")


def pick_audio_windows(
    duration_s: float,
    *,
    chunk_s: float = CHUNK_MAX_S,
    max_windows: int = MAX_WINDOWS_HARD_CAP,
    segment_ranges: Optional[Sequence[Tuple[float, float]]] = None,
) -> List[Tuple[float, float]]:
    """Return contiguous (start_s, length_s) windows covering the whole recording.

    segment_ranges is kept for call-site compatibility but ignored: scoring must
    hear the full take, not mid-segment samples.
    max_windows is a hard safety cap; if the recording needs more chunks, raise.
    """
    del segment_ranges  # full-coverage only
    duration_s = max(0.0, float(duration_s or 0.0))
    chunk_s = max(5.0, float(chunk_s))
    max_windows = max(1, int(max_windows))
    if duration_s <= 0:
        return []
    if duration_s <= chunk_s + 0.05:
        return [(0.0, round(duration_s, 3))]

    windows: List[Tuple[float, float]] = []
    start = 0.0
    while start < duration_s - 1e-6:
        if len(windows) >= max_windows:
            covered = windows[-1][0] + windows[-1][1] if windows else 0.0
            raise RuntimeError(
                f"录音约 {duration_s:.0f}s，连续切窗超过上限 {max_windows} 段"
                f"（已覆盖到 {covered:.0f}s）。请调高 SPEAKING_OMNI_MAX_WINDOWS 或分段提交。"
            )
        length = min(chunk_s, duration_s - start)
        windows.append((round(start, 3), round(length, 3)))
        start += length
    return windows


def _wav_segment_to_mp3_bytes(source_wav: Path, start_s: float, length_s: float) -> bytes:
    import shutil
    import subprocess

    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("找不到 ffmpeg，请安装并加入 PATH")
    with tempfile.TemporaryDirectory(prefix="omni_mp3_") as td:
        out = Path(td) / "seg.mp3"
        subprocess.run(
            [
                ffmpeg,
                "-y",
                "-nostdin",
                "-ss",
                f"{start_s:.3f}",
                "-t",
                f"{length_s:.3f}",
                "-i",
                str(source_wav),
                "-ar",
                "16000",
                "-ac",
                "1",
                "-codec:a",
                "libmp3lame",
                "-q:a",
                "5",
                str(out),
            ],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        return out.read_bytes()


def audio_bytes_to_data_urls(
    audio_bytes: bytes,
    *,
    filename: str = "recording.webm",
    mode: str = "practice",
    segment_ranges: Optional[Sequence[Tuple[float, float]]] = None,
) -> Tuple[List[str], List[dict[str, Any]], float]:
    """Convert upload to Omni data URLs. Returns (urls, window_meta, duration_s)."""
    del mode  # practice/mock both hear the full recording
    suffix = Path(filename or "recording.webm").suffix or ".webm"
    if len(suffix) > 8:
        suffix = ".webm"
    with tempfile.TemporaryDirectory(prefix="omni_score_") as td:
        raw_path = Path(td) / f"input{suffix}"
        wav_path = Path(td) / "full.wav"
        raw_path.write_bytes(audio_bytes)
        convert_to_wav16(raw_path, wav_path)
        duration_s = probe_duration_s(wav_path)
        windows = pick_audio_windows(
            duration_s,
            chunk_s=CHUNK_MAX_S,
            max_windows=MAX_WINDOWS_HARD_CAP,
            segment_ranges=segment_ranges,
        )
        urls: List[str] = []
        meta: List[dict[str, Any]] = []
        for start_s, length_s in windows:
            mp3 = _wav_segment_to_mp3_bytes(wav_path, start_s, length_s)
            b64 = base64.b64encode(mp3).decode("ascii")
            urls.append(f"data:audio/mpeg;base64,{b64}")
            meta.append(
                {
                    "start_s": start_s,
                    "length_s": length_s,
                    "bytes": len(mp3),
                }
            )
        return urls, meta, duration_s


def _chat_completions_url(base_url: str) -> str:
    base = (base_url or "").rstrip("/")
    if base.endswith("/chat/completions"):
        return base
    if base.endswith("/v1"):
        return base + "/chat/completions"
    return base + "/v1/chat/completions"


def call_omni_chat(
    *,
    api_key: str,
    base_url: str,
    model: str,
    system: str,
    user_text: str,
    audio_data_urls: Sequence[str],
    max_tokens: int = 8000,
    temperature: float = 0.1,
) -> str:
    if not api_key:
        raise RuntimeError("未配置 SPEAKING_AI_API_KEY")
    content: List[dict[str, Any]] = []
    for url in audio_data_urls:
        content.append({"type": "audio_url", "audio_url": {"url": url}})
    content.append({"type": "text", "text": user_text})
    body = {
        "model": model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": content},
        ],
        "max_tokens": int(max_tokens),
        "temperature": float(temperature),
    }
    raw = json.dumps(body, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        _chat_completions_url(base_url),
        data=raw,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=OMNI_TIMEOUT_S) as resp:
            payload = json.loads(resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:800]
        raise RuntimeError(f"Omni HTTP {exc.code}: {detail}") from exc
    choices = payload.get("choices") or []
    if not choices:
        raise RuntimeError(f"Omni 无返回 choices: {str(payload)[:400]}")
    msg = choices[0].get("message") or {}
    text = msg.get("content")
    if isinstance(text, list):
        parts = []
        for part in text:
            if isinstance(part, dict) and part.get("type") == "text":
                parts.append(str(part.get("text") or ""))
            elif isinstance(part, str):
                parts.append(part)
        text = "\n".join(parts)
    if not isinstance(text, str) or not text.strip():
        raise RuntimeError("Omni 返回空文本")
    return text.strip()


def score_speaking_with_omni(
    audio_bytes: bytes,
    *,
    filename: str,
    system: str,
    user_text: str,
    mode: str = "practice",
    segment_ranges: Optional[Sequence[Tuple[float, float]]] = None,
    api_key: str = "",
    base_url: str = "",
    model: str = "",
    max_tokens: int = 8000,
) -> dict[str, Any]:
    from ai_config import speaking_ai_settings

    settings = speaking_ai_settings()
    key = (api_key or settings["api_key"]).strip()
    base = (base_url or settings["base_url"]).strip()
    mdl = (model or settings["model"]).strip()
    if not key:
        raise RuntimeError("未配置 SPEAKING_AI_API_KEY（硅基流动口语 Omni）")

    urls, windows, duration_s = audio_bytes_to_data_urls(
        audio_bytes,
        filename=filename,
        mode=mode,
        segment_ranges=segment_ranges,
    )
    if not urls:
        raise RuntimeError("音频为空或无法切出可听窗口")

    covered = windows[-1]["start_s"] + windows[-1]["length_s"] if windows else 0.0
    window_note = "；".join(
        f"#{i + 1} {w['start_s']:.1f}s–{w['start_s'] + w['length_s']:.1f}s"
        for i, w in enumerate(windows)
    )
    augmented = (
        f"{user_text}\n\n"
        f"## 原音说明（模型已按时间顺序收到整段录音的连续切窗）\n"
        f"- 录音总时长约 {duration_s:.1f} 秒；本请求连续覆盖约 {covered:.1f} 秒（{len(windows)} 段，无跳段抽检）\n"
        f"- 切窗顺序：{window_note}\n"
        f"- listening_conditions 必须为 complete_audio；pronunciation_score_status=scored\n"
        f"- 请按时间顺序听完所有切窗后再给 PR；仍须 teacher_review.required=true（校准未单向稳定）\n"
        f"- 不要因为音频被切成多段就分别抬/压；把它们当成同一条完整录音\n"
        f"- PR 只能依据你听到的原音（可懂度、音段、重音、节奏、意群、语调）；"
        f"禁止把 ASR 转写差异（如 very/vary/berry）当作发音错误证据\n"
        f"- 四项评语严禁串项：LR 不写语法结构，GRA 不写词汇地道，PR 不写内容/流利\n"
        f"- 禁止口号化改写官方描述；why_this_band 必须落到可核对特征 + 原话\n"
    )
    # 稍降温度，减少口号化与串项漂移
    temperature = float(os.environ.get("SPEAKING_OMNI_TEMPERATURE", "0.1") or "0.1")
    text = call_omni_chat(
        api_key=key,
        base_url=base,
        model=mdl,
        system=system,
        user_text=augmented,
        audio_data_urls=urls,
        max_tokens=max_tokens,
        temperature=temperature,
    )
    return {
        "text": text,
        "model": mdl,
        "listening_conditions": "complete_audio",
        "duration_s": duration_s,
        "audio_windows": windows,
        "window_count": len(windows),
        "coverage": "full_contiguous",
    }
