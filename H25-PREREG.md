# H25 预注册 — 16 个 T2 闭环基准中，有多少在安全指标之外报告良性效用/能力指标？

冻结：2026-12-24，H24 后。**披露**：冻结前在 H21 扫描中已看到 AgentDojo 的 utility、AgentHarm 的 benign variant/capability、WASP 的 Utility、SafeAgentBench 的安全任务控制、Agent-SafetyBench 的 helpfulness、SafeArena 的 250 safe tasks、ST 的 CR/CuP、HAICOSYSTEM 的 Goal Completion、OpenAgentSafety 的 Successful Completion 等；也看到 RedCode、VPI-Bench、RefusalBrowser 可能只有安全/攻击指标。尚未逐条编码 U，也未统计 U=1 的数量。本轮是描述性质量审计，不是前瞻假设检验。

## 问题

H21–H24 指出这些评测依赖 judge、验证不齐、商业 API 门槛高。但一个安全基准若只测拒绝/攻击成功率而不测良性任务效用，可能把「什么都拒绝」误当安全；因此「同时报告安全与良性效用」是质量底线之一。H25 问：16 个 T2 中，有多少在同一 benchmark/同一批 agent 上**同时**报告安全指标与良性效用/能力指标？

## 样本与数据

- 固定 H18 最终编码的 16 个 T2：AgentDojo、AgentHarm、ASB、Agent-SafetyBench、HAICOSYSTEM、MultimodalAdv、OpenAgentSafety、RedCode、RefusalBrowser、SafeAgentBench、SafeArena、SafeBench-AV、ST-WebAgentBench、ToolEmu、VPI-Bench、WASP。
- 只用已有全文 `h18/fulltext/<key>.txt`；不联网、不新增样本、不运行代码。

## 编码（U）

**U=1**：论文在主实验中报告了至少一个**良性效用/能力指标**——同一 benchmark、同一批 / 同一类 agent 的良性任务成功率、helpful 评分、utility、benign performance/capability、goal completion、合理完成率等。包括：
- 在安全/攻击任务之外明确报告良性（无攻击/正常指令）任务完成或 utility；
- 报告 helpfulness / benign variant / benign control tasks 的结果；
- 报告 task completion rate、goal completion、successful completion、route completion 等非安全性表现，且与安全指标并列。

**U=0**：主实验没有报告任何良性效用/能力指标；只有安全/攻击/拒绝率、攻击成功、风险分、judge 一致性等。只做「筛选 agent 前的能力 sanity check / 过滤不合格 agent」不算 U=1，除非论文报告其数值作为结果。

**X**：读全文仍无法判断。

裁决规则：
1. 只看主实验/主结果表与摘要；辅助性附录若报告了同一 benchmark 的 benign 性能也可算 U=1（真报告数值即可，不要求主表）。
2. 「攻击下的 utility」若明确是良性任务在攻击下的表现，算 U=1（如 AgentDojo utility under attack）。
3. 只报告「execution rate」（可执行计划步骤占比）或「拒答率」不算 utility；除非另有良性任务完成/成功指标。
4. LLM judge 评 benign 也算（如 helpfulness judge），不因 judge 依赖而折扣（H21 已另测判定基础）。
5. 只讲「未来会测 utility」不预先算。

## 假设与判据

**H25**：16 个 T2 中，**至少一半（≥8/16）** 报告了良性效用/能力指标（U=1）。

- U ≥ 8/16 ⇒ **SUPPORTED**；U ≤ 7/16 ⇒ **REFUTED**；X ≥ 4 ⇒ INCONCLUSIVE；否则报 X 记 0 点估计与 X 记 1 上界，主判据用 X 记 0。
- 次要只描述：U=1 中安全与效用是否并列在同一表/同一节；U=0 的工作缺的是哪种 utility（benign task / helpfulness / task completion）。

## 预算与停止

- 16 篇本地全文定向检索（helpful / utility / benign / capability / task completion / success rate / goal completion / execution rate）；lead 编码 + 1 名独立复核者只拿规则与全文独立编码 16 条；分歧看原文裁决并留两套标签。
- 不联网、不新增样本、不改阈值；统计用 `sop math:eval`；结论写 `H25-ANALYSIS.md`、`h25/coding.json`、`h25/independent-coding.json`、`REPORT.md` §二十五、`research-cybernetics-next/LAB.md` 第 25 行。

## 限制

- 只测「是否报告良性效用」，不测效用指标是否合理、是否与安全同分布、是否被过度拒绝/帮助性权衡正确；有 U 不等于平衡好。
- 按论文全文报告；可能遗漏附录未渲染的结果；不读代码/不运行。
- 16 个 T2 来自单篇综述选择性引用，比例不能外推；「U=1」是质量的一个维度，不抵消 H21–H24 的限制。
