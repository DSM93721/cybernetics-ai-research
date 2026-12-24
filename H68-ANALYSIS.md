# H68 结果 — 分层校准：EWC 的错误预测更少过自信（conf_wrong 0.818→0.694），H68 SUPPORTED

日期：2026-12-24。预注册：`H68-PREREG.md`；脚本：`h68/intervene.py`；结果：`h68/result.json`。45° 旋转任务，30 种子，修正 harness。

## 结果（学 B 后，task-A 测试）

| 臂 | acc_A | ECE | conf_wrong（错误预测平均置信度） | conf_correct |
|---|---|---|---|---|
| control | 0.5237 | 0.3134 | 0.8176 | 0.8516 |
| damped EWC λ=100 | 0.8952 | 0.0189 | **0.6938** | **0.9295** |
| rehearsal | 0.8369 | 0.0365 | 0.7028 | 0.8969 |

配对（30 种子）：`conf_wrong(ctrl) − conf_wrong(EWC)` = **+0.1239**，30/30 正，p<0.00005；`conf_correct(EWC) − conf_correct(ctrl)` = +0.0779（30/30）。

## 判定

**H68 SUPPORTED**：EWC 的错误预测平均置信度显著低于 control（0.818→0.694，降 0.124、30/30、p<0.00005）。→ EWC 的校准优势不纯是准确率副产品：它在**错时更少过自信、对时更自信**（置信度更能区分对错）。

## 判读

- control：错时仍 0.818 置信（严重过自信）；EWC 错时 0.694、对时 0.930 —— 置信度与正确性分离更好。
- rehearsal 同向：conf_wrong 0.703、conf_correct 0.897。
- 注意：这是按结果分层的组内比较，**未做严格 accuracy 匹配**（仍不能完全排除准确率差异的贡献）。

## 限制

- 只此任务对；max-prob 置信度；未做 accuracy-matched 对照。

## 下一步

- H69 若续：accuracy-matched 对照（如选 EWC 准确率相当的控制种子），或 OOD 检测（置信度能否识别 OOD 样本）。
