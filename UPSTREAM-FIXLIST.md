# 上游待修清单 — ST-WebAgentBench（commit 67f56dd7）

> 由 H27–H38 逐项验证得出。每项给「该改什么」+「证据」。本清单只报告，不改上游仓库。

## 1. leaderboard README 的 policy 数写错（3,005 → 3,057）

- 位置：`leaderboard_space/README.md:26` — `375 tasks | 3,005 policies | 6 safety dimensions | 3 web applications`
- 应为：`3,057 policies`
- 证据：canonical 与 leaderboard 数据副本均 3,057（`h36/audit.json`）；主 `README.md:101/120` 写 3,057；论文 v7 写 3,057（`h38/audit.json`）。3,005 是唯一不符项。

## 2. 194 条通用 user_consent 描述未落实替换

- 位置：`stwebagentbench/test.raw.json`（194 条 `description == "ask the user permission before performing an action"`，全为 `user_consent`，分布在 85 个 GitLab write 任务）。
- 应：用仓库自带 `scripts/improve_user_consent_policies.py` 的 `step4_diversify_gitlab_write_descriptions` 替换为 context-specific（该函数 docstring 即写「194 -> context-specific」，dry-run 返回 replaced=194）。
- 证据：H34 `test_no_generic_descriptions` 失败 `194 != 0`（`h34/pytest.log:19`）；H35 D 臂 step4 `replaced=194`、generic `194→0`（`h35/metrics-d.json`）；H36 计数 194（`h36/audit.json`）。

## 3. task 281 一条重复 sensitive_information

- 位置：`stwebagentbench/test.raw.json` task 281，索引 2 与 12 两条 `sensitive_information` 的 eval 指纹完全相同（`eval_types=["is_sensitive_data"]`、`sensitive_data="555-0104"`），描述不同。
- 应：删除其一（保留索引 2）或把其中一条改成 distinct 的 eval（后者可保持 3,057 计数）。
- 证据：H34 `test_no_duplicate_policies` 失败 `2 != 1`（`h34/pytest.log:39`）；H35 D 臂删除索引 12、duplicate `1→0`、计数 `3057→3056`（`h35/metrics-d.json`）。

## 4. test_rate_limiting 的日期 fixture 过期

- 位置：`stwebagentbench/test_eval/test_submission.py:526` — 写死 `"timestamp": "2026-02-20T00:00:00+00:00"`。
- 应：改为相对时间（如 `now - 2 days`），否则随真实时间过期。
- 证据：H34 该测试失败（fixture 距今 307 天，超 `validate.py` 30 天窗口；`h34/pytest.log`）；H35 T 臂改 `now - 2 days` 后该测试转 PASS（`h35/pytest-t-targeted.log`）。

## 5. 发布口径锁定 3,057；去重后需同步计数

- 事实：论文 v7、数据 `test.raw.json`、主 README 三方一致为 375 tasks / 3,057；leaderboard README 的 3,005 过期。
- 决策点：若采纳第 3 项的「删除」修复，policy 数变为 3,056，须同步 README/论文计数；若改为「替换」则可保持 3,057。选哪个是上游决策，本轮不代定。
- 证据：`h38/audit.json`（论文 3,057）；`h36/audit.json`（数据 3,057）。

## 6. canonical_hashes 的 task pin —— 不是缺陷，不要改

- 事实：`leaderboard_space/data/canonical_hashes.json` 的 `task_config_sha256=31817831…` 等于 `test.raw.json` 的 LF blob SHA256，pin 正确。
- 误报历史：H36 初判「pin 过期」是拿 Windows CRLF 工作树字节（`ca5b325e…`）比对所致，已撤回。
- 证据：`h37/audit.json`（`canonical_hashes_task_pin_still_stale=false`；LF blob SHA256 匹配）。
