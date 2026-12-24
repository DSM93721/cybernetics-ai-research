# H67 预注册 — 换结局：45° 旋转部分共享任务上的校准（ECE）与噪声鲁棒性

冻结：2026-12-24，H66 后。H61/H65 已显示 damped EWC 在 45° 旋转任务上提高 avgAcc（+0.0929）。H67 换结局：同一任务上 EWC 是否也改善 task-A 的**校准**（ECE 更低）与**噪声鲁棒性**（加噪输入准确率更高）。

## 系统与臂

- H61 的 45° 旋转任务：A dirs=`e_k×3`；B dirs=`(e_k+e_{k+1})/√2×3`；单头 5-class，D=20，H=32，lr=0.1，300 步，30 种子，修正 harness（每臂 `.copy()`）。
- 臂：control、damped EWC λ=100、rehearsal。
- 结局（学 B 后在 task-A 测试集上）：
  - `acc_A`
  - `ECE`（10 等宽 bin，max softmax 置信度，ECE = Σ (n_b/N)|acc_b − conf_b|）
  - `robAcc`（task-A 测试输入加 N(0, 0.5²) 噪声后的准确率；每种子同一噪声样本给所有臂）
- 主判据：**ECE(control) − ECE(EWC) > 0**（EWC 的 ECE 更低）且配对单侧符号置换 p<0.05 ⇒ SUPPORTED。
- 次级：robAcc(EWC) − robAcc(control) > 0（p<0.05 则鲁棒性同向）；报告 acc_A/acc_B。

## 限制

- ECE 依赖分箱（10 bin）与 max-prob 代理；鲁棒性只测输入高斯噪声 σ=0.5；只此任务对。
