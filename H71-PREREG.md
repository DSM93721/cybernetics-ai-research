# H71 预注册 — accuracy-matched ECE：H68 的校准优势是否超出准确率？

冻结：2026-12-24，H70 后。H70：OOD AUROC 优势在 accuracy-matched 后消失（0.8313 vs 0.8311）。H71 用同一匹配方法检验 ECE：EWC vs 早停 control（acc 相同）。

## 系统与臂

- 同 H70：45° 旋转任务，单头 5-class，30 种子，300 步，修正 harness。
- **EWC**：damped λ=100 从学完 A 的 W 训练 300 步。
- **matched control**：纯 CE 从同一 A 起点训练，在 B 训练轨迹（step 0..300，每步记录 acc）上取 task-A 准确率最接近 EWC 的 checkpoint（含 step 0）。
- 结局：task-A 测试 **ECE**（10 等宽 bin，max-softmax）；次级 conf_wrong / conf_correct。

## 判据

- **主判据**：mean(ECE_matched − ECE_EWC) > 0 且配对单侧符号置换 p<0.05 ⇒ SUPPORTED（EWC 校准仍优，非纯 accuracy）。
- 否则 **REFUTED**（ECE 优势也可由 accuracy 解释）。
- 次级：conf_wrong / conf_correct 同法报告；matched step / |Δacc|。

## 限制

- 早停 control 没学完 B；只此任务对；ECE 依赖 10-bin 与 max-prob。
