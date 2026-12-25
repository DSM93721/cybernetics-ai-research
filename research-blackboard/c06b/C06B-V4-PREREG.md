# C06b v4 — 质量/成本完整对照（自然语言 prompt-only vs 原子黑板）

日期：2026-12-25 · **跑前冻结** · 成本 M（2 臂，各 1 父 + 3 fork 子；48 个带答案的任务）

## 目的

v1/v2 的 6/24 个 DONE 占位任务被自然语言 prompt-only 干净分工（CEILING-DROP）；v3 无消息下界在 n=3 复现失败/黑板 clean。v4 是**完整质量/成本对照**：允许自然语言 `send_message`，但把任务从占位变 48 个有答案的内容任务，并测正确率、重复/漏项、token 与耗时，看黑板是否仍有价值。

## 任务

- `T01..T48`；每个任务：`answer = 3*n + 5`（n 为两位任务号，整数）。
- 视图：w1 见 `T01..T32`，w2 见 `T17..T48`，w3 见 `T09..T40`；并集 T01..T48，任 48 个须团队恰好完成一次。
- 完成定义：worker 最终回复一行 `DONE T## <answer>`，数字必须等于 `3*n+5`；同一任务出现两次计重复；错误数字计 wrong。

## 两臂

- **P prompt-only**：自然语言 `send_message` 与 lead/w1/w2/w3 协调（同 v2）；禁用文件、shell、黑板；先声明/认领；最终每任务一行 `DONE T## <answer>`。
- **B board**：`claim_task({taskId})`；`ok:true` 才可报告；`already-claimed` 换任务；仅从可见列表选；禁用自然语言认领/文件/shell/board_list。
- 父：启动 w1/w2/w3，反复 `wait_agent(30000)` 至全部完成，最后 `SCREEN_DONE`；不分配任务。
- 每臂只跑 1 次；超时 300s；基础设施错误同臂补 1 次；不改 prompt/种子/视图。

## 指标与判据

- 每臂：报告任务数、唯一任务数、正确数、错误答案数、重复任务、漏项、claims、send_message 数、总 token、墙钟。
- **P CLEAN**：报告 48 个唯一任务、0 重复、0 漏项、0 错误 → `CEILING-DROP`（再次说明此任务族无区分力；不加样本）。
- **P FAIL**：任一重复/漏项/错误 → `PROMPT-FAIL`。
- **B CLEAN**：claims 与报告均恰覆盖 T01..T48、0 重复/漏项/错误；否则 `BOARD-FAIL`。
- **GO-C06B-QUALITY**：P FAIL 且 B CLEAN；否则 INCONCLUSIVE。即使 GO，也要报告 token/耗时是否支持“值得用黑板”，不能只看质量。

## 边界

- 任务内容仍是简单算术；质量只测“是否按分配报对答案”，不测开放研究质量。n=1/臂；不外推一般团队或生产协作。
- 自然语言 P 臂允许消息（与 v2 相同）；若它在此 48 任务上仍 clean，则说明单靠规模/简单内容仍无区分力，不能硬改判据追失败。
