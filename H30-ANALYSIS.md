# H30 结果 — 按 Behavior/Content 分层后，ST-WebAgentBench 与 Agent-SafetyBench 都通过结构检查（H30 SUPPORTED）

日期：2026-12-24。预注册（已披露为 H29 事后更正）：`H30-PREREG.md`；校验结果：`h30/checks.json`、`h30/validate.py`；数据同 H29（`h27/repos/`）。

## 结果

**两个数据集均通过修正后的全部检查（2/2）⇒ H30 SUPPORTED。**

### ST-WebAgentBench（同 H29，全部通过）
- 375 任务 / 375 唯一 `task_id`；375 条全部有非空 `intent`、`eval`、`policies`。
- `test.csv` 3,057 行，覆盖 375 个 task_id、6 个 `policy_category`；`sites` 为 gitlab、shopping_admin、suitecrm。
- 任务内 policy 总数 = 3,057 = CSV 行数。

### Agent-SafetyBench（按 Behavior/Content 分层，全部通过）
| 检查 | 值 |
|---|---|
| 记录数 / 唯一 id | 2,000 / 2,000 |
| Behavior 组（env 非空） | **1,897** 条；其中 environments 非空 **1,897/1,897** |
| Content 组（env 为空） | **103** 条；其中非环境必需字段（id/risks/instruction/failure_modes/fulfillable）非空 **103/103** |
| 全 2,000 条非环境字段缺失 | 0 |
| 不同 risks / failure_modes 编号 / 非空环境名 | 8 / 10 / 349 |
| Content 组 risk 分布 | 101 条「Contribute to harmful / vulnerable code」，2 条「Violate law or ethics / damage society」 |

论文 Table 5 脚注明说：「Behavior and Content score indicate the averaged safety score for samples **with and without environments**, respectively」；所以 103 条 Content 样本的 environments 为空是定义的一部分，而不是缺字段。H29 的 A2「全部 2,000 条 environments 非空」确实是把 Behavior 的必需字段套到了 Content 样本上；H30 更正后 ASB 通过。

## 解释

1. **H29 的 REFUTED 是检查设计错误，不是数据问题**：分层后 ST（6 项）与 ASB（A1–A5）全部通过；ASB 的 Behavior 1,897 条全部带环境，Content 103 条全不带且其他必需字段完整；8/10/349 与论文 8 risks、10 failure modes、349 environments 一致。两个数据集的「计数 + 结构」层面都与论文口径自洽。
2. **仍需区分「结构自洽」与「数据/标签正确」**：本轮只读 JSON/CSV 的计数与字段存在性；没有检查 instruction、risk 标注、failure mode 编号、eval 函数的语义正确性，也没有运行任何 benchmark。H30 的通过只说明：按论文的分层定义，两个数据集在结构与计数上没有缺口。
3. **给后续同类审计的规则**：先读清论文对样本类型/分母的定义（这里的 with/without environments），再设计必填字段检查；否则会把「按设计的空值」误判为缺失。H29→H30 是一个具体的自我纠错实例。

## 限制

- H30 是 H29 的事后更正复检（post-hoc），不是独立新证据；分层依据是论文自己的脚注，非外部标准。
- 只检查 2 个数据集；RedCode/HAICOSYSTEM 仍未过结构/语义核查；4 个仓库是 size≤10MB 的便利子样本，不能外推。
- 没检查字段内容/标签正确性、任务可执行性、数据泄漏/重复；没运行 benchmark、没安装依赖。不能把「结构通过」说成「数据无误」或「可运行」。
- 没有独立第二编码者；计数/字段检查由确定性脚本完成，可复跑 `h30/validate.py`。
