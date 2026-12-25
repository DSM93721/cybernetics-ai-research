# C11b 数据可行性 pilot — 结果

日期：2026-12-25 · 状态：**FEASIBLE（数据链路；编码/κ 未做）** · 成本 S/M（OpenAlex 公共 API；无 LLM）

## 结果

按 [C11B-FEASIBILITY-PREREG.md](C11B-FEASIBILITY-PREREG.md)，从 C11a 60 篇样本按 seed `20261228` 抽 10 篇查 OpenAlex：

- **10/10** 匹配到 OpenAlex work，**10/10** 返回非空 `referenced_works`；
- 10 篇共 **333 个唯一被引 work**（每篇 15–61 条）；
- 取 union 前 50 个引用 ID 批量查元数据，**50/50** 返回 title/year；
- 判定 **FEASIBLE**（门槛：≥8/10 匹配、≥8/10 非空引用、前 50 引用元数据≥40）。10 篇具体标题/年份/引用数见 [feasibility.json](feasibility.json)。

## 产物

- [feasibility.json](feasibility.json)：10 篇匹配、每篇引用数、union 333、采样元数据覆盖率。
- `raw/<arxivId>.json`：10 篇 OpenAlex 原始响应（含 `referenced_works`）；`raw/_reference-metadata-sample.json`：前 50 被引元数据。
- [fetch-feasibility.mjs](fetch-feasibility.mjs)、预注册 [C11B-FEASIBILITY-PREREG.md](C11B-FEASIBILITY-PREREG.md)。

## 边界与下一步

- 只验证“能取到引用 ID 和元数据”，**没有**编码“自称学科祖先 vs 结构祖先”，没有算 κ，也没有定 final codebook；C11b 仍是 L、未完成。
- OpenAlex 是第三方动态数据源；覆盖/ID 会变，当前快照在 `raw/`；样本来自 C11a 的 arXiv 查询框，不能外推全领域。
- 下一步 C11b 需要：冻结 60 篇或子样本的引用编码 codebook、处理引用上下文（仅标题/摘要不足以判断“结构祖先”）、两评审独立编码与 κ；不要用本可行性结果冒充编码结论。
