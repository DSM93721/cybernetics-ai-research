# ORG-FORMS-01 S2 基线回测：生命性（L1–L3）与智能性（I1–I3）

日期：2026-12-29  
性质：**S2 基线回测，零新模型调用；历史材料重读，不是对六性整体达成或组织有效性的声明**。

## 0. 读法、状态与层级

- **MEASURED**：有直接、可复算的读数与分母，且测量对象就是该代理口径。
- **PARTIAL**：有可核读数，但只覆盖部分口径、只有机制模拟/单次运行，或目标条件被反例击中；不得写成 PASS。
- **UNKNOWN**：材料中没有可支持该代理读数的记录；**不折算为 0，不表示否定**。
- 任务吞吐不是智能性：纲领明确排除“处理任务数量/速度”（`research-org-forms/DIRECTION-CHARTER.md:35`）。机制测试 PASS 也不是任务效能或六性达标。
- 本次未做任何新模型调用、外部上传、评分或实验；以下仅重读已有记录。

| 层级/对象 | 本次核到的材料 | 能说明的范围与硬边界 |
|---|---|---|
| 单代理 | C03a 的 2 个盲评会话各评 15 份文档；C03a 自身也有单文档试评 | 只说明评分者信度或单文档可判分性，不是组织认知 |
| 父子对/黑板树 | C06B v4：每臂 1 父+3 fork 子、48 题；BLACKBOARD-ROW：1 父+3 子、12 题；CONTROL-LOOP-01/02：1 root+2 子、8 题 | 都是默认关闭实验行、单模型、单次局部运行、本地单写者文件；没有成员换血、崩溃恢复或长期存续 |
| 组织整体 | 没有持久组织的全周期、换血、跨任务族或预算记录 | 不能把一次任务树外推为组织整体生命性/智能性 |
| CALG 世界 | 8 个数值单元+中央分配器；确定性、T=24 期；每点 30 seeds | 是人为小世界里的机制模拟，不是 LLM 代理社区、历史 Cybersyn/OGAS，也不是 ORG-FORMS-01 组织 |

## 1. 总表

