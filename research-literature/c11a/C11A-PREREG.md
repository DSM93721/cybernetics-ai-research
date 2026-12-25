# C11a — 2023–2026 LLM-agent 论文随机抽样框 预注册

日期：2026-12-25（Asia/Shanghai）· **取全量前冻结** · 成本 S/M（arXiv API 分页查询，无 LLM）

## 目的

为 C11b（后续编码“自称学科祖先 vs 结构祖先”）冻结一个可复算的概率抽样框：来源、查询、日期窗、去重规则、随机种子与配额先写死，防止看结果后换样本。

## 抽样框 F

- 来源：arXiv API `https://export.arxiv.org/api/query`（Atom）。
- 固定查询：`(cat:cs.AI OR cat:cs.CL OR cat:cs.MA) AND abs:"LLM agent"`；`sortBy=submittedDate`、`sortOrder=ascending`，每页 `max_results=1000`，从 `start=0` 取到 `opensearch:totalResults` 的全部记录（预计 4500–5000 条；取全量，不仅取前 1000）。
- 日期窗：以每个 arXiv 条目的 **首次 `published`** 字段为准，含 2023-01-01T00:00:00Z 到 2026-12-24T23:59:59Z（不含 2026-12-25）。
- 去重：按 arXiv base id（去版本 `vN`）去重；同 base id 取 `updated` 最新的一条。作者/分类/标题按 API 返回保存，不改写。
- 分层：按 `published` 的日历年分 4 层（2023/2024/2025/2026）。
- 样本量：每层目标 15 篇，共 60 篇（≥50）。若某层不足 15，取全层；全样本不足 60 时，从其余未入样合格记录按同样哈希规则补足到 60（若总池更小则全取）。不换种子。
- 随机规则：`key = sha256(SEED + "|" + baseId) hex`，SEED=`20261225`；每层按 key 字典序升序，取前 15。无人工挑选。

## 产物

- `frame.json`：全部去重后合格记录（id/title/published/updated/primary_category/categories/authors/abs_url），并带 totalResults、retrievedAt、query、过滤计数。
- `sample.json` / `sample.csv`：60 篇入样记录（含 stratum、key 前 12 位）。
- `C11A-RESULTS.md`：框大小、各年计数、样本计数、边界与 SHA 校验方式。
- 离线测试：base id 去版本、年份分箱、同 seed 哈希抽样确定性。

## 判据与边界

- 完成判据：API 全量分页无缺页（累计=totalResults 或明确记录 API 截断）；日期窗后 frame ≥50 且每层非空；sample 可由 `sample.mjs` 从 frame 同 seed 复算得到字节级一致；测试通过。
- 这是 **arXiv cs.AI/cs.CL/cs.MA + 摘要字面含 “LLM agent”** 的抽样框，不等于所有 LLM-agent 论文，也不保证同行评审/质量；也不包含非英文/非 arXiv 工作。C11b 只在这一框内做描述性编码，不能外推全领域。
- 本轮只做抽样框，不做“自称/结构祖先”编码与 κ（C11b 另立 L 级预注册）。
