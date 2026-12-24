# D3 audit task（r3 / H4）

- `task/`：给被测臂看的全部内容（`spec.md`, `rules.py`, `PROMPT.md` 模板）。
- `hidden/`：不给被测臂看：`reference.py`（规格参考实现）、`key.json`（18 个预埋变异与行号/复现输入）、`build_key.py`（生成与自检）、`score.py`（确定性评分）、`selftest.py`。
- 生成：`python hidden/build_key.py` → 校验“参考实现 + 18 处变异 == task/rules.py”，且每个变异在其 repro 输入上都改变行为。
- 评分自检：`python hidden/selftest.py`（oracle 18 条 → Q=1.0；空 → Q=0；错条款 → FP；重复条 → 不额外计 FP）。
- 冻结哈希：见 `FREEZE.txt`（生成后不得改题；改题须记 Amendment 并重置筛查门）。

筛查门（见 `../PREREG-D3.md`）：fresh root 单代理一次；Q≥0.80 弃题，≤0.60 才进 team 臂，0.60–0.80 灰区弃题。
