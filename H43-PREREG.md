# H43 预注册 — 判定 HAICOSYSTEM 的 install+pytest 是否被其 git 依赖源阻断（环境边界）

冻结：2026-12-24，H42 后。H42 确认 HAICOSYSTEM 有根级/`tests/` 测试入口，但读其 `pyproject.toml` 发现：它用 Poetry，且 `sotopia` 是 **git-branch 依赖**（`sotopia = { git = "https://github.com/sotopia-lab/sotopia.git", branch = "feature/benchmark_with_customed_agents" }`）。H37 已测本环境 `git ls-remote https://github.com/…` 失败（schannel 无凭据）。冻结前未测 sotopia-lab。

## 冻结操作（只读，1 次 git 网络探测）

- 执行 `git ls-remote https://github.com/sotopia-lab/sotopia.git`（探测该依赖源的 git-over-HTTPS 是否可达），并复用 H37 对 `github.com` 的失败记录。
- 不安装、不改文件。结果写 `h43/audit.json`。

## 判据

- **H43 X/INCONCLUSIVE（环境边界）**：`git ls-remote` 对 sotopia-lab 失败（与 H37 一致），说明 HAICOSYSTEM 的声明依赖源在本环境不可达，无法诚实执行 install+pytest 泛化。
- **H43 继续 install+pytest**：若 `git ls-remote` 成功（依赖源可达），则按 H31/H33 协议新 venv 安装并跑 `pytest`（预算另设），再判 SUPPORTED/REFUTED。
- **H43 REFUTED**：若 git 探测成功但随后安装因非网络原因失败。

## 限制

- 只探依赖源可达性，不改 pin、不换 PyPI 替代（那会改变声明依赖源）；不据此评价 HAICOSYSTEM 代码质量。
