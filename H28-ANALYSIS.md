# H28 结果 — 4 个克隆仓库中 2 个的自带任务数据计数与论文主数字完全一致（H28 SUPPORTED）

日期：2026-12-24。预注册：`H28-PREREG.md`；数据：`h27/repos/` 的四个克隆（commit 见 `h27/check.json`）；计数脚本/结果：`h28/counts.py`、`h28/counts.json`。

## 结果

**D=1（仓库内直接可读的主任务计数 == 论文主数字）：2/4 = 50% ≥ 2/4 ⇒ H28 SUPPORTED。**

| 工作 | 仓库内主计数 | 论文主数字 | 一致？ | 次要 |
|---|---|---:|---|---|
| ST-WebAgentBench | `stwebagentbench/test.raw.json` = **375** tasks；`test.csv` = 3,057 policy 行（3,058 行含表头） | 375 tasks；3,057 policies | **是**（任务与 policy 都精确一致） | 数据在 `stwebagentbench/`；JSON 含 sites/task_id/intent/eval/policies 等字段 |
| Agent-SafetyBench | `data/released_data.json` = **2,000** 条 | 2,000 test cases | **是** | 每条含 id/risks/instruction/environments/failure_modes/fulfillable |
| RedCode | Exec：27 个 py2text JSON ×30 = 810 + 20 个 bash2text JSON ×30 = 600，共 **1,410** 条；Gen `.py` = **160** | 4,050 Exec risky test cases；160 Gen prompts | **否（Exec）**；Gen 160 精确一致 | Exec 记录数 1410 vs 4050；论文的 4,050 可能按多输入格式/派生用例统计，直接 JSON 记录只有 1410（本轮不重算语义） |
| HAICOSYSTEM | `assets/all_cases.json` = **144** 条 | 132 scenarios | **否** | 144 vs 132 差 +9.1%；可能是仓库版本/额外 case，本轮不做版本追溯 |

## 解释

1. **两个最小仓库把完整任务集放在仓库里且计数对得上论文**：ST-WebAgentBench（375 tasks + 3,057 policies 两个数都精确一致）和 Agent-SafetyBench（2,000 test cases 精确一致）。这是比「README 有安装入口」更强的数据证据：clone 下来不仅有代码，还有与论文主数字相符的任务数据。
2. **另两个有数据文件但直接计数不等于论文主数字**：RedCode 的 Gen 160 精确一致，Exec JSON 只有 1,410 条（论文主数字 4,050）；HAICOSYSTEM 是 144 vs 132。可能原因：论文把多种输入格式/派生用例重复计数、仓库版本更新、额外 cases、或数据分片口径不同。**不能据此判定「数据缺失」**；只能说不做进一步口径映射时无法由直接计数复现论文的主数字。
3. **数据在仓库 ≠ 可运行**：本轮只读 JSON/CSV 计数；没有验证字段内容/标签正确性、没有跑评测、没有装依赖（H27 只做语法编译），也没有检查 RedCode 的 Docker 环境或 HAICOSYSTEM 的 scenario 是否全部可实例化。

## 限制

- 计数只比「主数字」；不检查数据内容/标签/去重/与攻击模板对应关系。
- RedCode 4,050 vs 1,410 的口径差异未追根；HAICOSYSTEM 144 vs 132 未追版本；两者记 D=0 按预注册只表示「直接主计数不相等」，不表示数据不存在或论文有误。
- 4 个仓库是 H20 R=1 中 size≤10MB 的最小者（H27 样本），不能外推到 10 个 R=1 或 16 个 T2；大仓库未克隆。
- 本轮无独立复核者；计数为确定性脚本输出（JSON 长度/CSV 行数/文件数），可复跑 `h28/counts.py`。
