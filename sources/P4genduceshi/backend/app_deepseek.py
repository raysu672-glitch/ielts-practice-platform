"""P4 跟读可选独立进程：DeepSeek ASR（逻辑在 scripts/deepseek_asr.py）。

主站默认已在 /api/p4/transcribe 本地调用同一模块；本文件供单独部署 p4 机时使用。
"""
from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, File, Form, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

APP_DIR = Path(__file__).resolve().parent
REPO_ROOT = APP_DIR.parents[2]
SCRIPTS = REPO_ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))
os.environ["PATH"] = str(APP_DIR) + os.pathsep + os.environ.get("PATH", "")

# 可选：本目录 .env / 仓库 config/ai.env
try:
    from ai_config import load_ai_env, load_env_file

    load_ai_env(override=False)
    load_env_file(APP_DIR / ".env", override=False)
except Exception:
    pass

import deepseek_asr as asr  # noqa: E402

app = FastAPI(title="P4 Shadow Reading Backend - DeepSeek ASR")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    key, _ = asr.resolve_ai_credentials()
    return {
        "message": "P4 Shadow Reading Backend (DeepSeek ASR) is running",
        "asr": "deepseek",
        "chunkMaxSeconds": asr.ASR_CHUNK_MAX_S,
        "aiConfigured": bool(key),
        "note": "主站也可直接 /api/p4/transcribe，无需本进程",
    }


@app.get("/health")
def health():
    key, base = asr.resolve_ai_credentials()
    return {
        "ok": True,
        "asr": "deepseek",
        "aiConfigured": bool(key),
        "baseUrl": base,
    }


@app.post("/transcribe")
async def transcribe(
    file: UploadFile = File(...),
    text: Optional[str] = Form(None),
    hotwords: Optional[str] = Form(None),
):
    del hotwords
    try:
        content = await file.read()
        payload = asr.transcribe_audio_bytes(
            content,
            filename=file.filename or "recording.webm",
            reference_text=text or "",
        )
        return JSONResponse(payload)
    except Exception as exc:
        return JSONResponse(
            {"error": f"处理失败：{exc}", "recognizedText": "", "text": ""},
            status_code=500,
        )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
