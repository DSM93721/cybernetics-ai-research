# H26 结果 — 审计准备漏斗：26 条引用 → 25 工作 → 16 T2 → 12 仓库 → 9 README 入口 → 3 无商业 API → 1 测量可审计

日期：2026-12-24。预注册（已披露为 post-hoc 合成）：`H26-PREREG.md`；分项数据来自已落盘 JSON：`h18/coding.json`、`h19/github.json`、`h20/coding.json`、`h21/coding.json`、`h22/coding.json`、`h23/entries-result.json`、`h24/coding.json`；计算结果：`h26/funnel.json`。

## 结果

| 层 | 定义 | n / 16 | 通过者 |
|---|---|---:|---|
| 起点 | H18 T2 闭环执行 | 16 | 16 个 T2 |
| L1 | 论文给出可达官方 GitHub 仓库（H19 A=1） | 12 | 除 AgentHarm、ToolEmu、SafeBench-AV、SafeArena 外的 12 |
| L2 | L1 且 README 同时有安装+运行入口（H20 R=1）且主入口文件存在（H23 E=1） | **9** | ASB、Agent-SafetyBench、AgentDojo、MultimodalAdv、OpenAgentSafety、RedCode、ST-WebAgentBench、VPI-Bench、WASP |
| L3 | L2 且主流程不强制商业 LLM API（H24 A=0） | **3** | ASB、Agent-SafetyBench、RedCode |
| L4 | L3 且测量可审计（H21 D 纯确定性，或 H22 V=1 经验证 judge） | **1** | **Agent-SafetyBench**（微调 judge 经人工效度验证 V=1；且有本地 qwen 路径） |

**H26 主判据（post-hoc）：L2 ≥8/16 ⇒ SUPPORTED。实际 L2=9/16=56.25% ⇒ SUPPORTED。**

L2 中被卡住的 L1 工作（3 个）：HAICOSYSTEM（README 主入口 examples/run.py 404）、RefusalBrowser（主 README 只给 src/README.md 链接，无命令 → R=0）、SafeAgentBench（README 只装不跑，R=0）。

**敏感性/描述**：若忽略商业 API 限制，L2 中「测量可审计」的有 5 个——Agent-SafetyBench（V=1）、AgentDojo（D）、OpenAgentSafety（V=1）、ST-WebAgentBench（D）、VPI-Bench（V=1）；加上商业 API 门槛后只剩 Agent-SafetyBench 一条。可见 L4 的 1 不是因测量一项，而是商业 API 门槛叠加的结果。

## 这条漏斗说明什么

1. **从「综述提到」到「能拿到、能按 README 跑、无需商业 key、测量可审计」逐层收缩一个数量级**：26→25→16→12→9→3→1。H18–H24 每一层单看都有多数通过（如 16/25 闭环、12/16 有仓库、9/16 有文档入口），但叠起来只 1/16 到达 L4。这不是新数据，而是把前面各轮的口径合成后的「可审计准备度」图景。
2. **大部分损失发生在后半段**：16→12 失去 4 个无 GitHub 直链的（并非都不公开，只是论文只给项目页/HF）；12→9 失去 3 个文档/入口不行；9→3 失去 6 个被强制商业 API 挡住（AgentDojo、MultimodalAdv、OpenAgentSafety、ST、VPI、WASP）；3→1 失去 ASB、RedCode（都有 judge 属于 M 但无人工效度验证 V=0）。
3. **L4 不是质量排序**：只是一个事先写死的合成索引——(i) 可达官方仓库，(ii) README+入口文件存在，(iii) 文档未强制商业 API，(iv) 主安全结局是纯规则或有经人工验证的 judge。L4 不衡量难度、效度、环境影响、许可、样本量、benchmark 是否真实或是否有用；Agent-SafetyBench 过 L4 不代表它「最好」。商业 API 门槛是文档口径，改配置用本地模型可能绕过（未测）。
4. **对本报告主线的含义**：若「必要多样性」要求评测能吸收真实部署扰动，那么「条目多」远不等于「可独立审计的评测多」。这篇综述引用的 16 个闭环 agent 安全基准确有实质工作（H18），但向独立监管/审计可用的「最后一公里」——无商业依赖、测量可复核——非常窄（1/16）。这不是说其余 15 个没价值，而是说**在公开材料与文档口径下，它们的复现/审计门槛大多落在商业 API、judge 效度或文档入口上**。

## 限制

- **post-hoc 合成**：分项全部已在 H18–H24 测过，H26 只是集合交并；不能当新的假设检验，也没有新增样本/外部验证。
- 每一层都有前面各轮的限制：L1 只是 API 可见/非空；L2 只是 README/入口文件存在，未克隆/运行；L3 只是 README/主入口的**文档强制**商业 API 口径（改写配置/本地部署可能绕过，未测）；L4 把 D 或 V=1 当可审计，但 V=1 只表示报告了人工验证，不代表验证充分，D 也不保证测量无误（见 H21/H22）。
- 16 个 T2 是单篇综述的选择性引用；26→16 的每一步都基于原文/链接判断，可能有匹配/快照误差。
- 不把 L4=1/16 外推为「领域只有 1/16 可审计」；也不把 L2=9/16 说成「过半能复现」——只到文档/文件层。
- 未验证「本地路径」（Agent-SafetyBench qwen2.5-7b、ASB ollama、RedCode vllm）是否能在无 GPU/无权重的普通环境跑通。
