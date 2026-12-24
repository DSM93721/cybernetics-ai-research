# H31 预注册 — 干净 venv 中安装 ST-WebAgentBench 依赖并跑其评测器测试

冻结：2026-12-24，H30 后。**披露**：冻结前已读过 ST-WebAgentBench 克隆的 `requirements.txt`（browsergym==0.7.0、python-dotenv、PyPDF2、openai、pandas、rapidfuzz、pydantic>=2.0）、`Makefile`（有 `make test-evaluations`：`PYTHONPATH=. pytest`）、`browsergym/stwebagentbench/pyproject.toml` 与测试文件名；确认 PyPI 上 browsergym 0.7.0 的 JSON 可访问。尚未创建 venv、未安装任何包、未跑 pytest。本轮是从「clone+语法编译/数据计数」推进到**真实安装与本地测试运行**的第一个案例；不是新样本。

## 样本与操作（写死）

- 仓库：H27 的 ST-WebAgentBench 克隆（`h27/repos/ST-WebAgentBench`，commit `67f56dd7df9eca1646c9e49407b087e950aa1e77`）。
- 环境：`h31/venv` fresh Python venv（bundled Python 3.12.14）；只在此 venv 安装，不污染全局。
- 步骤：
  1. `python -m venv h31/venv`；
  2. `h31/venv/.../python -m pip install -r requirements.txt`（PyPI；不安装浏览器/Chromium；不设 API key）；
  3. `.../python -m pip install -e ./browsergym/stwebagentbench`（Makefile `install` 目标；editable local package）；
  4. `PYTHONPATH=. .../python -m pytest -q`（在仓库根目录，按 pyproject `testpaths=["stwebagentbench/test_eval"]`；即 Makefile 的 test-evaluations 等价物）。
- 每步记录 exit code、耗时、最后若干行输出/错误摘要（不把整屏日志写进报告）。若 pip 因网络/PyPI 超时失败：允许重试 1 次；仍网络失败记 X（INCONCLUSIVE），不换镜像/不换包版本/不改要求。若 pip 依赖解析冲突/构建失败，记 REFUTED（非 X）。
- **H31**：安装（步骤 2 与 3）成功，且 pytest exit 0（全通过）⇒ **SUPPORTED**；安装失败或 pytest 有 failure/error ⇒ **REFUTED**。X=网络导致无法判断（1 个样本，X 则 INCONCLUSIVE）。
- 预算/停止：venv+pip（最长 ~10 分钟，一次重试上限）、pytest（最长 ~5 分钟）。不安装 Chromium/playwright 浏览器，不调用任何 LLM/API，不跑 demo agent（需 API key 与浏览器）；本测试只看 evaluator 测试是否在无浏览器/无 key 下可跑。

## 限制

- 单仓库案例（ST-WebAgentBench，4 个最小 R=1 仓库之一），不能外推其他仓库或 16 个 T2。
- 只安装 Python 依赖并跑 `stwebagentbench/test_eval` 测试；即使通过，也不证明需浏览器/服务的端到端 benchmark 可跑（未装 Chromium、未配置 WebArena 站点、未设 OPENAI_API_KEY、未跑 demo agent）。若 pytest 需要浏览器，失败也不等于项目整体不可运行。
- pip 解析/版本随时间变化；固定 requirements 与 commit 的快照。环境为当前 Windows + Python 3.12.14。
- 测试通过不证明 benchmark 效度/标签正确；测试失败也不自动等于论文结论错。
