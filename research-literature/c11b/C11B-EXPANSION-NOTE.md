# C11b 数据扩展 — 10 篇可行性样本的参考文献与摘要

日期：2026-12-25 · 状态：DATA-EXPANDED（编码/κ 仍未做） · 成本 S/M（OpenAlex API；无 LLM）

## 结果

在 [C11B-FEASIBILITY-RESULTS.md](C11B-FEASIBILITY-RESULTS.md) 的 10 篇上扩展：

- 10/10 摘要通过 OpenAlex `abstract_inverted_index` 重建（每篇 964–1917 字符）。
- 333 个唯一被引 work 中 **327/333** 取到 title/year（6 个未解析，缺失 ID 列表在 [expanded.json](expanded.json) 的 `missingIds`）。
- 每篇引用数 15–61；`expanded.json` 保存 10 篇的 `abstract`、`references[{id,title,year}]` 与引用覆盖统计。
- 对 10 篇摘要/被引标题做**粗略关键词扫描**（不是正式编码）：摘要未出现 cybernetic/control theory/requisite variety/Ashby/Beer/Wiener 等 self-named 词；被引标题命中主要只是现代 LLM 的 “feedback”（如 Self-Refine、RLHF），不是经典控制论祖先。提示：这 10 篇里可能极少/没有结构祖先，κ 可能因零变异无法估计；需扩大/定向抽样或换 codebook。

## 边界

- 这只是数据扩展 + 关键词窥探，**没有**双编码“自称学科祖先 vs 结构祖先”，没有 κ，不能写成 C11b 结果。
- 10 篇是 C11a 样本按 seed 抽的，不是控制论相关论文定向样本；未解析的 6 条引用可能影响后续编码。
- 下一步：先定 codebook（含引用上下文/全文，不只标题），再做双编码；若所选样本全 0，应报告 κ UNDEFINED/零变异，不能写 1。

## 证据

[expanded.json](expanded.json)、[expand-c11b.mjs](expand-c11b.mjs)、`raw/abstracts/`、`raw/<arxivId>.json`。
