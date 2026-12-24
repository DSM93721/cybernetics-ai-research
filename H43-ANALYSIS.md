# H43 结果 — HAICOSYSTEM 的 install+pytest 被其 git 依赖源阻断，无法在本环境泛化，H43 X/INCONCLUSIVE

日期：2026-12-24。预注册：`H43-PREREG.md`；证据：`h43/audit.json`。

## 结果

**H43 X/INCONCLUSIVE（环境边界）。** HAICOSYSTEM 用 Poetry，且其核心依赖 `sotopia` 是 **git-branch 依赖**（`pyproject.toml`：`sotopia = { git = "https://github.com/sotopia-lab/sotopia.git", branch = "feature/benchmark_with_customed_agents" }`）。探测该依赖源：`git ls-remote https://github.com/sotopia-lab/sotopia.git` → **exit 128，Recv failure: Connection was reset**，与 H37 对 `github.com` 的 git-over-HTTPS 失败一致。

## 判读

1. **泛化到 HAICOSYSTEM 被环境阻断**：其声明依赖源是 git-over-HTTPS，而本环境该传输被重置；不换依赖源（改 PyPI 版本）就无法诚实执行 install+pytest。
2. **对比 ST-WebAgentBench**：ST 用普通 `requirements.txt`（PyPI 可达，H33 uv 54s 装完），所以 H31–H35 能完成 install+pytest；HAI 的 Poetry+git 依赖结构在本环境走不通。这是「依赖源可获取性」差异，不是 HAI 代码本身好坏。
3. **RedCode / ASB 同样受限或不适用**：RedCode 依赖 vllm/torch（重且需 GPU 语义）；ASB 无测试套件（H42）。故「测试不绿」的泛化在本环境只能止于 ST 一个完整数据点。

## 下一步

- 本线程（benchmark 可复现性审计 + 泛化）到此止：已交付 `UPSTREAM-FIXLIST.md`（H39）、口径锁 3,057（H38）、HF 不可核（H40/H41）、测试入口盘点（H42）、HAI 泛化被 git 依赖阻断（H43）。要继续泛化需一个可走 github.com:443 的网络或预先提供 sotopia 的本地/PyPI 替代（属于换依赖源，需单独预注册）。
