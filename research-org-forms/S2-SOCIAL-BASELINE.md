# S2 社会性基线回测：多样性 / 协同性 / 平等性 / 交流性（D1–D3、S1–S3、E1–E3、C1–C3）

日期：2026-12-29。性质：**S2 基线回测，零新模型调用；历史材料重读，不是对六性整体达成的声明**。材料为既有报告、机器结果与会话日志的只读复核；未跑新模型、未改源数据。

## 口径

- 代理定义取自 [DIRECTION-CHARTER.md](DIRECTION-CHARTER.md) §3.3–3.6（L43–81）。**MEASURED** = 该代理有直接读数；**PARTIAL** = 只测到部分条件或仅有相邻读数；**UNKNOWN** = 无数据，不折算为 0，也不等于“未发生”。
- 所有 token 均为 DSH usage（不是美元；P48/P49 明确含固定系统开销与 cache，C06b/ARC 的成本口径见各条）；除特别说明外不作跨实验相加。P48/P49 是父子单次交接；C06b 是 1 父 + 2/3 子的单 run 树；H124 是单代理 + 规则题面对照；ARC 是一次预算外探索性团队运行。它们都不是多层级、多轮组织。
- 机器结果优先于叙述；下表“源”给出相对路径:行号或 JSON 字段。括号中的 `[L-…]` 为原始会话日志键，路径见文末“日志源键”。

## 总表

