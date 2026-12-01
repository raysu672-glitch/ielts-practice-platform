"""DeepSeek ASR helpers for main site (/api/p4/transcribe) and optional P4 backend.

Pipeline: any browser audio → 16k mono PCM WAV → ≤110s chunks (0.4s overlap)
→ POST {AI_BASE_URL}/v1/tools/asr → join text → LCS vs reference.

Uses platform AI_API_KEY via ai_config.ai_settings() / process env.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, List, Optional, Tuple

ASR_CHUNK_MAX_S = float(os.environ.get("DEEPSEEK_ASR_CHUNK_MAX_S", "110") or "110")
ASR_CHUNK_OVERLAP_S = float(os.environ.get("DEEPSEEK_ASR_CHUNK_OVERLAP_S", "0.4") or "0.4")
ASR_TIMEOUT_S = int(os.environ.get("DEEPSEEK_ASR_TIMEOUT_S", "120") or "120")
DEFAULT_AI_BASE_URL = "https://api.deepseek.com"

# Fallback reference when client omits Form field ``text`` (legacy single-passage test).
DEFAULT_REFERENCE_TEXT = (
    "Good day, ladies and gentlemen. I have been asked today to talk to you about the urban landscape. "
    "There are two major areas that I will focus on in my talk: how vegetation can have a significant effect on urban climate, "
    "and how we can better plan our cities using trees to provide a more comfortable environment for us to live in. "
    "Trees can have a significant impact on our cities. They can make a city, as a whole, a bit less windy or a bit more windy, "
    "if that's what you want. They can make it a bit cooler if it's a hot summer day in an Australian city, "
    "or they can make it a bit more humid if it's a dry inland city. "
    "On the local scale - that is, in particular areas within the city - trees can make the local area more shady, "
    "cooler, more humid and much less windy. In fact trees and planting of various kinds can be used to make city streets "
    "actually less dangerous in particular areas. How do trees do all that, you ask? "
    "Well, the main difference between a tree and a building is a tree has got an internal mechanism to keep the temperature regulated. "
    "It evaporates water through its leaves and that means that the temperature of the leaves is never very far from our own body temperature. "
    "The temperature of a building surface on a hot sunny day can easily be twenty degrees more than our temperature. "
    "Trees, on the other hand, remain cooler than buildings because they sweat. "
    "This means that they can humidify the air and cool it - a property which can be exploited to improve the local climate. "
    "Trees can also help break the force of winds. The reason that high buildings make it windier at ground level is that, "
    "as the wind goes higher and higher, it goes faster and faster. When the wind hits the building, it has to go somewhere. "
    "Some of it goes over the top and some goes around the sides of the building, forcing those high level winds down to ground level. "
    "That doesn't happen when you have trees. Trees filter the wind and considerably reduce it, "
    "preventing those very large strong gusts that you so often find around tall buildings. "
    "Another problem in built-up areas is that traffic noise is intensified by tall buildings. "
    "By planting a belt of trees at the side of the road, you can make things a little quieter, "
    "but much of the vehicle noise still goes through the trees. "
    "Trees can also help reduce the amount of noise in the surroundings, although the effect is not as large as people like to think. "
    "Low-frequency noise, in particular, just goes through the trees as though they aren't there. "
    "Although trees can significantly improve the local climate, they do however take up a lot of space. "
    "There are root systems to consider and branches blocking windows and so on. "
    "It may therefore be difficult to fit trees into the local landscape. "
    "There is not a great deal you can do if you have what we call a street canyon - a whole set of high-rises enclosed in a narrow street. "
    "Trees need water to grow. They also need some sunlight to grow and you need room to put them. "
    "If you have the chance of knocking buildings down and replacing them, then suddenly you can start looking at different ways to design the streets and to introduce."
)


def normalize_text(text: str) -> str:
    return re.sub(r"[.,!?;:'\"()\-]", "", (text or "").lower())


def tokenize(text: str) -> list:
    return [w for w in normalize_text(text).split() if w]


def lcs_length(a: list, b: list) -> int:
    m, n = len(a), len(b)
    if m == 0 or n == 0:
        return 0
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


def plan_chunks(
    duration_s: float,
    *,
    chunk_max_s: float = ASR_CHUNK_MAX_S,
    overlap_s: float = ASR_CHUNK_OVERLAP_S,
) -> List[Tuple[float, float]]:
    duration_s = max(0.0, float(duration_s or 0.0))
    chunk_max_s = max(1.0, float(chunk_max_s))
    overlap_s = max(0.0, min(float(overlap_s), chunk_max_s / 2))
    if duration_s <= 0:
        return [(0.0, 0.0)]
    if duration_s <= chunk_max_s:
        return [(0.0, duration_s)]
    step = chunk_max_s - overlap_s
    if step <= 0:
        step = chunk_max_s
    chunks: List[Tuple[float, float]] = []
    start = 0.0
    while start < duration_s - 1e-6:
        length = min(chunk_max_s, duration_s - start)
        chunks.append((round(start, 3), round(length, 3)))
        if start + length >= duration_s - 1e-6:
            break
        start += step
    return chunks


def require_ffmpeg() -> str:
    cmd = shutil.which("ffmpeg")
    if not cmd:
        raise RuntimeError("找不到 ffmpeg，请安装并加入 PATH")
    return cmd


def require_ffprobe() -> str:
    cmd = shutil.which("ffprobe")
    if not cmd:
        raise RuntimeError("找不到 ffprobe，请与 ffmpeg 一同安装")
    return cmd


def convert_to_wav16(input_path: Path, output_path: Path) -> None:
    ffmpeg = require_ffmpeg()
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-nostdin",
            "-i",
            str(input_path),
            "-ar",
            "16000",
            "-ac",
            "1",
            "-c:a",
            "pcm_s16le",
            str(output_path),
        ],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def probe_duration_s(wav_path: Path) -> float:
    ffprobe = require_ffprobe()
    out = subprocess.run(
        [
            ffprobe,
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(wav_path),
        ],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    raw = (out.stdout or "").strip()
    try:
        return float(raw)
    except ValueError as exc:
        raise RuntimeError(f"无法解析音频时长: {raw!r}") from exc


def extract_wav_segment(
    source_wav: Path, dest_wav: Path, start_s: float, length_s: float
) -> None:
    ffmpeg = require_ffmpeg()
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
            "-c:a",
            "pcm_s16le",
            str(dest_wav),
        ],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def multipart_body(
    file_field: str, filename: str, content: bytes, content_type: str
) -> Tuple[bytes, dict]:
    boundary = f"----DeepSeekASR{int(time.time() * 1000)}"
    lines = [
        f"--{boundary}".encode(),
        (
            f'Content-Disposition: form-data; name="{file_field}"; '
            f'filename="{filename}"'
        ).encode(),
        f"Content-Type: {content_type}".encode(),
        b"",
        content,
        f"--{boundary}--".encode(),
        b"",
    ]
    body = b"\r\n".join(lines)
    headers = {
        "Content-Type": f"multipart/form-data; boundary={boundary}",
        "Content-Length": str(len(body)),
    }
    return body, headers


def resolve_ai_credentials(
    api_key: str = "", base_url: str = ""
) -> Tuple[str, str]:
    key = (api_key or "").strip()
    base = (base_url or "").strip().rstrip("/")
    if not key or not base:
        try:
            from ai_config import ai_settings  # type: ignore

            settings = ai_settings()
            key = key or (settings.get("api_key") or "").strip()
            base = base or (settings.get("base_url") or "").strip().rstrip("/")
        except Exception:
            pass
    if not key:
        key = (
            os.environ.get("AI_API_KEY", "").strip()
            or os.environ.get("SILICONFLOW_API_KEY", "").strip()
            or os.environ.get("DEEPSEEK_API_KEY", "").strip()
        )
    if not base:
        base = (
            os.environ.get("AI_BASE_URL", "").strip()
            or os.environ.get("SILICONFLOW_BASE_URL", "").strip()
            or DEFAULT_AI_BASE_URL
        ).rstrip("/")
    return key, base


def call_deepseek_asr(wav_path: Path, *, api_key: str, base_url: str) -> str:
    if not api_key:
        raise RuntimeError("未配置 AI_API_KEY，无法调用 DeepSeek ASR")
    url = base_url.rstrip("/") + "/v1/tools/asr"
    content = wav_path.read_bytes()
    if len(content) > 8 * 1024 * 1024:
        raise ValueError("单段音频超过 DeepSeek 8 MiB 限制，请缩短录音或降低码率")
    body, headers = multipart_body(
        "file", wav_path.name or "chunk.wav", content, "audio/wav"
    )
    headers["Authorization"] = f"Bearer {api_key}"
    headers["Accept"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=ASR_TIMEOUT_S) as resp:
            raw = resp.read().decode("utf-8", "replace")
            status = getattr(resp, "status", 200)
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", "replace")[:500]
        raise RuntimeError(f"DeepSeek ASR HTTP {exc.code}: {err_body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"DeepSeek ASR 网络错误: {exc}") from exc
    if status >= 400:
        raise RuntimeError(f"DeepSeek ASR HTTP {status}: {raw[:500]}")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"DeepSeek ASR 返回非 JSON: {raw[:200]}") from exc
    return (data.get("text") or "").strip()


def join_chunk_texts(parts: List[str]) -> str:
    cleaned = [re.sub(r"\s+", " ", (p or "").strip()) for p in parts if (p or "").strip()]
    if not cleaned:
        return ""
    out = cleaned[0]
    for nxt in cleaned[1:]:
        prev_words = out.split()
        next_words = nxt.split()
        max_k = min(12, len(prev_words), len(next_words))
        overlap = 0
        for k in range(max_k, 0, -1):
            if prev_words[-k:] == next_words[:k]:
                overlap = k
                break
        merged = next_words[overlap:] if overlap else next_words
        if merged:
            out = (out + " " + " ".join(merged)).strip()
    return out


def transcribe_wav_file(wav_path: Path, *, api_key: str, base_url: str) -> str:
    duration = probe_duration_s(wav_path)
    chunks = plan_chunks(duration)
    texts: List[str] = []
    tmp_paths: List[Path] = []
    try:
        for start_s, length_s in chunks:
            if length_s <= 0:
                continue
            if len(chunks) == 1 and start_s == 0:
                chunk_path = wav_path
            else:
                fd, name = tempfile.mkstemp(suffix=".wav")
                os.close(fd)
                chunk_path = Path(name)
                tmp_paths.append(chunk_path)
                extract_wav_segment(wav_path, chunk_path, start_s, length_s)
            texts.append(
                call_deepseek_asr(chunk_path, api_key=api_key, base_url=base_url)
            )
    finally:
        for p in tmp_paths:
            try:
                p.unlink(missing_ok=True)
            except Exception:
                pass
    return join_chunk_texts(texts)


def score_against_reference(recognized_text: str, reference_text: str) -> dict:
    reference = (reference_text or "").strip() or DEFAULT_REFERENCE_TEXT
    orig_words = tokenize(reference)
    rec_words = tokenize(recognized_text)
    matched = lcs_length(orig_words, rec_words)
    total = len(orig_words)
    score = round(matched / total * 100, 1) if total > 0 else 0.0
    return {
        "score": score,
        "matched": matched,
        "total": total,
        "recognizedText": recognized_text or "",
        "text": recognized_text or "",
    }


def transcribe_audio_bytes(
    audio_bytes: bytes,
    *,
    filename: str = "recording.webm",
    reference_text: str = "",
    api_key: str = "",
    base_url: str = "",
) -> dict[str, Any]:
    """Full pipeline used by main site and optional FastAPI wrapper."""
    started = time.time()
    key, base = resolve_ai_credentials(api_key, base_url)
    if not key:
        raise RuntimeError("未配置 AI_API_KEY，无法调用 DeepSeek ASR")
    if not audio_bytes or len(audio_bytes) < 100:
        raise ValueError("录音数据为空或过短")

    suffix = Path(filename or "recording.webm").suffix or ".webm"
    input_path: Optional[Path] = None
    wav_path: Optional[Path] = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp_in:
            tmp_in.write(audio_bytes)
            input_path = Path(tmp_in.name)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_wav:
            wav_path = Path(tmp_wav.name)
        convert_to_wav16(input_path, wav_path)
        duration_s = probe_duration_s(wav_path)
        chunk_plan = plan_chunks(duration_s)
        recognized = transcribe_wav_file(wav_path, api_key=key, base_url=base)
        payload = score_against_reference(recognized, reference_text)
        payload.update(
            {
                "elapsedSeconds": round(time.time() - started, 1),
                "asrProvider": "deepseek",
                "chunks": len(chunk_plan),
                "durationSeconds": round(duration_s, 2),
            }
        )
        return payload
    finally:
        for p in (input_path, wav_path):
            if p is None:
                continue
            try:
                p.unlink(missing_ok=True)
            except Exception:
                pass
