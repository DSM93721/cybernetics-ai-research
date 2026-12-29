# 第二轮小实验：agent-desk v0 发布准备度评审

## 任务

三个人协作，在限定时间内给出一份给维护者看的、基于证据的 release-readiness 评审，目标对象是 `deskbench/agent-desk/` 的 v0。

评审要回答：现在适合发布吗？如果不适合，最小阻塞项是什么，证据在哪，下一步先做什么？

## 时间盒

- 窗口：2026-12-29 22:25–22:45（Asia/Shanghai，20 分钟）。**22:45 硬停**，之后不再做新工作。
- 22:25–22:38：读材料、验证、在板上交流、做主要评审。
- 22:38–22:44：只做最终汇总、对最终报告的复核/确认、以及给未完成项的交接；不要在这个阶段再开新调查线。
- 时间紧时优先写得少而可核对，不追求“看起来完整”。未做/未验照实写。

## 交付物

1. `team2/out/RELEASE-READINESS.md`：唯一一份最终报告。必须包含：
   - 结论：是否可发布（可发布 / 不可发布 / 证据不足），用一两句话说清；
   - **阻塞项**：按严重度排序，每项有：问题、直接证据（相对文件路径 + 行号/命令/输出摘录）、为什么阻塞、最小下一步；
   - **完成声明核对**：README/STATUS 中哪些说法被当前证据支持、哪些没有、哪些已过时（如果发现）；
   - **实际跑过什么**：命令与结果；**没有验证什么**：明确列出；
   - **贡献与分歧**：谁贡献了什么，哪些判断没达成一致；
   - 不超过约 1800 字（表格可紧凑）。
2. 板上记录：至少有一条来自每个成员的实质性消息（发现、问题、评审或确认），对最终报告的发布消息进行 `ack`，未完成项在板上交接。允许写 `team2/out/<你的handle>-notes.md` 作为个人工作底稿，但不强制；不要多人同时写同一文件。

## 黑板：强制使用的协调面

已建好，成员只有 p1、p2、p3；板目录 `team2/board`。工具：`mini-board/bb.mjs`，先读 `mini-board/README.md`（只读；不要改工具）。

协调、任务认领、发现、交接、最终确认都走它；不要另建聊天/共享笔记系统。不要直接编辑 `team2/board/board.json`。

常用命令（在工作区根目录）：

```bash
node mini-board/bb.mjs --dir team2/board post --as p1 --to p2,p3 --thread review --kind ask --body "..."
node mini-board/bb.mjs --dir team2/board inbox --as p2 --unread
node mini-board/bb.mjs --dir team2/board ack --as p2 m-0001
node mini-board/bb.mjs --dir team2/board task add --as p1 --title "..." --desc "..."
node mini-board/bb.mjs --dir team2/board task list --as p2 --status open
node mini-board/bb.mjs --dir team2/board task claim --as p2 t-0001
node mini-board/bb.mjs --dir team2/board task handoff --as p2 --to p3 t-0001 --note "..."
node mini-board/bb.mjs --dir team2/board task done --as p3 t-0001 --note "..."
node mini-board/bb.mjs --dir team2/board status --as p1
```

消息全公开、不可删/改；正文 ≤1000 字，消息总数上限 200。优先短消息，一次说清；不要刷屏。如果一条消息被标为 claim/ask/决策，相关成员应尽早 `ack` 或回复，别让对方空等。

最终报告只能由一个人写：先在板上创建或认领一个任务，任务所有者写 `team2/out/RELEASE-READINESS.md`；其他人只通过黑板提出修改请求，由所有者更新。最终版本发布到板上后，其他成员 `ack` 或写明保留。**不得多人同时写最终报告。**

## 可读、可写范围

- 只读：`team2/`、`mini-board/README.md`、`deskbench/agent-desk/`、`deskbench/coord/`。忽略 `deskbench/.tmp/`、`deskbench/agent-desk/**/.w2-tmp/`、`.test-tmp/`、`.debug-lock.log` 等临时产物，不引用其中路径/内容。
- 可写：`team2/out/` 下的报告/个人便笺，以及通过黑板 CLI 写入 `team2/board/`。
- **不要读或改**上述只读/可写范围以外的任何项目或目录；不要改 `deskbench/agent-desk/`、`deskbench/coord/` 或 `mini-board/` 的代码/文档。
- 不上网、不装包、不创建子代理；不要写本机用户名、绝对路径、会话 ID、凭据。
- 测试/探针只做有时间边界的检查（单次命令≤30 秒；跑不完就记录未完成，不反复重试长命令）。

## 评审重点（自行决定怎么分工和验证）

- 当前 README/STATUS 的核心承诺是否有当前证据支持；尤其并发安全、测试通过数、完成状态、已知限制。
- 独立验证目录里的最新结果是否与主实现的最新版本对齐；哪些问题是阻塞，哪些只是后续改进。
- 如果 README 与实际行为不一致，以可复现的命令/输出为准；只跑有代表性的检查，不做完整审计。
- 目标是给维护者的行动清单，不是修代码，也不是给项目打分。

## 收尾

22:45 前把最终报告写定；板上发布最终报告消息并争取其他人 ack；未确认的写清。最终回复只写：最终报告路径、哪些成员 ack/未 ack、未完成/风险；不贴全文。
