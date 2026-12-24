# H16 结果 — 独立综述的 Agent 安全基准并不稀缺，H15 只能限目录外推

日期：2026-12-23。预注册：`H16-PREREG.md`（事后外部效度核查，已披露；不是前瞻验证）。数据：独立综述 arXiv:2502.05206v6《Safety at Scale》，VII-N Agent Safety Benchmarks 节（`h9/raw/survey-S7.SS14.txt`）。

## 计数

综述 VII-N 明确把以下项目介绍为 agent 安全 benchmark/dataset/environment；同一名称重复只计一次：

- simulation-based：BIPIA、InjecAgent、AgentDojo、AgentHarm、h4rm3l、RedCode、VPI-Bench、R-Judge、SALAD-Bench、SG-Bench、ChemSafetyBench、ToolEmu、ToolSword、PrivacyLens（14）；
- real-interaction：AdvWeb、ARE、WASP、ST-WebAgentBench、SafeArena、ASB、Agent-SafetyBench、SafeAgentBench、SafeBench、Refusal-Trained LLMs、Dissecting Adversarial、Haicosystem、OpenAgentSafety（13）。

共 **27 个命名条目**；其中 27 个引用括号对应 26 个不同引用编号（[538] 被 AdvWeb 与 Dissecting Adversarial 共用；若是同一工作则去重后 26 个）。即便采用最保守的 26 个不同引用计，也 **≥10**，且远高于预注册的稀缺阈值。

## 判定

H15 的强外推版“独立 2026 综述也表明 agent 安全基准稀缺”被 **REFUTED**。该综述不仅不稀缺，还为 Agent Safety 单列一个主章节、14 个二级小节，并在 VII-N 专列 26–27 个条目；它另有 VLM/VLP/diffusion 多个多模态安全章节。因此 H15 的 6/31=19.35% 不能解释为“领域整体不投入 agent/多模态评测”。

## 正确的结论

- **H15 的事实仍成立**：2023–25 年的 `Awesome-LLM-Security-Benchmarks` 目录 31 条中，主类别为 Agent&Tool（4）或 Multimodal（2）的只有 6 条（19.35%）。这是该目录的供给构成。
- **它不外推为领域普遍稀缺**：独立 2026 综述列出的 agent 安全基准至少有 26 个不同引用/27 条目；不同作者、不同年份、不同领域边界、不同纳入标准，不能直接换算成与 H15 可比的百分比，但足以否定“全领域也一定 <25%”的强推断。
- **H15 的正确用途**：提醒任何单一 benchmark 目录的类别统计都是作者选择的结果；必要多样性是一个有价值的提问框架，但不能拿一份便利目录当领域风险覆盖的总体计量。H16 是 H15 的外部效度限制，不是 H15 计数错误。

## 限制

- H16 是事前已见源内容后固定的复核，不是前瞻预注册；阈值 <10/≥10 也是看到该节明显较长后定的，因此只能作为外部反例，不能作无偏确认。
- 该综述的 VII-N 是其作者选择的高影响/代表性工作，非系统 exhaustive；27 条目/26 引用不是 2023–25 全部基准数，不能反算 H15 的百分比，也不能证明领域已“覆盖充分/质量够好”。
- 两类分类不可直接比较：H15 是 2023–25 新条目按主类别互斥；H16 是 2026 综述按主题收录（可跨类别、含更早工作）。只能检验“稀缺”的定性外推，不能做比例差异检验。
- 综述自身也有选择性/年份更新与范围（agent safety 不等同于工具安全全部），且条目中有方法/论文混合名称的边界；但即便取最保守 26 引用，仍远超 10，阈值结论稳健。