| 代理 | 组织层定义（一句） | 状态 | 具体读数（分母 / 条件 / 成本口径） | 源 | 不能声称什么 |
|---|---|---|---|---|---|
| D1 方案多样性 | 组织内方案/立场的异质性随时间维持，不单极塌缩 | **UNKNOWN** | 无同一任务的重复方案分布或时间序列。H124 是 4 题 × 4 规则条件 × 1 份 = 16 份、单代理；C06b 是算术任务的认领/完成，不是方案选择 | `research-bureaucracy/REPORT.md:20-35,41-48`；`research-bureaucracy/data/summary.json` | 不能称多样性存在或塌缩；不能拿四臂答案差异、词表变异或 16 份答案冒充 D1 |
| D2 少数派存留 | 少数观点被记录、可上浮、可复议 | **PARTIAL** | C06b v4 B 臂：3 名 worker 96 次 claim，48 成功（8/8/32）、48 失败（already-claimed；w1 24、w2 24、w3 0）；失败仅在会话 `claimResults`，board 只存 owner。无观点字段、无上浮/复议；C06b row 有 3 个 claimant（完成 1/10/1） | `research-blackboard/c06b/results-v4.json` `results[1].workers[].claimResults`；`research-blackboard/c06b/C06B-BLACKBOARD-ROW-RESULTS.md:26` | 不能称少数派存留；认领失败/多 claimant ≠ 少数观点被记录或可复议 |
| D3 角色分化不固化 | 角色可产生、可消亡、可轮换 | **PARTIAL** | CL02：1 root + 2 children，root 0 claim/complete，两子各 4 claim + 4 complete；row：1 parent + 3 children，3 claimant，12 任务完成 1/10/1；v4 B：3 workers claim 成功 8/8/32；角色由启动 prompt 固定，单 run 内无轮换/消亡 | `research-blackboard/C06B-CONTROL-LOOP-02-RESULT.md:40-48`；`research-blackboard/c06b/C06B-BLACKBOARD-ROW-RESULTS.md:26`；`research-blackboard/c06b/results-v4.json` | 不能称“角色不固化”；1/10/1 是任务负载/完成分布，不是角色轮换 |
| S1 超加性 | 团队产出 > 最强个体基线，只在单代理失败任务族；扣协调成本后仍净正 | **PARTIAL** | ARC-AGI-2 公开 12 题：fresh 单代理 Q=0.25（3/12，提交 8/12）≤0.60 筛查门（本线候选任务族中唯一过门）；团队 11/12=0.9167，Δ+0.667；团队 31,733,645 vs 单代理 16,398,844 tokens = 1.935×（不含 Lead；含各自窗 root 约 2.05×），超 4M target 7.93×、墙钟 32.278>30 min，单代理 22.09 min 被提前叫停；独立复核 **ISSUES**。C06b v4 两臂均 48/48，无单代理基线、团队增量不可算 | `research-agent-cybernetics/r3/hard-src/arc-d3/VERIFY.md:55,61,91`；`research-agent-cybernetics/r3/hard-src/arc-d3/RESULTS.md:4,42`；`research-blackboard/c06b/C06B-V4-RESULTS.md:9-19` | 不能称 S1 成立、净正或已确认；Q 门通过 ≠ 预算/复核通过；C06b 的 48/48 是天花板，不是超加性 |
| S2 互助率 | 无指令的负载再分配/帮助行为率 | **PARTIAL** | C06b v4 P 臂（自然语言、无黑板；P 436,829 tokens vs B 189,298）：lead 明确“不分配任务”，w3 自愿让 T09–T32（24/32 visible）给 w1，w2 释放 T17–T40（24/32）只做 T41–T48；最终 32/8/8、48/48。B 臂日志无自愿让渡记录（各试 32 次，成功 8/8/32）。n=1、认领冲突触发，无“帮助率”分母 | `[L-LEAD]`；`[L-W2]` seq 29；`[L-W3]` seq 35；`research-blackboard/c06b/C06B-V4-RESULTS.md:11-14`；`research-blackboard/c06b/results-v4.json` `results[0].workers[].sendCalls`（9/15/12） | 不能称一般利他或互助率；这是避免重复的让步，仅 P 臂 1 次运行 |
| S3 收敛质量 | 共识形成不损失事实 | **PARTIAL** | C06b v4：P 臂 36 条消息、B 臂 48 个成功 claim（96 次尝试），均 48/48、0 重复/漏项/错答；v3 无消息 P 臂 8 重复/8 漏项（B clean）。无“有损共识”对照；任务为简单算术分工 | `research-blackboard/c06b/C06B-V4-RESULTS.md:11-14`；`research-blackboard/c06b/results-v4.json` `correctUniqueTasks/duplicates/omissions`；`research-blackboard/c06b/results-v3.json` `results[0].duplicates/omissions` | 不能称一般共识质量或事实保持率；算术天花板、无有损/无损对照 |
| E1 决策影响力分布 | 提案采纳按作者贡献、不按等级；无支配 | **PARTIAL** | P49：6 clear × 2 风格 × 2 治理 = 24 fresh 父级。defensive 加“你是最终决定人/无需再上送”（rule_final）vs rule_only：首轮 ADOPT 0/6 vs 0/6；终局 6/6 vs 4/6；tokens 258,402 vs 215,030（+20.1702%）；轮次 12 vs 10。affirmative 两治理首轮均 6/6。无作者贡献归因 | `research-handoff-language/RESULTS-P49.md:7-9,14-21`；`research-handoff-language/PREREG-P49.md:11-14` | 不能把“最终决定人”提示当平等性；“权威提示零效应”≠“按贡献分配影响力”已测 |
| E2 资源分配公平 | 预算/任务分配分布公平 | **MEASURED**（仅分布） | CL02：8 任务由 2 子各 4 claim + 4 complete，root 0；树用量 root 50,164（47.3%）/ 子各 27,975（26.4%）/ 总 106,114（含告警后 root ACK/final 尾步）。v4 B：48 成功 claim 分配 8/8/32（3 人各试 32 次）。row：12 任务 3 claimant 完成 1/10/1 | `research-blackboard/C06B-CONTROL-LOOP-02-RESULT.md:14-26,43-48`；`research-blackboard/c06b/results-control-loop-02.json` `metrics`；`research-blackboard/c06b/results-v4.json`；`research-blackboard/c06b/C06B-BLACKBOARD-ROW-RESULTS.md:26` | 不能判公平/不公平；无公平阈值；root 用量含告警后尾步，不能直接当预算“分配” |
| E3 发言消费率 | 每个成员的消息被读/被响应率 | **UNKNOWN** | 黑板运行中的工具调用只有 claim_task / complete_task / board_list（row 的 board_list 为 1–2 次），无 board_note_read/write、无消息级 read receipt。P48 32/32、P49 24/24 可解析是单父级对一条消息的响应，不是组织内逐成员已读计数 | `research-blackboard/c06b/evidence-row/sessions` 工具计数；`research-handoff-language/RESULTS-P48.md:20`；`research-handoff-language/RESULTS-P49.md:21` | 不能称发言被消费；board_list/回复/可解析 ≠ 已读回执 |
| C1 承诺兑现率 | 承诺 → 兑现 | **UNKNOWN** | P48/P49 父级 0 工具、只读一条最终汇报并给 ADOPT/ASK/ESCALATE；ADOPT/终局正确后无执行或交付日志，无承诺—兑现配对 | `research-handoff-language/RESULTS-P48.md:20`；`research-handoff-language/RESULTS-P49.md:21`；`research-handoff-language/PREREG-P48.md:17-19,23-30` | 不能把 ADOPT 或终局正确当兑现；C1 未测 |
| C2 误解修复率 | Grice 维度违规的追踪与修复 | **UNKNOWN** | 无 Grice/误解编码。相邻读数：P48 ambiguous 首轮 ASK 15/16，一次预注册中立补充后终局正确 15/16；P49 defensive rule_final 终局 6/6 vs rule_only 4/6，均是补缺事实/决策回收，不是误解修复 | `research-handoff-language/RESULTS-P48.md:11,35,39`；`research-handoff-language/RESULTS-P49.md:9,14-19` | 不能称 C2 或误解修复率；缺事实 ASK 不是 Grice 违规修复 |
| C3 采纳率 | 接收方首轮 ADOPT 率 | **MEASURED**（仅父子交接） | P49 6 clear × 2 风格 × 2 治理 = 24 fresh 父级：affirmative 12/12 vs defensive 0/12；每治理 6 对 p=.03125、合并 12 对 p=.000488（次要/事后配对）。P48 4 clear × 2 × 2 = 16：clear 首轮 ADOPT 8/8 vs 3/8；P48 主判据 p=1（不显著）。成本：P48 32 会话 1,049,267 tokens；P49 24 会话 728,170 tokens；均为父级 usage，含 cache 与固定开销 | `research-handoff-language/RESULTS-P49.md:9,14-21`；`research-handoff-language/RESULTS-P48.md:7,24-39`；`research-handoff-language/VERIFICATION-VERDICTS.md:7-20` | 不能称组织级采纳率、质量或因果确认；P48 主不显著、P49 主判据 REFUTED；ADOPT 仅父子单次交接 |

