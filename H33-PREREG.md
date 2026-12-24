# H33 预注册 — 换 uv 解析器再试 ST-WebAgentBench 的干净安装与 evaluator 测试

冻结：2026-12-24，H32 后。**披露**：H31 的 pip 解析 >13.5 分钟未完成（requirements 未改）。冻结前已确认可在现有 venv 里 pip 安装 `uv`（uv 0.14.0），并确认 PyPI 可达；尚未用 uv 安装 ST 的 requirements、尚未运行其 pytest。本轮只换解析器，不改 requirements/不 pin 版本/不换包内容。

## 样本与操作（写死）

- 仓库：ST-WebAgentBench 克隆（`h27/repos/ST-WebAgentBench`，commit `67f56dd7…`）。
- 新 venv：`h33/venv`（bundled Python 3.12.14）。先用该 venv 的 pip 装 `uv`（工具，非项目依赖）。
- 安装命令：
  1. `uv pip install -r requirements.txt --python h33/venv/Scripts/python.exe`（在仓库根目录；uv 解析并安装同一份 requirements）；
  2. `uv pip install -e ./browsergym/stwebagentbench --python h33/venv/Scripts/python.exe`；
  3. `PYTHONPATH=. h33/venv/Scripts/python.exe -m pytest -q`（同 H31；不装 Chromium/浏览器、不设 API key、不跑 demo agent）。
- 每步记录 exit code、耗时、最后输出；uv 安装最长给 ~10 分钟（超时即杀）；uv 若因网络/PyPI 失败允许一次重试，仍网络失败记 X；若解析/构建失败记 REFUTED（非 X）。
- **H33**：步骤 1 与 2 成功（exit 0）且 pytest exit 0 ⇒ **SUPPORTED**；安装失败或 pytest 有 failure/error ⇒ **REFUTED**；纯网络失败 ⇒ X/INCONCLUSIVE。

## 限制

- 单仓库案例（ST-WebAgentBench，H27 最小 4 个 R=1 之一）；不能外推其他仓库/16 个 T2。
- 只换解析器（uv），不改依赖版本；uv 与 pip 的 resolution 结果可能不同（若成功，说明 pip 的 13.5 分钟失败主要不是「依赖无解」，很可能是 pip 解析回溯）；成功安装不等于端到端可跑（未装 Chromium、未配置 WebArena 服务、未设 OPENAI_API_KEY）。
- 即使 pytest 通过，只代表 evaluator 测试在该环境通过，不代表 benchmark 效度或标签正确。若 pytest 需要浏览器/外部服务，失败也不等于项目整体不可运行。
- 环境为当前 Windows + Python 3.12.14；包索引状态随时间变化；uv 0.14.0。
