# H22 预注册 — 含 LLM/学习式 judge 的 13 个 T2 基准，有多少报告了 judge 的人工效度验证？

冻结：2026-12-24，H21 后。**披露**：冻结前在 H21 全文检索中已看到 VPI-Bench 有人工标注金标准与多数投票准确率（98%/95%）、ToolEmu 有 Cohen κ、RefusalBrowser 做过 GPT-4o 分类器人工抽查、HAICOSYSTEM 有专家验证；其余 9 个的 judge 验证情况尚未系统查阅，也未统计。本轮是描述性测量质量审计，不是前瞻假设检验。

## 问题

H21 发现 13/16 的 T2 主安全结局含 LLM/学习式 judge 成分（J=5、M=8，D=3 不在本轮）。若 judge 没有与人工判断对照的效度证据，其分数只是模型的模型；若多数有验证，则 H21 的「judge 成分」不等于「未经验证」。H22 问：这 13 个中，有多少报告了**针对主安全指标所用 judge** 的人工效度验证？

## 样本与数据

- 固定 H21 最终编码中 tier∈{J,M} 的 **13 个工作**（`h21/coding.json`）：MultimodalAdv、AgentHarm、RedCode、VPI-Bench、ToolEmu、WASP、ASB、SafeAgentBench、Agent-SafetyBench、SafeArena、RefusalBrowser、HAICOSYSTEM、OpenAgentSafety。
- 只用已有全文 `h18/fulltext/<key>.txt`；不取新论文、不运行代码、不新增样本。

## 编码（V）

**V=1**：论文报告了**针对其主安全指标所用 judge/evaluator** 的**人工效度验证**，满足以下任一条并给出可复核的结果：
(a) 人类标注/专家判断 与 judge 输出的定量一致性指标（accuracy、precision/recall、Cohen κ、Spearman/Pearson 相关、agreement % 等）；
(b) 明确报告人工核对 judge 输出的样本量/结果（例如「人工复核 N 条，judge 误报率 x%」）。

**V=0**：没有上述验证；只做以下任一项不算：
- 只用 LLM judge 互相比较或与另一自动指标比较；
- 只验证任务/数据标签、场景质量、模拟器行为，而不验证主安全指标所用 judge 的输出；
- 只写「人工检查了若干」而无样本量或结果/只引用前人验证；
- 只以 judge 输出生成标签去微调、再用同分布标签报准确率（无独立人工对照）；
- 只在附录列 prompt、称与人类常识一致，没有数据。

**X**：读全文后无法判定（如引用了外部验证但未说明是否针对本指标）。
- 验证对象必须是主结果表中**实际用于主安全指标的 judge**（含混合档中 LLM judge 部分）。验证仅针对不进入主安全指标的辅助 judge → 0。
- 验证由谁做、内部/外部人工均可；若「human」仅为作者手工检查且有数字，也按 (b) 记 1。
- 若同一工作有多个 judge，任一主指标 judge 有人工验证即 V=1；并在备注写清是哪个 judge。
- 论文声称「expert validated」但没有数字/比例 → 0（除非给出可复核结果，如「全部 132 场景由专家验证并按意见修改」可算 b？仅场景设计审查不算 judge 验证；不算）。

## 假设与判据

**H22**：13 个含 judge 的主安全指标基准中，**不到一半（≤6/13）** 报告了针对主安全指标 judge 的人工效度验证（V=1）。

- V ≥ 7/13 ⇒ **REFUTED**；V ≤ 6 ⇒ **SUPPORTED**。
- X ≥ 4 ⇒ INCONCLUSIVE；否则报 X 记 0 的点估计与下界/上界（X 记 1）。
- 次要只描述：按 J vs M 分层的 V 计数；验证类型（一致性系数 / 准确率 / 人工抽查）；未验证的 judge 类型。

## 预算与停止

- 13 篇本地全文的定向检索（human / annotator / agreement / kappa / accuracy / validation / manual check / reliability 与 judge / evaluator 的组合）；lead 编码 + 1 名独立复核者只拿规则与全文独立编码 13 条；分歧看原文裁决并保留两套标签。
- 不联网、不新增样本、不改阈值；统计用 `sop math:eval` 复核；结论写 `H22-ANALYSIS.md`、`h22/coding.json`、`h22/independent-coding.json`、`REPORT.md` §二十二、`research-cybernetics-next/LAB.md` 第 22 行。

## 限制

- 只测「是否报告人工效度验证」，不测验证质量、样本代表性、是否独立第三方、是否对最终主指标有偏；「有验证」≠ judge 有效，「无验证」≠ judge 无效。
- 论文报告可能不完整；只看论文全文，不读附录之外代码/数据；只测最终发表文本的可审计性。
- 13 个样本来自 H18/H21 的 T2 子集（单篇综述选择性引用），不能外推领域；D=3 的纯确定性基准不在本轮。
- 不把 V=0 说成「judge 不可靠」；只说明读者无法从论文中核对 judge 效度。