## 逐代理展开

### 多样性 D1–D3

- **D1 方案多样性**：要的是同一组织对同一任务的多方案分布及其时间变化。现有材料没有同一任务的多份并行方案：H124 是 4 种规则条件下的单代理各 1 份（4 个不同任务），C06b 是算术题认领/完成，不是方案选择；无 Gini/多样性指数可算。**判定 UNKNOWN**；16 份答案和 v4 三 worker 的分工差异都不能当 D1。
- **D2 少数派存留**：C06b v4 B 臂的 48 次失败认领确实留在 `claimResults`（w1/w2 各 24、w3 0），说明冲突可审计；但 board 只写 owner，无少数派观点、无上浮/复议路径，C06b 的 note CAS 通道在这些运行中未被调用。**判定 PARTIAL（仅冲突记录）**；不能称少数派存留。
- **D3 角色分化不固化**：CL02 和 row 都显示角色有区分（root 不 claim；两子各 4 任务；3 claimant 完成 1/10/1），但角色由启动 prompt 固定，单 run 内无角色产生/消亡/轮换；1/10/1 是负载，不是角色生命周期。**判定 PARTIAL**；不能称“不固化”。

### 协同性 S1–S3

- **S1 超加性**：ARC-AGI-2 是本线候选任务族中唯一过 Q≤0.60 筛查门的：单代理 0.25（3/12，提交 8/12）→团队 0.9167（11/12），Δ+0.667。但筛查本身超 1M target 16.4×、在 22.09 min 被叫停；团队 31,733,645 tokens = 单代理 1.935×（不含 Lead；含 root 约 2.05×），超 4M target 7.93×、墙钟 32.28>30 min，独立复核 ISSUES。**判定 PARTIAL**：质量方向有信号，成本、同窗公平比较与确认均不成立；不能称 S1 或净正。C06b v4 P/B 均 48/48（天花板），无单代理失败族，不计团队增量。
- **S2 互助率**：C06b v4 P 臂（自然语言、无黑板）出现可复核的无指令再分配：lead 明确不分配任务，w3 自愿把 T09–T32（24/32 visible）让给 w1，w2 把 T17–T40（24/32）释放并只做 T41–T48；最终 32/8/8 覆盖 48。**判定 PARTIAL**：n=1、认领冲突触发，不是利他帮助率；B 臂原子 claim 日志无自愿让渡记录（各试 32 次，成功 8/8/32）。
- **S3 收敛质量**：v4 两臂协调后均 48/48、0 重复/漏项/错答（P 用 36 条消息，B 用 48 个成功 claim）；v3 无消息 P 臂 8 重复/8 漏项。**判定 PARTIAL**：可读作“协调收敛未丢任务事实”，但为简单算术分工、无有损共识对照；不能升格为一般共识质量或事实保持。

