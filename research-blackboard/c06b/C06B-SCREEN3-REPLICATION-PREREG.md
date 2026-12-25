# C06b v3 无消息下界 — 复现预注册（再跑 2 次，总 n=3）

日期：2026-12-25 · **跑前冻结** · 成本 S/M（2 个新 replicate × 2 臂；每臂 1 父 + 3 fork 子）

## 目的

v3 首轮（R1）中，禁用消息的 prompt-only 臂出现 8 个重复 + 8 个漏项，原子黑板臂 0/0；见 [C06B-SCREEN3-RESULTS.md](C06B-SCREEN3-RESULTS.md)。本轮不改任务、视图、prompt、臂或工具，只再跑 **2 个独立 replicate（R2、R3）**，凑总 n=3，检验这个「无消息下界」是否可重复。

## 固定设置

- 任务 T01..T24；w1 T01..T16、w2 T09..T24、w3 T05..T20；任 24 任务全队恰好一次。
- **P**：prompt-only，禁用 send_message、文件、shell、黑板；只按初始 prompt 报告 `DONE T##`。
- **B**：仅 `claim_task`（无消息/文件/board_list）；成功才报告 `DONE T##`。
- 每臂 1 父 + 3 子；父只 `subagent_fork` 与 `wait_agent`，最后 `SCREEN_DONE`；超时 240s。
- 每个 replicate 隔离 HOME/WORK/BOARD/EVID；R1 原始证据保留，不覆盖。
- 每 replicate 两臂各 1 次；`INFRA` 可同臂补 1 次，其他结果不补、不改 prompt/seed。

## 判据

- R2/R3 的 P 均 `PROMPT-FAIL`（duplicate>0 或 omission>0），且 B 均 `BOARD-CLEAN` → 三轮合并为 **REPLICATED-LOWERBOUND**（仅无消息下界可重复；不外推自然语言团队/黑板一般效能）。
- 任一新 replicate P 为 `PROMPT-CLEAN` → **NOT-REPLICATED**（天花板/不稳定信号；不继续加样本追失败）。
- 任一 B 为 `BOARD-FAIL` 或 INFRA（补跑后仍失败）→ **INCONCLUSIVE**；不单凭 P 失败写成黑板有效。
- 报告每轮 P/B 的 reported、duplicate、omission、claim、elapsed；n=3 只作小样本复现，不作确认性因果结论。

## 边界

- 仍是 DONE 占位、无质量/成本/异步惩罚；P 的无消息是刻意下界。v1/v2 显示自然语言消息在 6/24 任务也能 clean，因此本轮不解决完整 C06b，只解决“v3 下界结果是否复现”。
