# H64 结果 — 用修正 harness 重跑 5-class 系列 H58–H61：原判定全部复现

日期：2026-12-24。预注册：`H64-PREREG.md`；脚本：`h64/intervene.py`；结果：`h64/result.json`。每臂 `.copy()` 同起点。

## 关键对比

| 原实验 / 对比 | 原值 | H64 修正后 | 单侧 p | 判定 |
|---|---|---|---|---|
| H59 cyclic avgAcc(ewc)−ctrl | −0.0052 | **−0.0052** | 0.99 | REFUTED 成立（守恒） |
| H59 cyclic avgAcc(reh)−ctrl | +0.0016 | +0.0019 | 0.18 | 不显著 |
| H61 rotated avgAcc(ewc)−ctrl | +0.0932 | **+0.0929** | <0.00005 | SUPPORTED 成立 |
| H61 rotated avgAcc(reh)−ctrl | +0.1184 | +0.1185 | <0.00005 | — |
| H60 dual avgAcc(ewc100)−ctrl | −0.0082 | −0.0056 | 1.0 | INCONCLUSIVE 成立（无头寸） |
| H60 dual avgAcc(reh)−ctrl | −0.0015 | −0.0008 | 0.93 | — |
| H58 comb100 − ewc（fg） | +0.2177 | +0.2170 | <0.00005 | SUPPORTED（机械互补） |

对照 avgAcc：cyclic 0.4725；rotated 0.6763；dual 0.9258。

## 判定

**H64 SUPPORTED（复跑一致）**：H59 avgAcc 守恒、H58 机械互补、H61 旋转净增益、H60 双头无头寸——四项原判定全部复现。数值与修正前几乎相同（差异 ≤0.003）。

## 判读

- 修 bug 之后 5-class 系列结论稳健（与 h62/h63 一起，h54–h61 审计闭合）。
- H58 的 comb100−ewc 仍 +0.217、H59 守恒仍成立：与修正前一致。

## 限制

- 只重跑四组对比；未改任务，没加新假设。

## 下一步

- h54–h61 的 bug 审计完成（H62→H64 全部复现原判定）。H65 若续：回到新研究——扫旋转角/共享度看 net-gain 曲线，或换结局（校准/鲁棒性）。
