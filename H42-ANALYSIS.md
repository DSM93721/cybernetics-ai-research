# H42 结果 — 另 3 个最小仓库中 2/3 有可发现的测试入口（RedCode、HAICOSYSTEM），Agent-SafetyBench 无，H42 SUPPORTED

日期：2026-12-24。预注册：`H42-PREREG.md`；证据：`h42/inventory.json`。0 网络、只读、不装不跑。

## 结果

**H42 预注册「≥2/3 有可发现测试入口 ⇒ SUPPORTED」成立。** 盘点结果：

| 仓库 | test 文件 | tests/test 目录 | pytest 配置 | 测试入口 |
|---|---|---|---|---|
| Agent-SafetyBench（74feea8d） | 0 | 0 | 无 | **无** |
| RedCode（664e4793） | 1（`…/OpenCodeInterpreter/…/evalplus/tests/test_sanitizer.py`） | 1 | pyproject.toml + setup.cfg | **有**（vendored 子模块） |
| HAICOSYSTEM（702e4175） | 3（`test_acompletion.py` 等） | 1 | pyproject.toml | **有** |

`has_test_entry` = 2/3 → **SUPPORTED**。

## 判读

1. **「测试不绿」能否泛化：可泛化到 2/3，但不可到 ASB**。RedCode 与 HAICOSYSTEM 有测试入口，可用同协议去装依赖+跑测试；Agent-SafetyBench 无测试套件（其 README 的「运行」是 eval 脚本，不是 pytest），不能用测试口径泛化。
2. **入口≠可运行≠全绿**：RedCode 的唯一 `test_*.py` 位于 vendored 的 `OpenCodeInterpreter/evalplus` 子模块，未必是 benchmark 自身测试；HAICOSYSTEM 的 3 个测试文件在仓库根。若要泛化，需预注册「跑哪个测试入口、预期是否全绿」。
3. 结合 H34（ST 有 `stwebagentbench/test_eval` 且 3 失败/345 通过），4 个最小仓库里 3 个有测试入口、1 个无；「安装后测试不绿」目前只有 ST 一个数据点，不可外推。

## 下一步

H43 若续：在隔离 venv 里对 **HAICOSYSTEM**（有根级测试、H27 已确认主入口 `examples/experiment.py` 在）跑「install+pytest」，看是否也「能装但不全绿」；ASB 因无测试入口改用「README eval 命令是否可执行」的替代判据。
