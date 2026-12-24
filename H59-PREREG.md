# H59 预注册 — 稳态机制是否提高平均准确率（acc_A+acc_B)/2，还是只把能力沿前沿搬动？

冻结：2026-12-24，H58 后。H58 教训：comb 靠 acc_B 0.072<机会换低遗忘。H59 用联合结局 avgAcc=(acc_A(学B后)+acc_B)/2 判「机制是否提高总能力」，并扫 comb 低 λ 找 acc_B>机会 的 Pareto 点。

## 系统与臂

- 同 H57/H58 的 5-class 任务（A=e_k×3，B=循环置换，30 种子）。
- 臂：control；damped EWC λ=100；rehearsal；comb（damped EWC + rehearsal）λ∈{1,3,10,30,100}。
- `avgAcc = (acc_A_after + acc_B_after)/2`；与同种子 control 配对比较。

## 判据

- **主判据**：`avgAcc(EWC λ=100) − avgAcc(control) > 0` 且配对单侧符号置换 p<0.05 ⇒ SUPPORTED（EWC 提高总能力）；否则 REFUTED（EWC 只重分配，不提高总能力）。
- **次级报告**：rehearsal 与各 comb λ 的 avgAcc 差、acc_B>机会 0.20 的 λ、fg。

## 限制

- 只在这个 5-class 冲突任务上；平均准确率是代理，不测其他能力；「任一 λ 显著」只作次级，不作主判据。