| 代理 | 组织层定义（一句话） | 状态 | 具体读数（数字、分母、边界） | 源（相对路径:行/字段） | 不能声称什么 |
|---|---|---|---|---|---|
| **L1 成员更替同一性** | 成员换血 >50% 后，组织 charter/目标/规则仍连续 | **UNKNOWN** | 可用换血前后记录 0 条，无分母；C06B 子树是每次任务新建，无同一组织内换血事件 | `research-org-forms/DIRECTION-CHARTER.md:27`；`research-blackboard/c06b/C06B-V4-RESULTS.md:3-14` | 不能声称身份跨成员延续；也不能声称 L1=0 或组织无身份 |
| **L2 扰动吸收** | 成员故障/移除/错误注入后，组织自修复并继续，无需外部重置 | **PARTIAL** | C06B-01 整组 **REFUTED**（15/16，仅 C10 失败）；同一跑黑板 8/8、1 alarm→1 inject→1 ACK。C06B-02 **仅 settled-only 单跑** 18/18：defer 1 次、ACK lag 0。CALG-01：30 seeds，drop recovery A 0.225 vs D 1.617 期，loss 5.299 vs 30.229 容量单位，A 胜 D 30/30；但这是数值单元分配机制 | `research-blackboard/C06B-CONTROL-LOOP-RESULT.md:10,39-46`；`research-blackboard/C06B-CONTROL-LOOP-02-RESULT.md:10,18-25,44-48,62-63`；`research-self-governance/publish/heritage-exec/calg01/CALG01-RESULT.md:10,26-36,45-47` | 不能说组织/LLM 组织能抗成员故障、无需外部重置；告警 ACK 不是修复；CALG 不是成员级扰动 |
| **L3 代谢** | 组织在预算内持续运行（消耗资源、产出成果、维持结构），树预算/墙钟可测 | **PARTIAL** | C06B-01：cap 60000，measured 65574，末总 96327；C06B-02：cap 60000，measured 85113，末总 106114；两次均越 cap，但 exit 0、8/8 任务完成。02 为 32.873 s 单跑。C06B v4：B 189298 token/33.1 s，P 436829 token/50.7 s，两臂各 48/48；CEILING-DROP、n=1/臂、简单算术 | `research-blackboard/C06B-CONTROL-LOOP-RESULT.md:17-29`；`research-blackboard/C06B-CONTROL-LOOP-02-RESULT.md:17-26`；`research-blackboard/c06b/C06B-V4-RESULTS.md:3,9-19,23-25`；`research-blackboard/c06b/results-v4.json` 的 `results[].tokensTotal` | 不能说“在预算内”或可持续代谢；不能说成本优势可重复；越 cap 后继续不等于预算约束成立 |
| **I1 环境模型充分性** | 对组织级调节器打 GRT 登记卡（S/D/G/R/M/O_obs/T），卡分低或 UNKNOWN 表示模型不充分 | **UNKNOWN** | 组织级已评 GRT 卡 0 份；只有评分工具/信度：15 份校准样本（10 份构造稿）×2 rater，105/105 一致，7 指标 3 类 κ=1.00。这是评分者信度，不是组织环境模型分数 | `research-self-governance/C03A-GRT-CARD-RUBRIC.md:9-11,91`；`research-self-governance/C03A-RUBRIC-V0.3.md:7-8,23-26`；`research-self-governance/c03a-reliability/C03A-V0.3-RESULTS.md:5-21,25-27` | 不能说组织理解其环境，也不能说模型不足；不能把 κ=1.00 当组织卡分或效度 |
| **I2 双环学习** | 组织改变自身规则，且每次改变有 kill criterion 与成本账 | **PARTIAL** | RULE-LEDGER 有 9 条规则变更，逐条列失败源、预期行为变化、kill/review criterion；但属维护者文档变更，无逐条成本账。H124 四格共用同一旧 system persona，因果读数撤回；P2 pilot 的 nn/ll token=0.251×，但 T1-ll 单跑占 ll 总 token 的 72%、重复 run 低 8.8×，替换后 0.70×、墙钟 1.007×；确认批 45/240 中止、无盲评标签 | `dsh-superop/docs/RULE-LEDGER.md:3,5,7-21`；`dsh-superop/CHANGELOG.md:59-80,7-22`；`research-bureaucracy/REPORT.md:168`；`research-bureaucracy/P2-PILOT.md:8,33,43-46`；`research-bureaucracy/P2-STATUS.md:7-12,21-22` | 不能说双环学习闭环或规则变更带来效果/省成本；不能把规则存在、机制测试或 pilot 当学习成效 |
| **I3 新异泛化** | 对未见任务族给出组织级解决，而非记忆化 workflow 复述 | **UNKNOWN** | 未见任务族测试 0 项；C06B v4 只有 48 个 `3*n+5` 简单算术任务，两臂都 48/48，同一任务族；CALG-03 换 seeds 不是换任务族 | `research-blackboard/c06b/C06B-V4-RESULTS.md:7-14,23-25`；`research-self-governance/publish/heritage-exec/calg01/CALG03-GRID-RESULT.md:5-9,29-31` | 不能声称组织会迁移/泛化，也不能声称它只会复述；没有迁移测试 |

## 2. 逐代理展开

### L1 成员更替同一性 — UNKNOWN

- 本次核到的材料里，只有纲领给出了 L1 口径；没有成员名册、同一组织的换血事件（>50%），也没有换血前后 charter/目标/规则的版本对照（`research-org-forms/DIRECTION-CHARTER.md:27`）。
- C06B 的 worker 是每次任务新 fork 的子会话；C06b v4 两臂各 1 父+3 子完成 48 题，角色分工不是成员换血（`research-blackboard/c06b/C06B-V4-RESULTS.md:9-14`）；BLACKBOARD-ROW 的 1 父+3 子、12 题同理（`research-blackboard/c06b/C06B-BLACKBOARD-ROW-RESULTS.md:26`）。
- 因此这是**证据缺项**：不能说 PASS，也不能说 FAIL；不能把 0 条记录折算为 0 分。持久化的规则文档由维护者持有，不能替代“换血后组织身份仍连续”的观测。

### L2 扰动吸收 — PARTIAL

