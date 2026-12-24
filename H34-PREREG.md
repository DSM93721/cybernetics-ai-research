# H34 预注册 — 同一 venv 只补 pytest，重跑 ST-WebAgentBench evaluator 测试

冻结：2026-12-24，H33 后。H33 已确认：在 commit `67f56dd7df9eca1646c9e49407b087e950aa1e77` 上，uv 0.14.0 用 54.1 秒装完 requirements（97 包）、13 秒装完本地 editable；随后 `python -m pytest -q` 因 venv 未装 pytest 而 exit 1，未收集/未运行任何测试。H34 只修复这个预注册遗漏。

## 冻结条件与操作

- 复用现有 `h33/venv`（Python 3.12.14）和同一仓库 `h27/repos/ST-WebAgentBench`、同一 commit；**不重装 requirements，不改 requirements，不换任何项目依赖 pin**。
- 先保存补装前 `python -m pip freeze` 到 `h33/before-h34-pip-freeze.txt`（已保存，99 行），补装后再存 `h33/after-h34-pip-freeze.txt`；核对旧包版本不变，只允许新增 pytest 及其所需小依赖。
- 仅用该 venv 的 pip 补装测试运行器：`h33/venv/Scripts/python.exe -m pip install pytest`（不指定项目依赖/不做 requirements 安装；记录解析到的 pytest 版本）。安装预算 3 分钟；网络失败允许 1 次重试，仍失败记 X；包冲突/构建失败记 REFUTED。
- 在仓库根目录重跑与 H33 完全相同的命令：`PYTHONPATH=. h33/venv/Scripts/python.exe -m pytest -q`。日志写入 `h34/pytest.log`；记录 exit code 与耗时。pytest 预算 6 分钟，超时即杀并记 X/INCONCLUSIVE（不把超时算测试失败）。
- 不安装 Chromium/playwright 浏览器、不设 API key、不调用 LLM、不跑 demo agent；只运行仓库配置的 `stwebagentbench/test_eval`。

## 判据

- **H34 SUPPORTED**：pytest 补装成功，且同一命令 exit 0（全部通过，无 failure/error）。
- **H34 REFUTED**：pytest 成功启动并完成收集后，存在测试 failure/error，或测试阶段因项目依赖/导入失败而 exit 非 0。
- **H34 X/INCONCLUSIVE**：因网络、测试被超时中止或其他非项目原因无法判断。

## 限制

- 单仓库案例；只回答「补上运行器后，仓库自带的 evaluator/submission 测试在这套 Python 依赖环境能否通过」。
- 即使通过，也不证明 benchmark 端到端可跑、标签正确或效度充分；未装浏览器、未配置站点、未用 API key。
- pytest 版本取补装时的 PyPI 最新兼容版并在结果中记录；这不改动 H33 的 requirements pin。uv 0.14.0、Windows、Python 3.12.14、包索引 2026-12-24 状态。