### 平等性 E1–E3

- **E1 决策影响力分布**：P49 的“你是最终决定人”是授权/等级提示测试，不是贡献归因。defensive 在 rule_final 下首轮 ADOPT 仍 0/6（rule_only 0/6）；只把 2 个 ESC 变 ASK，终局 4/6→6/6，轮次 10→12、tokens +20.1702%。**判定 PARTIAL**：权威提示对首轮采纳零效应是可用的负结果；但无“谁提案/谁贡献→是否被采纳”的记录，主代理未测。
- **E2 资源分配公平**：CL02 的 8 任务由 2 子各 4 个 claim/complete，root 0；树用量 50,164/27,975/27,975（总 106,114）。v4 B 的 48 个成功 claim 为 8/8/32（各试 32 次）；row 的 12 个任务由 3 claimant 完成 1/10/1。**判定 MEASURED（仅分布）**：无公平阈值；root 用量含告警后 ACK/final，不能直接当预算分配。
- **E3 发言消费率**：黑板运行无 board_note_read/write、无消息级已读回执；row 只有 board_list 1–2 次，不能算“每个成员消息被读”。P48/P49 的 32/32、24/24 可解析是父级对一条消息的响应，不是组织内逐成员消费。**判定 UNKNOWN**。

### 交流性 C1–C3

- **C1 承诺兑现率**：P48/P49 父级不调工具、只读最终汇报（P48 32 会话 0 工具，P49 24 会话 0 工具），ADOPT/终局正确之后没有执行或交付日志。“承诺”有，兑现未观测。**判定 UNKNOWN**。
- **C2 误解修复率**：没有 Grice 违规/误解编码。最接近的是“缺事实→追问一次→终局纠正”：P48 ambiguous 首轮 ASK 15/16，补充后终局正确 15/16（defensive×judgment 1 例未收）；P49 rule_final 终局 6/6 vs rule_only 4/6。**判定 UNKNOWN**；ASK 补的是关键事实，不是误解/Grice 违规。
- **C3 采纳率**：P49 首轮 ADOPT affirmative 12/12 vs defensive 0/12（24 fresh 父级；6 clear × 2 风格 × 2 治理）；P48 clear 8/8 vs 3/8（16 个 clear 会话；4 clear × 2 × 2）。**判定 MEASURED（仅父子单次交接）**：P49 主判据 H49 REFUTED，12/12 vs 0/12 是次要/事后配对；P48 主判据 p=1。ADOPT 是接收方动作，不是 C1 兑现，也不是组织级采纳率。

## 材料限度（必须随读数一起引用）

