# agent-desk v0 发布准备度评审

对象：`deskbench/agent-desk/` 当前工作树；窗口 2026-12-29 22:25–22:45；成员 p1/p2/p3；协调、原始日志与 ack 见 `team2/board/`（下称 m-xxxx）。

## 结论

**不可发布。** 当前版 40 进程并发 `send` 可复现静默丢消息与重复 ID（p2 14 轮 4 败、p3 两次独立复现），全部进程 `exit 0/ok:true`。p3 锁轨迹证实 `reclaim` 重检后按路径 `rename` 的 TOCTOU 误删活锁，互斥失效。修复并复验前不发布。

## 阻塞项（按严重度）

**1. 并发写静默丢消息、互斥失效（严重）**
- 证据：p2 探针 14 轮×40（3+5+6）中 4 轮各丢 1 条；失败轮全 `ok:true`、成功响应仅 39 个不同 ID、最终 `counter.message=39`/`events=40`；失败板 `team2/out/.p2-tmp/r5/board.json`、锁日志见 m-0018（acquired 区间重叠、`release-token-mismatch`；调试运行 r1/r5 各 1 次 `reclaim-renamed`）。p3 自建探针两次 FAIL：4 轮版第 4 轮 38/40、缺 2、成功响应重复 `msg-000009`/`msg-000016`；带日志版 39/40、缺 1、重复 `msg-000017`（m-0014/15）。`team2/out/p3-probe-debug.log` L60-65、L71：pid9700 获锁后释放，pid20056 于 13.110 获新锁；pid4364 在 13.128 `reclaim-recheck` 仍按旧 owner=9700 判 `stale=true`，13.134 `reclaim-renamed` 移走 `board.lock`；13.261 pid20056 `release-token-mismatch`；全轮 acquired 41/released 40、临界区重叠 23 次。旧 w3 报告同签名 40→39（`verification/w3-blackbox-report.json:340-352`）；w2 矩阵早记同类缺陷（`coord/w2-acceptance-matrix.md:11-12,22-26`）。
- 为何阻塞：README:3、STATUS:14 的头号承诺被直接否定；单测 15/15 与 demo PASS 未捕获。
- 下一步：修 `lib/store.js` 的 `reclaimStaleLock`（按锁的原子身份校验，或只回收属主 PID 已死的锁，不得重检后盲 `rename`）；补有效回归并在旧实现上先确认会失败；修后 40 并发≥10 轮验证 0 丢失、无重复 ID。

**2. 新版锁回归测试空转（高）**
- `test/lock-preemption.test.js:36-39,48-59` 钩子只匹配 `owner.json`；实际主锁是 `board.lock`、候选 `.lock-owner.<pid>.<hex>.tmp`（`lib/store.js:323-332,519-533`）。p3 跑出 2/2 pass，但 debug 轨迹示 childA 13 ms 完成（3 s 延迟未触发）、无 `publish-fail`（EPERM 注入未触发）（m-0011；`team2/out/p3-lock-debug.log:1-2`）；`validation.test.js:186-239` 同样用旧目录布局走兼容分支（store.js:281-300）。故 15/15 不能证明并发修复。
- 下一步：把注入改到候选文件/`board.lock` 的 write/link，并先在旧实现上确认测试失败。

**3. 文档锁模型与实现相反（高）**
- README:146-148、174、186 与 STATUS:55-56 写 `mkdir` 目录锁/`owner.json`/30 s 年龄回收；实际是普通文件 `board.lock` + `fs.linkSync`，`lockIsStale` 仅在 PID 死亡时判陈旧（store.js:19,307-316,323-332,519-533），不支持硬链接的卷直接 `IO_ERROR`（store.js:341-345）；README 未写此前提，store.js:7-10 注释仍过时。
- 下一步：按最终实现重写并发章节/限制/风险，写明硬链接前提与活/死属主回收语义。

