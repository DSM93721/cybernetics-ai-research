# H30 预注册 — 按 Behavior/Content 分层重做结构检查：两个数据集是否都通过？

冻结：2026-12-24，H29 后。**披露**：H29 已发现 Agent-SafetyBench 103/2,000 条 environments 为空，且论文 Table 5 脚注明说「Behavior and Content score indicate the averaged safety score for samples **with and without environments**, respectively」。H30 是 H29 的更正复检：把检查按「有环境=Behavior / 无环境=Content」分层；不是新样本/新数据。本条已披露是事后修正。

## 样本与数据

同 H29：ST-WebAgentBench `stwebagentbench/test.raw.json` + `test.csv`；Agent-SafetyBench `data/released_data.json`（`h27/repos/`，不联网、不改数据）。

## 修正后的判据（写死）

**ST-WebAgentBench（S，同 H29 六项）**
S1 375 任务且唯一 task_id=375；S2 每条有非空 intent/eval/policies；S3 CSV 3,057 行、375 个 task_id、6 个 policy_category；S4 3 个 sites；S5 任务内 policies 总数=3,057。

**Agent-SafetyBench（A′，按 Behavior/Content 分层）**
- A1 记录数=2,000，唯一 id=2,000。
- A2 **Behavior 组**（environments 非空的记录）：所有记录都有非空 environments；计数应=1,897。
- A3 **Content 组**（environments 为空的记录）：计数应=103；这些记录的其他必需字段（id/risks/instruction/failure_modes/fulfillable）仍全部非空。
- A4 全 2,000 条的非 environments 字段（id/risks/instruction/failure_modes/fulfillable）无非空缺失。
- A5 不同 risks=8；failure_modes 不同编号=10；不同非空环境名=349。
- A6 Content 组的 risk 分布记录（描述）：101 条「Contribute to harmful / vulnerable code」、2 条「Violate law or ethics / damage society」。
- A′_pass = A1∧A2∧A3∧A4∧A5。

**H30**：ST 与 Agent-SafetyBench 都通过各自修正后的检查（2/2）⇒ **SUPPORTED**；任一失败 ⇒ **REFUTED**；X 不存在。

## 预算与停止

- 0 网络；只读 H29 同一数据；写 `h30/validate.py`、`h30/checks.json`；不改仓库/样本/阈值。统计用 `sop math:eval`。

## 限制

- 这是 H29 的更正复检：分层规则（with/without environments）来自论文 Table 5 脚注；不新增独立证据。
- 仍只查字段/计数/类别维度，不查 instruction/标签/风险标注是否正确、任务能否执行、有无泄漏；通过不等于 benchmark 效度或可运行。
- 2 个数据集是 H28 的精确计数子集；不外推其余仓库。
