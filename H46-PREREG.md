# H46 预注册 — 跨域不变式：「可寻址性 ≠ 实际运作」在制度史/开源仓库/benchmark 三域均非正关联

冻结：2026-12-24，H45 后。此前三个独立域各自得出「可寻址/可审计代理预测不了实际运作」：制度史（H9–H12）、开源评测仓库（H13–H14）、benchmark（H45）。H46 不做新实验，只做跨域对照并把三域数字对账。

## 冻结操作

- 产出 `CROSS-DOMAIN.md`，列出三域的「可寻址代理 → 运作代理」与实测关联，断言三域关联均非正（in-sample）。
- 三条子断言各自 `cite:check`；全 SUPPORTED ⇒ H46 SUPPORTED；任一 UNSUPPORTED/CONTRADICTED ⇒ REFUTED。

## 三条子断言（写死）

1. **制度史域**：H9 宽口径 G2a=1 vs 0 的 reorient/terminate 为 2/5 vs 2/5，**RD 0**、Fisher 双侧 p=1.00（可寻址/控制者变更不预测 reorient/terminate）。
2. **开源仓库域**：H13 Organization vs User 的 2026 有 push 为 2/6 vs 4/11，**RD −0.0303**、Fisher 双侧 p=1.00（机构归属不预测维护）。
3. **benchmark 域**：H45——数据最完整/最可审计的 ST 测试 `3 failed/345 passed/1 skipped`，且唯一 L4（Agent-SafetyBench）`has_test_entry:false`（可审计阶梯不预测可复现）。

## 判据

- **H46 SUPPORTED**：三条子断言全部 `cite:check SUPPORTED`。
- **H46 REFUTED**：任一断言 UNSUPPORTED，或三域中有任一域关联为正。

## 限制

- 三个域均为**描述性、样本内、非正关联**；不是因果，也不外推「可寻址性永远无用」。可寻址性可能是必要条件，本对照只否证「充分性/预测性」。
