---
name: ielts-p2-material-mount
description: >-
  雅思口语 Part 2：按题卡每个小问（cue）直接编写可背素材；口语化、中文逻辑强好背、能说满约 2 分钟、Band 6。
  当要写/改 P2 题目素材、答题线、示范或套题页时使用。
  文件：p2-data.js、scripts/p2_cue_materials.py、scripts/merge_p2_cue_materials.py、p2-app.js。
---

# 雅思口语 Part 2（按小问编素材）

## 总纲（现行）

**先不参考旧九套串题素材。**  
每一道 P2 题：对着题卡 `cuePoints` **逐条写本题可背素材**（`cueSteps`），一条小问对应一段；整段串起来口语化、中文逻辑清楚好背，英文 Band 6，**能说满约 2 分钟**。

旧 `materials`（yumeng/badminton…）仅作历史备份，**新内容与挂载不以它们为准**。

## 四条质量标准

1. **小问全覆盖** — 每个 cue 有一段 `cueSteps`；不许跳问、不许答成别题。  
2. **口语化 + Band 6** — 短句、说白了→比如、日常词；`sampleEn` ≥ 120 词，宜能撑满约 2 分钟。  
3. **中文强逻辑、好背** — 一段一个意思：钩子 → 说白了 → 比如；因果时间清楚，读两遍能复述。  
4. **展开即要背的话** — 套题中间区 /「去背」看到的就是本题 `cueSteps`，不要再跳去无关旧素材。

## 产品怎么练

| 环节 | 做什么 |
|---|---|
| 背素材 | 按题背：本题 `cueSteps`（一问一段） |
| 套题 | 展示题卡小问 → 按答题线/cueSteps 说满两分钟 → 感受收尾 |
| 示范 | `sampleEn` / `sampleZh` 与 cueSteps 同事件同顺序 |

## 题目字段

```text
cuePoints      题卡小问（必须展示）
cueSteps[]     本题素材：与 cue 逐条对齐
  cue / label / zhOutline / hooks / zh / en
applyOutline   可背提纲（可从 cueSteps 生成）
sampleEn/Zh    完整示范（≈2 分钟）
opening*       开头扣题
endingTip      收尾
```

`materialId` / 旧角度字段：新题可不填；有 `cueSteps` 时 UI 优先用本题素材。

## 写一段（中英）

**中文：** 一段一个意思；提纲可当记忆骨架；人名地点因果少跳。  
**英文：** 对齐中文逻辑；busy / tired / clear / walk 这类词；少书面腔。

## 改一题流程

1. 列出每个 cue。  
2. **不参考旧九套**，按小问写 `cueSteps`（含说白了→比如）。  
3. 串成 `sampleEn`（≥120 词）+ 中文提纲/示范。  
4. 套题页核对：题卡可见；展开 = 要背内容。  
5. 写入 `scripts/p2_cue_materials.py` → `merge_p2_cue_materials.py` → bump `?v=`。

## 进度

| 状态 | 说明 |
|---|---|
| 策略 | 按小问编本题素材（停用旧九套串题） |
| 已写 | 热度 #1–#10 本题 `cueSteps`（`p2_cue_materials.py`） |
| 线上 | 仅当用户明确要求 P2 上线 |

## 仓库入口

`sources/kouyulianxi/p2-data.js` · `scripts/p2_cue_materials.py` · `scripts/merge_p2_cue_materials.py` · `sources/kouyulianxi/p2-app.js`
