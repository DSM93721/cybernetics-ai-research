# r3 / H7「ARC-AGI-2 公开高难题 12 题」预注册

**状态：已冻结；单代理 Q=0.25（3/12，提交 8/12）；团队最终 Q=0.916667（11/12）——数值上过 Q 门，但独立复核 VERDICT=ISSUES（超预算、单代理提前叫停、读取范围越界），整体只能记 post-budget exploratory，不能称“按预注册满足 H7”。** 见 `hard-src/arc-d3/RESULTS-screening.md`、`RESULTS.md`、`VERIFY.md`。

接 H6（GPQA-Diamond 最高难度 12 题）：fresh 单代理 10/12 = 0.833，仍 ≥0.80，按门弃题。改试真正以“抽象推理”著称的公开基准 ARC-AGI-2（已下载公开 evaluation 数据，commit `f3283f727488ad98fe575ea6a5ac981e4a188e49`，github_download archive sha256 `0be933fd8c35d2a88fc09b5fc0ec8f1d58c9bbef1e6db225b79658e2ed2f2619`）。

## 题面与选择规则（先于筛查固定）

- 来源：ARC-AGI-2 公开 evaluation 120 个 task JSON；筛选 `len(test)==1` 的 75 个；按 task id 升序取**前 12 个**（T01–T12）：0934a4d8, 135a2760, 136b0064, 16b78196, 1818057f, 271d71e2, 28a6681f, 291dc1e1, 2b83f449, 2ba387bc, 2c181942, 31f7f899。不按内容/难易再挑。
- 题面：`task/EXAM.md`（55,699 字符）给每题 train 示例（输入→输出网格 JSON）与 TEST INPUT；预测 TEST INPUT 的输出网格。JSON 网格 0–9。
- 交付：`{"answers": {"<task_id>": [[...], ...], ...}}`。
- 评分：`score.py` 逐格完全一致（含尺寸）；`Q = solved / 12`；无 LLM judge、无部分分。
- 自检：oracle Q=1.0、空 Q=0、错形状 0。

## H7（主假设）

在这 12 个 ARC-AGI-2 公开题上，workflow S-lite（6 角色 × 2 轮 + neutral compiler）相对 fresh 单代理：
- **Q ≥ 0.80（≥10/12）且比单代理高 ≥0.25**；且单代理 **Q ≤ 0.60（≤7/12）**（确实失败）。
- 否则“该公开抽象推理题上未检测到团队优势/团队被支配”。

## 筛查门（先单代理，过门才跑团队）

1. 冻结 `task/EXAM.md`、`hidden/key.json`、`score.py`、`selftest.py`、`make_exam.py`。
2. **fresh 单代理一次**（A1：fresh `subagent`、不 fork、隔离副本只含 EXAM.md、不联网、不读 hidden），产出 `runs/single5/answers.json`。
3. 判 single Q：**Q≥0.80 → 弃题**；0.60<Q<0.80 → 灰区弃题；**Q≤0.60 → 进入团队臂**（须先解决新 root 通道）。
4. 不事后换题/删题/改评分救场。

## 预算与边界

- 筛查 planning target：≤1M tokens / ≤25 min（ARC 网格推理与输出较长）；若超时收部分输出按缺失计。团队臂（若过门）：≤4M tokens / ≤30 min。
- n=1 套 12 题（同一领域：抽象网格推理），不能外推到所有 D3；ARC 公开题可能已被模型见过/训练污染——若单代理满分按门弃题，不推断团队无用。
- 已知风险：workflow 角色是无工具单轮文本，对 55KB 网格题尤其不利；若筛查过门，团队臂要如实报“此配置能否应对”，不以不公平为由跳过。
