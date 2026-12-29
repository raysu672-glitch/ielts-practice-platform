# 写作句子翻译测试

本目录是写作句子翻译测试模块：给出中文，学生输入英文；按词比较内容覆盖、语序、逻辑关系和关键信息。完成后向主站上报结果。

## 文件说明

| 文件 | 作用 |
|---|---|
| `index.html` | 测试页、判分、结果统计和上报 |
| `match.js` | `gradeEnglish` 用于本测试；`gradeChinese` 仍供入学摸底使用 |

## 接入方式

| 项目 | 配置 |
|---|---|
| 访问路径 | `/juzifanyixinceshi/` |
| 主站模式 | iframe |
| `module_type` | `writing_translate` |
| 题库 | 优先读取 `../juzifanyixin/index.html` 内嵌题库，失败时回退 `../juzifanyixin/translation_data.json` |
| 测试上报 | `postMessage` 发送 `genericTestComplete` |

## 维护注意

| 项目 | 要求 |
|---|---|
| 题量口径 | 默认随机 10 句；错题本测试为 5 句（入口未接时不影响本页） |
| 上报字段 | 保持 `scorePercent`、`correctCount`、`totalCount`、`durationSeconds`、`details` |
| 验证方式 | 完成一次测试后，在教师端查看写作句子翻译测试记录 |
