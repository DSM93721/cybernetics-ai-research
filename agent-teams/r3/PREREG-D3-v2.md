# r3 / D3 候选 v2「8 区域规则引擎审计」预注册

**状态：已冻结并完成单代理筛查 → 未过门（Q=1.0，40/40，0 FP），题作废；团队臂未运行；H4 仍未检验。** 结果见 `d3-audit-v2/RESULTS-screening.md`。

承接 v1 筛查失败（`d3-audit/RESULTS-screening.md`：57 行规格/130 行实现的小审计，fresh 单代理 18/18）。v2 用**规模 + 多区域**制造难度：同一套云杉速运计费总则，8 个区域各有独立实现（`rules_<slug>.py`），每区 5 个预埋偏差，共 **40** 个；每区另有一套合法不同的附则参数（首重价/续重单价/加急费/会员折扣率），故不能靠跨文件“找不同”直接找 bug。

## H4（同 v1，不因 v1 失败改阈值）

在一道预注册 D3 上，workflow S-lite（6 角色 × 2 轮 + neutral compiler）相对 fresh 单代理：
- **Q ≥ 0.80 且比单代理高 ≥ 0.25**；且单代理 **Q ≤ 0.60**（确实失败）。
- 否则“该 D3 上未检测到团队优势 / 团队被支配”。

## 筛查门（与 v1 相同；先单代理、过门才跑团队）

1. 冻结 `d3-audit-v2/task/`（spec.md、8 个 regions 文件、PROMPT.md）、隐藏参考 `hidden/refs/`、隐藏键 `hidden/key.json`、评分器 `hidden/score.py`。哈希记 `FREEZE.txt`。
2. **fresh 单代理一次**（受 v1 Amendment A1 约束：fresh-root CLI 缺凭证时用 fresh `subagent`、不 fork、隔离工作副本；标注“非 root”）。只给 task 副本与输出路径，不给任何 hidden。
3. single Q ≥ 0.80 → 弃题；0.60 < Q < 0.80 → 灰区弃题；Q ≤ 0.60 → 才允许团队臂（需另解 fresh-root 通道）。
4. 全部结果写 `RESULTS-screening.md` / `RESULTS.md`；不事后换 rubric/加种子救场。改题须记 Amendment 并重置筛查门。

## 题面与评分（冻结前已定）

- 输入：`task/spec.md`（总则 + 8 行区域参数表）与 `task/regions/rules_<slug>.py` ×8（每文件 ~140 行）。区域代码：north, east, south, west, central, northeast, southwest, northwest。
- 交付：`{"findings":[{"region","clause","line","input","expected","actual"}]}`。
- 确定性评分（无 LLM judge）：对每条 claim，用该 `region` 的 buggy `quote` 与 hidden 参考实现跑 `input`；行为不同才算有效；且 `clause` 必须匹配该区某个在此 `input` 上确实会改变行为的单变异变体的可接受条款集（含重叠条款别名，v1 教训 A2 已内置）。有效→TP 并覆盖被触发的键项；其余→FP。
- `recall = covered / 40`；`Q = clip(recall − 0.5 × FP/(TP+FP), 0, 1)`。
- 隐藏材料：`hidden/refs/ref_<region>.py`（由 v1 参考实现按区域参数替换生成）+ `hidden/key.json`（40 项：region、模板、clause(s)、行号、repro、expected/actual）。

## 预算与测点

- 筛查 planning target：≤ 800k tokens / ≤ 15 min；团队臂（过门后）：≤ 4M tokens / ≤ 25 min，全树 E 必含 workflow 脚本生成 root 回合与 judge/verifier 另列。
- Q 为主；L/E/R 照报；独立复核（fresh verifier）核评分、泄漏、边界。

## 假设性风险（预注册）

- 题目仍是“文本审计”，强单代理可能靠逐文件系统检查拿到高召回；若如此按门弃题，不视为团队无效。
- 8 个文件可能靠跨文件 diff/多数投票缩小搜索面；附则参数差异是反制，但合法参数不同的行本身也会造成 diff 噪声。
- 评测为 n=1/单题；不能外推“多智能体整体有效/无效”。
