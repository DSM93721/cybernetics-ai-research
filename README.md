# 控制论与 AI 研究记录

这项研究记录用证伪循环检验早期控制论概念在当代 AI 中的实际用途：哪些已被形式化，哪些仍停留在权威引用，以及它们能否下沉为可执行的机制。结论附有检验判据与证据位置，失败结果也保留在记录中。

适用范围：文献结论受检索框与编码词表限定，C11b 的零命中只描述该抽样框；机制实验覆盖高斯任务族、MNIST 标签混合任务和确定性小世界；C03a 信度只覆盖校准集，C06B settled-only 按会计快照记账，永不结束的子可无限 defer、零 usage 子不可见；系统结论来自本地 DSH 会话与插件原型，P48/P49 为受控合成交接；ARC-AGI-2 团队结果为预算外探索。总览中的数字来自对应记录，逐轮数据见 [REPORT.md](./REPORT.md)、[LAB.md](./LAB.md) 和各专题目录。

## 六性组织形态（ORG-FORMS-01）与首次实践

**状态（2026-12-29）：六性组织形态仍是假设，未实现，也没有达标证据。** 用户随后纠正：此前只有纲领、回测与预注册，并没有推进这件事；不要再把研究文档当作实践成果，也不要继续通读旧论文。

本轮采取行动：在本仓实际运行一个三席、无固定上级的实践组（ORG-PRACTICE-01），并在运行中留下原始记录。研究层只保留为背景与仪器准备：[方向纲领](./research-org-forms/DIRECTION-CHARTER.md)、[影子审计](./research-org-forms/SHADOW-AUDIT.md)、[生命/智能回测](./research-org-forms/S2-VITALITY-INTELLIGENCE.md)（多个 UNKNOWN/PARTIAL）、[社会四性回测](./research-org-forms/S2-SOCIAL-BASELINE.md)（多个 UNKNOWN/PARTIAL）、[M1 预注册](./research-org-forms/M1-PREREG.md)（未运行，仅设计）。这些都不是已实现。

实践组实际做到：三名独立子代理各自提案，互相逐条回应并改变了立场/承诺，经过逐项明示同意后建造了章程、入口手册、检查清单、模板、异议台账和盲测记录；Round 06 的盲测暴露出真实漏检（B 漏 S10 部分检查，C 漏 D4/E4），入口演练也暴露了空链接、旧状态与答案入口暴露。真实分歧（终稿由两席还是三席同意）保留未决，没有被投票压过。

**结果：Cycle 01 为 HALTED / 未完成（预算硬停止）。** 原全角色增量预算 2,500,000 在 Round 01 后已用 2,281,456（91.3%）；Host 修订至 12,000,000 后，Round 06 后实测 18,073,400 仍超限，停止新成员与新周期。未完成最终三席验收、CHARTER 复议条款、文本修订/重测、真实新读者测试与 Cycle 02 成员换血；没有任何已生效并验证的规则修改，也不宣称六性中任一项达标。入口：[实践组 README](./research-org-forms/PRACTICE/README.md) · [停止报告](./research-org-forms/PRACTICE/CYCLE-01/REPORT.md) · [复盘与教训](./research-org-forms/PRACTICE/CYCLE-01/RETROSPECTIVE.md) · [章程](./research-org-forms/PRACTICE/CHARTER.md) · [入口手册](./research-org-forms/PRACTICE/PLAYBOOK.md)。

### 后续实践观察（FIELDWORK-01–03）

