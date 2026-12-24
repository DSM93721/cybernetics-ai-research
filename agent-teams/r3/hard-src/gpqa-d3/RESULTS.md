# H6 / GPQA-Diamond 最高难度 12 题 — 单代理筛查结果（未过门）

日期：2026-12-24。题面/答案键冻结见 `FREEZE.txt`；预注册见 `r3/PREREG-D3-gpqa.md`。

- 来源：GPQA Diamond 官方 zip（`gpqa_diamond.csv`，198 行）。选择规则：`Writer's Difficulty Estimate` 为 `Post-graduate level or harder` 的全部 12 题，按 Record ID 排序 Q01–Q12。选项洗牌 seed=6（首个使正确字母 A/B/C/D 各 3 题的种子；正确字母序列 `BCADADDBCABC`）。
- 单代理：按 A1 用 fresh subagent（`single-screen-4`，不 fork、零继承上下文、只见 EXAM 的隔离副本）作答；交付 `runs/single4/answers.json`。
- 评分（`score.py`，逐题字母匹配）：**correct 10 / 12，wrong 2，missing 0，Q = 0.833333**。错题：Q06、Q08。
- 预注册门：Q≥0.80 → 弃题（太易）；**未过门**，不跑团队臂；H6 未进入检验。
- 结论：即便取 GPQA-Diamond 的“研究生后或更难”全部 12 题，fresh 单代理仍拿 10/12（0.833），达不到“单代理确实失败（≤0.60）”。公开基准可能训练污染，也可能是模型确实强；n=1、12 题、同模型，不能外推。

**下一步**：已转向 ARC-AGI-2 公开 evaluation 前 12 个单 test 输入任务（见 `../arc-d3/RESULTS.md`）。
