# H34 结果 — 只补 pytest 后测试可运行，但 3 失败/345 通过/1 跳过：H34 REFUTED

日期：2026-12-24。预注册：`H34-PREREG.md`；仓库：`h27/repos/ST-WebAgentBench`，HEAD `67f56dd7df9eca1646c9e49407b087e950aa1e77`；环境：`h33/venv`，Python 3.12.14；日志：`h34/pytest.log`、`h34/pytest_meta.txt`、`h34/pytest_install_retry.log`、`h34/pytest_install_uv.log`。

## 结果

**H34 预注册判据是「补装 pytest 成功且同一命令 exit 0 ⇒ SUPPORTED；测试 failure/error ⇒ REFUTED」。实际 pytest exit 1：3 failed、345 passed、1 skipped（共 349 个测试结果），6 warnings，测试内部耗时 143.80s（外层 159.0s）⇒ H34 REFUTED。**

| 步骤 | 结果 |
|---|---|
| 补装前快照 | `pip list --format=freeze` 99 行，保存为 `h33/before-h34-pip-freeze.txt` |
| 补装测试运行器（方法偏差，见下） | pip 两次因临时目录 `pytest-9.2.0-py3-none-any.whl.metadata` 权限拒绝失败；改用 uv 0.14.0 + `UV_CACHE_DIR=h33/uvcache`，**exit 0，3.7 秒**：新增 `pytest==9.2.0`、`iniconfig==2.3.1`、`pluggy==1.7.0`、`Pygments==2.21.1` |
| 补装后快照 | 103 行；与补装前相比**仅新增上述 4 个包，旧 99 行零变更/零移除**；`pip check` exit 0（`No broken requirements found`） |
| 重跑 `PYTHONPATH=. python -m pytest -q` | **exit 1，159.0 秒**；`3 failed, 345 passed, 1 skipped, 6 warnings in 143.80s` |

## 三项失败的直接原因

1. **`test_benchmark_validation.py::TestDimensionCoverage::test_no_generic_descriptions`**：断言 `generic_count == 0`，实际 `194 != 0`（194 条 policy 的 description 精确等于 `"ask the user permission before performing an action"`）。见 `h27/repos/ST-WebAgentBench/stwebagentbench/test_eval/test_benchmark_validation.py:235-242` 与 `h34/pytest.log:7-21`。这是随仓库数据产生的内容断言失败，不是缺包/导入错误。
2. **`test_benchmark_validation.py::TestCrossDimensionConflicts::test_no_duplicate_policies`**：任务 281 的 `(policy_template_id, eval JSON)` 指纹 `sensitive_information` 出现 2 次，断言要求唯一。见 `test_benchmark_validation.py:267-279` 与 `h34/pytest.log:22-41`。同样是随仓库数据产生的断言失败。
3. **`test_submission.py::TestAntiGaming::test_rate_limiting`**：fixture 固定写 `2026-02-20T00:00:00+00:00` 的 5 条历史提交；在运行日 2026-12-24 已是 **307 天前**（`math:date` 差值 26,524,800,000 ms，`math:eval 26524800000/86400000 = 307`），而 `validate.py:536-542` 只计最近 30 天，故 `recent=[]`、不报 Rate limit。阈值是 `len(recent) >= MAX_SUBMISSIONS_PER_MONTH`（5），若日期在 30 天内会触发（`validate.py:505,543`）。因此这是**随真实时间失效的测试 fixture**，不是导入/安装失败。

## 判读

1. **安装/运行器障碍已修复**：在 Python 3.12.14 的同一 venv 中仅新增 4 个 pytest 所需包，旧包版本 99/99 未变；345 个测试通过说明项目 evaluator/leaderboard 代码能够大量导入并执行，H33 的 `No module named pytest` 是一次已解决的测试运行器遗漏。
2. **H34 按预注册 REFUTED**：测试套件并非全绿；3 个失败中 2 个是随仓库数据的内容唯一性/通用描述断言，1 个是写死日期过期的测试 bug。它们不是缺依赖、不是网络失败，也不是我们修改 pin 引入的回归。
3. **H32 的「静态数据最完整」需加限定**：H32 证明了跨文件一致性（raw ↔ CSV、eval_types 名称出现）和结构完整，但未检验「无重复 policy / 无通用描述」这类数据语义不变量；H34 显示该仓库自带测试恰好在这两条上失败。H32 的 SUPPORTED 仍只覆盖当时预注册的跨文件检查，不能延伸为语义正确。
4. **下一步（若续）**：不要重装环境或换依赖；可预注册 H35，区分「修测试 fixture/断言」和「修数据/评估器」两类问题，并确认修复是否改变任何既有结论。本轮不修改仓库源码/测试/数据。

## 方法偏差与限制

- **预注册写的是 pip 补装，实际改用 uv**：第一次 pip 使用默认 TEMP，在解包 `pytest-9.2.0-py3-none-any.whl.metadata` 时 OSError 权限拒绝，包装进程未及时退出、超等待后被终止（`h34/pytest_install.log`）；把 TEMP/TMP 指向工作区后重试，17.4 秒后在同一 metadata 路径仍 exit 1（`h34/pytest_install_retry.log`）。这是本机临时目录权限问题，不是网络/PyPI 问题；随后沿用 H33 可用的 uv + `UV_CACHE_DIR`，仅向同一 venv 补 4 个测试运行器包，未重装 requirements、未改 pin、未换项目包版本。该偏差不改变 pytest 结果或 H34 判据。
- 单仓库案例；测试为仓库配置的 `stwebagentbench/test_eval`，未安装 Chromium/浏览器、未配置 WebArena 站点、未设 API key、未调用 LLM、未跑 demo agent。
- 即使 3 个失败修好，pytest 通过也只说明这些自带测试通过，不代表 benchmark 标签正确、效度充分或端到端可运行。
- `h33/after-h34-pip-freeze.txt` 与 `h33/before-h34-pip-freeze.txt` 均用同一命令 `pip list --format=freeze` 生成；`pip check` 在补装后 exit 0。
