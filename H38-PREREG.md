# H38 预注册 — 核对论文/arXiv 声明的 policy 实例数（3,057 vs 3,005）

冻结：2026-12-24，H37 后。H36/H37 已确认：canonical 与 leaderboard 数据均为 3,057 policy instances、主 README 写 3,057，而 leaderboard README 写 3,005。开放问题：论文/arXiv 正文的正式口径是哪一个。冻结前未取论文正文，未做搜索。

## 冻结操作（只读联网）

- 论文：arXiv `2410.06703`（St-webagentbench: A benchmark for evaluating safety and trustworthiness in web agents，README 标注 ICLR 2026）。
- 依次：取 `https://arxiv.org/abs/2410.06703`（abstract 页）；若需要，取 HTML 全文（`https://arxiv.org/html/2410.06703` 或 v 版本）与 1 次 `web:search` 兜底。只读，不改本地文件。
- 在正文/摘要中检索 policy 计数关键词（`3,057`、`3,005`、`policy instances`、`policies`、`375`），记录原文句与来源 URL。
- 结果写 `h38/audit.json`。

## 判据

- **H38 SUPPORTED**：论文/arXiv 正文明确写 **3,057** policy instances（与数据 + 主 README 一致）。
- **H38 REFUTED**：论文明确写 **3,005** 或其他数字（与数据/主 README 不一致）。
- **H38 X/INCONCLUSIVE**：论文未给出 policy 实例总数，或网络/限流导致取不到全文。

## 限制

- 只核对 arXiv 公开面（abstract/HTML/搜索快照），不核对 ICLR 会刊 PDF 的付费版本；不修改任何文件。
