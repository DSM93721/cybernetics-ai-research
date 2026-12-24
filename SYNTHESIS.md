# 合成结论 — 可寻址/可审计 ≠ 可复现（H18–H44 benchmark 审计，样本内）

## 命题

在本审计样本内，H26 的「可寻址/可审计」阶梯（L1–L4）与「可复现」（clone + install + pytest 全绿）**不等价**。两个最直接的反例：

1. **数据最完整的案例测试不全绿**：ST-WebAgentBench 静态数据最完整（375 tasks / 3,057 policy instances，去重模板 11 种、6 类），但补装 pytest 后测试为 `3 failed / 345 passed / 1 skipped`（H34），根因是 3 个可操作点（194 generic、task 281 重复、rate-limit 日期过期；H39）。
2. **唯一 L4 无测试套件**：H26 阶梯里唯一「可独立审计」（L4）的 Agent-SafetyBench，经 H42 盘点**没有**测试套件（其 README 的「运行」是 eval 脚本，非 pytest）。

## 证据链

| 子断言 | 证据 | cite:check |
|---|---|---|
| ST 补 pytest 后 `3 failed / 345 passed / 1 skipped` | `h34/pytest.log:97` | SUPPORTED |
| ST 数据 3,057 行、去重模板 11 | `h44/audit.json` | SUPPORTED |
| H26 的 L4 = Agent-SafetyBench | `h26/funnel.json:39` | SUPPORTED |
| Agent-SafetyBench `has_test_entry: false` | `h42/inventory.json:11` | SUPPORTED |

## 边界（重要）

- 这是**样本内描述性结论**，不是普适定律；只覆盖 H18–H26 的 16 个 T2 及 H27 的 4 个最小仓库，未对其他 L2 仓库做 install+pytest（HAICOSYSTEM 被 git 依赖阻断、RedCode 依赖 vllm/torch、ASB 无测试）。
- 「可寻址/可审计」是 H19–H26 的文档/工件层判据，本就未宣称「可运行」；本结论只是用实测把两层拆开，不否定 H19–H26 的阶梯本身。
