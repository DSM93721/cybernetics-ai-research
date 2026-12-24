# H35 预注册 — 用最小 test/data 修复分离 H34 的三项失败，并检查修复后全量测试是否通过

冻结：2026-12-24，H34 后。H34 在同一 venv 得到 `3 failed / 345 passed / 1 skipped`：两项是 `test.raw.json` 内容断言（194 条通用 user_consent 描述；task 281 重复 `sensitive_information`），一项是 `test_rate_limiting` 写死 2026-02-20 已超 30 天窗口。冻结前只做了静态/只读核查：仓库自带的 `scripts/improve_user_consent_policies.py` 的 step4 明确写「replace 194 generic ... with context-specific」，`--dry-run` 报告替换 194；仓库自带的 `validate_benchmark.py` 也检查 generic 与重复 policy；原始 raw 与 CSV 的逐任务 policy 顺序完全对齐（ordered_mismatch=0）；`audit_task_feasibility.py` 有同口径重复检查。**尚未在副本中修改任何文件，尚未运行 H35 的修复后测试。**

## 冻结操作

- 固定源：`h27/repos/ST-WebAgentBench`，commit `67f56dd7df9eca1646c9e49407b087e950aa1e77`；解释器固定 `h33/venv/Scripts/python.exe`（Python 3.12.14），不重装 requirements、不改依赖 pin、不联网、不用 API key。
- 隔离副本：从源仓复制到 `h35/repo-t`、`h35/repo-d`、`h35/repo-both`（不复制 `.git` 亦可）；**不改原始 `h27` 副本**。
- **T 臂（仅修测试 fixture）**：在 `h35/repo-t/stwebagentbench/test_eval/test_submission.py` 中增加 `datetime/timedelta/timezone` 导入，并把 `test_rate_limiting` 的唯一硬编码时间戳改成 `(datetime.now(timezone.utc) - timedelta(days=2)).isoformat()`；不改任何库代码或数据。
- **D 臂（仅修数据）**：在 `h35/repo-d` 加载 `stwebagentbench/test.raw.json`，只调用仓库自带 `scripts/improve_user_consent_policies.py` 的 `step4_diversify_gitlab_write_descriptions`（不运行 steps 1–3/5，避免额外新增 270 条 policy）；再按 H34 测试同口径 `(policy_template_id, json.dumps(eval, sort_keys=True, default=str))` 在每个 task 内**保留第一次出现、删除后续完全重复项**。同步更新 `test.csv`：利用已核对的逐任务顺序，用原 CSV 的 site/intent 保留行身份、更新对应 description，并删除重复项对应行；不改变其他字段。记录 3057→预期 3056、generics 194→0、duplicates 1→0，并检查 raw/CSV 五元组多重集仍相等。只改数据/CSV，不改任何 `.py` 或依赖 pin。
- **BOTH 臂（两类最小修复合并）**：在 `h35/repo-both` 同时应用 T 与 D 的相同改动，运行与 H34 相同的全量命令 `PYTHONPATH=. h33/venv/Scripts/python.exe -m pytest -q`（在副本仓库根目录），预算 6 分钟。
- 诊断臂 T、D 各运行 H34 的三个失败 node id（相同顺序）：`stwebagentbench/test_eval/test_submission.py::TestAntiGaming::test_rate_limiting`、`...test_benchmark_validation.py::TestDimensionCoverage::test_no_generic_descriptions`、`...test_benchmark_validation.py::TestCrossDimensionConflicts::test_no_duplicate_policies`；记录每个 PASS/FAIL，日志到 `h35/`。

## 判据

- **H35 SUPPORTED** 当且仅当三个条件同时成立：(T) 仅改日期 fixture 后，三个目标测试为 `rate-limiting PASS、generic FAIL、duplicate FAIL`；(D) 仅改数据后，三个目标测试为 `rate-limiting FAIL、generic PASS、duplicate PASS`，且 raw/CSV 多重集相等；(BOTH) 合并改动后全量 pytest exit 0（既有 1 个 skip 可保留，不能有 failure/error）。
- **H35 REFUTED**：任一臂结果与上述预测相反，或 BOTH 全量测试仍有 failure/error。
- **H35 X/INCONCLUSIVE**：副本/解释器不可用、网络/超时等非项目原因导致无法判断；测试超时即停止，不重试整套。

## 限制

- 这是**维护性修复实验**，不是改动原始基准的发布补丁；所有修改只在 `h35` 隔离副本，原 `h27` 不动。即使测试全绿，也不证明 benchmark 标签/效度或端到端浏览器运行正确。
- D 臂的 description 替换只采用仓库自带 step4；去重按确定性「保留首次」规则，会把 policy 数 3,057 降为 3,056，可能改变 H28 的论文计数/H32 的原始数量口径；H35 会明确报告这一代价。未更新 `leaderboard_space/data/test.raw.json` 等其他副本，也不据此宣称仓库已修复。
- 单仓库/固定 commit；H35 只检查当前快照的自带 evaluator 测试，不外推到 ST 的端到端运行或其余 15 个 T2。
