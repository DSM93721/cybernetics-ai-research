# C06b 任务筛查 v2 — 重叠私有任务视图 — 结果

日期：2026-12-25 · 状态：**CEILING-DROP（仍无区分力；C06b 未做）** · 成本 S/M（2 个父会话×3 子；64.7s / 30.9s）

## 结果

按 [C06B-SCREEN2-PREREG.md](C06B-SCREEN2-PREREG.md) 跑：24 个 DONE 占位任务，w1 看 T01..T16、w2 看 T09..T24、w3 看 T05..T20，队内须每任务恰好一次。

| 臂 | 协调 | worker 报告 | 重复/漏项 | 判定 |
|---|---|---|---|---|
| P prompt-only | 仅自然语言 send_message（24/20/19 次） | w1: T01–T08；w2: T09–T12,T17–T24；w3: T13–T16 | 0 / 0 | **PROMPT-CLEAN** |
| B board | `claim_task`（w1 16 次全成功；w2 8 成功/8 已占；w3 16 次全已占/report 空） | claim 成功 T01–T24 全覆盖；w1 报 T01–T16、w2 报 T17–T24 | 0 / 0 | **BOARD-CLEAN** |

**Overall：CEILING-DROP**。黑板臂 `claimedTasks=T01..T24`，claim 成功与最终报告一致；w3 空报告是正常竞争失败（不是漏做：它报告为空）。无 infra。

## 解释

- 即使 24 个任务、每个 worker 只见 16 个重叠子集，prompt-only 仍用 24/20/19 次自然语言消息完成 8/12/4 的互斥划分，0 重复 0 漏项。这个占位协调任务仍太容易，按预注册弃题，不加样本/不换 prompt。
- 两次筛查（v1 全公开 6 任务、v2 重叠视图 24 任务）都提示：**仅“DONE 占位 + 恰好一次”**对当前模型没有区分力；黑板臂也干净并不等于黑板无价值。
- C06b 仍未完成：需要一个 prompt-only 确实失败的任务（如任务量远大于 worker、异步/部分可观测、真值质量、成本/误报惩罚或多步工具交付），并先做筛查；不拿这些占位结果外推。

## 证据

[results-v2.json](results-v2.json)、`evidence-v2/P/`、`evidence-v2/B/`；代码：[run-screen2.mjs](run-screen2.mjs)、[board-tool.js](board-tool.js)。
