# H16 预注册（事后外部效度核查）— 独立综述是否也显示 Agent 安全评测稀缺？

冻结：2026-12-23，H15 后。**透明披露：冻结前已打开该综述并浏览其目录/Agent benchmark 小节以确认它可用于核查；因此这不是严格前瞻预注册，而是“预先固定判据的外部效度复核”。** 结论只用于修正 H15 的外推边界，不作验证性显著检验。

## 数据源

《Safety at Scale: A Comprehensive Survey of Large Model and Agent Safety》arXiv:2502.05206v6（14 Apr 2026），HTML 存 `h9/raw/safety-at-scale-2502.05206v6.html`。看独立作者（Fudan 等）的 **VII-N Agent Safety Benchmarks** 章节；该章明确分 simulation-based / real-interaction 并介绍具体基准。

## 假设与判据

H15 的更强外推版：若当时目录 Agent&Tool 仅 4/31（12.9%）反映领域普遍供给稀缺，那么另一份 2026 年大综述的专门 agent benchmark 章节也应只列出少数基准（预注册阈值 <10 个不同命名条目）。

- **H16（H15 外推版）成立**：VII-N 中不同且被明确介绍为 benchmark/dataset/evaluation suite 的命名条目 **<10**。
- **H16 REFUTED（领域稀缺不成立）**：≥10。
- 计数口径：一个论文/项目一个条目，即使在多个句子重复也只计一次；纯攻击方法/防御方法不算，必须被列作 benchmark/dataset/environment/evaluation suite 并在该节中有评测量/任务描述。括号中的共同条目归并；只计 VII-N 明确介绍的，不把全文其他章提到的东西算入。

## 预期/停止

- 只读 VII-N（survived text `h9/raw/survey-S7.SS14.txt`）一次计数；不查其他章、不换 source、不换阈值。若条目分类有边界争议，用“明确出现名称并有 benchmark 描述”的保守计数，同时把有争议条目列出。
- n 是“综述列出的条目数”，不是 2023–25 全领域总基准数；综述的选择/年份/主题不覆盖所有多模态安全基准，因此它不能计算与 H15 可比的百分比，也不能反驳“该目录 2023–25 新条目中 agent+multimodal 仅 19.35%”这个事实。它只检验把 H15 外推为“领域整体评测稀缺”的强声明。