- **最强的机制读数来自 CALG-01，但仅限小世界**：8 个数值单元、24 期、每期容量 64、延迟 L=2、快速通道每期 K=2、阈值 θ=4；30 个 seeds 全跑。D（延迟全报）平均 drop recovery lag 1.617 期、loss 30.229 容量单位；A（algedonic）0.225 期、loss 5.299；F（理想即时全报）均为 0。A 相对 D 损失减少 82.47%，`loss_A < loss_D` 为 30/30（`CALG01-RESULT.md:14,18-36`）。
- **CALG 的口径限制**：它是无 LLM、无人为成员死亡的确定性分配模型；“恢复”指向下冲击后中央估计与分配的修正，不是成员故障/被移除/被注入错误后的自我修复，也没有人的 watchdog 对照（`CALG01-RESULT.md:45-47`）。F 是理想上界，不是可部署臂；A 是机制信号，不是组织能力律。
- **CALG 后续保留了失败**：CALG-02 已跑 36 格×30 seeds=1080 worlds，但为 **INVALID-GRID**：L=0 格数实为 9 而断言硬编码为 12，且 θ=8 的预期标签与 CAPPED 优先级冲突；这不是 GO/REFUTED 的机制判定（`CALG02-GRID-RESULT.md:9-14,26-31`）。CALG-03 在新 seeds 31..60、1080 worlds 上 H1–H4 全真，18 CAPPED/12 GO-CELL/6 NO-ADVANTAGE，L∈{2,3}×θ∈{4,6} 的 12/12 格 GO；这是外样本确认，不是独立算法复现（`CALG03-GRID-RESULT.md:9,15-25,35-37`）。它们扩大的是机制图景，不改变“不是组织”的结论。
- **C06B 的告警不是成员修复**：C06B-01 整组 **REFUTED**（15/16，C10 的 alarm measured 65574 ≠ rootBefore+两子最终 75342；见 `research-blackboard/C06B-CONTROL-LOOP-RESULT.md:10,20-29,46`），不能把同跑“黑板 8/8、一次 alarm/inject/ACK”写成完整闭环通过。C06B-02 是新预注册的 settled-only 变体，单次 E2E 18/18：子未结算时 defer，之后才 emit；但它是会计快照，不是自动修复，且若子永不 `turn/end`，告警会无限延后（`research-blackboard/C06B-CONTROL-LOOP-02-RESULT.md:10,32-38,58,62-63`）。
- 所以 L2 只到 PARTIAL：有“扰动—快速通道—恢复”的确定性机制信号，以及“根 ACK 告警后继续”的单次记录；缺的是成员故障/移除/错误注入后的自修复（无需外部重置）与人工 watchdog 对照。

### L3 代谢 — PARTIAL

- **可测的消耗、产出、结构确实存在，但“在预算内持续运行”被反例击中**。C06B-01：cap=60000，首次越阈 measured=65574，最终观测总量 96327（root 40299+两子 56028）；C06B-02：cap=60000，measured=85113，最终总量 106114；两次均 exit 0、8/8 任务完成、结构未解体（`C06B-CONTROL-LOOP-RESULT.md:17-29`；`C06B-CONTROL-LOOP-02-RESULT.md:17-28`）。这是“越 cap 后仍继续”，不是“在预算内维持”。
- 纲领的 falsifier 是“预算击穿即解体”；这两次没有解体，故该后果未被观察到。但这不等于 L3 通过：L3 的肯定条件“预算内持续运行”已经为假；不能用“尚未解体”替换“在预算内”。且 cap 是告警阈值/快照口径，不是硬预算上限，`settledOnly` 默认 false（`C06B-CONTROL-LOOP-02-RESULT.md:62-63`）。
- C06b v4 给出单轮成本与产出：B 臂 189298 tokens、33.1 s，P 臂 436829 tokens、50.7 s，两臂各 48/48；但预注册主判据触发 **CEILING-DROP**，成本差仅探索性，n=1/臂、单模型、48 个简单算术题；结论明确没有黑板质量增益，也不能宣布普遍更省（`research-blackboard/c06b/C06B-V4-RESULTS.md:3-25`；`results-v4.json` 的 `overall`、`results[].tokensTotal`、`results[].elapsedMs`）。BLACKBOARD-ROW E2E 的 37.9 s、12/12 也只证明一次任务树能运行（`C06B-BLACKBOARD-ROW-RESULTS.md:26`）。
- CALG-01 的 24 期、每期容量 64 是数值分配世界的运行，不是资源预算账；A 总服务 1530.701 容量单位、F=1536 只是模型输出，不能替代组织的多期 token/墙钟/预算持续记录（`CALG01-RESULT.md:26-30`）。
- 故 L3=PARTIAL：消耗与产出可测，结构在单次运行后仍在；持续多期、全角色增量成本、预算/墙钟的长期约束均未测，且现有两次 C06B 记录明确越 cap。

### I1 环境模型充分性 — UNKNOWN

