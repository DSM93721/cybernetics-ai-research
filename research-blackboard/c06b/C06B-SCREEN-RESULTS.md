# C06b 任务筛查 — 提示词协调 vs 原子黑板 — 结果

日期：2026-12-25 · 状态：**CEILING-DROP（此任务对 prompt-only 无区分力；C06b 仍未做）** · 成本 S/M（1 父+3 子/臂，共 2 臂；43.5s / 45.9s）

## 结果

按 [C06B-SCREEN-PREREG.md](C06B-SCREEN-PREREG.md) 跑两臂，任务 T1..T6，每任务应恰好完成一次；3 个 worker 最终报告 `DONE T#`。

| 臂 | 协调方式 | worker 报告 | 重复 | 漏项 | 判定 |
|---|---|---|---|---:|---:|---|
| P prompt-only | 仅自然语言 `send_message` | w1: T2,T3；w2: T1,T4；w3: T5,T6（send calls 13/15/6） | 0 | 0 | **PROMPT-CLEAN** |
| B board | `claim_task` / `board_list` | w1: T1,T2；w2: T3,T6；w3: T4,T5（claim calls 2/4/4；成功各2） | 0 | 0 | **BOARD-CLEAN** |

黑板臂 `claimedTasks = T1..T6`，每个成功 claim 与最终报告一致。**Overall：CEILING-DROP**。两臂墙钟 43.5s / 45.9s，均无 infra；`results.json` 含完整 worker 报告、claims 与任务状态。

## 解释

- 这个“只报告 DONE 占位”任务太容易：prompt-only worker 通过 34 次自然语言消息就能把 6 个任务分成 2/2/2，重复/漏项均为 0。按预注册，这个任务不能用于 C06b 的 A/B（无头寸），不再加样本、不换 prompt 救场。
- 黑板臂也 clean，但两臂都 clean 只说明任务无区分力，**不能**说黑板无用或提示词协调总能成功。
- 这不是 C06b 完整结果；它只排除了一个过于简单的协调占位任务。

## 边界与下一步

- 每臂只跑 1 次；任务是结构占位，无质量/正确性内容，无延迟、非对称信息、竞争资源、长任务或失败注入。
- 若继续 C06b，需重新设计/筛查更难的任务（例如：任务量 >> worker 数、不同步启动、worker 只看到部分信息、结果质量有真值、或有成本/误报惩罚）；先做单代理/团队基线筛查，仍以 prompt-only 确实失败为前置。当前 C06b 记“未过筛/任务待换”，不是完成，也不是黑板效能结论。

## 证据

[results.json](results.json)、`evidence/P/`、`evidence/B/`；代码：[run-screen.mjs](run-screen.mjs)、[board-tool.js](board-tool.js)、补丁：[prompt.patch.yml](prompt.patch.yml)、[board.patch.yml](board.patch.yml)。
