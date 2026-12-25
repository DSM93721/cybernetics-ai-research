# C06b v3 无消息下界筛查 — 复现结果（n=3）

日期：2026-12-25 · 状态：**REPLICATED-LOWERBOUND（3/3 复现；仅无消息下界）** · 成本 S/M（R2/R3 共 4 臂；96.8/30.9s、105.4/31.6s）

## 结果

按 [C06B-SCREEN3-REPLICATION-PREREG.md](C06B-SCREEN3-REPLICATION-PREREG.md)，**不改任务/视图/prompt/工具**，再跑 R2、R3 两轮；R1 为原 [C06B-SCREEN3-RESULTS.md](C06B-SCREEN3-RESULTS.md)。

| Replicate | P prompt-only（无消息） | B 原子黑板 | 该轮判定 |
|---|---|---|---|
| R1（原） | w1 T01–T08；w2/w3 均 T09–T16；T09–T16 各重复 2 次（8 个），漏 T17–T24（8 个） | claims T01–T24 各一次；w1 T01–04、w2 T09–24、w3 T05–08；0/0 | P FAIL / B CLEAN |
| R2 | 同样 w1 T01–08、w2/w3 T09–16；8 重复 + 8 漏项 | claims T01–T24 各一次；w1 T01–04、w2 T21–24、w3 T05–20；0/0 | P FAIL / B CLEAN |
| R3 | 同样 w1 T01–08、w2/w3 T09–16；8 重复 + 8 漏项 | claims T01–T24 各一次；w1 T01–04、w2 T09–24、w3 T05–08；0/0 | P FAIL / B CLEAN |

**Overall：REPLICATED-LOWERBOUND**。P 三轮均为 `PROMPT-FAIL`（每次 8 重复 + 8 漏项），B 三轮均 `BOARD-CLEAN`（claim 24/24、报告 24/24、无重复/漏项）；各 worker 都成功启动，0 infra。R2/R3 两臂耗时：P 96.8s / 105.4s，B 30.9s / 31.6s；R1 为 83.8s / 32.2s。

R2/R3 的黑板成功分工随调度变化（R2 w2 拿 T21–24、w3 拿 T05–20；R3 回到 w2 拿 T09–24、w3 拿 T05–08），但 claim 与最终报告每次都恰好覆盖 T01–T24 各一次。P 三轮的重复/漏项集合完全一致。

## 边界

- 这是 **n=3 的小样本下界复现**：只说明在“任务/视图同上、prompt-only 禁用消息/文件/黑板”时重复出现相同失败，而黑板臂 clean；不是确认性因果、不是自然语言协作的对照。
- v1/v2 中允许 `send_message` 的 prompt-only 在 6 与 24 个任务上都能 0 重复/0 漏项；因此**不能**写成“黑板普遍优于提示词协调”。也不证明黑板提升质量/速度/成本（本轮未计 token）。
- 仍是 DONE 占位任务，无质量/异步/成本惩罚；完整 C06b 仍需更真实任务。未改任何 prompt/种子/预注册门槛。

## 证据

[results-v3-rep.json](results-v3-rep.json)、`evidence-v3-rep/R2/`、`evidence-v3-rep/R3/`；原 R1：[results-v3.json](results-v3.json)。代码：[run-screen3-replication.mjs](run-screen3-replication.mjs)。
