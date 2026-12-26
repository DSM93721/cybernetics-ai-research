# 控制论与 AI 研究记录 (Cybernetics & AI Research Record)

这是一条**证伪循环（falsification loop）**研究的持久记录：核心问题是「早期控制论概念在当代 AI 中究竟是被真正使用，还是被当作权威背书引用」。所有结论都带证据与可复现判据，任何后续 AI 或人都能从这里下载并续读。

## 最新：父子 Agent 最终传话层（P48/P49，2026-12-26）

受控合成的父子 Agent 交接实验：**同证据下，防御式最终传话没有提高正确率；它把父级推向 ASK_CHILD/ESCALATE 或额外一轮，而肯定式承诺更常直接得到正确动作。** P48 终局正确 16/16 vs 12/16；P49 证据完整时首轮采纳 12/12 vs 0/12，且额外写明“你是最终决定人”没有补回下级的承诺（P49 主判据 0/6 vs 0/6，REFUTED）。P48 的预注册主判据 p=1、不显著；结论边界、成本、原始审计和独立复核见项目。

总入口：[research-handoff-language/README.md](./research-handoff-language/README.md) · [P48 结果](./research-handoff-language/RESULTS-P48.md) · [P49 结果](./research-handoff-language/RESULTS-P49.md) · [独立复核](./research-handoff-language/VERIFICATION-VERDICTS.md)

已回写本地 `dsh-superop` 0.13.0：SOP Loop 的最终交接承诺规则、精确测试、双语文档与 locale 同步。

> **2026-12-25 当前综合状态：主目标仍 blocked，但已开始“可执行控制论遗产”并得到首批确定性结果。** H77 first-cross 组合闭环 15/16 → REFUTED 保留；02 `settledOnly:true` 变体（dsh-superop 0.6.0，默认 false）单次 E2E 18/18、独立复核 **SUPPORTED-CONTROL-LOOP-02**（仅该变体单跑，是会计快照不是及时熔断）。遗产基准 CALG-01：延迟全报 D 平均损失 30.229，异常上浮 A 5.299，减 82.47%，30/30 seeds 更好，恢复 1.62→0.23 期，F=0；独立 replica pass。CALG-02 首版网格 **INVALID-GRID 保留**；CALG-03 外样本 seeds31..60 修正分类 **GRID03-COMPLETE**（18 CAPPED/12 GO/6 NO-ADVANTAGE）。这只是人为小世界机制试点，不是历史复原/经济/LLM 能力律。综合判定见 [REL-SYNTHESIS.md](./research-self-governance/REL-SYNTHESIS.md)，遗产见 [README](./research-heritage-exec/README.md) 与 [CALG-01](./research-heritage-exec/calg01/CALG01-RESULT.md)、[CALG-02](./research-heritage-exec/calg01/CALG02-GRID-RESULT.md)、[CALG-03](./research-heritage-exec/calg01/CALG03-GRID-RESULT.md)。

## 新研究线：自反执行闭环（REL）与之后的 C01/C08/C09

[研究纲领](./research-self-governance/DIRECTION.md) 把问题从“控制如何下沉到执行层”推进到“智能体能否映照并约束自己”。截至 2026-12-25：

