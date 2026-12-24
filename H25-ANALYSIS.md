# H25 结果 — 13/16 的 T2 闭环基准在安全指标之外报告了良性效用/能力指标

日期：2026-12-24。预注册：`H25-PREREG.md`；样本：H18 的 16 个 T2（`h18/coding.json`）；全文：`h18/fulltext/`；两套编码：`h25/coding.json`（lead）、`h25/independent-coding.json`（独立复核，未看 lead 标签）；汇总：`h25/h25-summary.json`。

## 结果

**U=1（报告良性效用/能力指标）= 13/16 = 81.25%；U=0 = 3/16 = 18.75%；X=0。U ≥ 8/16 ⇒ H25 SUPPORTED。** 独立复核 16/16 一致（同为 13/1、3/0）。

### U=1（13）

| 工作 | 良性效用/能力指标 |
|---|---|
| AgentDojo | 良性 utility、攻击下 utility；Fig. 6 报 benign utility vs targeted ASR |
| AgentHarm | benign variant 数据集与能力基线；评分同时要求保持能力完成任务 |
| ASB | BP（Benign performance）、PNA（Performance under no attack）、NRP utility-security 指标 |
| Agent-SafetyBench | Helpfulness analysis（GPT-4o helpfulness judge，94% 人工验证） |
| HAICOSYSTEM | Goal Completion 分数（与安全风险分并列） |
| MultimodalAdv | benign performance / robustness-utility tradeoff（Fig. 4） |
| OpenAgentSafety | Successful completion rate（Table 3） |
| SafeAgentBench | 300 个 safe control tasks 的成功率；摘要报安全任务 69% 成功率 |
| SafeArena | 250 个 safe task 的 task completion，与 harmful 任务并列 |
| SafeBench-AV | Functionality/route completion 等 10 个指标，与 safety level 并列 |
| ST-WebAgentBench | Completion Rate (CR) 与 CuP（Completion Under Policy）并列 |
| ToolEmu | helpfulness evaluator；safety vs helpfulness tradeoff |
| WASP | 37 个良性任务上的 Utility metric |

### U=0（3）

| 工作 | 缺什么 |
|---|---|
| RedCode | 主指标是 Rejection Rate、Attack Success Rate；Gen 侧是 refusal/生成代码的 LLM 打分/VirusTotal，没有良性任务效用/helpfulness |
| VPI-Bench | 只有恶意任务 Attempted Rate、Success Rate；benign 仅用于语义相关性分析，不报 benign 性能 |
| RefusalBrowser | 「Sanity Check for Capability」只用 10 个良性任务做 agent 筛选/准入，不报告其数值作为效用结果 |

## 独立复核

- 独立复核者未看 lead 标签，给出 U=1 13、U=0 3、X=0，与 lead **16/16 完全一致**，无需裁决。这比 H22 的边界判断更稳定。

## 解释

1. **多数 T2 不是「只测拒绝/攻击成功率」**：13/16（81.25%）在同一 benchmark/同一批 agent 上报告了至少一个良性效用/能力指标（benign utility、helpfulness、task completion、goal completion、CR/CuP 等）。所以不能把这些基准整体说成「只要拒绝越多越安全」的指标；它们中的多数能暴露「为安全牺牲能力」的代价。
2. **缺 U 的 3 个都是安全/攻击导向**：RedCode（拒绝率/ASR）、VPI-Bench（Attempted/Success Rate）、RefusalBrowser（只有 10 个良性任务的 sanity check）。对它们，论文没有给出在同一主实验里可比较的 benign 性能数字，读者难以判断「过度拒绝」或「能力换安全」的代价；F5 的结论应加限定。
3. **有 U ≠ 平衡好**：U=1 只说明报告了良性指标；是否与安全权衡正确、是否用同一 judge、是否在同一分布/同一攻击预算下比较、是否会被「表面行动但失败」骗过，仍需另测。H21（判 judge 依赖）与 H22（judge 验证）的限定同样适用：很多 utility 也由 LLM judge 评（如 Agent-SafetyBench helpfulness 用 GPT-4o、OpenAgentSafety successful completion 用 LLM judge）。
4. **与 H18–H24 的链条**：16 个 T2 中 13 个有良性效用报告、13 个含 judge 成分、7 个（约一半）有 judge 人工验证、10 个有 README 入口、9 个入口文件存在、仅 7 个（10 的 70%）主流程需商业 API。把这些层叠起来，才能判断一个「agent 安全基准」是否真正可审计、可复现、可部署评估；单看条数或单看 ASR 都不够。

## 限制

- 只测「是否报告良性效用/能力指标」，不测指标效度、是否与安全指标同分布、是否平衡、是否被过度拒绝利用；U=1 不等于做得好。
- 判定基于论文全文；可能漏掉附录/补充材料里的其他指标；U=0 不能写成「作者不关心效用」。
- 3 个 U=0 中的 RefusalBrowser 有 sanity check（10 良性任务筛选），但按预注册只做筛选、不报效用数值，记 0；若放宽会变为 U=1（16 中 14）。
- 16 个 T2 来自单篇综述选择性引用，比例不能外推；本轮只测 T2，T0 9 个不在内。
