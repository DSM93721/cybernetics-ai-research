# 跨域不变式 — 「可寻址性 ≠ 实际运作」在三域均非正关联（样本内）

把三个独立域的数字摆在一起，得到一个一致的结构性结果：**可寻址/可审计/归属代理，都不能在样本内正向预测实际运作**。

| 域 | 可寻址代理 | 运作代理 | 实测关联 | 判定 |
|---|---|---|---|---|
| 制度史（H9–H12） | G2a 控制者变更 | reorient/terminate | 2/5 vs 2/5，**RD 0**，Fisher p=1.00 | H9 REFUTED |
| 开源评测仓库（H13–H14） | GitHub Organization 归属 | 2026 有 push（维护） | 2/6 vs 4/11，**RD −0.0303**，Fisher p=1.00 | H13 REFUTED |
| benchmark（H18–H45） | 可审计阶梯 L1–L4 / 数据完整度 | clone+install+test 全绿（可复现） | 数据最完整 ST 测试 `3 failed/345 passed/1 skipped`；唯一 L4（ASB）`has_test_entry:false` | H45 SUPPORTED（命题成立） |

## 表述（谨慎）

- 三域一致地**否证「可寻址性 ⇒ 实际运作」的充分性/预测性**；**不是**否证必要性——可寻址性仍可能是运作的必要但不充分条件。
- 这是**样本内描述性**结果：三个域的代理、样本量与判据各不相同，不能合并成一个统计量，也不外推「可寻址性永远无用」。

## 证据对账（cite:check 全 SUPPORTED）

1. 制度史：`H9-ANALYSIS.md`（风险差 = 0、Fisher p = 1.00）。
2. 开源仓库：`H13-ANALYSIS.md`（2/6 − 4/11 = −0.0303、双侧和 = 1.00）。
3. benchmark：`h34/pytest.log:97`（3 failed / 345 passed / 1 skipped）+ `h42/inventory.json:11`（has_test_entry:false）。
