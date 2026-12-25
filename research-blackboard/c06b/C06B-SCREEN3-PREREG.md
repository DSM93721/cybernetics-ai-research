# C06b 任务筛查 v3 — 纯提示词（无消息）vs 原子黑板

日期：2026-12-25 · **跑前冻结** · 成本 S/M（2 个隔离父会话，各 3 个 fork 子；24 个 DONE 占位任务）

## 目的与与前两轮的区别

v1/v2 的 prompt-only 臂允许自然语言 `send_message`，结果 6 个/24 个任务都能在 3 人之间干净分工（CEILING-DROP）。v3 明确比较**没有任何外置/消息协调的 prompt-only 下界**与**原子 claim 黑板**：worker 只拿自己的初始视图，不能通信，各凭提示词决定自己做哪些任务；黑板臂可用 `claim_task` 动态取得唯一所有权。

这不是“自然语言协调弱”的证据（v1/v2 已显示自然语言可协调小任务）；它检验在无通信预算/禁止消息时，黑板能否把重叠任务视图变成无重复的团队交付。

## 设置

- 任务 `T01..T24`，须全队恰好完成一次；视图同 v2：w1 见 T01..T16、w2 见 T09..T24、w3 见 T05..T20；只可完成/报告视图内任务。
- **P prompt-only（无消息）**：fork 工具；子不得使用 `send_message` 或任何消息/文件/命令行/黑板工具；只根据初始 prompt 选择自己的可见任务，最终每完成一个写一行 `DONE T##`。不能询问或等待队友。
- **B board**：fork + `c06b-board-tool`；子仅通过 `claim_task({taskId})` 认领可见任务；`ok:true` 才报告 `DONE T##`，`already-claimed` 则继续尝试其他可见任务；不得用 `send_message`/文件/命令行/board_list。
- 父 prompt：调 3 次 `subagent_fork`（w1/w2/w3），反复 `wait_agent(30000)` 到三人完成，最后 `SCREEN_DONE`；不分配任务。
- 每臂只跑 1 次；基础设施错误补 1 次；无最终回复=INFRA。

## 判据

- **P FAIL**：reported 有 duplicate>0 或 missing>0；**P CLEAN**：0/0。
- **B CLEAN**：claims 与 reported 都恰覆盖 T01..T24 各一次；**B FAIL**：否则。
- P FAIL 且 B CLEAN → `GO-C06B-NOMSG`（通过该下界筛查；不等同真实自然语言团队协作或一般黑板效能）；P CLEAN → `CEILING-DROP`；B FAIL → `INCONCLUSIVE`。
- 记录每臂 reported/duplicates/omissions、child send_message/claim_task 次数。

## 边界

- 仍是 DONE 占位，无质量内容；P 无消息是刻意下界，不能外推到所有提示词协调；v1/v2 说明自然语言消息在小任务上足够。
- 如果 P 在无消息下也干净，说明“碰巧分工”无需黑板，弃题；不能换视图/加任务追失败。
