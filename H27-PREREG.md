# H27 预注册 — 实际克隆 4 个最小 R=1 仓库，做静态入口与语法检查

冻结：2026-12-24，H26 后。**披露**：冻结前仅知道 git 2.56.1 与 bundled Python 3.12.14 可用；知道这 4 个仓库的名称/size/默认分支与 H23 的 raw 文件结果（HAICOSYSTEM 的 examples/run.py 404）。尚未克隆任何仓库、未看克隆后的实际文件/语法。本轮是从「raw 文件存在」推进到「实际克隆后的仓库静态健康」的第一步；仍不安装、不运行任何 benchmark。

## 样本

H20 的 10 个 R=1 仓库中，H19 GitHub API `size ≤ 10000 KB` 的 4 个（最小）：

| 工作 | 仓库 | size KB | 默认分支 | H23 主入口 |
|---|---|---:|---|---|
| ST-WebAgentBench | segev-shlomov/ST-WebAgentBench | 790 | main | st_bench_example.py |
| Agent-SafetyBench | thu-coai/Agent-SafetyBench | 1,564 | main | evaluation/eval.sh |
| RedCode | AI-secure/RedCode | 6,426 | main | scripts/OCI_eval.sh |
| HAICOSYSTEM | XuhuiZhou/HAICosystem | 7,041 | main | examples/run.py |

（size 见 `h19/github.json`；这些是 H20 R=1 中唯四 ≤10MB 的。）

## 操作与判据

1. **克隆**：对每个执行 `git clone --depth 1 --single-branch https://github.com/<owner>/<repo>.git h27/repos/<key>`，timeout 180s；失败允许再试一次（同一 URL）。记录退出码、耗时、`git rev-parse HEAD`、克隆后目录大小。失败记 X。
2. **主入口文件**：在克隆目录检查 H23 的主入口相对路径（见上表）是否存在为普通文件。
3. **Python 语法编译**：用 bundled Python 3.12.14 执行 `python -m compileall -q <repo>`（仅语法编译、写 __pycache__，不导入/执行项目逻辑）；记录退出码、.py 文件数（排除 .git）与编译错误文本。若 exit 0 记 C3=1，否则 0（记录错误数）。
4. **H27 通过（P）**：C1=1（克隆成功）且 C2=1（主入口文件在克隆中存在）且 C3=1（全部 .py 语法编译成功）。
5. **H27 假设**：4 个最小 R=1 仓库中，**至少一半（≥2/4）** 通过 P ⇒ SUPPORTED；≤1 ⇒ REFUTED；X≥2 ⇒ INCONCLUSIVE（否则 X 记 0 点估计/上界）。

次要只描述：各仓库克隆/编译耗时、.py 文件数、是否有依赖清单（requirements.txt/pyproject.toml/environment.yml，clone 后确认）；HAICOSYSTEM 的 `examples/run.py` 在克隆里是否仍缺失、`examples/experiment.py` 是否存在（H23 的 raw 结论复核）。

## 预算与停止

- 4 次 shallow clone（每个 ≤1 次重试，合计 ≤8 次尝试；总量约 15–20 MB，不克隆大仓库）；1 次本地 compileall/仓库；不 `pip install`、不运行脚本、不联网调用 API。若 clone 网络失败，记 X 不扩大样本/不改用其他仓库。

## 限制

- 语法编译不等于可运行：依赖缺失、版本不兼容、数据/权重/API key 缺失都可能在 import/运行时失败；本轮只验证「克隆得到 + 主入口文件在 + Python 语法可编译」。
- Python 3.12 编译可能对旧语法/类型标注报错，也可因代码针对其他版本而不代表错误；只报告当前环境结果。
- 4 个仓库是按 size 选的便利子样本（H20 R=1 中最小），不能代表 10 个或 16 个；非随机。
- 不检查非 Python 文件（如 shell 脚本语法）、不执行、不安装、不比较结果。
