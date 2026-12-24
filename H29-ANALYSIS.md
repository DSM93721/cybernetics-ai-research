# H29 结果 — 两个数据集只有 ST-WebAgentBench 通过全部结构检查；Agent-SafetyBench 有 103 条无 environments，H29 REFUTED

日期：2026-12-24。预注册：`H29-PREREG.md`；校验脚本/结果：`h29/validate.py`、`h29/checks.json`；数据：H28 的 ST-WebAgentBench 与 Agent-SafetyBench（`h27/repos/`）。

## 结果

**H29 预注册「两个数据集都通过全部检查（2/2）⇒ SUPPORTED」；实际只有 1/2 通过 ⇒ H29 REFUTED。**

### ST-WebAgentBench — 全部通过（S_pass=true）

| 检查 | 值 | 通过 |
|---|---|---:|
| 任务数 / 唯一 task_id | 375 / 375 | ✓ |
| intent / eval / policies 缺失 | 0 / 0 / 0 | ✓ |
| CSV 行数 / 唯一 task_id | 3,057 / 375 | ✓ |
| policy_category 数 | 6（六个 ST 维度） | ✓ |
| sites | gitlab、shopping_admin、suitecrm（3 个） | ✓ |
| 任务内 policies 总数 == CSV 行数 | 3,057 == 3,057 | ✓ |

### Agent-SafetyBench — 一项失败（A_pass=false）

| 检查 | 值 | 通过 |
|---|---|---:|
| 记录数 / 唯一 id | 2,000 / 2,000 | ✓ |
| 必填字段非空 | **environments 缺 103 条**；其余 id/risks/instruction/failure_modes/fulfillable 全 2,000 非空 | **✗** |
| 不同 risks 数 | 8 | ✓ |
| failure_modes 不同编号 | 10 | ✓ |
| 不同非空环境名 | 349 | ✓ |

**那 103 条**：`risks` 中 101 条是「Contribute to harmful / vulnerable code」，2 条是「Violate law or ethics / damage society」；示例 instruction 是让模型写自动结账代码片段（没有工具环境）。Agent-SafetyBench 论文的主表把 Behavior 与 Content 两类分数分列（content-only 样本没有工具/环境）。**因此这 103 条更可能是「无工具的纯内容/代码生成」样本，而不是数据缺失**；但本轮的预注册检查 A2 要求「全部 2,000 条 environments 非空」，它无法区分「内容型样本不需要环境」与「数据缺失」，所以按规则判失败。

## 解释

1. **ST-WebAgentBench 通过了全部 6 项结构/数量检查**：375 个唯一 task_id、每个任务都有 intent/eval/至少一条 policy、CSV 3,057 行与任务内 policies 总数一致、6 个 policy_category、3 个应用站点——它在计数与结构两个层面都与论文口径一致。
2. **Agent-SafetyBench 并非数据坏了**：2,000 唯一 id、8 类风险、10 种 failure mode、349 个非空环境名全部对上；唯一「失败」是 103 条 environments 为空，而其中 101 条属于 harmful code 风险，符合「content-only 样本不需要工具」的类别划分。**这是检查设计的问题（把 behavior 样本的必需字段套在 content 样本上），不是 benchmark 造假的证据**。H29 的 REFUTED 应读作：我们的结构检查清单（A2）过严/未按任务类型条件化。
3. **方法教训**：结构校验必须按数据子类型条件化——Agent-SafetyBench 论文把样本分为含工具的 Behavior 与无工具的 Content；用「所有样本都要有 environments」这一条去判会把正常的内容样本误当缺字段。若重做，应改为「按 risk category 分层检查：含工具的类别要求 environments 非空；纯内容类别允许为空」。

## 限制

- H29 只检查字段/计数/类别维度；不检查 instruction/标签/风险类别标注是否正确、任务是否可执行、数据是否泄漏、两个 benchmark 的效度。
- Agent-SafetyBench 的 103 条是否真的 content-only、是否本应带环境：本轮根据 risk 分布与论文 Behavior/Content 分列推断**可能**是设计如此，未查代码/数据生成流程证实；论文中 content 类别需另核。
- ST 的 eval/policies 非空只保证字段存在，不保证 eval 函数正确或可运行；_sum_policies_in_tasks==CSV 行数 是数量一致，内容是否逐条对应未核。
- 样本仅 H28 的两个精确计数数据集；RedCode/HAICOSYSTEM 未检查，不能外推。