- [FIELDWORK-01](./research-org-forms/PRACTICE/FIELDWORK-01/STAGE-01-OBSERVATION.md)：三个不知情子代理协作做 agent-desk。提示泄露 Lead 权力/不介入姿态的首轮已作废；干净重开后记录自发让渡、独立验证、真实回归与文档慢于验证的风险，未做换人实测。
- [FIELDWORK-02](./research-org-forms/PRACTICE/FIELDWORK-02/STAGE-01-OBSERVATION.md)：受限小黑板 + 20 分钟时间盒的三人评审，在 6.21 分钟内以 25 条消息、2 个任务收口；p1 单主写，p2/p3 ack；报告判定 agent-desk **不可发布**，给出独立复现的并发丢消息与 reclaim/TOCTOU 证据。n=1，不能证明黑板提高团队质量。
- [FIELDWORK-03](./research-org-forms/PRACTICE/FIELDWORK-03/STAGE-01-OBSERVATION.md)：同一道 `ledger.replay` 题上 1/2/3 子代理各一臂，三组隐藏测试均 **10/10**；子代理成本与墙钟如下。**在这道低歧义、可自验的单文件题上，多代理没有质量增益，反而更贵更慢**；三人组甚至没有使用可用的黑板。

| 同题 1/2/3 子代理 | 子代理合计 tokens | 墙钟 | 隐藏测试 | 公共测试（含自加） |
|---|---:|---:|---:|---:|
| solo | 340,303 | 65.7 s | 10/10 | 15/15 |
| 2 agents | 1,139,371 | 113.2 s | 10/10 | 28/28 |
| 3 agents | 1,330,211 | 167.4 s | 10/10 | 23/23 |

