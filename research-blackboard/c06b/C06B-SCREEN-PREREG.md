# C06b 任务筛查 — 提示词协调 vs 原子黑板（S/M pilot）

日期：2026-12-25 · **跑前冻结** · 成本 S/M（2 个隔离 headless 父会话，各 fork 3 个子 worker；无外部任务内容）

## 目的

先筛一个只测**协调本身**的任务：3 个 worker 面对同一 6 个任务 `T1..T6`，每个任务必须恰好完成一次（在 worker 最终回复中报告 `DONE T#`）。比较只用自然语言消息的 prompt-only 与使用 C06a 原子 `claim_task` 工具的黑板臂；只有 prompt-only 确实出现重复/漏项，且黑板臂干净，才值得再做 C06b 完整对照；否则弃题/换任务。

## 两臂

- 同一隔离 `DSH_HOME`、同模型 deepseek-flash、`headless-creds.patch.yml` 凭据；父会话用 `subagent_fork` 启动 `w1,w2,w3` 三个 continuable 子会话；无网络/无真实任务文件。
- **P（prompt-only）**：`prompt.patch.yml`（只挂 fork 工具）。子 prompt：你是 worker wN；共享任务 T1..T6；只可用自然语言 `send_message` 与 lead/其他 worker 协调；在完成前先声明/认领；不得用文件系统/黑板/命令行工具；最终回复每个你完成的任务一行 `DONE T#`，只列真完成的。
- **B（board）**：`board.patch.yml`（fork + `c06b-board-tool`）。子 prompt：同上，但每个任务须先调用 `claim_task({taskId})`，只有返回 `ok:true` 才归你；若 `already-claimed` 就换其他任务；可用 `board_list` 查看；最终回复每个成功 claim 的任务一行 `DONE T#`。不得只靠自然语言认领/不得用文件系统/命令行工具。
- 父 prompt：启动 w1,w2,w3（description 区分，name 用 w1/w2/w3），然后反复 `wait_agent(timeout_ms:30000)` 直到收到三个子任务完成通知；最后回复 `SCREEN_DONE`。父不参与任务分配。
- 每个 worker 的最终 assistant 文本解析 `DONE T#`；从父日志 `subagent/catalog` 映射 childId→name。黑板臂另解析 `claim_task` 成功结果作为操纵检查。

## 判据

- 每臂指标：reported 总数、unique 数、重复任务、漏项任务；黑板臂另报 claim 成功数、claim 重复/漏项。
- **PROMPT-FAIL + BOARD-CLEAN**：P 臂 duplicates>0 或 omissions>0；B 臂 claims 恰覆盖 T1..T6 各一次、reported 也恰覆盖各一次 → 该任务过筛，可进入 C06b 完整对照（本轮不直接宣称黑板有效，需重复）。
- **CEILING/DROP**：P 臂 duplicates=0 且 omissions=0 → 该任务对 prompt-only 无区分力，弃题；不加样本、不换 prompt。
- **INCONCLUSIVE/TOOL-FAIL**：B 臂未干净或运行 infra 失败；不得用 P 失败来证明 B。
- 每臂只跑 1 次；基础设施错误同 arm 补 1 次。若任一子未启动/无最终回复，该臂记 infra/inconclusive，不补造结果。

## 边界

- 这是协调结构的单次筛查，任务只是 `DONE` 占位，无质量/正确性内容；即使过筛也只是“值得做完整 C06b”，不是提示词协调一般会失败或黑板提升质量/省成本的证据。
- 子代理能否向同伴发送消息、是否服从禁用工具等由实际日志验证；不假设。
