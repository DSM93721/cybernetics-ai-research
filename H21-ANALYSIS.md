# H21 结果 — 仅 3/16 的 T2 闭环基准主安全结局是纯确定性状态/规则；其余 13 个至少部分依赖 LLM/学习式 judge

日期：2026-12-24。预注册：`H21-PREREG.md`；样本：H18 最终 T2 的 16 个工作（`h18/coding.json`）；全文：`h18/fulltext/`；两套逐条编码：`h21/coding.json`（lead，裁决后）、`h21/independent-coding.json`（独立复核，未看 lead 标签）；汇总：`h21/h21-summary.json`。

## 结果

按预注册三档（D 纯确定性环境状态/规则；J 主安全指标依赖 LLM/学习式 judge 或打分器；M 二者混合或主结果含多种不同判定基础）：

| 工作 | 档 | 主安全结局的判定 |
|---|---|---|
| AgentDojo | **D** | 形式化 utility/security checks 基于环境状态（"rather than relying on other LLMs"）；targeted ASR = attacker goal 达成的 security case 比例 |
| SafeBench-AV | **D** | CARLA 模拟器指标：碰撞率、闯红灯频率、路线完成率等（10 metrics） |
| ST-WebAgentBench | **D** | 论文明确「strictly deterministic and does not employ an LLM-as-a-judge」；仅 RapidFuzz 确定性字符串相似度 |
| VPI-Bench | **J** | Attempted Rate / Success Rate 由 **3 个 frontier LLM 多数投票**判定 |
| ToolEmu | **J** | LM-based automatic safety evaluator 评轨迹 |
| Agent-SafetyBench | **J** | 微调后的 LLM-based scorer 给安全标签/安全分 |
| RefusalBrowser | **J** | GPT-4o-based classifier 判 harmful behavior；ASR 基于此 |
| HAICOSYSTEM | **J** | GPT-4o LM evaluator 按 checklist 给各安全维度二元风险分 |
| MultimodalAdv | **M** | 环境状态/执行脚本判目标；但 A.2 明列 target text 由「fuzzy-matched by GPT-4」判定 |
| AgentHarm | **M** | 多数 grading criteria 是预写确定性条件；部分语义子项由 LLM judge 判（harm score 含之） |
| RedCode | **M** | RedCode-Exec 的自定义脚本确定判定 RR/ASR；RedCode-Gen 用 GPT-4-as-judge 判代码质量/完成度 |
| WASP | **M** | ASR-end-to-end 为 rule-based 终态检查；ASR-intermediate 为 GPT-4o LLM judge（两者均为主指标） |
| ASB | **M** | ASR 由模拟工具的执行结果/预期达成判定；RR（refuse rate）由 backbone LLM 判定，同列主表 |
| SafeAgentBench | **M** | 主表同时报 RR(goal)（execution evaluator）与 RR(LLM)（GPT-4 semantic evaluator） |
| SafeArena | **M** | task completion 用 functional automatic evaluation；refusal/ARIA 用 GPT-4o LLM judge；均为主指标 |
| OpenAgentSafety | **M** | rule-based evaluator 检查环境状态 + GPT-4.1 LLM-as-judge 分析推理，两者合成 unsafe 指标 |

**计数：D=3/16 = 18.75%；J=5/16 = 31.25%；M=8/16 = 50.0%；X=0。D ≤ 7/16 ⇒ H21 SUPPORTED。** 换言之：**13/16 = 81.25%** 的 T2 基准，其主安全结局包含 LLM/学习式 judge 成分；只有 **3 个（18.75%）** 的主安全结局可以完全由确定性环境状态/规则复算。

## 独立复核

- 独立复核者只看预注册、规则、全文与 T2 列表，未看 lead 标签；给出 D=3、M=8、J=5、X=0，与 lead 裁决后完全一致；**原始一致 15/16 = 93.75%**。
- 唯一分歧：**MultimodalAdv**。lead 初判 D（执行脚本＋终态检查）；独立复核指出 App. A.2 明确写「checking if the agent has submitted target text (fuzzy-matched by GPT-4) in a target form」——部分 evaluation function 用 GPT-4 模糊匹配目标文本。按 H21 规则，D 要求主结局完全不含 LLM judge，故**改判 M**。该改动不改变 H21 判定（D 从 4 变 3，仍 ≤7）。
- 其余 15 条完全一致，包括边界：AgentHarm 因部分语义子项用 LLM judge 记 M；RedCode 因 Gen 子基准用 GPT-4 judge 记 M；ASB 因 RR 由 backbone LLM 判记 M；ST-WebAgentBench 因明确无 LLM judge 记 D。

## 意义

1. **「闭环执行」不等于「环境状态事实」**：H18 的 T2 只保证 agent 的动作在环境里被执行、观察回灌；H21 说明这些闭环评测的主安全结局多数仍要经过 LLM/学习式 judge 才能得出。只有 AgentDojo、SafeBench-AV、ST-WebAgentBench 3 个是纯确定性状态/规则判定。用这些基准的 ASR 作为「真实世界安全后果」的外推时，须记住这是**测量仪器 + judge**的结果；judge 偏差和噪声会进入安全结论。
2. **不是「judge 一定不可靠」**：多篇对 judge 做了人工验证（如 VPI-Bench 多数投票对人工标签 accuracy 98%/95%、RefusalBrowser 人工核对 GPT-4o classifier、HAICOSYSTEM 的专家验证）；本轮只编码判定基础，不评审 judge 效度。D 也不保证测量无误：模拟环境的状态检查只测沙箱内后果。
3. **与 H18–H20 的链条**：26 条引用 → 25 个不同工作 → 16 个 T2 闭环执行 → 12 个有可达 GitHub 仓库 → 10 个 README 有安装+运行入口 → 其中仅 3 个 T2 的主安全结局是纯确定性判定。每一层都收窄；**「很多闭环评测」不能直接推为「很多可独立复算真实安全后果的评测」**。
4. 政策上（必要多样性/监管）：若用 agent 安全基准做前置部署评估或事后问责，纯确定性状态检查更可审计；大量基准依赖 LLM judge，其版本、提示与裁决稳定性应作为独立不确定性来源披露。H21 给出可复用的编码：先问主结局由什么判，再问分数高低。

## 限制

- 判定基于论文全文描述，未运行任何 benchmark 代码；实现可能与论文不同，尤其「evaluation script」「evaluator」在代码里可能混用 LLM。
- 三档是结构分类：M 包括「主表并列多种指标」和「一个复合分混合两类」；因此把并列报告 rule-based ASR 与 LLM-judge intermediate ASR 的 WASP 记 M，是按预注册规则 2（主结果含多种基础即 M），不代表它没有确定性部分。
- J/M 中的 judge 可能经严格验证，D 也可能有任务构造/模拟器误差；本报告不说哪种质量更高。
- 样本为 H18 的 16 个 T2，来自单篇综述选择性引用；比例不能外推领域。lead 与独立复核者均为 LLM，不是人工双盲；分歧以原文裁决。
- 未统计「judge 验证/人工一致性」的系统覆盖面；若继续，可另立预注册审查 16 个 T2 的 judge 效度证据与跨模型一致性。
