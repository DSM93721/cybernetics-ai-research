# H42 预注册 — 另 3 个最小 R=1 仓库是否自带可发现的测试套件（离线盘点）

冻结：2026-12-24，H41 后。H27–H41 只对 ST-WebAgentBench 做了 install+pytest（H34：3 失败/345 通过）。要判断「安装后测试不绿」能否泛化，先盘点另外 3 个最小仓库（H27 的 `Agent-SafetyBench`、`RedCode`、`HAICOSYSTEM`）是否自带测试套件。冻结前未盘点。

## 冻结操作（0 网络，只读）

- 固定 `h27/repos/Agent-SafetyBench`（74feea8d）、`h27/repos/RedCode`（664e4793）、`h27/repos/HAICOSYSTEM`（702e4175）。
- 对每个仓库检索：`test_*.py` / `*_test.py` / `tests/` 或 `test/` 目录 / `pytest.ini` / `pyproject.toml` 的 `[tool.pytest.ini_options]` / `Makefile` 的 `test` 目标 / `unittest` 文件。
- 记录「有测试入口 = 1，无 = 0」与入口示例（文件:路径），写 `h42/inventory.json`。

## 判据

- **H42 SUPPORTED**：3 个仓库里 **≥2** 有可发现的测试套件/测试入口（说明「测试不绿」值得用同协议去泛化）。
- **H42 REFUTED**：**≤1** 个有测试套件（说明测试口径无法泛化到另 3 仓）。
- **H42 X/INCONCLUSIVE**：本地仓库文件缺失导致无法判定。

## 限制

- 只判「有没有测试入口」，不装依赖、不运行测试；单测入口≠可运行≠全绿。
