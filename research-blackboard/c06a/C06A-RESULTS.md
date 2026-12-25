# C06a — 最小黑板/认领介质原型（并发写保护）结果

日期：2026-12-25 · 状态：**DONE-PROTOTYPE（本地多进程验收通过；非预注册行为实验）** · 成本 M，纯本地 Node，无 LLM

## 做了什么

实现 [blackboard.mjs](blackboard.mjs)：

- **原子认领**：每任务一个 lock 文件，`writeFileSync(..., {flag:'wx'})` 独占创建；EEXIST 返回 `already-claimed` + 当前 claim。任务 id 用 sha256 映成文件名，防路径注入。
- **版本笔记 + CAS**：`compareAndSwapNote(key, expectedRevision, newValue, agent)` 在 per-key lock 内读当前 revision；相等才写 revision+1，不等返回 `conflict` + 当前值；写入 temp + rename。
- **成本账本**：`recordCost({agent,taskId,tokens,ms})` 在 costs lock 内 append JSONL；`readCosts`/`summarize` 可核对条数、token/ms 总和。
- **多进程 CLI**：[worker.mjs](worker.mjs) 用 `BB_START_AT` 同步起跑，分别做单任务争抢、全任务认领、CAS 自增、成本追加；[blackboard.test.mjs](blackboard.test.mjs) 是验收。

这是原型工程验收（criteria 写成测试），不是 C06b 的预注册行为对照；C06a 原本就是 TODO 原型。

## 验收结果

`node --test research-blackboard/c06a/blackboard.test.mjs` → **5/5 通过**；连续重复 3 次均 5/5（15/15，记录在 [evidence/test-repeats.txt](evidence/test-repeats.txt)）。

| 测试 | 并发配置 | 结果断言 |
|---|---|---|
| 单任务原子认领 | 8 进程同时抢 1 个任务 | 恰 1 个 `ok:true`，7 个 `already-claimed`；cost 1 条=100 tokens |
| 全任务认领 | 8 进程争抢 12 个任务 | 12 个任务全部 claimed、0 open、无重复（12 distinct id）；cost 12 条=1200 tokens |
| CAS 无丢更新 | 6 进程 × 20 次自增同一 key | 最终 `value=120` 且 `revision=120`；每次失败 CAS 重试，无 lost update |
| 成本账本并发追加 | 6 进程 × 30 条 | 180 条、6 个 agent、合计 360 tokens / 180 ms，JSONL 全部可解析 |
| 单元 | claim/CAS/成本 | 二次 claim 拒绝；stale expected revision 返回 conflict 且原值不变；正确 revision 提交 rev2；成本合计正确 |

## 实测踩到的 Windows 并发坑（保留）

- 首次 CAS 并发测试 6×20：出现 `EPERM rename ...tmp -> ...json`（锁外读者/文件共享导致 rename 暂时失败）。修：写入仍由 per-key lock 串行，Windows 瞬态 EPERM/EACCES/EBUSY 的 rename 重试（最多 50 次、3–12ms 抖动），CAS 语义不变。
- 重跑后出现 `EPERM open ...lock`（并发创建/删除锁文件时，`wx` 未必返回 EEXIST）。修：锁获取把 EPERM/EACCES/EBUSY 当作 contention 重试，只有其他错误直接抛出。
- 修复后连续 3 次全套 5/5。说明：**“文件锁”在 Windows 上不能只抓 EEXIST；瞬态 sharing violation 必须重试**；这是原型边界，不叫分布式一致性。

## 边界

- 本地单机文件系统原型；没有租约/心跳/过期回收：持有者崩溃可能留下 `.lock` 或 `.claim`，当前只能等锁超时/人工清理；不支持任务释放、抢占、优先级、公平性。
- 锁外读者可能读到旧 revision，这是设计（CAS 会冲突重试）；笔记内容用 temp+rename，读者不会读到半写 JSON（rename 重试后）。
- 未与真实 agent 协调任务对接，也未测网络盘/NFS/多机；C06b（提示词-only vs 外置介质同任务、重复工作/漏项/冲突/墙钟/全树 token）仍未跑，且需要先筛出提示词协调确实失败的困难任务。
- 不声称黑板提高团队质量或省 token；这里只证明介质层原子认领、CAS、成本账本在本地并发下的行为。
