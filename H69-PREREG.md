# H69 预注册 — OOD 检测：EWC 的置信度是否更能区分 ID 与 OOD？

冻结：2026-12-24，H68 后。H67/H68 显示 EWC 的置信度更可靠（ECE 0.019、错时 conf 0.694）。H69 测它能否迁移到 OOD 检测：45° 任务训练后用 max-softmax 置信度区分 task-A 测试（ID）与 OOD 样本。

## 系统与臂

- 同 H67：45° 旋转任务（A=`e_k×3`，B=`(e_k+e_{k+1})/√2×3`），单头 5-class，30 种子，300 步，修正 harness。
- 臂：control、damped EWC λ=100、rehearsal。
- ID：`Xat`（task-A 测试，1000 样本）。
- OOD1：`X ~ N(0, I_20)` 随机高斯（1000 样本，与类均值无关）。
- OOD2：未用方向 `e_5..e_9 ×3` 的 5 簇（每类 200，共 1000）。
- 分数 = max-softmax 置信度；结局 = **AUROC(ID 为正类)**，1=完美区分。

## 判据

- **主判据**：`AUROC_EWC − AUROC_control > 0` 且配对单侧符号置换 p<0.05（OOD1）⇒ SUPPORTED（EWC 的置信度也更能做 OOD 检测）。
- 次级：OOD2 的 AUROC、rehearsal 同法报告。

## 限制

- OOD 只有两种合成分布；AUROC 只测排序；置信度= max softmax。
