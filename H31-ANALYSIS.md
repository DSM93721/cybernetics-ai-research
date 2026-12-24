# H31 结果 — 干净 venv 安装 ST-WebAgentBench 依赖超过 13.5 分钟仍未完成，pytest 未跑到；H31 REFUTED（预算内）

日期：2026-12-24。预注册：`H31-PREREG.md`；仓库：`h27/repos/ST-WebAgentBench`（commit 67f56dd7…）；日志：`h31/pip_create.log`、`h31/pip_upgrade.log`、`h31/pip_requirements.log`；venv：`h31/venv/`（约 19.2 MB）。

## 结果

**H31 预注册判据：干净 venv 中 `pip install -r requirements.txt` 与 `pip install -e ./browsergym/stwebagentbench` 成功，且 `pytest -q` exit 0 ⇒ SUPPORTED；安装失败/测试失败 ⇒ REFUTED。实际：安装没有在预算内完成，pytest 从未运行 ⇒ H31 REFUTED（不能判 SUPPORTED）。**

时间线（本地时间 2026-12-24）：

| 步骤 | 结果 |
|---|---|
| `python -m venv h31/venv`（bundled Python 3.12.14） | exit 0，24.9s |
| `pip install --upgrade pip` | 已满足（pip 25.0.1），无需升级 |
| 网络/小包测试：`pip install rapidfuzz` | exit 0（说明 PyPI 可达、pip 能装包；非网络故障） |
| `pip install -r requirements.txt`（约 8:06:31 启动） | **未完成**：日志停在 `Collecting sniffio ... Downloading ... metadata`（最后写入 8:06:55，文件 12,752 字节）；Python 进程持续高 CPU（依赖解析/回溯）；到 8:20:24 仍无新输出，按预算 kill |
| `pip install -e ./browsergym/stwebagentbench` | 未执行（pip 未返回） |
| `pytest -q` | 未执行（`h31/pytest.log` 不存在） |

关键日志尾部（`h31/pip_requirements.log`）：`Collecting httpx2<3,>=2.12.0 (from openai->-r requirements.txt (line 4))` … `Collecting sniffio (from openai->-r requirements.txt (line 4))`。pip 在解析 `browsergym==0.7.0` → `browsergym-visualwebarena==0.7.0` → `libvisualwebarena==0.0.8` → `transformers` 等依赖链，已经看到尝试下载 `transformers-5.27.1`、`scikit-image-0.26.0`、`httpx2` 等；**卡点在依赖解析（高 CPU、日志不前进），不是网络不可达**。

## 判读

1. **「clone + 语法编译 + 数据计数」不代表「能装上依赖」**：ST-WebAgentBench 的 H27/H28/H30 检查全过（clone、compileall、375 tasks/3,057 policies、6 类、3 站点），但在一个干净 Python 3.12.14 venv 里，按仓库 `requirements.txt` 安装超过 13.5 分钟仍未结束；连本地子包 editable install 与 evaluator pytest 都没跑到。
2. **REFUTED 的准确含义**：按预注册的预算（pip ~10 分钟）和判定（非网络失败⇒REFUTED），这是「预算内干净安装不可完成」，**不是**「这个 benchmark 根本装不上/不能跑」的终局证明；pip 是我们在 8:20 主动 kill 的，未看到 terminal error。可能的成因是 pip 对 2024 年的 browsergym==0.7.0 与 2026 年最新依赖（如 transformers 5.27.1、scikit-image 0.26、httpx2）做大规模回溯；换更早的依赖版本/缓存/较大预算可能装得上（本轮未改 requirements/未换镜像/未 pin 版本）。
3. **这与 H21–H24 的限制相互印证**：ST-WebAgentBench 在 H24 是 A=1（主流程需 OPENAI_API_KEY）；即使第一步安装过关，仍需 API key、WebArena 服务、Chromium（Makefile 的 setup 还要 `playwright install chromium`）才能跑端到端。本轮只尝试了「安装 + evaluator 单元测试」这一最小链条的第一步，结果连安装预算内都没完成。

## 数据质量备注

- 这是实际执行（venv/pip/pytest）而非文档阅读；所有命令与输出存在 `h31/`。venv 仍在工作区（19.2 MB）；未改仓库源码，未安装 Chromium，未申请/使用 API key，未运行任何 agent/demo。

## 限制

- 单仓库案例（ST-WebAgentBench，4 个最小 R=1 仓库之一）；不能外推到其他仓库或 16 个 T2。
- pip 安装被中断而非自然失败；没有错误码/依赖冲突结论；可能只是需要更长时间或不同解析器/版本 pin。
- 未安装 playwright/Chromium、未配置 WebArena 站点、未设 API key，因此即便安装完成，pytest 能否在无浏览器/无 key 下通过仍未验证。
- 环境为当前 Windows + Python 3.12.14 + pip 25.0.1；网络、镜像与 2026-12-24 的包索引状态相关。预注册允许「pip 因网络超时」记 X，但本案例网络小包已成功、进程在高 CPU 解析，故按「非网络」记 REFUTED；若重跑时是纯网络失败应记 X（INCONCLUSIVE）。
