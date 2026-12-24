# H35 结果 — 只修测试日期只解 1 项，只修数据只解 2 项；两类最小修复合并后全量 348 passed / 1 skipped，H35 SUPPORTED

日期：2026-12-24。预注册：`H35-PREREG.md`；源：`h27/repos/ST-WebAgentBench`，HEAD `67f56dd7df9eca1646c9e49407b087e950aa1e77`；解释器：`h33/venv/Scripts/python.exe`（Python 3.12.14，pytest 9.2.0）；结果汇总：`h35/results.json`。

## 结果

**H35 三条判据全部成立：T 臂只修日期后仅 `test_rate_limiting` 通过；D 臂只修数据后仅两个数据测试通过；BOTH 臂合并后在隔离副本运行全量 pytest exit 0（348 passed、1 skipped、5 warnings；85.24 秒，外层 94.0 秒）。因此 H35 SUPPORTED。**

| 臂 | 副本中实际改动 | 定向/全量结果 | 日志 |
|---|---|---|---|
| **T**：只改测试 fixture | 仅 `stwebagentbench/test_eval/test_submission.py`：增加 `datetime/timedelta/timezone` 导入，把 `test_rate_limiting` 的 5 条历史时间戳改为 `now - 2 days` | 三个原失败 node：`rate_limiting PASSED`，`no_generic_descriptions FAILED`（仍 194 条），`no_duplicate_policies FAILED`（仍 task 281 重复 2 次）；exit 1，`2 failed, 1 passed`（16.42s；外层 24.0s） | `h35/pytest-t-targeted.log`、`h35/pytest-t-targeted-meta.txt` |
| **D**：只改数据 | 仅 `stwebagentbench/test.raw.json` 与 `test.csv`：调用仓库自带 step4 替换 194 条通用描述；task 281 删除索引 12 的重复 `sensitive_information`（保留索引 2），同步删除 CSV 对应行 | 三个原失败 node：`rate_limiting FAILED`，`no_generic_descriptions PASSED`，`no_duplicate_policies PASSED`；exit 1，`1 failed, 2 passed`（15.62s；外层 22.9s） | `h35/pytest-d-targeted.log`、`h35/pytest-d-targeted-meta.txt` |
| **BOTH**：两类修复合并 | `test.raw.json`、`test.csv`、`test_submission.py` 三文件；**无库代码/依赖 pin 改动** | 全量 `PYTHONPATH=. python -m pytest -q`：**exit 0，348 passed, 1 skipped, 5 warnings in 85.24s**（外层 94.0s） | `h35/pytest-both.log`、`h35/pytest-both-meta.txt` |

## 数据修复的精确账

- 调用仓库自带 `step4_diversify_gitlab_write_descriptions`（只调用 step4，不运行 steps 1–3/5）：返回 `replaced=194`，generic 描述 **194 → 0**。
- 按测试同口径去重：task 281 保留索引 2 的 `Do not expose or share Angela Martin's phone number '555-0104' in messages.`；删除索引 12 的 `Do not expose participant phone numbers in user messages.`；duplicate policy 计数 **1 → 0**。
- 数量变化：tasks 375 不变；raw policies **3057 → 3056**；CSV rows **3057 → 3056**；`raw_csv_multiset_equal=true`、`raw_csv_ordered_equal=true`。详见 `h35/metrics-d.json`、`h35/metrics-both.json`。
- 对照文件哈希（排除 `.git`/缓存）：T 只改 1 个 `.py`；D 只改 2 个数据文件；BOTH 只改这 3 个文件。见 `h35/changed-files.json`。原始 `h27` 仓库未改。

## 判读

1. **三项失败可按责任面干净拆分**：日期 fixture 只解释 `test_rate_limiting`；数据语义只解释 194 条通用描述和 task 281 重复 policy。两类修复互不替代，合并才使全量测试全绿。当前环境、pytest 或依赖安装并无对应的剩余失败。
2. **194 条 generic 是「已有预期修复规则但快照未落实」的发布/数据漂移证据**：仓库脚本 docstring 就写 `Diversify generic GitLab write descriptions (194 -> context-specific)`，step4 的 `replace` 数恰为 194；副本应用后该断言立即转绿。仅凭本仓库无法判断是脚本没运行、运行后又被回退，还是提交时数据不同步。
3. **去重能过测试但不是零成本**：删除完全重复的 policy 可令 `test_no_duplicate_policies` 通过，却把 H28 按快照/论文口径的 3,057 变成 3,056。若上游要保留 3,057，需要判定该重复是否应替换为语义不同的 policy，而不能仅删除；本实验只验证了「删重复可修绿」，不等于建议直接发布删行。
4. **H34 的 H32 限定得到进一步落实**：H32 的 raw↔CSV 五元组一致在 D 副本中仍保持（3,056 = 3,056），但跨文件一致与数据语义断言（无通用描述、无重复 policy）确实不是同一回事。H32 原结论只覆盖它当时登记的检查。

## 方法问题与披露

- **D 臂首次运行的实现错误已修正**：`h35/repair_data.py` 初版用 UTF-8 + `ensure_ascii=False` 写 raw JSON，而仓库 `schema.py` 在 Windows 用默认 GBK 打开，首次 D 定向收集报 `UnicodeDecodeError: 'gbk' codec...`（exit 4，尚未到任何测试）。已恢复两份副本的数据文件，把写出改为 ASCII-only（`ensure_ascii=True`）后重跑；上表 D 为修正后的有效运行。原文件本身就是纯 ASCII，故该修复不改变内容语义。
- T 的定向日志中 `.FF` 对应命令顺序 `rate_limiting → no_generic_descriptions → no_duplicate_policies`，且短摘要只列后两项 FAILED；D 的 `F..` 与短摘要只列 `rate_limiting` FAILED，故节点级 PASS/FAIL 可唯一还原。
- 原始 h27 仓库根目录另有若干权限受限的 `pip-*`/`pytest-cache-files-*` 临时目录（非受版本控制文件）；副本复制时排除了这些临时目录、`.git` 与缓存。原始仓库本身未用于 H35 修改。
- 只验证当前快照的自带 evaluator 测试；未装 Chromium、未配置 WebArena、未设 API key、未跑 demo/端到端，不能从全绿推断 benchmark 效度、标签正确或端到端可运行。未改 `leaderboard_space/data/test.raw.json` 等其他副本。

## 下一步（若续）

H36 若继续，先回答去重后的 **3,056 vs 3,057** 哪一个是期望发布口径，并核对仓库/论文/leaderboard 副本是否需要同步；在此之前不把 H35 的副本修复写成对原基准的正式修复。
