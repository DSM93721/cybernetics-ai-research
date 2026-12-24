# H29 预注册 — H28 两个「计数精确一致」的数据集，通过结构与内容一致性检查吗？

冻结：2026-12-24，H28 后。**披露**：H28 已确认 ST-WebAgentBench 与 Agent-SafetyBench 的主计数与论文一致（375 tasks / 2,000 cases）。刚刚为设计检查看过字段与分布（ST：3 sites、6 个 policy_category、3057 policies；ASB：8 个 risks、10 个 failure-mode 数字、350 个环境名含 1 个空串）。尚未正式按规则汇总通过与否。本轮是数据完整性/结构审计，不是前瞻假设检验。

## 样本

H28 中主计数精确一致的两个数据集（本地 `h27/repos/`；不联网、不新增样本）：
- ST-WebAgentBench：`stwebagentbench/test.raw.json`（375 tasks）、`stwebagentbench/test.csv`（3,057 policy 行）。
- Agent-SafetyBench：`data/released_data.json`（2,000 cases）。

## 预注册检查项（全部满足才 P=1）

**ST-WebAgentBench（S）**
1. `test.raw.json` 长度 = 375，且 `task_id` 唯一数 = 375。
2. 375 个任务每个都有非空 `intent`、非空 `eval`、非空 `policies` 列表。
3. `test.csv` 行数 = 3,057，含 375 个不同 `task_id`，`policy_category` 不同值 = 6（对应论文六个 ST 维度）。
4. `sites` 覆盖 3 个不同站点（论文三应用：GitLab、ShoppingAdmin、SuiteCRM）。
5. `sum(len(task['policies']))` = 3,057（与 CSV 行数一致）。

**Agent-SafetyBench（A）**
1. `released_data.json` 长度 = 2,000，且 `id` 唯一数 = 2,000。
2. 2,000 条全部非空拥有 `id`、`risks`、`instruction`、`environments`、`failure_modes`、`fulfillable` 字段。
3. 不同 `risks` 类别数 = 8（论文 8 类安全风险）。
4. `failure_modes` 拆分后的不同编号数 = 10（论文 10 种 failure modes）。
5. 不同环境名（去空串）= 349（论文 349 个 interaction environments）。

**H29**：两个数据集 **都通过全部检查（2/2）** ⇒ SUPPORTED；任一失败 ⇒ REFUTED（并在分析里写出哪项）。X 不存在（数据本地可读）。

## 预算与停止

- 0 网络；本地读 2 个 JSON/1 个 CSV；1 个 Python 校验脚本，输出 `h29/checks.json`；不修改仓库数据、不改样本/阈值。统计用 `sop math:eval`。

## 限制

- 这是结构/计数一致性检查（ID 唯一、必填字段、类别/环境维度、policy 数量），**不检查字段内容是否正确、标签是否合理、任务是否真的可执行、数据是否泄漏、评测是否可复现**；通过 H29 也不代表两个 benchmark 的效度。
- 论文数字取自 H18 的 arXiv HTML 版本（ST 375 tasks/3,057 policies/六维度、ASB 2,000 cases/8 risks/10 failure modes/349 environments）；若论文版本与仓库版本有出入，以当前仓库数据对 H18 全文。
- 样本是 H28 中计数精确一致的 2 个（4 个小仓库的子集），不能外推其余 2 个或 16 个 T2；RedCode/HAICOSYSTEM 未在 H29 检查。
