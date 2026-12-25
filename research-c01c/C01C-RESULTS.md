# C01c — 真实元数据真值小任务（clone 错误相关 pilot）结果

日期：2026-12-25 · 状态：**CEILING（3/3 clone Q=1.00；错误相关无定义）** · 成本 M（3 个 fresh headless clone；71.9/80.1/53.6s）

## 做了什么

按 [C01C-PREREG.md](C01C-PREREG.md)，用 C11a 冻结的 60 篇 arXiv 样本（真实 API 元数据）生成 30 道确定性题目，覆盖分类/年份/标题关键词计数、作者数极值、最早/最晚发表、列表与不同第一作者数；三个同模型 clone C1/C2/C3 拿到同一 60 行表与同一 prompt，一次输出 JSON 答案。真值由 [build-task.mjs](build-task.mjs) 从 [task.json](task.json) 计算，判分由 [score-c01c.mjs](score-c01c.mjs) 归一化 exact match。

## 结果

| clone | 正确/30 | Q | 墙钟 | tokens |
|---|---:|---:|---:|---:|
| clone1 | 30/30 | 1.00 | 71.9s | 28414 |
| clone2 | 30/30 | 1.00 | 80.1s | 30611 |
| clone3 | 30/30 | 1.00 | 53.6s | 23813 |

- mean Q = **1.00**；30 道题全员全对（每题 correctCount=3）。总 tokens 82838，总墙钟 205614 ms。
- 误差相关：每对 clone 误差数均 0，方差为 0 → Pearson error correlation **UNDEFINED**（不写 0/不写 1）。
- 唯有效贡献：每个 clone `uniqueCorrect=0`；两两答案一致率 1.00；没有分歧题。
- 判定：**CEILING**（按预注册：3/3 Q=1.00 → 停止加 clone，不换题救场）。此题对当前模型无区分力；不提供“clone 错误独立性”信息。

## 解释与边界

1. 这是**真实元数据上的精确聚合任务**，不是开放任务质量；它证明该题/该模型下 Q 与误差相关都测不出（天花板），不证明任何关于克隆普遍独立/无用的结论。
2. 样本仍是 C11a 的 arXiv 查询框（cs.AI/CL/MA、摘要字面含 “LLM agent”），60 行展示表是外部 API 的再呈现；不外推所有论文/工作。
3. 若要继续 C01c，需要更难、带真实交付质量/多步工具或部分可观测的任务（并另行预注册）；不能用本 30 题加样本或换题追误差相关。

## 证据

[task.json](task.json)、[prompt.txt](prompt.txt)、[raw-clone1.json](raw-clone1.json)、[raw-clone2.json](raw-clone2.json)、[raw-clone3.json](raw-clone3.json)、[runs.json](runs.json)、[results.json](results.json)、`evidence/clone*-attempt1.jsonl`。
