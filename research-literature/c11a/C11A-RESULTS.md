# C11a — 2023–2026 LLM-agent 论文随机抽样框 结果

日期：2026-12-25 · 状态：**DONE（抽样框/样本冻结；未编码）** · 成本 S/M（5 次 arXiv API 分页请求；无 LLM）

## 结果

按 [C11A-PREREG.md](C11A-PREREG.md) 取全量并冻结：

- 查询：`(cat:cs.AI OR cat:cs.CL OR cat:cs.MA) AND abs:"LLM agent"`；日期窗按首次 `published` 2023-01-01..2026-12-24 UTC。
- API 报告 total **4553**；5 页实际取回 **4553** 条（1000+1000+1000+1000+553），unique base ids **4553**，窗内合格 **4553**。无缺页。
- 年份分布：2023 **53**、2024 **336**、2025 **917**、2026 **3247**（2026 占绝大多数，因此用年份分层，不按全局均匀抽）。
- 分层随机样本：每层 15，共 **60**（≥50）；由 `frame.mjs` 的 `sampleFrame` 同 seed `20261225` 从 `frame.json` 重算得到完全相同的 60 条完整记录与 60 个 arxivId（`sameFullRecords:true`）。
- 测试：`node --test frame.test.mjs` → **6/6**（XML 解码/去版本/日期窗/确定性分层/缺层补足/CSV）。

样本首尾（完整 60 见 [sample.csv](sample.csv) / [sample.json](sample.json)）：

- 首：`2310.14403`（2023，cs.AI）“O3D: Offline Data-driven Discovery and Distillation for Sequential Decision-Making with Large Language Models”
- 尾：`2612.37895`（2026）

## 产物

- [frame.json](frame.json)：4553 条框记录（id/title/published/updated/categories/authors/absUrl；不含摘要全文本）与每页 raw XML.gz 的 sha256。
- [sample.json](sample.json) / [sample.csv](sample.csv)：60 条样本，含 stratum 与 `sha256(SEED|id)` key（CSV 取前 12 位）。
- [raw/](raw/)：5 个 gzip Atom 原页；累计 entries=4553。
- [fetch-frame.mjs](fetch-frame.mjs)、[frame.mjs](frame.mjs)、[frame.test.mjs](frame.test.mjs)。

## 判定与边界

- 完成判据全部满足：全量分页、frame≥50、每层非空、样本可复算、同 seed 字节级一致、测试通过。
- 这是 arXiv **cs.AI/cs.CL/cs.MA 下摘要字面含 “LLM agent”** 的抽样框，不等于所有 LLM-agent 论文：无同行评审筛选、无质量筛选、非英文/非 arXiv 工作不在框内；2026 年占比极高（这是实际增长率/索引结果，不由本轮校正）。
- `primaryCategory` 可跨到 cs.RO/cs.LG 等（因为 OR 分类查询的交叉列出），不是错误；样本呈现的是查询框本身。
- C11b（全量参考文献双编码与 κ）是 L 级且未做；本轮未编码任何“自称学科祖先 vs 结构祖先”，不能声称引用模式结论。