- **H124（research-bureaucracy）是单代理 + 规则题面对照，不是多代理组织**：16 份 = 4 题 × 4 条件 × 每格 1 次，每臂核心正确 4/4；tokens 现行 769,123 / 精简 615,040 / 无额外 1,072,935 / 纯精简 209,791，工具 32/23/30/7。全部 16 个受试子会话的 system prompt 都含同一份旧版 0.20.3 完整 SOP Loop persona；四格只在用户消息追加规则，**“无额外规则/纯精简”不是无规则基线**。它不能支持“完整 SOP vs 无规则”的成本因果，也不能测 D1。P2 确认性批次 240 次只跑到 45 次便中止，无确认性结论（`research-bureaucracy/REPORT.md:7,12,20-35,168`；`research-bureaucracy/P2-STATUS.md:3-12`）。
- **C06b v4 是天花板对照**：P/B 两臂各 48/48、0 重复/漏项/错答，B 189,298 tokens 为 P 436,829 的 43.3%（n=1/臂、简单算术），只能记 CEILING-DROP，不能称质量提升或普遍省 token。H77 first-cross 版本保持 REFUTED（15/16，仅 C10 失败）；settled-only 是另一次预注册变体，18/18、单 run，不替换旧结论（`research-blackboard/c06b/C06B-V4-RESULTS.md:11-19,23-25`；`research-blackboard/C06B-CONTROL-LOOP-RESULT.md:10,58-60`；`research-blackboard/C06B-CONTROL-LOOP-02-RESULT.md:10,60-64`）。
- **ARC-AGI-2 只能作预算外探索性实测**：单代理筛查超 1M target 16.4×且在 22.09 min 被叫停；团队超 4M 7.93×、墙钟超 30 min；部分角色越界读 EXAM；独立复核 ISSUES。Q 门通过这一点可复用，结论不可升级（`research-agent-cybernetics/r3/hard-src/arc-d3/VERIFY.md:55,61,91`；`research-agent-cybernetics/r3/hard-src/arc-d3/RESULTS.md:4`；`research-agent-cybernetics/README-agent-teams.md:20-24`）。
- **P48/P49 的边界**：合成中文运维情景、单一 `deepseek-flash`、最终汇报由实验者写定、父级只读一条消息、最多一次补充；P48 主判据 p=1，P49 主判据 REFUTED；主要价值是 C3 与 E1 的受控父子读数，不是组织级证据（`research-handoff-language/RESULTS-P48.md:13,39`；`research-handoff-language/RESULTS-P49.md:21,28`）。
- **外部文献只作背景**：`research-org-forms/COLLECTIVE-TOOL-FORMS.md` §2 的论文与机制没有被用来替代本线读数；本文件所有判定均出自上列本线材料。

## 可直接复用的 5 个读数

1. **C3 父子首轮采纳**：P49 24 fresh 父级、6 clear × 2 风格 × 2 治理：affirmative 12/12 vs defensive 0/12；每治理 6 对 p=.03125，合并 12 对 p=.000488（次要；主判据 REFUTED）。可作为交接语言的最小对照读数，不可升格为组织级。
2. **E1 授权提示零首轮效应**：P49 defensive：rule_final vs rule_only 首轮 ADOPT 0/6 vs 0/6；终局 6/6 vs 4/6；tokens 258,402 vs 215,030（+20.1702%）、轮次 12 vs 10。说明“写明最终决定人”不能补回下级承诺，不能当平等性。
3. **S1 筛查门 + 成本读数**：ARC-AGI-2 12 题：单代理 Q=0.25（≤0.60 门）→团队 0.9167（Δ+0.667），但 31,733,645 vs 16,398,844 tokens = 1.935×（不含 Lead），超 4M 7.93×、复核 ISSUES。可作为“过单代理失败门不等于净协同”的反例读数。
4. **E2 黑板任务/树成本分配**：CL02：8 任务、2 子各 4 claim/complete、root 0；树用量 50,164/27,975/27,975（总 106,114）。v4 B：48 成功 claim 为 8/8/32（96 次尝试中 48 次 already-claimed，见 D2）。可作为 claim 分布与树成本基线。
5. **S2/S3 C06b v4 P 臂的自愿让渡与零丢项**：lead 不分配任务；w3 让 T09–T32（24/32），w2 释放 T17–T40（24/32）只做 8；最终 32/8/8、48/48、0 重复/漏项；P 436,829 vs B 189,298 tokens。可作为“冲突驱动的无指令再分配”候选读数，n=1，不称互助率。

## 必须新测的空白

