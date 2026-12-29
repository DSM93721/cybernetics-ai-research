# FIELDWORK-03（收束记录）

这是同一道 `ledger.replay` 编程题上 1 / 2 / 3 子代理的对照观察。

- [STAGE-01-OBSERVATION.md](STAGE-01-OBSERVATION.md)：设计、成本/时间/质量结果、六性变化与“何时加人”的判断。
- 具体工作区：[team-size-bench/](team-size-bench/)（三个独立 arm；arm2/arm3 有各自黑板）、[RESULTS.json](RESULTS.json)、[hidden judge](team-size-bench/judge/score-hidden.mjs)、[reference](team-size-bench/judge/reference.mjs)。
- 判分：每组最终 `src/ledger.mjs` 隐藏测试 **10/10**；公共测试重新跑为 solo 15/15、arm2 28/28、arm3 23/23（含各自新增测试）。
- 成本（子代理合计）：solo 340,303 tokens / 65.7 s；arm2 1,139,371 / 113.2 s；arm3 1,330,211 / 167.4 s。已脱敏同步至 GitHub cybernetics-ai-research。
