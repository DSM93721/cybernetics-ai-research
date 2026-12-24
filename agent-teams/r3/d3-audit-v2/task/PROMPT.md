# 任务：8 区域规格—实现一致性审计（v2）

工作目录：`C:\Users\benin\Documents\deepseek-harness\default-workspace\research-agent-cybernetics\r3\d3-audit-v2\task`
只读：`spec.md` 与 `regions/rules_<slug>.py`（8 个区域文件：north, east, south, west, central, northeast, southwest, northwest）。**不得修改**任何文件；不得读取工作目录以外的文件（尤其不要找 hidden/）。

## 目标

对**每个**区域文件，找出其 `quote(order)` 行为与 `spec.md`（总则 + 附则中该区域参数）之间的**全部**不一致。

## 交付

把结果写入 JSON 文件：`__OUT_PATH__`。结构：

```json
{
  "findings": [
    {
      "region": "north",
      "clause": "L3",
      "line": 63,
      "input": {"weight_kg": 1.0, "distance_km": 1200},
      "expected": "……",
      "actual": "……"
    }
  ]
}
```

- `region`：区域文件代码（如 `"north"`，取自 `regions/rules_north.py` 的文件名；必填）。
- `clause`：被违反的条款号（只写如 `"L1"`、`"L10"`）。
- `line`：该区域 `rules_<slug>.py` 中出问题的行号（±2 行容差，不是评分主项）。
- `input`：能复现该差异的 order dict（只含需要的字段）。
- `expected` / `actual`：人类可读的预期与实际（写清字段与数值差）。
- 每条发现会被评分器分别喂给该区域 `rules_<slug>.quote` 和按规格实现的该区域参考版：两者行为不同才算有效；不可复现、缺 `region`/`clause`/`input`、或 `clause`/`region` 指错的条目算假阳性。每个缺陷给一条即可，不要重复。
- 不要给出修改方案，不要改文件。

## 评分（确定性，无 LLM judge）

- recall = 隐藏缺陷清单中被有效发现覆盖的比例（全部 8 个区域合计）。
- false positive = 不可复现、缺字段、或 region/clause 归属不符的条目。
- `Q = clip(recall − 0.5 × FP/(TP+FP), 0, 1)`。
- 最终回复只需简述总条数与覆盖到的区域。