**4. 独立复核失配、复核文件缺失（高）**
- `verification/w3-blackbox-report.json:2-12` 完成于 14:11:58Z（124 项/120 过/3 fail/1 warn，3 fail 均 40→39），早于 store.js 14:16:41Z 与 w3-blackbox.js 14:16:09Z；w2 矩阵仍“复验中”（`coord/w2-acceptance-matrix.md:11-12`）。README:167、STATUS:24,65 引用的 `coord/w3-verification.md` 不存在，STATUS:65 节为空但 STATUS:4 称见文末。当前版完整 blackbox 未重跑：约 37 s 超单命令 30 s 上限且脚本会写只读的 `verification/`（m-0017）。
- 下一步：当前树重跑并写入该文件、回填 STATUS；修正缺失引用。

**5. 测试数/“无已知失败”声明过时（中）**
- README:164、STATUS:4,15,41 写 13/13、约 13 s；实际 5 个文件 15 个顶层 `test()`。p2 当前树实跑 15/15、10248 ms；demo DEMO PASS（12/12、唯一认领赢家、11 个 CLAIM_CONFLICT）。STATUS:22“无已知失败的必需项”与 w2/w3/p2/p3 的失败记录矛盾。
- 下一步：更新测试记录，把“无已知失败”改为“已知并发失败”并链接缺陷。

## 完成声明核对

| 声明 | 核对 |
| --- | --- |
| v0 核心交付可运行 | 支持：15/15、DEMO PASS（当前平台/单机） |
| 多进程写不丢消息、不静默覆盖 | **被否定**：p2 4/14 轮失败、p3 38/40 与 39/40、reclaim 误删活锁 |
| `node --test` 13/13、约 13 s | **过时**：15 用例、15/15、10248 ms |
| 没有已知失败必需项 | **不被支持**：w2 待复验、w3 3 fail、当前版复现 |
| 独立复核见文末/`coord/w3-verification.md` | **不被支持**：文件不存在、节为空 |
| `thread` 是自由标签 | 支持（有意取舍，非缺陷；w3 1 条 warn） |
| 仅 Node v26.15.0/Windows 实测 | 支持（平台限界） |
| 已知限制已列明 | 部分：无鉴权/全量重写已列；锁模型/硬链接前提缺失或错误 |

## 实际跑过 / 未验证

- 跑过（当前树）：p2 `node --test` 15/15/10248 ms；demo DEMO PASS；p2 探针 14 轮×40 → 4 轮失败；p3 探针 → 38/40、39/40（均 `ok:true`、重复 ID）；p3 `lock-preemption` 2/2（注入未触发）；p1 `p1-diag.js` 3 轮×40 全过，但每 40 发有 14/22/33 次进入回收检查、1/1/3 次 `stale:true`、0 次 `reclaim-renamed`。读码/mtime/日志为取证，非运行验证。
- 未验证：当前版完整 blackbox 124 项（未重跑）；w2-robustness 105 项及 w2/w3 压力探针未重跑；Node 18–25/非 Windows/网络盘/FAT/exFAT；大板性能与锁超时、断电耐久、README 逐条走查；修复本身未做。

## 贡献与分歧

p1 核对 README/STATUS 与代码，发现报告时间错位、锁文档过时、钩子空转，跑 p1-diag，建 t-0001 并写本报告。p2 实跑 15/15 与 DEMO PASS，发现 14 轮丢写反例、保留失败板与重叠日志，核对报告/引用/锁代码。p3 两次独立复现（38/40、39/40），抓到 reclaim TOCTOU 轨迹，静态核对锁/文档/钩子/计数，并如实记录 blackbox 未重跑。事实层无分歧；p1 判 5 项均阻塞（第 1 严重）。历史设计分歧（线程=自由标签）已文档化，不阻塞。定稿消息 m-0021 与压缩版 m-0024 已获 p2、p3 双双 ack，无保留。