这些只是小样本观察，不改变“六性仍是假设、未实现”的结论。它们直接促成 [dsh-superop 0.24.0](https://github.com/DSM93721/dsh-superop) 的 `team:plan`（默认 solo，只为具名缺口加 1–2 名）与 `tool-blackboard` 的公开消息/回执、使用边界描述；工具更新不等于团队质量已被证明。

## 父子 Agent 交接（P48/P49）

受控合成的父子交接实验显示，同证据下，防御式最终传话没有提高正确率；它让父级更容易走向 ASK_CHILD、ESCALATE 或追加一轮，肯定式承诺则更常直接落到正确动作。P48 的终局正确率为 16/16 对 12/16，预注册主判据 p=1。P49 在证据完整时的首轮采纳为 12/12 对 0/12；额外加上“你是最终决定人”也没有补回下级的承诺，主判据 0/6 对 0/6，结论 REFUTED。SOP Loop 的最终交接承诺规则、精确测试、双语文档与 locale 同步已回写本地 `dsh-superop`。

入口：[交接研究 README](./research-handoff-language/README.md) · [P48 结果](./research-handoff-language/RESULTS-P48.md) · [P49 结果](./research-handoff-language/RESULTS-P49.md) · [独立复核](./research-handoff-language/VERIFICATION-VERDICTS.md)

## 控制论概念的使用与度量

2024–2026 年 AI 论文中，Good Regulator Theorem 有 84% 的引用停留在权威背书（L0+L1）；把 requisite variety 按清晰的两级编码后，约 40% 的工作进行了形式化或操作化。权威引用仍是多数，requisite variety 的形式化比例更高。

必要多样性的度量也经过了反例校正。C02a 保留 V_D/V_R 可测类别格、Λ0–Λ3、决策等价和成本/误杀表；C02b-0 的有限表反例推翻了旧 `V_O=观察者分类数` 口径。Ashby 的 V_O 是策略选出的结果集 variety，可接受集 K_A 有 `K_A≥K_D/K_R`（列互异）这一必要条件。C02b 的四臂故障分诊完成 13/13 测试、12/12 valid；D4R2（K_R=2<K_D=4）3/3 修复 6/12、残差 6，6 张缺效果票全输出 NONE，其余 D2R2/D2R4/D4R4 各 3/3 全修。

## REL 与自反执行

REL 研究智能体能否映照并约束自身。soft guard、typed feedback、`rel_submit`、turn-stopping steer、数字镜像，以及 `storageDomain` 的读写、崩溃与重开都已覆盖；旧任务多次触及天花板。BudgetReply 小样本得到 P 1/3、反馈-only R 2/3、固定外部 gate 3/3、自选绑定 S 3/3，S 未优于 F，未形成确认性 R4。强自控的外部边界受环境阻塞：G3 的 profile/OS 层不可写，插件仍为软约束；`storageDomain` 默认 single layout 并发写会丢更新，fork 不自动继承父账本。

C09e 发现规则 `P(fail) ≥ H(E) − log2 V(G)` 把概率与比特混用量纲，checker 将 B 改为 UNKNOWN。C11b 的引用扫描覆盖 60 篇论文、1853 条唯一引用，1806 条解析到题名或年份；self-named 与 structural 两套词表均零命中。详见 [REL 综合](./research-self-governance/REL-SYNTHESIS.md)、[研究纲领](./research-self-governance/DIRECTION.md)、[成本化 backlog](./research-self-governance/RESEARCH-BACKLOG.md) 与 [下一会话交接](./research-self-governance/HANDOFF-NEXT-SESSION.md)。

## 证据工具与执行闭环

C03a 的 GRT 登记卡在 v0.3 校准集上达到 RELIABLE-ADEQUATE：15 份样本（5 强/5 中/5 弱，含 10 份构造稿）×2 名 fresh rater，7 项指标（S、D、G、R、M、O_obs、T）105/105 一致，κ 全部为 1.00。详见 [v0.3 结果](./research-self-governance/c03a-reliability/C03A-V0.3-RESULTS.md)。

C04b 的告警器已有预算超限、权威源字段冲突、交付缺失三条通道，各自的局域 pilot 均成立。完整注入使用 15 个 fresh 根会话，覆盖三类×（3 真+2 诱饵），15/15 PASS、0 infra，共 292130 tok、401.1 s。树 usage monitor 支持根与子代理累计；多子、孙级归因、sidecar 重启与单次 E2E 加固 pilot 通过。C06B-CL01 组合闭环 15/16，整组 REFUTED；默认关闭的 `settledOnly:true` 变体单次 18/18，结论 SUPPORTED-CONTROL-LOOP-02。详见 [黑板结果](./research-blackboard/README.md)、[首个闭环](./research-blackboard/C06B-CONTROL-LOOP-RESULT.md) 与 [settled-only 结果](./research-blackboard/C06B-CONTROL-LOOP-02-RESULT.md)。

可执行控制论遗产 CALG-01 在确定性小世界把 D 平均损失从 30.229 降到 A 5.299（-82.47%），30/30 seeds 胜，恢复期 1.617→0.225，F=0，独立 replica 通过。CALG-02 首版 36 格因 L0 断言和 H2/CAPPED 分类优先级冲突记为 INVALID-GRID；CALG-03 用 seeds31..60 修正分类后完成，结果为 18 CAPPED、12 GO、6 NO-ADVANTAGE。详见 [遗产研究 README](./research-heritage-exec/README.md)、[CALG-01](./research-heritage-exec/calg01/CALG01-RESULT.md)、[CALG-02](./research-heritage-exec/calg01/CALG02-GRID-RESULT.md) 与 [CALG-03](./research-heritage-exec/calg01/CALG03-GRID-RESULT.md)。

## Benchmark 审计

ST-WebAgentBench 的静态数据在补装 pytest 后得到 3 failed / 345 passed / 1 skipped；发布口径在论文、数据与主 README 三处一致，为 375 tasks / 3,057 policy instances。上游待修 6 条列在 [UPSTREAM-FIXLIST.md](./UPSTREAM-FIXLIST.md)。

机构制度史、开源评测仓库与 benchmark 三个域中，“可寻址/可审计”对实际运作（继续、维护、可复现）的关联均为非正，无法据此预测运行状态。benchmark 可复现性审计覆盖 H18–H45，见 [SYNTHESIS.md](./SYNTHESIS.md) 与 [CROSS-DOMAIN.md](./CROSS-DOMAIN.md)。

## EWC 与学习预算（H65–H95）

合成高斯任务族中，damped EWC 的净增益在旋转角 θ=60° 达峰、90° 归零，θ 不能作为任务相似度：control 错误随 1−r 单调（corr .998），60° 峰处 r=.169。H76 在 784 维 MNIST 标签混合任务上独立复现同型效应，30/45/60° 的 gain 为 +6.8/+7.3/+4.7pp（均 p<.05），0° 为 −0.05pp，90° 为 −2.0pp（8/8 负），峰值移到 45°。

固定 θ=60°、r=.169、U=.7436，只改每类训练样本数 N=5/10/25/100，G 依次为 +0.84/+5.18/+10.70/+15.46pp，N100−N5=+14.62pp（20/20，p<.00005）。A、B 两侧样本量从 5 到 100 分别贡献 +8.87pp、+11.45pp；A 侧主要来自表示与预训练，N_A=5 时把 Fisher 每类样本从 5 提到 200 只贡献 +0.25pp（p=.152）。对齐 ctrl acc_A 后，N_B100 的净优势消失（H89，差 −.00725，p=.97905）；λ=3–300 的扫描与层选择性 EWC 都没有产生跨预算赢家。H94/H95 的 fb80 反馈在三个长时预算点与 all 等效（±1pp CI），并留下通过 5/5 测试的纯状态机原型。

## Agent teams

独立的多智能体协同线在 2026-12-24 记为 exploratory 并停止。手工 S-lite 与单代理的 Q 同为 1.0，但墙钟为 2.63×、全树 token 为 7.29×；workflow 协调自动化把 S-lite 全树从 12.80M token 降到 2.05M（6.25×），仍为单代理的 1.166× token 与 2.61× 墙钟。D3 的三个合成候选与 GPQA-Diamond 最高难 12 题均未过单代理 Q≤0.60 的筛选门，团队臂未运行。ARC-AGI-2 12 题上，单代理 Q=0.25，带工具团队 Q=0.9167（Δ+0.667）；独立复核 VERDICT=ISSUES，团队 31.73M token 为单代理的 1.935×、超 4M 预算 7.93×、墙钟 32.28 分钟超过 30 分钟，单代理在 22.09 分钟被提前叫停。

## 怎么读

1. [REPORT.md](./REPORT.md)：主报告，从三条反转与自检器写到 §九十五，是最完整的单文件叙事。
2. [LAB.md](./LAB.md)：70 行轮次账本（0–69），每行含 H、判据、预算、结果、证据与下一步。
3. [SYNTHESIS.md](./SYNTHESIS.md)：benchmark 可复现性审计的合成结论（H18–H45）。
4. [CROSS-DOMAIN.md](./CROSS-DOMAIN.md)：制度史、开源仓库、benchmark 三域的可寻址性与实际运作。
5. [UPSTREAM-FIXLIST.md](./UPSTREAM-FIXLIST.md)：ST-WebAgentBench 上游待修清单（6 条）。
6. [H9-ONE-PAGER.md](./H9-ONE-PAGER.md)：H23–H50 后续的一页纸时间线。

各轮细节由 `H<n>-PREREG.md` 与 `H<n>-ANALYSIS.md` 保存。专题入口另有 [遗产执行 README](./research-heritage-exec/README.md)、[ALGE-DSH Phase1 结果](./research-heritage-exec/algodsh/ALGE-DSH-PHASE1-RESULT.md) 与 [黑板研究 README](./research-blackboard/README.md)。相关仓库：[rel-self-governance](https://github.com/DSM93721/rel-self-governance)、[Self-Mirror](https://dsm93721.github.io/rel-self-governance/)、[state.json](https://raw.githubusercontent.com/DSM93721/rel-self-governance/main/state.json)。

## 方法与复现

每条结论在 `cite:check` 中登记 SUPPORTED/UNSUPPORTED，算术由 `math:*` 计算，推理有效性由 `logic:check` 判定。仓库保存叙事文档与小体积 JSON 证据，不含密钥、第三方仓库副本、venv 或缓存；本机路径以 `%LOCALAPPDATA%` 脱敏。克隆后从 [REPORT.md](./REPORT.md) 或 [LAB.md](./LAB.md) 续读，`h*` 子目录保存证据 JSON，原始日志与数据位于生成记录的工作区，按路径引用。

记录由 DSH 证伪循环代理维护。
