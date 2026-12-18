# 雅思口语模考打分包 v1.6

本包给藕叶英语（或其他使用者）搬运转写/出分网站时用。

**本包还不是一个已经上线的网站，也不是可以自动打分的程序。** 它是规则、流程、校准数据和网站对接约定。录音转写、网页打分界面要另做。

打包日期：2026-12-18（Asia/Shanghai）。当前校准样本：**12** 场。官方档位描述条文没有改写。12 场之后仍不能写成已经稳定、方向单一的系统偏差，也不设自动加减分。

## v1.6 相对 v1.5 改了什么

v1.5 已含第 11 场对标与流利 4/5 取证提醒。v1.6 **新增第 12 场对标**，并同步更新文首判断和取证提醒：

1. 把第 12 场追加进 `website/校准笔记.md`（去标识）和 `internal/校准笔记-含姓名.md`。文首改为 12 场：本场词汇/语法对齐，流利高 2 档、发音高 1 档；与第 10 场词汇偏严并存。仍不设自动加减分。
2. 把本场新出现的取证提醒写进 `website/打分流程.md` 和私下 `internal/SKILL.md`（官方条文仍不改写）。例如：全场多次 ≥5 秒且近乎逐词时，给 FC 5 前先核 Band 3/4；节奏几乎从未建立时 PR 可停在 4。第 5–11 组原有提醒仍然有效，不互相自动抵消。
3. `VERSION`：`version=1.6`，`calibration_samples=12`，`bias_status=not_settled_one_direction`，`evolution=grok_bot_only`，`website_uses=frozen_export`。
4. README / 网站对接说明中的样本数与版本号改为 12 / 1.6。

## 目录结构

包根目录直接包含：VERSION、README.md、NOTICE.md、website/、internal/。

- website/：可发布到网站的冻结层（无真实学生姓名）
- internal/：仅拥有者私下使用，含姓名校准与官方摘录指针；不要上网

## 网站该用哪一层

只把 `website/` 拿到网站。不要发布 `internal/`。

## 怎么打分

见 `website/打分流程.md`，并对着官方 Speaking Band Descriptors。打分前先读 `website/校准笔记.md` 文首「系统性偏差」。有考官分时按 `website/校准协议.md`：先锁定独立分，再对标，再更新笔记与版本。

## 校准与偏差

目前 12 次对标仍不能写成已经稳定、方向单一的系统偏差。不要为了贴近某一次考官分而改标准，也不要回溯改已经写下的独立分，更不要在网站上自动往松或往严偎。`bias_status=not_settled_one_direction`。

## 接到网站

本包可以成为网站的规则层，但本身不是网站代码。接法详见 `website/网站对接说明.md`。要点：

- 持续进化只在 Grok Bot；网站只用冻结导出版。
- 出分报告标明「模考独立评分」。
- 在系统偏差尚未单一稳定前，建议老师复核后再发给学生。
- 不要在程序里根据校准表自动加分或减分。

## 官方条文

不要把官方 IELTS 原文整份放进可上网的 `website/`。需要时打开 IELTS.org 当前公开版 Speaking Band Descriptors / Key Assessment Criteria。`internal/official/SOURCES.md` 只保留来源指针。
