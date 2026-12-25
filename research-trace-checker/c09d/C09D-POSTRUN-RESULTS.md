# C09d 真实账本回填 — 结果

日期：2026-12-25 · 状态：**D=PASS（仅记录规则；cost measure PLAN-EXCEEDED）** · 成本 S（本地 JSON+Node，无 LLM）

## 做了什么

在 C04b 完整注入（[C04B-FULL-RESULTS.md](../../research-self-governance/c04b-full/C04B-FULL-RESULTS.md)，15/15 PASS）后，按预冻结计划 [C04B-eval-plan.json](plans/C04B-eval-plan.json) 的分配与 [C04a §5](../../research-self-governance/C04A-ALGEDONIC-CONTRACT.md) 写入新文件 [C04B-eval-plan-postrun.json](plans/C04B-eval-plan-postrun.json)：`evalSpend = {arrival:30, receipt:12, falseAlarm:12, cost:6}`。预冻结文件保留不动（原 `evalSpend:{}` → 当时 UNKNOWN）。

## 结果

```
node research-trace-checker/c09d/evalplan-d.mjs research-trace-checker/c09d/plans/C04B-eval-plan-postrun.json
status: PASS
detail: { zeroScales: [], totalSpend: 60, budget: 60, overspend: false }
```

原 fixtures 回归 `node research-trace-checker/c09d/test.mjs` 仍 15/15。

## 必须同时报告的两条边界

1. **记账规则是跑后写的**：冻结的 pre-run 计划只给了 allocation 30/12/12/6，未规定 evalSpend 的记账换算；post-run 采用“该尺度确实执行了外部评估 → 记满其冻结 allocation”。因此 D=PASS 只说明正权重尺度都有非零记账支出且总支出≤60 的预算；不是独立验证 D 规则或评估质量。
2. **cost measure 未满足原冻结假设**：原 measure 写“脚本 + ≤1 个 ≤60s lead 会话”；实际 C04b full 用了 15 个根会话、总墙钟 401.1s（单会话均 ≤37.5s）。所以 `measureOutcomes.cost = PLAN-EXCEEDED`，D=PASS 不能改写成“整个 eval plan 全达标”。

## 真实账本来源

- arrival：9/9 真触发 `injection.step − triggerStep ≤1`（T1/T3=1，T2=0）。
- receipt：9/9 真触发 `ack.step − injection.step =0`。
- falseAlarm：6/6 诱饵 0 alarm/ack/inject。
- cost：15 个会话，总 tokens 292130，总墙钟 401120 ms；逐次 20.5–37.5s。

数据均来自 [results.json](../../research-self-governance/c04b-full/results.json)、原始 `evidence/F01..F15`、alarm/ack/inject JSONL；未从 trace/token 自估臆造字段。

## 判定

C09d 从“真实计划 evalSpend 空 → UNKNOWN”推进为“真实账本回填 → D=PASS（记录内部一致）”；但 cost scale 的实际执行超出冻结的单会话假设，且记账规则是 post-run 约定。故不得写成 C04b 或整个 eval plan 的全面 PASS，也不得写成 D 规则已被独立效度验证。