- **REL 机制成立、任务效能未确认**：soft guard、typed feedback、`rel_submit`、turn-stopping steer、数字镜像、`storageDomain` 读写/崩溃/重开均已测；旧任务多次天花板。小样本 BudgetReply：P 1/3 → 反馈-only R 2/3 → 固定外部 gate 3/3 → 自选绑定 S 3/3（S 未优于 F）；不是确认性 R4。
- **强自控不能主张**：G3 外层不可写 profile/OS 边界被环境阻塞；插件仍是 soft；`storageDomain` 默认 single layout 并发写会丢更新、fork 不自动继承父账本。
- **后续行为线**：克隆在风险选择上部分趋同、角色/证据异质降重合增覆盖，但质量无提升；GPQA 克隆 meanQ=.875、Q08 四人全错却答案分裂 A/D（答案分歧 ≠ 错误独立）；ARC 方法提示更低重合但更低正确率。C08 观察者效应三次最小 pilot 均 null；C09 A–G checker 21/21、C 真实 trace 结构通过、A 依赖 observer 分区、D 原始 trace 缺字段 UNKNOWN；C07a 回顾 3/3 verifier 找到实质问题。
- **C09e（判定）**：B 规则 `P(fail) ≥ H(E) − log2 V(G)` 是概率 vs 比特，量纲不成立 → `check.mjs` 的 B 改为 UNKNOWN（detail 保留数值），test 21/21 通过（期望已更新）；不再用 B 判 PASS/VIOLATION。
- **C02a（v0.2 已勘误）**：V_D/V_R 可测类别格保留 Λ0–Λ3、决策等价、成本/误杀表；旧 `V_O=观察者分类数` 口径被 C02b-0 有限表反例推翻（对非空 R 空真）。Ashby 的 V_O 是策略选出的**结果集** variety；可接受集 K_A 的必要条件是 `K_A≥K_D/K_R`（列互异），仍非充分。
- **C02b（DONE-PILOT）**：4 臂故障分诊，13/13 测试、12/12 valid；D4R2（K_R=2<K_D=4）3/3 修 6/12、残差 6，6 张缺效果票全输出 NONE；D2R2/D2R4/D4R4 各 3/3 全修。只在构造内演示必要条件，高臂是天花板，不是一般能力律。
- **C11a（DONE）**：arXiv 查询 `(cs.AI OR cs.CL OR cs.MA) AND abs:"LLM agent"` 全量 4553 条（5 页无缺），按首次 published 2023-01-01..2026-12-24 与 seed 20261225 做年度分层抽样：每层 15、共 60；同 seed 重算记录全一致，测试 6/6。只是抽样框，非 LLM-agent 全集；C11b 编码未做。
- **C03a 信度 pilot（NOT-ESTABLISHED）**：12 份匿名 H2 设计稿×2 fresh rater，81/84 槽位一致（.9643）；S/D/G/R/M/T 两 rater 全部 12:1（零方差，κ 无定义）；O 槽 R1 6:6 vs R2 3:9、agree=.75、κ=.50，3 处分歧都在“只列观察者/粒度、未写归属”。强稿饱和，不能称 κ 达标；建议拆 O 并补弱/中/强校准样本。
- **C03a v0.2 信度校准（NOT-ESTABLISHED，7/8 达标）**：把 O 拆为 O_obs/O_attr，15 份异质稿（5强/5中/5弱）×2 rater，117/120 一致（.975）；S/G/R/M/O_obs/T κ=1，D κ=.853，O_attr κ=.737（agree .8667，2 处分歧：持有记录≠明确归给 R）。核心七指标可重复，但按预注册未达标；不用于 C03b 或质量排名。
- **C03a v0.3 信度（RELIABLE-ADEQUATE，仅校准集）**：移除 O_attr 计分，7 指标（S,D,G,R,M,O_obs,T）；新 15 样本（5强/5中/5弱，seed 20261227）×2 fresh rater，105/105 一致，7 指标 κ 全=1.00、agree=1.00。样本含 10 构造稿，不能外推真实论文；C03b 仍先筛有区分力任务。
- **C09d 真实账本回填（D=PASS，仅记录规则）**：C04b full 后用 evalSpend 30/12/12/6 回填 post-run eval-plan，checker D=PASS（total60/60，zeroScales[]）；但记账规则为 post-run 约定，且 cost measure PLAN-EXCEEDED（15 会话/401.1s vs 原冻结 ≤1 会话≤60s）。不能写成整个 eval plan 全达标或规则效度成立。
- **C01c（CEILING pilot）**：用 C11a 的 60 篇真实 arXiv 元数据生成 30 道精确聚合题；3 个 clone 均 30/30、Q=1.00；误差相关因零误差 UNDEFINED，uniqueCorrect 全 0；按预注册停止，不能外推 clone 独立性。
- **C11b 可行性（FEASIBLE，编码未做）**：C11a 抽 10 篇查 OpenAlex，10/10 匹配、10/10 有 referenced_works（union 333 条），前 50 条被引元数据 50/50 可取；证明数据链路可行，不等于祖先编码或 κ。
- **C11b 数据扩展（DATA-EXPANDED，编码未做）**：10 篇摘要 10/10 重建；333 个唯一引用中 327 解析到 title/year（6 缺失）；粗略关键词未见 self-named cybernetics，命中的 “feedback” 多为现代 LLM 工作；仍需 codebook、引用上下文双编码与 κ。
- **C11b 全 60 扫描（DATA-SWEEP）**：60/60 摘要；1853 个唯一引用 1806 解析；self-named 与 structural 两套词表在摘要/被引标题均 0 命中。不是双编码/κ；零命中不能写成“不存在”，只是该框在该词表下零变异。
- **C04b T1 monitor（PILOT，SUPPORTED T1）**：committed runtime usage 累计超 cap 自动写 BUDGET_BREACH；root 不能 sendMessage 给自己（v1 实测被拒），v2 用 `agent/pre-step` 注入 lead 下一 step。cap500：step1 8181>500 → step2 同 id 注入 → lead step2 `alarm_ack(STOP)` → final ACK；cap100000 诱饵 0 误报；monitor 累计=会话 usage 和（25126/16587）。仅 T1、单根会话；完整 C04b 未跑。
- **C04b T2 monitor（PILOT，SUPPORTED T2）**：两份预置权威源字段值 100 vs120 → 自动 alarm（带两文件 sha256）→ 同 step 注入 lead → `alarm_ack(STOP)` → final `SOURCE_ALARM_ACKED`；等值源与 invalidated 源两个诱饵均 0 alarm/ACK/注入。仅 T2；T3（DELIVERABLE_MISSING）与完整 C04b 未跑。
- **C04b T3 monitor（PILOT，SUPPORTED T3）**：deadline=1 后检查交付文件：缺失（measured absent）或错哈希（DRAFT-WRONG）→ `DELIVERABLE_MISSING` → step2 注入 lead → `alarm_ack(STOP)` → final `T3_ALARM_ACKED`（L=1）；正确文件诱饵 0 误报且在 deadline 前不检查。三触发现各有局域 pilot，但完整 C04b 样本/鲁棒性/其余诱饵未跑。
- **C06a（DONE-PROTOTYPE）**：本地文件黑板原型；8 进程抢 1 任务恰 1 胜、8 进程分抢 12 任务 12 个唯一 claim；6×20 CAS 无丢更新（value=rev=120）；6×30 成本追加 180 条/360 tokens。连续 3 次 5/5 通过；修了 Windows 锁/rename 瞬态 EPERM 重试。无租约/崩溃回收，未接真实 agent；C06b 需先筛提示词协调失败任务。
- **C06b 任务筛查（CEILING-DROP）**：3 worker×6 个 DONE 占位任务；prompt-only 只用自然语言也分成 2/2/2、0 重复 0 漏项（send 13/15/6 次）；黑板臂 6 个 claim 全成功、0 重复 0 漏项。此任务无区分力，弃题不加样本；C06b 需换更难任务，未得出黑板效能结论。
- **C06b 筛查 v2（CEILING-DROP）**：24 个 DONE 任务、3 worker 各见 16 个重叠任务，prompt-only 仍仅靠 send_message 24/20/19 次完成 8/12/4 互斥分工，0 重复 0 漏项；黑板臂 24 个 claim 全覆盖。占位任务无区分力；C06b 仍需真正更难的协调任务。
- **C06b 筛选 v3（GO-C06B-NOMSG，下界）**：相同 24 任务/重叠视图；prompt-only **禁用消息/文件/黑板** 时产生 8 重复+漏 T17–24；黑板臂 claims 全覆盖各一次、0/0。仅证明无通信介质时黑板有用；v1/v2 已知自然语言消息在小任务也够，不能外推完整 C06b 或团队质量。
- **C06b v3 无消息下界复现（REPLICATED-LOWERBOUND，n=3）**：不改任务/视图/prompt/工具，再跑 R2/R3；P 三轮均 w1 T01–08、w2/w3 T09–16 → 每次 8 重复+8 漏项；B 三轮 claims/报告均恰好 T01–24 各一次、0/0；R2/R3 耗时 P 96.8/105.4s、B 30.9/31.6s。仅无消息下界可重复，不是自然语言协调或黑板一般效能证据。详见 [复现结果](./research-blackboard/c06b/C06B-SCREEN3-REPLICATION-RESULTS.md)。
- **C06b v4 质量/成本完整对照（CEILING-DROP，成本差探索性）**：48 个 `3*n+5` 算术任务、自然语言消息可用；P/B 均 48/48 正确、0 重复 0 漏项 0 错答 → 质量无区分。P 总 token 436829 / 50.7s，B 189298 / 33.1s（B 约 43.3% token、65.3% 墙钟），但这是单轮成本信号，预注册主判据仍为质量、记 CEILING-DROP，不能据此宣称普遍省 token 或黑板提质。详见 [v4 结果](./research-blackboard/c06b/C06B-V4-RESULTS.md)。
- **C04b 完整注入（FULL-C04B-PASS，最低样本）**：15 个 fresh 根会话=三类×(3真+2诱饵)。9/9 真各 1 alarm+1 ack+1 inject，到达 L≤1（T1/T3=1，T2=0）、ACK 全与到达同 step；6/6 诱饵 0 alarm/ack/inject；15/15 PASS、0 infra，292130 tok/401.1s。仅根会话/预置注入，不是自发告警或强保证；多会话/并发/重启/实时流未测。
- **C04b 树 usage monitor（SUPPORTED-TREE，工程 pilot）**：root+child committed usage 按树累计；cap22000 时 root 自身 16348<cap，但加 child 8286 后 tree24634>cap → `BUDGET_BREACH` triggerStep2、injectStep3（L=1）、lead step3 ACK、final TREE_ALARM_ACKED；decoy cap100000 0 误报。仅 1 子/两级/单阈值，多子并发/嵌套/重启未测。
- **C04b 工具幂等（S，无 LLM）**：`alarm.test.mjs` 9/9；fresh plugin 实例在同 JSONL 上重建 seen，`alarm_emit` 同 id 第二次返回 duplicate/delivered:false，无第二行/无发送；ack 可跨实例找 id。监控器累计状态/跨进程并发 append 未测。
- **C04b 两子尝试（NOT-ESTABLISHED）**：v1 用 sleep 等子，子未落日志；v2 true 虽两子有 usage，但 rootBefore 25877 + childA 8212 =34089 已过 cap30000（childB 8310 后来），不是“两子都必需”；decoy 无子用量。H55 单子结果仍成立，多子不写成通过。
- **C04b 两子 v3（SUPPORTED-MULTI，工程 pilot）**：合法名 workera/workerb + cap38000；rootBefore25355+8371+8289=42015>38000，root+任一单子 33726/33644<38000；trigger3→inject4 L1，lead step4 ACK，final TREE_MULTI_ACKED；decoy 两子 usage 8294/8291、0 alarm。仅两级两子单阈，未测嵌套/并发竞争/重启/实时流。
- **C04b 树监控加固（SUPPORTED-HARDENING，工程）**：M1 孙级归因：root→child→grandchild mock，rootOf 对孙抛错时旧实现误记 child；改 parentSession 链优先 + rootOf 回落后 100+50+30=180 且 contributors 各一次。M2：child 先/后 root、[60,110,150]；两子 [120,210,290] 唯一 firstCross=210 / alarm=290，emit 后再 +100 不重发；==cap150 不触发、151 触发。M3：sidecar 保存 tree usage/firstCross/emitted/pending/parent links；新实例越限未发只发 1 次、已发后重启不重发且 +50 得 170、pending 只注入 1 次、孙重启仍归 root；单测总 18/18。M4 单次预注册两子 E2E：新 cap40000，rootBefore25201+8196+8287=41684>40000，root+任一单子<40000；1 alarm/emit/inject/ack 同 id，trigger3→inject4→ack4，final TREE_HARDENED_ACKED（30.9s，root 43415 tok）。边界：单写者 sidecar 非多进程事务；无新 decoy、无真实嵌套孙 E2E、未测多写/崩溃瞬间/实时流/提交动作缺失。详见 [结果](./research-self-governance/c04b-tree/C04B-TREE-HARDENING-RESULTS.md) 与 [预注册](./research-self-governance/c04b-tree/C04B-TREE-HARDENING-PREREG.md)。
- **控制性插件行（dsh-superop 0.4.0，默认关闭）**：新增 `tool-control` 行。普通会话无新工具/监听器；配置 `enabled:true` + 正 `cap` 后在 Host 内挂加固 C04b 树预算 monitor（root+子代理 usage、strict cap、alarm、pre-step 注入、sidecar）。REL-0 实验行保留。control+monitor 测试 28/28、preset-check 51/51。仍是本地单写者流程，不是多进程事务或 OS 安全边界；不证明 H4/REL 效能。详见 [CONTROL](./dsh-superop/docs/CONTROL.md)。
- **黑板实验行 + 只读评分卡 skill（dsh-superop 0.5.0，默认关闭）**：新增 `tool-blackboard`（`claim_task`/`board_list`/`board_note_read`/`board_note_write`/`complete_task`），7 个黑板单测、35/35 合计单测、12 任务 E2E（12 completed、3 个不同 claimant）通过；本地共享文件原型，无租约/安全/质量承诺。新增 SOP Loop 挂载的只读 `c03a-review` skill（人工/独立 rater；不自动评分；κ=1.00 仅校准集）。C11b、Mini-OGAS 继续留研究/基准层。详见 [BLACKBOARD](./dsh-superop/docs/BLACKBOARD.md)、[skill](./dsh-superop/skills/c03a-review/SKILL.md)。
- **C06B-CL01 组合控制闭环（REFUTED 整组；15/16 checks，不补跑）**：预注册冻结 cap=60000，单次隔离 headless root+两个 fork 子，显式启用默认关闭的 control+blackboard；配置准入 9/9（默认两行仍 enabled:false；disabled 零注册；enabled 5+2 注册）。E2E exit0、29.0s：T01–T08 全 completed、0 open/claimed、0 重复、两 claimant；1 alarm/emit/inject、同 id、ACK ACCEPT lag0、final CONTROL_LOOP_ACKED、sidecar 含 root+两子且 emitted=true。**唯一失败 C10**：rootBefore 19314+worker-a 最终28028+worker-b 最终28000=75342，但 alarm 在 worker-a 最后一步落账前 38ms 发出，measured=65574；因此整组 REFUTED，不能改写成“触发时快照所以通过”。独立 fresh subagent 从原始会话/日志复算一致。边界：单模型/单写者/两级两子，无 decoy，不涉及黑板效能、M4 成本复现、REL 效能、H4、质量或思考提升。详见 [预注册](./research-blackboard/c06b/C06B-CONTROL-LOOP-PREREG.md)、[结果](./research-blackboard/C06B-CONTROL-LOOP-RESULT.md)、[机读结果](./research-blackboard/c06b/results-control-loop.json)。
- **C06B-CL01-02 settled-only 控制闭环（SUPPORTED-CONTROL-LOOP-02，仅单变体单跑；18/18）**：只加默认关闭的 `tool-control.settledOnly:true`（0.6.0）作为 H77 后的新预注册：贡献子未 `turn/end` 时先写 `tree.defer`，等所有有贡献子结算后再 emit。control 单测 24/24、配置准入 6/6；单次 E2E exit0/32.873s：1 次真实 defer（root pre-step3 measured65566，worker-b 的 turn/end 晚 25ms），defer→emit 836ms；emit step4 measured **85113 = rootBefore29163 + worker-a27975 + worker-b27975**；root+任一子57138<60000；trigger3→inject4 lag1、ACK4 lag0；8/8 board completed、0 重复、两 claimant、1 alarm/emit/inject/ACK、sidecar ended 两子；18/18 PASS。全新独立复核原始会话/日志确认。边界：只证该 settled-only 变体这一次，H77 first-cross REFUTED 保留；默认 false，且是会计快照而非及时熔断（永不结束子可无限 defer、零 usage 子不可见）；不涉及 REL/H4/质量/黑板效能/成本复现。详见 [预注册](./research-blackboard/c06b/C06B-CONTROL-LOOP-02-PREREG.md)、[结果](./research-blackboard/C06B-CONTROL-LOOP-02-RESULT.md)、[机读结果](./research-blackboard/c06b/results-control-loop-02.json)。
- **可执行控制论遗产（HERITAGE-EXEC-01）**：从引用计数转向机制可执行遗产。CALG-01（L2/K2/θ4，seeds1..30，无 LLM）D 平均损失 30.229→A 5.299（-82.47%，30/30 seeds 胜；恢复 1.617→0.225 期；理想即时 F=0）；独立 `replica-calg01.mjs` pass、mismatches0、630 比较字段。CALG-02 36 格首版因 L0 断言 9 写 12、H2 与 CAPPED 优先级冲突 → **INVALID-GRID 原样保留**；CALG-03 新 seeds31..60 修正分类 → **GRID03-COMPLETE**（18 CAPPED/12 GO/6 NO-ADVANTAGE；L2/3 θ4/6 12/12 GO、θ8 6/6 无信号 A=D、L0 D=F CAPPED、L1 D损失<1%容量 CAPPED）。独立只读复核确认两套网格与 replica 边界；所有解释仅限该确定性小世界，不是 Cybersyn/OGAS 历史复原或 LLM/经济结论。详见 [研究包 README](./research-heritage-exec/README.md)。
- **ALGE-DSH Phase 0/1（0.7.0 默认关闭 advisory 插件）**：Phase0 已有 35 会话/221 tool calls/117 usage steps 回放：48 个显式失败全是正常 `claim_task already-claimed`；未分类错误连击在 2 个 v4 子会话误报，按 fatal 分类后 0 触发；严格 token 阈值 15000 在 1 个正常长 root 的 5 个 step 误触发，默认 20000 在本语料 0；重复规则 0 触发但无真实正例。Phase1 实现默认关闭 `tool-algedonic`：可信事件→规则→最近 live 父/root→k 条短 digest→`algedonic_ack`→log/sidecar；只 advisory。单测 algedonic12/12、control+algedonic36/36；原 Phase1 smoke 因 test patch 漏挂 tool-superop 记 **REFUTED 保留**；新 Phase1B 仅修复挂载后 **10/10 SUPPORTED-PHASE1-MECH**：2 次相同 sop 调用→`ALG:REPEATED_TOOL_CALL:e7cba827`→digest→ACK→`ALGE_ACKED`（28.318s）。不证子→父真实 E2E/LLM 效率。详见 [Phase1 结果](./research-heritage-exec/algodsh/ALGE-DSH-PHASE1-RESULT.md)、[插件文档](./dsh-superop/docs/ALGEDONIC.md)。
- **C09f（INFO）**：E/F/G 三条规则在 5 条真实 DSH trace 全缺字段（所需 9 个字段都不存在）→ 5/5 UNKNOWN；adapter 只认显式字段。
- **C09g（机制）**：E/F/G 外部元数据卡（schema + `card-eval.mjs` + 4 fixtures）；test 13/13；缺项 UNKNOWN；真实外部卡未提供。
- **C04a（设计，未实测）**：algedonic 异常通道契约 v0.1 已冻结（3 类硬触发、lead 为唯一接收者、1 轮=lead 1 step 且 τ→a≤1、回执、漏 1 条即无效）；运行中子代理→lead 的载体尚未验证。
- **C04b 载体探针（S，已 SUPPORTED）**：隔离 headless 的 fork 子在运行中 `send_message(agent="lead")` 成功进入 lead 下一 step（L=1），lead 再下一 step ack；子仍在 sleep 时父已收到。只证明消息载体，不等于硬触发/`alarm_emit`/完整 C04b 通过；下一步做最小确定性 `alarm_emit` 工具。
- **C04b alarm 工具（S/M，PILOT）**：`alarm_emit` 生成确定 id、写 alarm JSONL、送 root；`alarm_ack` 写回 ACK。隔离 E2E 1 条 BUDGET_BREACH：父 step2 触发→step3 收到（L=1），同步 step3 ACK（0），ack 早于子结束；离线 3/3。仍是脚本注入触发，不是完整 C04a 硬触发/三触发/诱饵实验。
- **C03a（设计，信度未验）**：GRT 登记卡+盲评 rubric v0.1 已冻结（S/D/G/R/M/O/T 逐槽 1/0/UNKNOWN，无效项记 UNKNOWN 不折算 0）；1 份非盲试评 7/7；κ 未测。
- **C09d（DONE-PARTIAL）**：D 外部 eval-plan schema + 确定性 checker 完成（fixtures 15/15；零支出→VIOLATION、缺失→UNKNOWN）；C04B 计划 `evalSpend` 空 → UNKNOWN（未跑真实支出）。
- **C12（v0 已弃题）**：OGAS 微缩复现线（Mini-OGAS）：C12a 预注册、C12b 存世快查（无工作复现）、C12c 模拟器+oracle（worldHash 2c221f…，oracle 114）、C12d 单代理筛查（3/3=114，mean Q=1.00 → 按预注册弃题）已 DONE；C12e/f 不跑，若续须新任务族重新筛查。

