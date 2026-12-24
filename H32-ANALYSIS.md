# H32 结果 — ST-WebAgentBench 的 375 个任务与 3,057 条 policy 通过语义/跨文件一致性检查（H32 SUPPORTED）

日期：2026-12-24。预注册：`H32-PREREG.md`；校验脚本/结果：`h32/validate.py`、`h32/checks.json`；数据：`h27/repos/ST-WebAgentBench`（commit 67f56dd7…）。

## 结果

**H32 SUPPORTED（全部检查通过）。**

| 检查 | 结果 |
|---|---|
| 主 eval_types 分布 | string_match 214、program_html 146、url_match 61（375 个任务全部有非空 eval_types） |
| eval_types 在仓库 Python 源码中出现 | program_html=true、string_match=true、url_match=true（3/3） |
| 逐任务 policy 数 == CSV 行数 | 375 个 task_id 全部一致，0 mismatch |
| CSV 中多出的 task_id | 0 |
| raw 5-tuples vs CSV 5-tuples（顺序不计） | 3,057 == 3,057，**多重集合完全相等**（task_id, policy_template_id, policy_category, source, description） |
| policy 行字段缺失（policy_template_id/policy_category/source/description） | 0 |
| policy 自己的 eval_types 为空 | 0 |

## 意义

1. **ST-WebAgentBench 不只在计数上对得上（H28/H30），跨文件内容也一致**：raw task JSON 里的 3,057 条 policy 与 `test.csv` 的 3,057 行，在五元组（含 description）上作为多重集合完全相等；375 个任务每个的 policy 数与 CSV 逐任务一致；3 个主 evaluator 类型都在仓库源码里有实现引用；没有字段缺失。
2. **这是本系列第一次「字段语义/跨文件一致性」过检的基准**：H27 clone+编译、H28 计数、H30 结构、H32 跨文件内容一致——ST-WebAgentBench 在静态数据质量上目前是最完整的一个案例。但仍有 H31：其 `requirements.txt` 依赖安装在 13.5 分钟预算内没完成，pytest 未跑；**静态数据一致 ≠ 可安装/可运行**。
3. **检查的范围要说清**：H32 只验证主 `eval.eval_types` 的字符串在仓库源码文本里出现；没有验证对应函数被正确接线、没有检查 policy 内部更细的 eval 子类型（如 `is_ask_the_user` 等）是否都已实现、也没有检查 intent 与 policy 语义是否合理。`policy_multiset_equal` 是强的跨文件一致性证据，但仍不能证明标签有效。

## 限制

- 单仓库（ST-WebAgentBench）；ASB 未查、其余 T2 未查；不能外推。
- 「eval_types 在源码文本中出现」是存在性检查（字符串出现在某个 .py 文件中），不是函数实现正确性/可调用性的证明。
- 未验证 raw tasks 的 `policies` 与 CSV 之外的字段（intent、eval 内部细节、instantiation_dict）语义正确性；未运行任何评测器。
- 无独立复核者；确定性脚本可复跑 `h32/validate.py`。
