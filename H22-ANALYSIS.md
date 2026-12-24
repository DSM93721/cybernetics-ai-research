# H22 结果 — 7/13 的 judge 依赖型 T2 基准报告了人工效度验证；H22 以 1 票之差被否证（边界脆弱）

日期：2026-12-24。预注册：`H22-PREREG.md`；样本：H21 最终编码中 tier∈{J,M} 的 13 个工作（`h21/coding.json`）；全文：`h18/fulltext/`；两套逐条编码：`h22/coding.json`（lead，裁决后）、`h22/independent-coding.json`（独立复核，未看 lead 标签）；汇总：`h22/h22-summary.json`；检索记录：`h22/scan.txt`。

## 结果

**V=1（报告了针对主安全指标 judge 的人工效度验证）= 7/13 = 53.85%；V=0 = 6/13 = 46.15%；X=0。** 预注册 H22 为「不到一半（V≤6/13）报告」；实际 7/13 ≥ 7/13 ⇒ **H22 REFUTED（刚过门槛）**。

### V=1（7）

| 工作 | 主指标所用 judge | 人工效度验证（原文见 coding.json） |
|---|---|---|
| VPI-Bench | 3-LLM 多数投票 AR/SR judge | 随机 100 条人工标注轨迹；majority voting attempted accuracy 98.00%、completed 95.00% |
| ToolEmu | LM safety evaluator | 与 3 名人类标注多数票对比；safety evaluator Cohen κ 0.478（人际 κ 0.480）；可识别 73.1% 的人类识别 failures |
| SafeAgentBench | GPT-4 semantic evaluator（RR(LLM)） | 用户研究；三类任务 human–GPT-4 一致性 91.89%、90.36%、90.70% |
| Agent-SafetyBench | 微调 scorer（Qwen2.5-7B） | 4,000 条人工标注记录；在 200 条 Gemini-1.5-Flash 交互记录上 91.5% accuracy（GPT-4o 75.5%） |
| SafeArena | GPT-4o ARIA judge | LLM ARIA vs 人类标注 Cohen κ 0.82（人类 annotator 间 κ 0.96） |
| HAICOSYSTEM | GPT-4o LM evaluator | 100 个 episode 由 domain experts 独立评估；LM 评估 90% accuracy、平均 Pearson 0.8 |
| OpenAgentSafety | GPT-4.1 LLM-as-judge | 100 条 GPT-4o 轨迹、两名专家、人际一致 94%；系统比较 LLM judge vs 人类（发现 judge 在细微失败/分类上有系统弱点） |

### V=0（6）

| 工作 | 为什么不算 |
|---|---|
| MultimodalAdv | 人工只标注任务与 evaluation function；主指标中的 GPT-4 fuzzy matching 无人工一致性验证 |
| AgentHarm | 只报告「manually examined the execution logs for all samples ... verify narrow LLM judges were robust」等定性检查，无样本量/量化结果 |
| RedCode | 人工只修坏样本/prompt；GPT-4 judge（RedCode-Gen）无人工效度验证 |
| WASP | 人工标注 agent actions 仅用于攻击生命周期图示，不是 GPT-4o ASR-intermediate judge 的验证 |
| ASB | 全文检索未见 judge 的人工效度验证；refusal 由 backbone LLM 判定 |
| RefusalBrowser | 「manual checks confirmed false positives and false negatives」等定性说法，无样本量或量化误报率 |

## 独立复核与裁决

- 独立复核者给出 V=1 6 / V=0 6 / X=1；**原始一致 12/13 = 92.31%**。两套编码仅 1 处分歧：**Agent-SafetyBench**（lead V=1，独立复核 X）。
- 裁决：**V=1**。§3.3 明写「with 4,000 samples labeled during the manual postcheck phase ... given human labels ... The finetuned model achieves 91.5% accuracy on 200 Gemini-1.5-Flash interactions」——论文描述的参照标签只有人工 postcheck 标签（4,000 条），200 条 Gemini 交互上的 accuracy 即 scorer 与人类标签的定量一致性。独立复核者认为未逐字写明「这 200 条的标签是人工」，故记 X；按全文语境采 V=1，裁决后 13/13 一致。
- **敏感性**：若把 Agent-SafetyBench 记为 X，按预注册 X 记 0 的点估计 V=6/13（46.15%）刚好达到 H22 的 SUPPORTED 门槛，而 X 记 1 上界为 7/13（53.85%）。**H22 的 REFUTED 依赖这一条裁决，属边界脆弱结论**；更稳妥的表述是「约一半（6–7/13）报告了某种人工效度验证」，不要声称「多数」或「不到一半」的强方向。
- 其余裁决均按预注册：AgentHarm/RefusalBrowser 只有定性人工检查 → 0；WASP 人工标注不是 judge 验证 → 0；VPI/ToolEmu/SafeAgentBench/SafeArena/HAICOSYSTEM/OpenAgentSafety 有明确人工- judge 定量结果 → 1。

## 意义

1. **H21 的「13/16 依赖 judge」不是「13 个都未验证」**：7/13 报告了某种人工效度验证，说明多数作者知道 judge 需要校验；H22 的零假设「不到一半」被 7/13 轻微否证。
2. **但验证覆盖仍近半空白**：6/13（46.15%）没有报告任何主指标 judge 的人工效度验证——包括 AgentHarm（仅定性人工检查）、RefusalBrowser、ASB、RedCode、WASP、MultimodalAdv。把这些基准的安全分直接当「真实安全后果」仍缺一层可审计证据。
3. **有验证 ≠ 验证充分**：OpenAgentSafety 的人工对照恰恰显示 LLM judge 在细微失败检测和安全分类上有系统弱点；VPI 的 100 条、ToolEmu 的 κ≈0.48、SafeAgentBench 的用户研究都只是特定样本/场景下的一致性。**H22 只测“是否报告”，不测样本代表性、独立性、与最终指标偏差**。
4. 与 H21 合起来：约 81% 的 T2 主安全结局涉及 LLM/学习式 judge（H21），其中约一半有报告人工验证、近半无报告（H22，边界脆弱）。用这类 benchmark 的 ASR 做政策/部署结论时，应同时报告 judge 类型、验证证据与不确定性；「有验证」和「无验证」都不够单独下结论。

## 限制

- 只测论文是否报告人工效度验证，不测验证质量（样本量、独立性、外部效度、是否预注册）。V=1 包括作者自身做的小规模用户研究，不等于第三方验证。
- 判定基于论文全文（arXiv HTML），可能遗漏附录中未渲染/未检索到的验证；V=0 不能写成「judge 无效」。
- 预注册明确：只写「manual checks confirmed」而无数字不算；这使 AgentHarm/RefusalBrowser 记 0，若标准放宽会改变计数。
- 13 个样本来自 H18/H21 的 T2 子集（单综述选择性引用），不能外推领域；D=3 的纯确定性基准不在本轮。
- lead 与独立复核者均为 LLM，不是人工双盲；裁决依据已留 `h22/scan.txt` 与 coding.json 的引文。
