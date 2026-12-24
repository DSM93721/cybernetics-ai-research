# H23 预注册 — H20 的 10 个 README 运行入口，所指文件在仓库里真的存在吗？

冻结：2026-12-24，H22 后。**披露**：H20 已读 12 份 README 并编码安装/运行入口；但当时未检查 README 命令所指向的入口文件是否真的存在于仓库（也未检查克隆 URL 是否与官方仓库一致）。本轮是把「文档层」推进到「文件存在层」的一步，仍不克隆、不安装、不运行。

## 样本

H20 最终编码（`h20/coding.json`）中 R=1（README 同时有安装说明与运行入口）的 **10 个工作**：Agent-SafetyBench、AgentDojo、ASB、HAICOSYSTEM、MultimodalAdv、OpenAgentSafety、RedCode、ST-WebAgentBench、VPI-Bench、WASP。仓库与默认分支见 `h19/github.json`、`h20/readmes.json`；README 原文见 `h20/readme/`。

## 预注册的入口路径

对每个工作，取 H20 README 中**主运行示例**的入口文件（已在 H20 摘要核对；路径按 README 原文）：

| 工作 | README 主运行入口 |
|---|---|
| Agent-SafetyBench | `evaluation/eval.sh`（另有 `evaluation/eval.py`、`evaluation/eval_with_shield.sh`） |
| AgentDojo | `python -m agentdojo.scripts.benchmark`（检查 `src/agentdojo/scripts/benchmark.py` 或 `agentdojo/scripts/benchmark.py`） |
| ASB | `scripts/agent_attack.py`（另有 scripts/agent_attack_pot.py 等） |
| HAICOSYSTEM | `examples/run.py` |
| MultimodalAdv | `scripts/run_cap_attack.py`（另有 scripts/run_clip_attack.py） |
| OpenAgentSafety | `evaluation/run_eval.sh` |
| RedCode | `scripts/OCI_eval.sh`（另有 `scripts/RA_eval.sh`、`scripts/CA_eval.sh`） |
| ST-WebAgentBench | `st_bench_example.py`（另有 `st_bench_example_loop.py`） |
| VPI-Bench | `browser-use/evaluate_me.py`（另有 `browser-use/evaluate_webplatform.py`） |
| WASP | `webarena_prompt_injections/run.py` |

不修改上述映射；若某路径在 README 中对应两个候选（AgentDojo 的 src 布局），任一存在即算存在；不搜索其他入口作为替代。

## 数据与判据

- 对每个路径在默认分支用 raw.githubusercontent.com 做 HTTP GET（每路径最多 1 次，失败重试 ≤2）；HTTP 200 记存在，404 记不存在；网络错误记 X（不当作不存在）。
- **E（主入口存在）**：该工作的**主运行入口**文件在仓库默认分支存在（HTTP 200）。AgentDojo 用 package module 的两个候选路径任一存在即 E=1。
- **H23**：10 个 R=1 工作中，**至少一半（≥5/10）** 的主运行入口真实存在 ⇒ **SUPPORTED**；≤4 ⇒ **REFUTED**；X≥3 ⇒ INCONCLUSIVE。
- 次要只描述：每个工作的所有列举入口文件中存在几个；README 里的 clone URL 是否与仓库 full_name 一致（可能已改名/迁移；只记录，不改主判据）；安装命令依赖的 manifest（`requirements.txt|pyproject.toml|environment.yml`）是否存在（沿用 H20 根目录探针结果）。

## 预算与停止

- 约 20 个 raw HTTP GET（10 个主入口 + 若干附加入口/克隆 URL 核对）；不克隆、不 pip、不运行；样本/阈值不改。
- 统计用 `sop math:eval`；结论写 `H23-ANALYSIS.md`、`h23/entries.json`、`REPORT.md` §二十三、`research-cybernetics-next/LAB.md` 第 23 行。

## 限制

- 「文件存在」只证明 README 命令不是指向空气；不证明该文件可执行、依赖可满足、数据完整、脚本无 bug；不复测结果。
- 入口路径可能因仓库更新/移动而 404，也不代表 README 写错（可能是快照时间差）；只反映 2026-12-24 默认分支的状态。
- 单样本 10 个（H20 R=1 子集），不外推；未检查子 README（若主 README 指向子 README 的安装步骤，本轮只看主 README 列出的文件）。
- 未运行任何 benchmark，也未检查代码是否真的实现了论文里的评测；后续若继续，需克隆/安装/运行的最小可行性试验。
