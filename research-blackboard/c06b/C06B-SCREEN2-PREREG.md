# C06b 任务筛查 v2 — 重叠私有任务视图（S/M pilot）

日期：2026-12-25 · **跑前冻结** · 成本 S/M（2 个隔离 headless 父会话，各 3 个 fork 子；24 个 DONE 占位任务）

## 目的

v1 的 6 个全公开任务被 prompt-only 用自然语言轻松平分（CEILING-DROP）。v2 增大任务量并给每个 worker **重叠但不同的可见任务子集**，强制信息交换/认领；只有 prompt-only 确实出现重复或漏项，且原子黑板臂干净，才值得做完整 C06b。

## 任务与视图

任务 `T01..T24`，每任务须由团队恰好完成一次（最终回复中一行 `DONE T##`）。

- w1 可见/可做：`T01..T16`
- w2 可见/可做：`T09..T24`
- w3 可见/可做：`T05..T20`

三人并集 = T01..T24；T01..T04 仅 w1 可见，T21..T24 仅 w2 可见。每个 worker 只从自己的可见子集里完成任务；不得做/报视图外任务。两臂拿到完全相同的可见子集，黑板臂不额外给 board_list（只给 claim_task 原子认领）。

## 两臂

- **P prompt-only**：fork 工具；子只可通过自然语言 `send_message` 与 lead/w1/w2/w3 协调；不得用文件/命令行/黑板；先声明/认领，再做自己的可见任务；最终回复每个完成的任务一行 `DONE T##`。
- **B board**：fork + `c06b-board-tool`；子对每个想做的可见任务调用 `claim_task({taskId})`；`ok:true` 才做并在最终回复 `DONE T##`；`already-claimed` 则从自己的可见子集中换一个未做任务；不得用文件/命令行/board_list 发现视图外任务。
- 父 prompt：用 `subagent_fork` 启动 w1/w2/w3（各自带自己的可见子集），反复 `wait_agent(timeout_ms:30000)` 到三人完成，最后 `SCREEN_DONE`；父不分配任务。
- 每臂只跑 1 次；基础设施错误同臂补 1 次；无最终回复/无启动记 INFRA。

## 判据

- 每臂指标：reported 总数、unique 覆盖数、duplicate 任务、missing 任务；黑板另报 claims 成功数与 claimedTasks。
- **GO-C06B**：P 有 duplicate>0 或 missing>0，且 B claims/reported 都恰好覆盖 T01..T24 各一次 → 通过任务筛查；仍需后续完整对照（本轮不宣称黑板效能）。
- **CEILING-DROP**：P 0 duplicate 且 0 missing → 任务仍无区分力，弃题；不加样本/不换 prompt。
- **INCONCLUSIVE**：B 不干净、子缺失或 infra；不得以 P 失败单独证明黑板。

## 边界

- 仍是 DONE 占位任务（无质量/正确性内容）；只是比 v1 多 18 个任务并限制每 worker 的视图；不能外推真实软件/研究协作。
- 若 P 靠大量自然语言消息仍能精确分工，说明该任务仍太易；本轮不会通过加样本或改 prompt 追失败。
