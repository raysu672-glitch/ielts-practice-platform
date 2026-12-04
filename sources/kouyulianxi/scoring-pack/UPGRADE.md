# 打分包升级说明

网站只使用本目录的**冻结导出版**（`VERSION` + `NOTICE.md` + `README.md` + `website/`）。

不要把压缩包里的 `internal/` 放进本仓库或前端静态资源。

## 收到新版本压缩包时

1. 解压新包，核对 `VERSION`（如 `1.3`）与 `website/`。
2. 用新包的 `website/`、`VERSION`、`NOTICE.md`、`README.md` **整夹替换**本目录对应文件。
3. 同步改 `speaking-score-engine.js` 里的 `PACK.version`、`calibrationSampleCount` 与冻结操作提醒（若流程有新增取证提醒）。
4. 刷新 `index.html` / `mock-speaking.html` 的 `?v=` 缓存参数。
5. 本地跑 `node tests/test_speaking_score_engine.js` 与全量前端测试。

校准进化只在外部（Grok Bot）完成后再导出冻结包；网站不在线改规则，也不根据新报告自动加减分。
