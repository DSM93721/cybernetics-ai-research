# H70 结果 — accuracy-matched OOD：AUROC 差 +0.0002（p=0.32），H70 REFUTED

日期：2026-12-24。预注册：`H70-PREREG.md`；脚本：`h70/intervene.py`；结果：`h70/result.json`。45° 旋转任务，30 种子，修正 harness。

## 结果

- EWC acc_A = 0.8952；matched control acc_A = 0.8953（mean |Δacc| = 0.0017，matched step 均值 6.6）。
- AUROC（OOD1，N(0,I)）：EWC 0.83128，matched control 0.83107，差 **+0.00021**（n_pos 18/30，单侧 p=0.3235）。

## 判定

**H70 REFUTED**：accuracy 匹配后 EWC 的 OOD AUROC 优势消失（+0.0002，p=0.32 不显著）。→ H69 的 OOD 增益（0.690→0.831）**可由准确率解释**，不是 EWC 的独立特性。

## 判读

- 早停 pure-CE control 到相同 acc_A（约 6.6 步）后，AUROC 与 EWC 相同（0.831）。
- 与 H68 对照：分层校准（conditional on correct/wrong）仍显示 EWC 置信度更好，但 OOD 这一维度在 accuracy-matched 下不剩额外收益。
- 方法：matched control = 从同一 A 起点沿 B 训练轨迹（step 0..300）取 acc 最接近 EWC 的 checkpoint。

## 限制

- 早停 control 没学完 B（只约 6.6 步）；只 OOD1；单任务对。

## 下一步

- H71 若续：对 ECE 也做 accuracy-matched（对照 H68）；或换其它结局、多任务序贯。
