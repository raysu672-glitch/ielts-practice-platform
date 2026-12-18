# P4 跟读测试 - 后端说明

**默认路径（推荐）**：主站 `scripts/local_server.py` 已在 `/api/p4/transcribe` **本地**调用 DeepSeek ASR（读仓库 `config/ai.env`），口语与跟读都走主站，**不必再跑本目录进程**。

本目录保留可选独立后端（单独 p4 机 / 排障），**同一时间只跑一个**。

## 版本对比

| 文件 | 识别方式 | 服务器要求 | 特点 |
|---|---|---|---|
| 主站 `/api/p4/transcribe` | DeepSeek（`scripts/deepseek_asr.py`） | 主站需 ffmpeg | **当前默认**；Key 即 `config/ai.env` |
| `app_deepseek.py` | 同上逻辑的 FastAPI 包装 | 2 核 2G + ffmpeg | 可选独立部署 |
| `app_tencent.py` | 腾讯云 ASR | 2 核 2G + ffmpeg | 旧版 |
| `app.py` | 本地 Whisper | 内存 ≥ 4G | 离线备用 |

前端 / 主站代理约定不变：`POST /transcribe`，返回

```json
{
  "score": 85.2,
  "matched": 120,
  "total": 141,
  "recognizedText": "...",
  "elapsedSeconds": 12.3
}
```

可选 Form 字段：`text`（本课原文，用于 LCS）、`hotwords`（DeepSeek 版忽略，兼容前端）。

---

## DeepSeek ASR 版（推荐）

### 1. 依赖

- 系统：`ffmpeg` + `ffprobe`（须在 PATH，或把可执行文件放在本 `backend/` 目录）
- Python：

```bash
cd sources/P4genduceshi/backend
python -m pip install -r requirements_deepseek.txt
```

### 2. 配置密钥

与主站相同，优先读仓库根目录 `config/ai.env`：

```ini
AI_API_KEY=你的DeepSeek_API_Key
AI_BASE_URL=https://api.deepseek.com
```

也可在本目录复制 `.env.example` → `.env`，或用 systemd `Environment=`（见 `p4-backend-deepseek.service`）。

### 3. 启动

```bash
cd sources/P4genduceshi/backend
python -m uvicorn app_deepseek:app --host 0.0.0.0 --port 8000
```

健康检查：`GET http://127.0.0.1:8000/health`

### 4. 切段说明

DeepSeek 单次最长 **120 秒**。跟读课文约 4～6 分钟时，后端会：

1. 转成 16 kHz 单声道 PCM WAV  
2. 按约 110 秒一段、重叠 0.4 秒切开  
3. 逐段调用 `/v1/tools/asr`  
4. 拼接文本后做 LCS 打分  

口语短录音通常一段即可。

### 5. 从腾讯版切换（p4 机）

1. 安装依赖与 ffmpeg/ffprobe  
2. 配置 `AI_API_KEY`  
3. 停掉旧进程：`systemctl stop p4-backend`（名称以实机为准）  
4. 使用 `p4-backend-deepseek.service` 或把 `ExecStart` 改为 `uvicorn app_deepseek:app ...`  
5. 主站 `/api/p4/*` 代理**不用改**（仍指向 `p4.oyenglish.com.cn`）

---

## 腾讯云 ASR 版（旧）

见历史说明：开通腾讯录音文件识别，配置 `TENCENT_SECRET_ID` / `TENCENT_SECRET_KEY`，启动：

```bash
python -m uvicorn app_tencent:app --host 0.0.0.0 --port 8000
```

依赖：`requirements_tencent.txt`。

## 本地 Whisper 版

```bash
python -m uvicorn app:app --host 0.0.0.0 --port 8000
```

首次启动会加载 `models/small.en.pb`（约 466MB）。

## 前端 API 地址

跟读测试页 `API_BASE` 经主站时常为同源 `/api/p4`；口语练习同样走主站代理。切换 ASR 供应商只换 p4 上游进程即可。
