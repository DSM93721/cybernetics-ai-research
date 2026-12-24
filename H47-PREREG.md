# H47 预注册 — 可行性检查：能否为「requisite variety / Ashby」建 2024–2026 AI 引文样本（复制 H1）

冻结：2026-12-24，H46 后。核心线的下一个候选实验是复制 H1 的「引用 vs 使用」审计到第二个控制论概念 requisite variety（Ashby's law）。冻结前未建样本。先做可行性检查：检索源能否给出 2024–2026 的 AI 论文引文样本。

## 冻结操作（只读联网探测）

- 探测三条检索源：`web:search`（Bing）3 个查询、Semantic Scholar API、arXiv search（`/search/?searchtype=all&query="requisite variety"`）。
- 判：能否稳定取得 ≥8 篇 2024–2026 且可判归属（AI/LLM/agent/alignment）的候选论文。结果写 `h47/audit.json`。

## 判据

- **H47 SUPPORTED（可行）**：至少一条检索源能给出 ≥8 篇 2024–2026 的 AI/LLM 引文候选，可进入复制实验。
- **H47 X/INCONCLUSIVE（环境边界）**：无检索源能稳定给出该样本（Bing 失效/S2 限流/arXiv 混杂旧论文），复制实验在本环境不可行。

## 限制

- 只判检索可行性，不建样本、不编码；不改文件。
