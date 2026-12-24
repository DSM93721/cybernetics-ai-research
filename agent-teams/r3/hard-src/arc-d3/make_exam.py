"""Build the ARC-AGI-2 D3 exam: first 12 (by task id) public evaluation tasks that have exactly one test input."""
import json, hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EVAL = ROOT.parent / "arc-agi-2" / "arcprize-ARC-AGI-2-f3283f7" / "data" / "evaluation"

files = sorted(EVAL.glob("*.json"))
single = []
for p in files:
    d = json.loads(p.read_text(encoding="utf-8"))
    if len(d.get("test", [])) == 1:
        single.append((p.stem, d))
print("total tasks", len(files), "single-test", len(single))
sel = single[:12]


def g(grid):
    return json.dumps(grid, separators=(",", ":"))


(ROOT / "task").mkdir(exist_ok=True)
(ROOT / "hidden").mkdir(exist_ok=True)
lines = [
    "# ARC-AGI-2 抽象推理测评（12 题）",
    "",
    "每题给出若干训练示例（INPUT 网格 → OUTPUT 网格）与一个 TEST INPUT；请推导规则并给出 TEST INPUT 对应的输出网格。",
    "网格用 JSON 二维整数数组表示（行 × 列，颜色 0–9）。同一题输出网格尺寸不需要与输入相同，由示例推断。",
    "不要联网；不要读本题以外的文件/数据集/答案。可用 python 做草稿。",
    "",
    "交付：JSON 写入 `__OUT_PATH__`：{\"answers\": {\"<task_id>\": [[...], ...], ...}}，包含下面 12 个 task_id 的预测网格。",
    "每题只看 TEST OUTPUT 是否与隐藏答案逐格完全一致（尺寸也须一致）。",
    "",
]
key = {"items": [], "n": len(sel)}
for idx, (tid, d) in enumerate(sel, 1):
    lines.append(f"## T{idx:02d} — task_id: {tid}")
    for j, pair in enumerate(d["train"], 1):
        lines.append(f"TRAIN {j} INPUT: {g(pair['input'])}")
        lines.append(f"TRAIN {j} OUTPUT: {g(pair['output'])}")
    lines.append(f"TEST INPUT: {g(d['test'][0]['input'])}")
    lines.append("")
    key["items"].append({"id": f"T{idx:02d}", "task_id": tid, "answer": d["test"][0]["output"],
                         "train_count": len(d["train"]), "input_shape": [len(d["test"][0]["input"]), len(d["test"][0]["input"][0])],
                         "answer_shape": [len(d["test"][0]["output"]), len(d["test"][0]["output"][0])]})

(ROOT / "task" / "EXAM.md").write_text("\n".join(lines), encoding="utf-8")
key["selection_rule"] = "ARC-AGI-2 public evaluation, files sorted by task id, filtered to exactly one test input, first 12; answers = test[0].output"
key["source_commit"] = "f3283f727488ad98fe575ea6a5ac981e4a188e49"
(ROOT / "hidden" / "key.json").write_text(json.dumps(key, ensure_ascii=False, indent=1), encoding="utf-8")
print("exam chars", len("\n".join(lines)))
for it in key["items"]:
    print(it["id"], it["task_id"], "train", it["train_count"], "in", it["input_shape"], "out", it["answer_shape"])
