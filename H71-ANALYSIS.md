# H71 结果 — accuracy-matched ECE：差 +0.0016（p=0.038，效应极小）；conf_wrong 无差

日期：2026-12-24。预注册：`H71-PREREG.md`；脚本：`h71/intervene.py`；结果：`h71/result.json`。45° 任务，30 种子，修正 harness；matched control 早停到同准确率（mean step 6.6，|Δacc|=0.0017）。

## 结果

| 指标 | EWC λ=100 | matched control |
|---|---|---|
| acc_A | 0.8952 | 0.8953 |
| ECE | 0.01894 | 0.02053 |
| conf_wrong | 0.6938 | 0.6933 |
| conf_correct | 0.9295 | 0.9314 |

配对差：ECE_matched − ECE_EWC = **+0.00159**（22/30 正，单侧 p=0.038）；conf_wrong 差 = −0.00049（p=0.66，无差）。

## 判定

**H71 按预注册判据 SUPPORTED，但效应量极小**（ECE 只差 0.16pp，0.0205 vs 0.0189）；**conf_wrong 完全无差**（0.6933 vs 0.6938）。

## 判读

- accuracy 匹配后，H68 的「错时更少过自信」优势（0.818→0.694）消失；ECE 只剩 +0.0016 的微小残差（勉强显著）。
- → **H67/H68 的校准与置信度优势绝大部分是准确率的副产品**，不是 EWC 的独立性质（与 H70 的 OOD 结论一致）。

## 限制

- early-stopped control 只走了 6.6 步 B；只此任务对；ECE 10-bin。

## 下一步

- H72 若续：换新的独立问题；或把这些「准确率副产品」的结论综合进主报告。