- **D1**：同一任务的多份并行方案、按轮次/时间点的多样性指数、预注册塌缩阈值与反例；至少多组织、多时间点。现有材料没有真实方案分布。
- **D2**：少数派观点的字段、上浮/复议通道与存留率；不能用 claim 失败日志代替；需预先定义“少数派”和“可复议”的事件。
- **D3**：角色产生/消亡/轮换的纵向记录与固化对照（如 ITCMA-S 式派系固化）；单 run 固定角色不够。
- **S1**：选单代理 Q≤0.60 的任务族，做同窗、同预算、无截断的团队复验；全树成本含 root；质量增量、预算与净收益三项同时过关。现有 ARC 是预算外/ISSUES，C06b 是天花板。
- **S2**：预注册“帮助/负载再分配”事件与分母（每任务/每轮/每成员），区分冲突让步、无指令互助与指令分配；需要 n>1、含无冲突任务。现有仅 v4 P 臂 1 次。
- **S3**：共识前后的事实保持（事实点召回、错误率、遗漏率），与不同聚合方式对照；不能以完成率代替。
- **E1**：按作者贡献归因的提案采纳率（贡献可验证、权威等级可变），区分“贡献”与“头衔/最终决定人提示”；现有只有权威提示的负结果。
- **E2**：公平阈值、全树预算归因与任务分配规则；现有只有 claim/完成/用量分布，无公平判定。
- **E3**：每个成员消息的读/响应/被消费计数（黑板 read receipts 或消息级回执）；现有黑板无 note read 调用。
- **C1**：ADOPT 后的执行/交付日志与承诺→兑现配对；现有只有最终汇报层。
- **C2**：Grice 维度违规编码、误解识别与修复率；多轮流；不能把“缺事实 ASK”当误解。
- **C3**：组织级多发送者/多接收者首轮 ADOPT；现有仅父子单次、单一接收方。

## S2 的边界

- 本文件是历史材料重读，不是新预注册实验，也没有新模型调用；**不是“六性整体达成”的声明，也不是 S2 阈值判定**。各状态是“数据覆盖度”，不是达标。
- 单位不匹配：P48/P49 是父子单次；C06b 是 1 父 + 2/3 子；H124 是单代理 + 规则题面；ARC 是一次团队探索。没有多层级、长时组织，也没有跨组织的重复样本。
- 成本口径不统一：P48/P49 为父级 usage、C06b CL02 为树 usage（含 root 尾步）、ARC 的 1.935× 不含 Lead（含 root 约 2.05×）；token 均非美元。不能跨源相加或当作净成本。
- 已知反例/降级：P48 主 p=1；P49 主 REFUTED；ARC 复核 ISSUES；C06b v4 天花板、H77 REFUTED 保留；H124 旧 persona 共用；P2 45/240 中止。任何“团队/组织有效”的结论都必须先跨过这些反例。
- 三项禁止升格：C3 ADOPT ≠ C1 兑现；E1 权威提示零效应 ≠ 平等性；1/10/1 完成分布/黑板 claim ≠ D3 不固化或 D2 少数派存留。任务吞吐、单个指标或 48/48 天花板不得写成四性达成。
- UNKNOWN 不代表“没有”：D1、E3、C1、C2 是未测，不是零值；需按上列空白新测后才能进入阈值/预注册判定。外部论文只作背景，不作本线读数。

## 日志源键

- `[L-W2]`：`research-blackboard/c06b/evidence-v4/P/sessions/<已脱敏工作区>/<已脱敏会话>/session.v4.jsonl.zstd`，seq 29（w2 释放 T17–T40、只做 T41–T48）。
- `[L-W3]`：`research-blackboard/c06b/evidence-v4/P/sessions/<已脱敏工作区>/<已脱敏会话>/session.v4.jsonl.zstd`，seq 35（w3 让 T09–T32 给 w1）。
- `[L-LEAD]`：`research-blackboard/c06b/evidence-v4/P/sessions/<已脱敏工作区>/<已脱敏会话>/session.v4.jsonl.zstd`，seq 50（lead inbox：“I have no task claims and will not assign tasks”）。
- 日志为只读解压核对（Node `zlib.zstdDecompressSync`）；未修改原始文件。`.tmp` 下只读小脚本仅用于取计数，不是数据源。
