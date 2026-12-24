# H45 结果 — 「可寻址/可审计 ≠ 可复现」三条子断言全部 cite:check SUPPORTED，H45 SUPPORTED

日期：2026-12-24。预注册：`H45-PREREG.md`；交付：`SYNTHESIS.md`。0 网络、只读合成。

## 结果

**H45 预注册「三条子断言全部 cite:check SUPPORTED ⇒ SUPPORTED」成立。** 对账结果：

| 子断言 | 证据 | 结果 |
|---|---|---|
| ST 补 pytest 后 `3 failed / 345 passed / 1 skipped` | `h34/pytest.log:97` | SUPPORTED |
| ST 数据 3,057 行、去重模板 11 | `h44/audit.json` | SUPPORTED |
| H26 的 L4 = Agent-SafetyBench | `h26/funnel.json:39` | SUPPORTED |
| Agent-SafetyBench `has_test_entry: false` | `h42/inventory.json:11` | SUPPORTED |

## 判读

- 在本审计样本内，「可寻址/可审计」（H26 阶梯）不等于「可复现」：数据最完整的 ST 测试不全绿，唯一 L4 的 ASB 无测试套件。
- 这是把 H18–H44 的 benchmark 可复现性审计回收到核心命题的合成结论，明确限定为**样本内描述性**，不外推为普适规律。

## 收束

ST-WebAgentBench 审计线（H27–H44）与本合成（H45）到此完整闭环；可交付 = `UPSTREAM-FIXLIST.md`（H39）+ `SYNTHESIS.md`（H45）+ REPORT v2.29。
