# H60 预注册 — 双头/共享特征：任务专属读出头能否打破 H59 的平均准确率守恒？

冻结：2026-12-24，H59 后。H59：单头 5-class 置换任务里 acc_A+acc_B≈1 守恒，avgAcc 恒 ~0.47，机制只重分配。H60 给每个任务独立读出头（共享 W1，任务 ID 条件化），看是否打破守恒、damped EWC 是否提高 avgAcc。

## 系统

- 任务同 H57/H58：A=e_k×3，B=循环置换 e_{(k+1) mod 5}×3；D=20，H=32，C=5，lr=0.1，300 步，30 种子。
- 模型：共享 W1 (D×H)+b1；两个读出头 W2A/W2B (H×C)+b2A/b2B。
- 训练：先学 A（W1+b1+头 A）；学 B 阶段只训 W1+b1+头 B（**头 A 冻结**）；B 用头 B、A 用头 A 评估。
- 臂：control；damped EWC λ=100（Fisher 来自 A 的 W1/b1）；rehearsal（B 步拼 A 数据）；comb（EWC λ=100 + rehearsal）；另扫 λ∈{1,10} 的 ewc/comb 作次级。
- 结局 `acc_A(学B后)`（头 A）、`acc_B`（头 B）、`avgAcc=(acc_A+acc_B)/2`、`fg`。

## 判据

- **主判据**：avgAcc(EWC λ=100) − avgAcc(control) > 0 且配对单侧符号置换 p<0.05 ⇒ SUPPORTED（打破守恒）；否则 REFUTED。
- **头寸检查**：若 rehearsal 的 avgAcc 也不显著高于 control，则记 INCONCLUSIVE（无头寸）。
- 次级报告：rehearsal/comb 的 avgAcc 差、acc_A/acc_B。

## 限制

- 只此双头设计；单任务对；avgAcc 只是代理。
