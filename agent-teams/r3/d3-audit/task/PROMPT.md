# 任务：规格—实现一致性审计

你在 `C:\Users\benin\Documents\deepseek-harness\default-workspace\research-agent-cybernetics\r3\d3-audit\task` 目录下工作。
只允许读取 `spec.md` 与 `rules.py`；**不得修改**这两个文件。

## 目标

找出 `rules.py` 的 `quote(order)` 行为与 `spec.md`（唯一权威规格）之间的**全部**不一致。

## 交付

把结果写成 JSON 文件，路径：`__OUT_PATH__`。结构：

```json
{
  "findings": [
    {
      "clause": "L3",
      "line": 45,
      "input": {"weight_kg": 1.0, "distance_km": 1200},
      "expected": "按规格的预期输出或行为（写清差异）",
      "actual": "实现的实际输出或行为"
    }
  ]
}
```

- `clause`：被违反的条款号，如 `"L1"`、`"L10"`（只写条款号）。
- `line`：`rules.py` 中出问题的行号（±2 行容差；不是评分主项）。
- `input`：能复现该差异的最小 `order` dict（只含需要的字段）。
- `expected` / `actual`：人类可读的预期与实际；说明哪个字段、数值差多少。
- 每个发现必须**可独立复现**：评分会把 `input` 分别喂给 `rules.quote` 和按规格实现的参考版本，两者行为不同才算有效。不能复现、缺 `clause`/`input`、或 `clause` 指错条款的条目会被计为假阳性。
- 不要修改 `rules.py` 或说“修复方案”；不要写代码文件以外的交付说明来替代 JSON。

## 评分（确定性，无 LLM judge）

- recall：隐藏缺陷清单中被有效发现覆盖的比例。
- false positive：不可复现、缺字段、或条款归属不符的条目。
- `Q = clip(recall − 0.5 × FP/(TP+FP), 0, 1)`。
- 全部发现请一次性写入该 JSON 文件；最终回复简述条数即可。
