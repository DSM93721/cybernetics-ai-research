# H61 预注册 — 旋转 45° 的部分共享任务：damped EWC 是否提高 avgAcc？

冻结：2026-12-24，H60 后。H59 在标签冲突任务里 avgAcc 守恒；H60 双头把冲突和头寸一起消掉（天花板）。H61 用「部分共享」任务：A 的 dirs=`e_k×3`，B 的 dirs=`(e_k+e_{k+1})/√2×3`（45° 旋转，特征部分重叠、非标签置换冲突），找有头寸且可能净增益的设定。

## 系统

- 单头 MLP：D=20，H=32，C=5，lr=0.1，300 步，30 种子（同 H57）。
- A：dirs_A=`e_k×3`；B：dirs_B=`(e_k+e_{k+1 mod 5})/√2×3`。
- 臂：control；damped EWC λ=100；rehearsal；comb（EWC λ=100 + rehearsal）；扫 comb λ∈{1,3,10,30,100}（复用 h59 结构，含 ewc λ=100）。
- 结局：`acc_A(学B后)`、`acc_B`、`avgAcc=(acc_A+acc_B)/2`、`fg`。

## 判据

- **主判据**：avgAcc(EWC λ=100) − avgAcc(control) > 0 且配对单侧符号置换 p<0.05 ⇒ SUPPORTED；否则 REFUTED。
- **头寸检查**：若 rehearsal 的 avgAcc 也不显著高于 control，则记 INCONCLUSIVE（无头寸）。

## 限制

- 只此旋转设计；只此任务对；avgAcc 只是代理。
