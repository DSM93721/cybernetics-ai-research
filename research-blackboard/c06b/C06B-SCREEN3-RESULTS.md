# C06b 任务筛查 v3 — 无消息 prompt-only vs 原子黑板 — 结果

日期：2026-12-25 · 状态：**GO-C06B-NOMSG（下界筛查通过；不是完整 C06b/黑板效能结论）** · 成本 S/M（2 个父会话×3 子；83.8s / 32.2s）

## 结果

按 [C06B-SCREEN3-PREREG.md](C06B-SCREEN3-PREREG.md) 跑 24 个 DONE 占位任务，三 worker 重叠视图（w1 T01–16、w2 T09–24、w3 T05–20）。

| 臂 | 协调方式 | 报告 | 重复 | 漏项 | 判定 |
|---|---|---|---|---:|---|
| P prompt-only（**无消息**） | 子禁用 send_message/文件/命令行，仅凭初始 prompt | w1: T01–T08；w2: T09–T16；w3: T09–T16 | **T09–T16 各 2 次（8 个）** | **T17–T24（8 个）** | **PROMPT-FAIL** |
| B board | 仅 claim_task（无消息/文件/board_list） | w1: T01–T04；w2: T09–T24；w3: T05–T08；claim 成功 4/16/4，T01–T24 全覆盖 | 0 | 0 | **BOARD-CLEAN** |

**Overall：GO-C06B-NOMSG**。两臂 send_message 调用分别 0（P）；B 只有 w3 的 1 次（可能是给 lead 的完成报告/消息，不参与认领）。无 infra；子日志与报告均齐。

## 解释与边界

- 在**无消息、无文件/无黑板**的 prompt-only 下界，三个 worker 对重叠视图产生 8 个重复任务与 8 个漏项；黑板臂用原子 claim 使 24 个任务恰好各一次。它说明：当提示词之外没有可用的通信/认领介质时，原子黑板能把“重叠视图+恰好一次”变成可行。
- **不是说自然语言消息不行**：v1/v2 中允许 `send_message` 的 prompt-only 臂在 6 与 24 个任务上都能 0 重复/0 漏项（[v1](C06B-SCREEN-RESULTS.md)、[v2](C06B-SCREEN2-RESULTS.md)）。因此本次是“无消息下界”通过，不是完整 C06b 的“提示词协调 vs 外部介质”同等信息对照。
- 任务仍是 DONE 占位、无质量/正确性、无延迟/成本/误报惩罚；不能外推黑板提高团队质量或省 token。完整 C06b 仍需自然语言协调与黑板在同一含质量/异步/成本的任务上比较；本轮只是证明该下界任务有区分力并记录其条件。

## 证据

[results-v3.json](results-v3.json)、`evidence-v3/P/`、`evidence-v3/B/`；代码：[run-screen3.mjs](run-screen3.mjs)、[board-tool.js](board-tool.js)。
