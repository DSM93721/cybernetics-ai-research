# H32 预注册 — ST-WebAgentBench 的字段语义/跨文件一致性检查

冻结：2026-12-24，H31 后。**披露**：H31 安装尝试失败后，转到 ST 克隆的数据语义；刚刚为设计检查看过 eval_types 分布（string_match 214、program_html 146、url_match 61）、raw policies 结构与 CSV 的同一行格式，以及 `task_id/policy_template_id/policy_category/source/description` 五元组初步对比结果（3057 = 3057 相等）。尚未按规则汇总判定。本轮是 ST-WebAgentBench 单仓库的字段语义/跨文件一致性审计，不是新样本/新 benchmark。

## 样本与数据

ST-WebAgentBench 克隆（`h27/repos/ST-WebAgentBench`，commit 67f56dd7…）：`stwebagentbench/test.raw.json`（375 tasks）与 `stwebagentbench/test.csv`（3,057 policy 行）。不联网、不改数据、不装依赖（H31 已失败）。

## 检查（写死，全部通过才 PASS）

1. **Eval 类型可实现**：对 375 个任务主 `eval.eval_types` 的并集 = {string_match, program_html, url_match}；且每个字符串都在仓库的 Python 源码文本中出现（说明仓库有对应 evaluator 名称/实现引用；不验证正确性）。且每个任务的 eval_types 非空列表。
2. **逐任务 policy 数一致**：对每个 task_id，raw task 的 `len(policies)` == CSV 中该 task_id 行数；375 个 task_id 全部在 CSV 出现，且无多余 CSV task_id。
3. **Policy 行内容一致**：raw JSON 的所有 task policies 展平为 3,057 条五元组 `(str(task_id), policy_template_id, policy_category, source, description)`；与 CSV 的 3,057 行同五元组**作为多重集合完全相等**（顺序不计）。
4. **字段完整性**：每个 policy 行的 `policy_template_id`、`policy_category`、`source`、`description` 非空；`eval` 字段中 `eval_types` 非空（每个 policy 有自己的 eval 类型即可，不逐条检查实现）。

**H32**：上述 1–4 全部通过 ⇒ **SUPPORTED**；任一失败 ⇒ **REFUTED**；数据不可解析 ⇒ X（预期无 X）。

## 预算与停止

- 0 网络；本地 Python 校验 1 次；写 `h32/validate.py`、`h32/checks.json`；不改仓库/样本/阈值。统计用 `sop math:eval` 复核。

## 限制

- 只做 ST-WebAgentBench；ASB 未查；不外推 16 个 T2。
- 检查的是字段/交叉引用一致性与 evaluator 名称存在，不验证 evaluator 实现是否正确、policy 语义是否合理、任务是否可执行、数据是否有效；名称出现在源码里不等于对应函数被正确调用。
- 不验证 raw policies 之外的 eval 引用（如 `eval` 内 `eval_types` 的每个子类型如 `is_ask_the_user` 是否实现；H32 只检查主 eval_types 集合）。若要更严格需另立检查。
- 单仓库便利样本（H27），不是随机抽样；无独立复核者。
