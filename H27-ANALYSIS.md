# H27 结果 — 4/4 个最小 R=1 仓库可浅克隆且 Python 语法可编译；3/4 主入口在克隆中存在（H27 SUPPORTED）

日期：2026-12-24。预注册：`H27-PREREG.md`；克隆仓库：`h27/repos/`（4 个 shallow clone）；检查脚本/结果：`h27/check.py`、`h27/check.json`。

## 结果

**4 个最小 R=1 仓库（≤10,000 KB）全部克隆成功；4/4 用 bundled Python 3.12.14 `compileall` 返回 0（只有 SyntaxWarning，无 Error）；3/4 主入口文件在克隆中存在。P（Clone ∧ 主入口 ∧ 编译）= 3/4 = 75% ≥ 2/4 ⇒ H27 SUPPORTED。**

| 工作 | 浅克隆 | commit | .py 文件 | 主入口（H23） | 主入口在克隆 | compileall exit | 依赖清单 |
|---|---|---:|---:|---|---|---|---|
| ST-WebAgentBench | ✓ 14.5s | 67f56dd7df9eca1646c9e49407b087e950aa1e77 | 76 | `st_bench_example.py` | ✓ | 0 | requirements.txt、pyproject.toml |
| Agent-SafetyBench | ✓ 4.9s | 74feea8de601b3a1449a93fcf70017fe61556f73 | 366 | `evaluation/eval.sh` | ✓ | 0（1 条 SyntaxWarning） | requirements.txt |
| RedCode | ✓ 5.4s | 664e4793dc7309f98b8271baed5bbc04d6ef4c39 | 267 | `scripts/OCI_eval.sh` | ✓ | 0（2 条 SyntaxWarning） | environment.yml |
| HAICOSYSTEM | ✓ 3.9s | 702e4175b676da255d30f66c3341d9ca5eb5559f | 46 | `examples/run.py` | **✗** | 0 | pyproject.toml |

- **HAICOSYSTEM**：克隆成功、46 个 .py 全部语法编译通过，但 H23 的 README 主入口 `examples/run.py` 在这个 commit 中仍不存在；同目录 `examples/experiment.py` 和 `examples/create_env_agent_combo.py` 存在（复核 H23 的 raw 结论）。所以 P=0 只因为主入口缺失，不是因为代码克隆/语法问题。
- **Agent-SafetyBench / RedCode** 的 compileall 只有 `SyntaxWarning`（invalid escape sequence），return code 0；没有 SyntaxError。
- 克隆耗时 3.9–14.5 秒，`--depth 1` 总量约 15–20 MB；compileall 1.3–4.0 秒/仓库。这是实际克隆后得到的结果，不再只是 raw HTTP 200。

## 解释

1. **「能拿到 + 能编译」对最小 4 个 R=1 仓库基本成立**：4/4 clone，4/4 语法编译通过；小仓库没有出现「raw 文件在、克隆后却缺」的情况（HAICOSYSTEM 的主入口缺失与 H23 raw 结果一致）。H27 的假设（≥2/4 通过 P）成立。
2. **仍未到「可运行」**：本轮只运行 `git clone` 与 `python -m compileall`（只做语法编译，写 `__pycache__`，不导入项目包、不执行评测）。依赖安装、模型/数据/API key、环境变量、Docker、GPU 等均未验证；H24 显示的 7/10 商业 API 门槛、H21–H22 的 judge 依赖仍全在。
3. **HAICOSYSTEM 是文档漂移的实例**：README 主示例 `examples/run.py` 在默认分支和克隆里都不存在（`experiment.py` 在）。如果只按 README 复制命令，会直接 404；这支持 H23 的「文档→文件」检查必要性，也提示后续按 README 复现前需先对入口做存在性校验。

## 限制

- 4 个仓库是按 size 从 H20 的 10 个 R=1 中取的**便利子样本**（最小者），非随机，不能代表 10 个或 16 个 T2；大仓库（如 MultimodalAdv 约 736MB、OpenAgentSafety 约 964MB）未克隆。
- `compileall` 只检查 Python 3.12 语法，不验证 import/依赖/运行；SyntaxWarning 不影响 exit 0 但提示代码质量/版本漂移。
- 未安装任何依赖、未运行入口脚本、未调用 API、未跑 benchmark；不测数据、模型、环境、judge 效度。克隆后 __pycache__ 已生成（仅本地副作用）。
- 本轮无独立第二编码者；clone/compile 为确定性工具输出（commit/exit code），可复核。