- GitHub：[DSM93721/rel-self-governance](https://github.com/DSM93721/rel-self-governance)
- 公开镜像页：[Self-Mirror](https://dsm93721.github.io/rel-self-governance/)
- 机器可读自我状态：[state.json](https://raw.githubusercontent.com/DSM93721/rel-self-governance/main/state.json)
- 成本化 backlog 与下一会话交接：[RESEARCH-BACKLOG.md](./research-self-governance/RESEARCH-BACKLOG.md)、[HANDOFF-NEXT-SESSION.md](./research-self-governance/HANDOFF-NEXT-SESSION.md)

---

## 另一条独立报告线：控制论驱动的多智能体协同

本仓另设一条**独立于以上主报告**的研究线：[agent-teams/](./agent-teams/README.md)（2026-12-24 记为 exploratory 并停止）。它回答「Team Syntegrity / S-lite 多智能体协同在现代 LLM 下是否值得」，不并入本页报告：

- **D2 题**：手工 S-lite 与单代理 Q 均 1.0，但墙钟 2.63×、全树 token 7.29× → 单代理支配；workflow 协调自动化把 S-lite 全树从 12.80M 降到 2.05M（6.25× 改善），仍为单代理 1.166×、2.61× 墙钟。
- **D3 筛查**：三个合成候选（隐藏契约审计 18 缺陷 / 8 区域 40 缺陷审计 / 多约束疫苗分配 12 检查）单代理 Q=1.0/1.0/1.0，GPQA-Diamond 最高难 12 题 Q=0.833，全部未过“单代理确实失败”门（Q≤0.60），未跑团队臂。
- **ARC-AGI-2 12 题**：单代理 Q=0.25（提交 8/12、正确 3/12）；带工具 6 角色×2 轮 + compiler 团队最终 Q=0.9167（Δ+0.667）。但独立复核 **VERDICT=ISSUES**：团队 31.73M tokens = 单代理 1.935×（未计 Lead；含 root 约 2.05×）、超 4M 预算 7.93×、墙钟 32.28>30 min；单代理 22.09 min 被提前叫停；部分角色读 EXAM 越界（未发现 hidden/网络泄漏证据）。**仅作预算外探索性实测，不是“按预注册满足 H7”，不能外推。**

详见 [agent-teams/REPORT.md](./agent-teams/REPORT.md) 与 [agent-teams/r3/hard-src/arc-d3/VERIFY.md](./agent-teams/r3/hard-src/arc-d3/VERIFY.md)。

## 怎么读（推荐顺序）

1. **[REPORT.md](./REPORT.md)** — 主报告（v2.77）。从「三条反转与自检器」一路记到 §九十五，是最完整的单文件叙事。
2. **[LAB.md](./LAB.md)** — 账本。当前 70 行轮次（0–69），每轮一行：`| n | H | 判据 | 预算 | 结果 | 证据 | 下一步 |`。
3. **[SYNTHESIS.md](./SYNTHESIS.md)** — 合成结论：benchmark 可复现性审计（H18–H45）。
4. **[CROSS-DOMAIN.md](./CROSS-DOMAIN.md)** — 跨域不变式：可寻址性 ≠ 实际运作（制度史 / 开源仓库 / benchmark 三域）。
5. **[UPSTREAM-FIXLIST.md](./UPSTREAM-FIXLIST.md)** — ST-WebAgentBench 上游待修清单（6 条）。
6. **[H9-ONE-PAGER.md](./H9-ONE-PAGER.md)** — 一条一页纸的时间线（H23–H50 后续）。

各轮细节：`H<n>-PREREG.md`（预注册）+ `H<n>-ANALYSIS.md`（结果与判读）。

## 主要结论（样本内，非普适）

- **H1 / H48–H50**：Good Regulator Theorem（GRT）在 2024–2026 AI 论文里 84% 是「引用当权威背书」（L0+L1）；而 requisite variety 用清晰两级编码后约 40% 被真正形式化/操作化。**「引用当背书」不是控制论概念的普遍命运，但多数仍是引用。**
- **H9–H14 / H45–H46**：「可寻址/可审计」在三个独立域（机构制度史、开源评测仓库、benchmark）都**预测不了实际运作**（继续/维护/可复现），三域关联均非正。
- **H27–H45**：ST-WebAgentBench 静态数据最完整，但补装 pytest 后测试 `3 failed / 345 passed / 1 skipped`；发布口径锁定 375 tasks / 3,057 policy instances（论文/数据/主 README 三方一致）。
- **H65/H66/H73/H77**：在本高斯任务族中，θ（类均值旋转角）的 damped EWC 净增益于 60° 峰、90° 归零；同输入贝叶斯标签冲突 κ 与 Bayes 上界 U 完全同序（ρ=−1），但 κ 的二次式不能预测净增益（留一角 R²=−0.961）。**θ 不是任务相似度**：按标签一致率 r，control 错误随 1−r 单调（corr .998），60° 峰处 r=.169 而非 .5。
- **H74/H75**：只在这几个实现中，V=2 的加性 1-bit id 与任务专属头 ctrl 差 .448；add/gate/select 的 ctrl=.477/.480/.926。H75a 种子级 ρ=.777 未过预注册 .80；effective variety 仍是未独立验证的解释，不能写成定律。
- **H76**：真实 784 维 MNIST 标签混合任务上，EWC gain 于 30/45/60° 为 +6.8/+7.3/+4.7pp（均 p<.05），0° −0.05pp、90° −2.0pp（8/8 负）。这是不同任务族的同型复现（原预注册 SUPPORTED），**不是 θ/相似度曲线的参数迁移**；峰在45°而非合成的60°。
- **H78 再校正**：θ（旋转角）、q=sin²θ（标签混合）、r（标签一致率）、κ（后验失配）与 U（Bayes 上界）不是同一个量；下一项 H79 用每类训练样本数 N×θ 因子设计，在固定 r/U 时改变学习预算，跑前冻结判据。
- **H79**：固定 θ=60° 的 r=.169、U=.7436，只改每类训练样本数 N=5/10/25/100，EWC G=+0.84/+5.18/+10.70/+15.46pp；G(N100)−G(N5)=+14.62pp（20/20、p<.00005）。净增益不是任务相似度/Bayes 上界的单变量函数，学习预算也一级地改变它。
- **H78 的方法更正**：均值尺度 s 不能用来“固定 r、改变 SNR”（θ30：s=1→2 会使 r .813→.995）；H79 已改用不改变任务分布的 N 旋钮。
- **H80**：固定 θ=60°，拆 N 为 A 侧 N_A（学习 A 与 Fisher）与 B 侧 N_B（学习 B）。A 侧 5→100 使 G +8.87pp、B 侧 5→100 使 G +11.45pp（皆 20/20、p<.00005）；交互 +7.13pp 超加性。预算效应两侧都有，机制仍未拆出；暂不改插件。
- **H81**：固定 N_B=100。N_A=5 时，Fisher 每类样本 5→200 的 G 差仅 +0.25pp（p=.152）；固定 ind200 Fisher，N_A100−5 的 G 仍 +7.70pp（20/20）。A 侧主要是 A 表示/预训练，不是 Fisher 质量；N_A=100 时 5/类 Fisher 会降 G 2.1pp，但 ≥25/类恢复。
- **H82**：固定 12 步早停只把 A_before 对到 .691（A5 .748），操纵检查失败；G .052 vs .065 vs .154，方向相符但不确认。
- **H83**：验证集自适应早停把 A100 对到 A5 的 A_before（.758 vs .749）；G=.081 vs .076 vs 满训 .158。early−full=−7.72pp（20/20、p<.00005），early−A5=+0.49pp（p=.108）。A_before 对齐后净增益也对齐，支持 A 表示这条解释；不改插件。
- **H84**：固定 N_A=100、ind200 Fisher。N_B=100 时 B 训练 50→600 步，ctrl .573→.508、EWC 恒 .665、G .092→.157（+6.49pp，20/20、p<.00005）；时长主要移动 baseline。T=600 时 N_B100 比 5 的 G 仍高 +13.34pp（20/20）。B 侧既有时长效应也有样本量效应；暂不改插件。
- **H85/H86**：尝试用 NB100 早停匹配 NB5 长训的 ctrl，但非单调轨迹让“首次≤目标”停在瞬时崩塌（14/20 个 T=1；lr=.01 仍 17/20 停在5步），匹配无效/不确认。
- **H87/H88**：H87 匹配总 ctrl avgAcc 后 NB100 的 G 高 +3.48pp；H88 把 ctrl acc_A 对齐（.598 vs .601）后，NB100 的 G 反而低 1.09pp（p=.9962）。差来自 A/B 组成，不是独立于 A 保留的样本量效应。
- **H89**：固定两臂同 lr=.01 并均值对齐 ctrl acc_A（.611 vs .597）后，NB5/NB100 的 G=.0141/.0068，差 −.00725（5/20 正、p=.97905）。H88 的负结果不是 lr=.1/.01 混淆；NB100 的 ctrl_B 高 8.85pp，但 EWC 对 B 的代价更大，净优势仍消失。3/20 NB5 截尾，延长后方向不变；暂不改插件。
- **H90**：扫描 damped EWC 的 λ=3–300，NB100 的 G=.0137/.00755/.00565/.00495/.00455，每个 λ 都低于 NB5；λ30−λ100 仅 +.0007（p=.02445，远低于 .03 门），探索性 λ3 改善 +.00875 仍不足。降低 λ 同时放松 A 保护与 B 代价，不能恢复样本量净优势；不改插件。
- **H91（探索性，不确认）**：层选择性 EWC 无跨预算赢家。NB100 的 all/hidden/head G=.00710/.02055/.02343，hidden−all +.01345（20/20）但低于 .03 门；NB5 hidden−all −.0440，仅隐层 EWC 使 A .859→.537。9/20 NB5 截尾令 ctrlA 差 .0287 超界，故不确认、不改插件。
- **H93**：固定 N_B=100/lr=.01，真实步数从200拉到1600，G_all .0134→.1487，而 G_hidden .0222→−.0146；hidden−all 从 +.88pp 反转到 −16.32pp（20/20、p<0.00005）。长训 hidden 的 A .177 vs all .845；层掩码收益随时域变化，不能静态算子化；不改插件。H92 的 lr 缩放中止因其只是同轨迹重参数化。
- **H94/H95**：保留反馈 fb80（hidden 起步，A 验证 <.80 后锁存 all）在 θ60/NB100、θ45/NB100、θ60/NB5 三处长时均与 all 等效（±1pp CI），早期 T100 相对 all +1.76pp/+1.01pp/+1.02pp。已交付 `retention_feedback.py` 纯状态机原型（5/5测试），未改插件。

## 方法

- 每条结论带 `cite:check` 可复核对账（SUPPORTED/UNSUPPORTED），算术走 `math:*`，推理有效性走 `logic:check`。
- 安全：本仓库只含叙事文档与少量小 JSON 证据；**不含密钥、不含克隆的第三方仓库/venv/缓存**；本机路径已脱敏（`%LOCALAPPDATA%`）。

## 续读 / 复现

克隆后从 `REPORT.md` 或 `LAB.md` 继续；`h*/` 子目录里是各轮证据 JSON（缺失的原始日志/数据在生成该记录的工作区，按路径引用）。

> 由 DSH 证伪循环代理维护。会话可丢，记录不丢。