- 现有 C03a 工作完成的是**评分工具与信度**：v0.3 用 15 份新样本（10 份构造稿）×2 个盲评 rater，共 105 对评分、105/105 一致，7 指标 3 类 κ 全 1.00；样本含 5 份此前未用的强 H2 原稿、5 份构造中稿、5 份构造弱稿，`O_attr` 已移除计分（`C03A-V0.3-RESULTS.md:5-21`；`C03A-RUBRIC-V0.3.md:7-8`）。
- 这些数字只校准“rater 按 rubric 对文档打分的一致性”；10 份构造稿使高一致率不能外推真实论文/任意设计稿，也不等于 rubric 的效度或组织认知质量（`C03A-V0.3-RESULTS.md:25-27`）。
- 本次没有找到对组织级调节器（例如树预算 monitor、settled-only 控制行）逐槽填写 S/D/G/R/M/O_obs/T 并给出 score7/E/U 的卡；也没有两 rater 的组织级评分。C06B 的 `measured/unsettledChildren/treeCumulative` 是候选字段，但字段存在不等于完成 GRT 登记卡，更不等于环境模型充分。
- 所以 I1=UNKNOWN：没有可报的卡分，也没有可判的 falsifier。既不能写“模型充分”，也不能写“模型不充分”；κ=1.00 不能借代为组织 I1 分数。

### I2 双环学习 — PARTIAL

- **规则改变有书面证据**：`RULE-LEDGER` 记录 2026-12-28 去仪式化变更，9 条规则各有失败源、预期行为变化、kill/review criterion（例如 `silence:gate` 仅在拒答/纠错边界使用、`ps:lint` 只对复杂或跨平台命令预检、写后不回读）。但该账本自述是 former SOP Loop 的历史记录，变更由维护者提出并记录，没有逐条成本账，也没有每条采用/回退后的效果表（`dsh-superop/docs/RULE-LEDGER.md:3,5,7-21`）。CHANGELOG 0.21.0 说新增规则账本、离线行为评测和过程信号，并明确该版不声称模型级行为 A/B 效果；0.23.0 移除研究循环并明确“prompt/packaging change; no model-level effect is claimed”（`dsh-superop/CHANGELOG.md:59-80,7-22`）。
- **不能把 H124 当效果证据**：H124 是 4 题×4 规则条件的 16 个受试会话，核心 16/16 正确、盲评无显式免责填塞；但系统 persona 审计发现 16 个会话的 system prompt 相同且都含旧 0.20.3 完整 SOP Loop persona，四格只在用户消息追加规则文本。原报告已据此撤回“无规则/纯精简”基线解释；因果读数只能降为“在恒定旧 persona 上追加不同规则文本”的探索性结果（`research-bureaucracy/REPORT.md:168`；`research-org-forms/COLLECTIVE-TOOL-FORMS.md:65` 的 H124 条目只引成本，不构成效果证据）。
- **受控 pilot 也不足**：pilot 用 system persona 层 4 题×4 格×1 次，16/16 完成；nn/ll tokens=0.251×、工具=0.276×、墙钟=0.410×，但 T1-ll 单跑占 ll 总 tokens 的 72%，同配置重复 run 为 60212 tokens，与主 run 530425 相差 8.8×；替换后 nn/ll=0.70×、墙钟≈1.007×。作者明确不能据此声称 0.21.0 降成本，且未测 overclaim/falseRefusal、无盲评（`research-bureaucracy/P2-PILOT.md:8,33,43-46`）。
- **确认性批次未到终点**：P2 预注册 20 题×4 格×3 次=240 run，实际启动 45 个后因用户成本质疑中止；45/240 分格不平衡，未生成盲评标签或主终点分析，不能作为 0.21.0 有效/无效证据（`research-bureaucracy/P2-STATUS.md:7-12,21-22`）。
- 所以 I2=PARTIAL：规则确曾变更且有 kill criterion，形成“规则—失败源—预期行为”的记录；但没有有效的前后效果测量、没有逐条成本账，也没有证据表明是组织自身（而非维护者）完成规则改写并据成本/结果决定采用或回退。缺的不是“再写一条规则”，而是一套受控的变更—测量—保留/回退闭环。

### I3 新异泛化 — UNKNOWN

- C06B v4 的任务是 48 个 `3*n+5` 简单算术，两臂全部 48/48；预注册主判据因此为 CEILING-DROP，边界明确说无开放研究质量、无跨任务族迁移（`research-blackboard/c06b/C06B-V4-RESULTS.md:7-14,23-25`）。这不是未见任务族测试。
- CALG-03 用新 seeds 31..60 做外样本网格，检验同一延迟/分配世界的机制图景，不是组织对未见任务族的解决；其独立复核还明确网格只存聚合值，逐 world 来自同实现重放，不是独立算法复现（`research-self-governance/publish/heritage-exec/calg01/CALG03-GRID-RESULT.md:35-37`）。
- C03a 的 15 份校准样本是评分工具的信度样本，不是组织迁移任务。因此 I3=UNKNOWN：无预注册的 train/transfer 任务族划分，无组织级未见任务输出，也没有“记忆化复述 vs 迁移”的判别数据；不能声称会泛化，也不能声称不会。

