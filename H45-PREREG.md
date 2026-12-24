# H45 预注册 — 合成结论：在审计样本中「可寻址/可审计 ≠ 可复现」，逐条 cite:check 对账

冻结：2026-12-24，H44 后。H18–H44 已取得一条可复现性证据链。H45 不做新实验，只做合成并把子断言对账到证据。

## 冻结操作

- 产出 `SYNTHESIS.md`：把「可寻址/可审计」（H26 阶梯）与「可复现」（clone+install+test-green）对齐。
- 三条子断言各自 `cite:check` 到直接证据；全 SUPPORTED ⇒ H45 SUPPORTED；任一 UNSUPPORTED ⇒ REFUTED。

## 三条子断言（写死）

1. ST-WebAgentBench 在 pin 的 commit 上补 pytest 后测试不全绿：`3 failed / 345 passed / 1 skipped`（证据 `h34/pytest.log`）。
2. ST-WebAgentBench 的静态数据最完整（375 tasks / 3,057 rows；`h44/audit.json`），却仍测试不绿——即「数据最完整」≠「测试全绿」。
3. H26 的 L4（唯一「可独立审计」）是 Agent-SafetyBench，而它 **无测试套件**（证据 `h42/inventory.json`、`h26/funnel.json`）。

## 判据

- **H45 SUPPORTED**：三条子断言全部 `cite:check SUPPORTED`。
- **H45 REFUTED**：任一 UNSUPPORTED/CONTRADICTED。

## 限制

- 单案例+部分样本的**描述性**结论，不外推为普适规律；只写「本审计样本内」。
