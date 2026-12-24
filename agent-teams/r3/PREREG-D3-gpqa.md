# r3 / H6「公开高难题 GPQA 最高难度 12 题」预注册

**状态：冻结前草案（写入后即冻结，见 `hard-src/gpqa-d3/FREEZE.txt`）；未执行。**

三个合成 D3 候选（v1/v2/v3）连续未过筛查门（单代理 Q=1.0），已触发停止规则、停止 H4。按此前规划改走**公开、已知难的单代理题目**，不再自己造题。

## 题面与选择规则（先于筛查固定）

- 来源：GPQA Diamond（`gpqa_diamond.csv`，官方仓库 `idavidrein/gpqa` dataset.zip，解压后 198 行；sha256 记在 `hidden/key.json` 的 `source_sha256`）。
- 选择规则：取 `Writer's Difficulty Estimate` 恰为 `Post-graduate level or harder (...)` 的全部 **12** 题，按 `Record ID` 排序编号 Q01–Q12；不按内容或答案再挑。
- 选项顺序：用 `random.Random(6*100+i)` 洗牌；seed=6 是预先生成的第一个使正确字母 A/B/C/D 各 3 题 的种子（避免位置泄露）。
- 交付：`{"answers":[{"id":"Q01","choice":"A"},...]}` 12 条。确定性评分：答对题数/12，无 LLM judge。
- 文件：`hard-src/gpqa-d3/task/EXAM.md`（给臂）、`hidden/key.json`（不给臂：正确字母/选项原文/来源元数据）、`score.py`、`selftest.py`（oracle Q=1.0、空 0）。

## H6（主假设）

在这 12 题上，workflow S-lite（6 角色 × 2 轮 + neutral compiler）相对 fresh 单代理：
- **Q ≥ 0.80 且比单代理高 ≥0.25**；且单代理 **Q ≤ 0.60**（确实失败）。
- 否则“该公开难题上未检测到团队优势/团队被支配”。

## 筛查门（先单代理，过门才跑团队）

1. 冻结 `task/EXAM.md`、`hidden/key.json`、`score.py`、`selftest.py`、`make_exam.py`。
2. **fresh 单代理一次**（A1：fresh `subagent`、不 fork、隔离工作副本、仅见 EXAM、不联网、不读 hidden），产出 `runs/single4/answers.json`。
3. 判 single Q（正确题数/12）：**Q≥0.80 → 弃题**（太易）；0.60<Q<0.80 → 灰区弃题；**Q≤0.60 → 进入团队臂**（需新 root；见下）。
4. 不事后换题/换种子/删题救场。12 题全不解散。

## 团队臂（若过门；新 root 仍待解）

- 同 12 题、同评分；workflow S-lite：6 角色 R1 各自独立作答 → 6 fresh R2 看 6/6 R1 修订+跨队批评 → neutral compiler 汇总 12 题最终答案。约 13 个 fresh 单轮子会话。
- **通道**：仍缺 fresh-root 凭证；若无法解决，将如实标注为“同 root 内 workflow 复跑（root 历史不计入臂）”并明确不等同预注册新 root 口径。
- 预算 planning target：筛查 ≤ 300k tokens / ≤ 15 min；团队 ≤ 2M / ≤ 25 min；全树 E 包含 workflow 脚本生成前置、judge/verifier 另列。

## 边界

- n=1 套 12 题（同一模型、同一领域群：化学/物理/生物的 post-grad 题）；不能外推到所有 D3 或所有多智能体。
- 公开基准可能已被训练数据污染/模型可能“见过”；这是相较合成题的新混淆。若单代答对，按门弃题即可，不能推断“团队无用”。
- 12 题属于不同学科；团队臂若过门，可看 Q 差异分布而不是仅总分。