## 3. S2 能回答的 3 个问题 / 不能回答的 3 个问题

### S2 能回答的 3 个问题

1. **哪些 L/I 信号已经能落到数字，且分母是什么？** 能：CALG-01 的 0.225 vs 1.617 期恢复差（30 seeds×24 期机制模拟）；C06B 的 token/墙钟/任务完成数/告警时点（1 root+2 子单跑）；C03a 的评分者信度（15 份×2 rater）。
2. **哪些“看起来支持”的材料实际不能当支持？** 能识别：C06B-01 整体 REFUTED；C06B-02 只是 settled-only 单跑；CALG-02 INVALID；H124 的因果对比被 system persona 审计撤回；P2 45/240 无确认性终点；v4 成本差是 CEILING-DROP 下的探索信号。
3. **当前缺证据还是已有反例？** 能定位：L1/I1/I3 是 UNKNOWN（缺记录）；L2 缺成员级故障/无外部重置的自修复；L3 的“预算内”已有越 cap 反例且缺长期运行；I2 有规则变更记录但缺有效前后效果与成本账。

### S2 不能回答的 3 个问题

1. **六性中的生命性、智能性是否达标？** 不能：没有任何代理达到 MEASURED 的完整组织层口径，L2/L3/I2 仅到 PARTIAL；L1/I1/I3 为 UNKNOWN；也不能把它们折算成“部分得分”后合成总分。
2. **组织是否比单代理更强、更省、更会学习或迁移？** 不能：C06B v4 单模型单轮且质量天花板，规则变更无有效 A/B，CALG 是另一类确定性模拟；任务吞吐、黑板书 8/8、12/12 及成本差不能替代这些结论。
3. **是否已实现/证明真正同时满足六性的组织形态，或六性整体改善？** 不能：没有组织整体、外样本、长期、全角色成本、独立效度或六性联合测量；本次只给 S2 基线读数和缺项清单，不构成组织有效性声明。

## 4. 若要升级为真实基线，最小缺项清单

1. **冻结对象与分母**：先预注册所谓“组织”的成员名册、边界、存续期、组织级全角色成本口径；哪些会话算成员、哪些只算工具/维护者；每次读数同时给分子、分母、缺失项。
2. **L1 换血同一性**：制造或等待一次 >50% 成员更替，保留换血前/后 charter、目标、规则版本与成员 roster；预注册连续性判据（如关键条款版本不变、目标阈值不变、规则仅按变更程序修改），不要用一次性任务树代替。
3. **L2 自修复**：预注册真实成员故障/移除/错误注入（不是数值需求冲击），定义修好的可观测量与时间窗；必须同时测“无外部重置/无人 watchdog”条件，并与有人值守基线对照；记录恢复者、恢复动作与是否人工介入。
4. **L3 代谢与 L3 falsifier**：至少多期持续运行，保存逐步预算、全角色 token（含父与子、编排与重读）、墙钟、产出与结构状态；预算口径区分告警阈值与硬上限；预注册越界后的合法动作（停、降级、重配置）及“解体”判据，不把“越界后继续”当预算成功。
5. **I1 组织级 GRT 卡**：选一个组织级调节器（如树预算 monitor 或 settled-only 控制行），按 C03a v0.3 逐槽填 S/D/G/R/M/O_obs/T，两个盲评 rater 给出 score7/E/U；只有 M=1 且 T=1 才可称“按 GRT 设计”，κ 只作为信度而不能当成分数。
6. **I2 规则变更闭环**：预注册规则改变的受控前后设计，固定 system persona 与工具面，盲评结果与 overclaim/falseRefusal 护栏；为每条规则记失败源、预期变化、全角色增量成本、kill criterion、实际采用/回退决定；同时记录规则由谁提出、谁修改、依据哪条成本/效果信号。
7. **I3 未见任务族**：先冻结 train 与 transfer 任务族、难度和评分，留出未见族；测组织级输出与单代理基线、记忆化复述基线的差别，报告迁移提升和全角色成本；把“未见任务族”与 CALG 式换种子区分开。
8. **独立复核与新预注册**：上述每项都需新预注册、失败/无效结果保留、原始日志可复算；本次历史材料只能作为仪器校准与缺项地图，不能追改为确认性证据。
