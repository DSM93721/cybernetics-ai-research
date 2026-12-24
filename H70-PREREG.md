# H70 预注册 — accuracy-matched OOD 检测：EWC 的 AUROC 优势是准确率带来的吗？

冻结：2026-12-24，H69 后。H69：EWC 的 OOD AUROC 0.690→0.831，但 accA 也差很多（0.895 vs 0.524）。H70 用「早停 control 到与 EWC 同 accuracy」做准确率匹配，检验 OOD AUROC 优势是否超出 accuracy。

## 系统与臂

- 同 H67/H69：45° 旋转任务，单头 5-class，30 种子，300 步，修正 harness。
- **EWC**：damped λ=100 从学完 A 的 W 训练 300 步。
- **matched control**：纯 CE 从同一 A 起点训练，在 B 训练轨迹（step 0..300，每步记录）上取 task-A 准确率最接近 EWC 的 checkpoint（含 step 0）。
- 结局：OOD1（N(0,I)，同 H69）的 AUROC（max-softmax 置信度）。

## 判据

- **主判据**：mean(AUROC_EWC − AUROC_matched) > 0 且配对单侧符号置换 p<0.05 ⇒ SUPPORTED（OOD 优势不是 accuracy 带来的）。
- 次级：matched accuracy 差（应≈0）、matched step 分布。

## 限制

- 早停匹配的 control 没学完 B（只是同 accuracy）；只 OOD1 一个结局；单任务对。
