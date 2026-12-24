# H48 预注册 — 复制 H1：requisite variety（Ashby's law）在 2024–2026 AI 论文中是「引用/背书」还是「使用」

冻结：2026-12-24，H47 后。H47 判定检索源不可用；现 DeepSeek 自带 `web_search`/`web_fetch` 已可用（实测返回学术结果、arxiv HTTP 200），故恢复核心线复制实验。冻结前已确认检索源可用并取得首批候选。

## 样本与操作

- 概念：**requisite variety / Ashby's law**（「only variety can destroy variety」，Ashby 1956）。
- 样本：DeepSeek `web_search` 检索 2024–2026 引用/使用该概念的 AI/LLM/agent/alignment 论文，取 **N=12**（含 reserve，全文可得者编码）。
- 编码：沿用 H1 四层——**L0** 仅提及；**L1** 权威背书/背景；**L2** 形式化（给出 variety 的量化/不等式/信息论推导）；**L3** 可操作（用于方法/实验/度量/系统设计）。每条记一句原文依据。

## 判据（与 H1 同阈值）

- **H48 SUPPORTED**：L0+L1 ≥ 60%（复现「引用当权威背书」）。
- **H48 REFUTED**：L2+L3 ≥ 50%（说明该概念被实质使用）。
- 介于两者之间 ⇒ INCONCLUSIVE；样本 <10 可编码 ⇒ X。

## 限制

- 单检索源（DeepSeek 搜索）+ 小样本 pilot；编码由 lead 单人完成，无独立复核（若结果临界再补）。不外推全领域。
