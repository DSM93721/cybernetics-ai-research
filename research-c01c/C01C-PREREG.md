# C01c — 真实元数据真值小任务（clone 错误相关 pilot）预注册

日期：2026-12-25 · **跑前冻结** · 成本 M（3 个 fresh headless clone；无子代理）

## 目的

在**真实数据**上建一个 30 题、可确定性判分的质量任务，测三个同模型 clone 的 Q、逐题错误相关、唯有效贡献与成本；不用自造数学/代码题，不用 ARC。

## 数据与任务

- 数据：C11a 冻结样本 [sample.json](../research-literature/c11a/sample.json) 的 60 篇 arXiv LLM-agent 论文；只展示字段 `arxivId, published, primaryCategory, firstAuthor, authorCount, title`。这是真实 API 元数据的再呈现，不是新造论文。
- 30 题（`build-task.mjs` 计算并冻结真值）覆盖：primary category 计数、年份/分类交叉计数、标题关键词计数、作者数极值、发表时间最早/最晚、按标题关键词列出 ID、分类排名、不同第一作者数。所有题都可从展示表确定性回答。
- 3 个 fresh headless clone `C1/C2/C3`，同 prompt、同模型 `deepseek-official/deepseek-flash`、同 `headless-creds.patch.yml`、隔离 cwd、无工具要求/无子代理、timeout 120s。
- 输出只许一个 JSON：`{"answers":{"Q01":"...","Q02":"...",...}}`；计数写整数串；ID 写 arXiv ID；列表写逗号分隔（顺序无关）；分类写代码（如 `cs.LG`）。不要求解释。

## 判分

- 归一化：trim/小写；ID 可去 `arxiv:` 前缀；计数按整数；列表拆逗号/分号/空格后排序集合；分类字符串精确。逐题 exact match。
- `Q = correct / 30`；报告每 clone、均值、逐题通过率。
- 错误相关：逐题 `e_i=1` 若 clone i 答错；每对 clone 报 30 题的 Pearson φ（二值误差相关），若任一方误差方差为 0 → `UNDEFINED`，不写 0。另报逐题全对/全错/有分歧计数。
- 唯有效贡献：`unique_i = #题 i 对且另外两 clone 都错`；另报至少一人对/三人全对。
- 成本：每 clone tokens、墙钟。

## 判据与停止

- 这是描述性 pilot；若 3 个 clone 全部 `Q=1.00`（30 题全对）→ **CEILING**：该任务对当前模型无区分力，停止加 clone，不换题救场。
- 否则报 `INFO` 的 Q/误差结构，不把 n=3 当普遍规律；不宣称 clone 无效或独立。
- 基础设施错误（超时/解析失败）同 clone 重跑 1 次；仍失败 → INCONCLUSIVE。模型答错/JSON 无效不补跑。

## 边界

- 任务考的是长表上的精确聚合/筛选，不是开放任务质量；但数据真实、真值由原始 arXiv 样本计算。
- 样本是 C11a 的 60 篇 cs.AI/CL/MA + 摘要含 “LLM agent” 框，不外推所有论文/所有任务。
- 不把 Q 当“智能”或把误差相关当因果；只作为 C01c 的可判分任务素材与 clone 误差 pilot。
