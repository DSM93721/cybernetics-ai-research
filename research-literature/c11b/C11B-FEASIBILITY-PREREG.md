# C11b 参考文献祖先编码 — 数据可行性 pilot 预注册（S/M）

日期：2026-12-25 · **跑前冻结** · 成本 S/M（OpenAlex 公共 API；无 LLM）

## 目的

C11b 的完整任务是“全量参考文献双编码 + κ”。在投入 L 级编码前，先验证数据链路：C11a 的 60 篇样本中抽 10 篇，OpenAlex 是否能匹配到 work、是否返回 `referenced_works`，以及这些引用 ID 的元数据是否可批量取到（用于后续“自称学科祖先 vs 结构祖先”双编码）。

## 抽样与查询

- 样本：C11a [sample.json](../c11a/sample.json) 60 篇中，按 `sha256("20261228|" + arxivId)` 升序取前 10。
- 对每篇请求 `https://api.openalex.org/works/https://arxiv.org/abs/<arxivId>?select=id,title,publication_year,referenced_works,referenced_works_count`；保存原始 JSON。
- 汇总：匹配数、有 `referenced_works` 的篇数、每篇引用数、10 篇引用的 union 数。
- 另把引用 ID 的前 50 个（按 union 排序）用 OpenAlex `works?filter=openalex:<id1>|<id2>|...&select=id,title,publication_year&per-page=50` 批量取元数据，验证可解析的标题/年份。

## 判定与边界

- `FEASIBLE`：≥8/10 匹配到 OpenAlex work；≥8/10 返回非空 `referenced_works`；前 50 个引用 ID 中可解析到的标题≥40。否则 `DATA-GAP`（记录原因，C11b 在补数据前不做）。
- 本 pilot **不编码**“自称学科祖先 vs 结构祖先”、不算 κ、不选最终 codebook；只回答“能否取到全量参考文献及其元数据”。
- OpenAlex 覆盖/ID 变更/许可限制可能影响后续；当前日期快照保存于 `raw/`；样本是 C11a 的 arXiv 查询框，不外推全领域。
