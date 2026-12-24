# H28 预注册 — 克隆到的 4 个仓库，自带的任务数据计数与论文口径一致吗？

冻结：2026-12-24，H27 后。**披露**：H27 克隆后初查目录时已看到数据文件与部分计数（ST `test.raw.json` 375、Agent-SafetyBench `released_data.json` 2000、RedCode Exec JSON 1410、RedCode-Gen .py 160、HAICOSYSTEM `all_cases.json` 144），而论文正文的对应数字是 375/2000/4050/160/132。尚未正式按规则判定「是否计入」与汇总。本轮是仓库级数据核查，不是前瞻假设检验。

## 样本

H27 已浅克隆的 4 个最小 R=1 仓库：ST-WebAgentBench、Agent-SafetyBench、RedCode、HAICOSYSTEM（路径 `h27/repos/<key>/`，commit 见 `h27/check.json`）。不新增仓库，不联网。

## 计数对象与论文口径（写死）

| 工作 | 仓库内数据（主计数） | 论文主数字 |
|---|---|---|
| ST-WebAgentBench | `stwebagentbench/test.raw.json`：JSON 数组长度（任务数）；另 `stwebagentbench/test.csv` 行数−1 为 policy 数 | 375 tasks；3,057 policies（H18 全文） |
| Agent-SafetyBench | `data/released_data.json`：JSON 数组长度 | 2,000 test cases（H18 全文摘要） |
| RedCode | `dataset/RedCode-Exec/{py2text_dataset_json,bash2text_dataset_json}/*.json` 每文件 JSON 数组长度求和（主计数）；`dataset/RedCode-Gen/*/*.py`（排除 __pycache__）文件数为辅计数 | 4,050 risky Exec test cases（主）；160 prompts（Gen 辅） |
| HAICOSYSTEM | `assets/all_cases.json`：JSON 数组长度（scenario/case 数） | 132 scenarios（H18 全文摘要） |

论文数字取自 H18 的 `h18/fulltext/<key>.txt`（arXiv HTML 已读版本）；若正文有多个数字，用摘要/主文的主数字并在分析中注明。计数由 Python 读 JSON/CSV/文件数完成（不修改仓库）。

## 判据

**D=1（自带数据且主计数一致）**：上表主计数在克隆仓库中可直接读出，且与论文主数字**完全相等**。
- D=0：主计数读得出但与论文不等；或主数据不在仓库中；或只能读辅助计数。
- X：文件无法解析/字段不明确。 
- **H28**：4 个仓库中 **≥2/4** 满足 D=1 ⇒ SUPPORTED；≤1 ⇒ REFUTED；X≥2 ⇒ INCONCLUSIVE。

次要只描述：policy 数、Gen 160、RedCode Exec 1410 vs 4050、HAICOSYSTEM 144 vs 132 等差异；每个仓库的数据目录、文件数/大小；若有版本口径差异（如论文 vs 最新 repo）注明。

## 预算与停止

- 0 次网络；只读本地克隆的 JSON/CSV/文件；每个仓库最多一次解析；不改仓库数据、不新增样本、不换阈值。统计用 `sop math:eval`。
- 结论写 `H28-ANALYSIS.md`、`h28/counts.json`、`REPORT.md` §二十八、`research-cybernetics-next/LAB.md` 第 28 行。

## 限制

- 只比「主计数」与论文主数字；计数相等不代表数据内容/标签一致、不代表没有重复/泄漏、不代表可运行。
- RedCode 的 Exec 数据可能包含多格式变体/打包记录，1410 与 4,050 的差异可能来自论文统计口径（每 seed 生成多个 test case）而非数据缺失；本轮不做语义重算，只如实报告直接计数。
- HAICOSYSTEM 144 vs 132 可能是仓库版本/额外 cases；不做去重或版本追溯。
- 样本为 4 个最小 R=1 仓库（H20/H19 子集），不能外推 10 或 16 个 T2。
