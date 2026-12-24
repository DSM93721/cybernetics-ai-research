# H23 结果 — 9/10 的 README 主运行入口在仓库中真实存在；HAICOSYSTEM 的 examples/run.py 已不在

日期：2026-12-24。预注册：`H23-PREREG.md`；样本：H20 的 10 个 R=1 工作；路径与结果：`h23/entries.json`、`h23/entries-result.json`；汇总：`h23/h23-summary.json`。

## 结果

**主运行入口存在（HTTP 200）= 9/10 = 90% ≥ 5/10 ⇒ H23 SUPPORTED；E=0 1 个；X=0。**

| 工作 | 主入口（README） | HTTP |
|---|---|---:|
| Agent-SafetyBench | `evaluation/eval.sh`（另有 `evaluation/eval.py`） | 200 |
| AgentDojo | `src/agentdojo/scripts/benchmark.py`（README: `python -m agentdojo.scripts.benchmark`） | 200（`agentdojo/...` 为 404，src 布局存在） |
| ASB | `scripts/agent_attack.py` | 200 |
| HAICOSYSTEM | `examples/run.py` | **404** |
| MultimodalAdv | `scripts/run_cap_attack.py` | 200 |
| OpenAgentSafety | `evaluation/run_eval.sh` | 200 |
| RedCode | `scripts/OCI_eval.sh`（另有 RA/CA_eval.sh 均 200） | 200 |
| ST-WebAgentBench | `st_bench_example.py`（另有 `st_bench_example_loop.py` 200） | 200 |
| VPI-Bench | `browser-use/evaluate_me.py` | 200 |
| WASP | `webarena_prompt_injections/run.py` | 200 |

### 例外与次要发现

- **HAICOSYSTEM**：README 的 Usage 主示例是 `python examples/run.py --codename="TeladocRequestPrescription_0"`，但默认分支 `main` 上 `examples/run.py` 返回 404；同目录下 `examples/experiment.py` 与 `examples/create_env_agent_combo.py` 存在（均 200）。所以不是「没有运行脚本」，而是 README 的主示例文件名与当前仓库不一致（可能是改名/快照差）；按预注册只查主入口，记 E=0。
- **VPI-Bench**：README 也写 `python browser-use/evaluate_webplatform.py`，但该路径 404；主入口 `browser-use/evaluate_me.py` 存在，所以主判据不受影响。README 的第二条命令可能过期。
- **Agent-SafetyBench**：README 的第二个代码块写 `cd score; bash eval_with_shield.sh`；预注册表里的 `evaluation/eval_with_shield.sh` 是我在 entries.json 里把目录写错（不在 README 里），其 404 不算文档缺失；主入口 `evaluation/eval.sh` 与 `evaluation/eval.py` 均在。
- **clone URL 不一致（只记录）**：ASB README 的 `git clone https://github.com/Zhang-Henry/ASB.git` 与论文/我们的官方仓 `agiresearch/ASB` 不同；SafeAgentBench README 的 `git clone https://github.com/shengyin/safeagentbench.git` 与 `shengyin1224/SafeAgentBench` 不同。可能是旧用户名/转移；本轮未追查重定向。其余有 clone 命令的仓库（MultimodalAdv、RedCode）与官方仓一致。

## 解释

1. **README 的入口基本指向真实存在的文件**：10 个 R=1 中 9 个主运行入口存在（90%）；这说明 H20 的「README 有 install+run」不是纯粹的文案——至少主入口文件在仓库里找得到。H23 的假设（≥5/10）成立。
2. **仍有两类「文档漂移」**：HAICOSYSTEM 的主示例 `examples/run.py` 404（但实验入口 `examples/experiment.py` 存在）；VPI-Bench 的 `evaluate_webplatform.py` 404（主入口 evaluate_me.py 在）。这说明 README 层的「有运行命令」之后，还需检查命令所指的当前文件；只做文档关键词匹配会把过时命令当可用入口。
3. **文件存在 ≠ 可运行**：本轮仍未克隆/安装/运行；入口文件存在只说明文档到文件层对齐。依赖、数据、API key、权限、运行结果都未验证。与 H18–H22 连起来：26 条引用 → 25 工作 → 16 个 T2 → 12 仓库 → 10 个 README 有安装+运行 → 9 个主入口文件存在 → 实际能跑的数量仍未知。

## 限制

- 只查 10 个工作的主入口路径（+ 预设的少量附加路径），不搜替代路径；HTTP 404 可能是默认分支/路径/改名/快照差异，不等于脚本从未存在。
- 用 raw.githubusercontent.com 的 GET 状态码判定存在性，未克隆、未运行、未检查文件内容/可执行性/依赖；不证明文件实现了论文的评测。
- 入口路径映射来自 H20 的 README 原文；Agent-SafetyBench 的附加路径映射有误（已说明，不影响主判据）；AgentDojo 的 `python -m` 模块路径以 src 布局存在为准。
- 样本为 H20 R=1 的 10 个（单综述的 T2 子集），不能外推；无独立第二编码者（HTTP 200/404 为确定性检查）。
- 未检验 ASB/SafeAgentBench README clone URL 是否重定向到官方仓；仅记录不一致。
