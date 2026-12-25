# C06b 黑板进入控制插件 — tool-blackboard 行预注册

日期：2026-12-25 · **E2E 前冻结** · 成本 S/M（本地单测 + 1 个隔离 headless 父会话/3 子）

## 目的

把已测试的 C06a 文件黑板做成 `dsh-superop` 的默认关闭实验行 `tool-blackboard`，提供 `claim_task` / `board_list` / `board_note_read` / `board_note_write`（CAS）/ `complete_task`，用于长任务外部状态和团队协调原型。**不承诺思考质量或团队效能提升**。

## 实现验收（单测）

- 默认 `enabled:false`：不注册任何工具。
- `enabled:true` + 配置目录/tasks：注册 5 个工具；任务 claim 唯一；note CAS 拒绝旧 revision；只有 claimant 能 complete；重复 complete/claim 被拒；所有任务状态可为 open/claimed/completed。
- 继承 C06a 并发测试（8 进程抢 1、8 抢 12、6×20 CAS、6×30 成本）。
- `complete_task` 新增测试：非 owner 失败、owner 成功、重复完成失败、完成后不可再 claim。

## 小规模 E2E（1 次）

- 隔离 headless：1 父 + 3 fork 子 `workera/workerb/workerc`；任务 `T01..T12`；共享板目录由 `C06B_BOARD_DIR` 指定；`tool-blackboard` row `enabled:true`。
- 子 prompt：用 `claim_task` 领取 open 任务，`ok:true` 后调用 `complete_task`，重复直到没有可领任务；最终报 `DONE T##`；不用自然语言/文件/shell 作为认领替代。
- 父：启动三人、`wait_agent` 至全部完成、回复 `BLACKBOARD_ROW_DONE`。
- **判据**：exit 0、无超时、三子均有日志与最终回复；板端 12 个任务全部 `completed`、0 open、0 claimed；恰 12 个 `.done`；至少 3 个成功 claim（避免单 worker 全包的空洞运行）。
- 失败则记录原因，不补跑；不写质量/效能结论。

## 边界

- `tool-blackboard` 是本地共享文件原型，默认关闭；不是 OS/安全边界；无租约/崩溃回收；claim/complete 共享目录必须由用户控制。C06b v1/v2/v4 显示自然语言消息在简单任务也能 clean，v4 质量 48/48 双方；本行只是在执行层提供可审计的 claim/notes/complete 流程。
