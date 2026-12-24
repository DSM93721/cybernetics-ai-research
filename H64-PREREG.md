# H64 预注册 — 用修正 harness 重跑 5-class 系列 H58–H61

冻结：2026-12-24，H63 后。H62/H63 已确认 H57 与 2-class 核心在修正（每臂 `.copy()` 同起点）后结论稳健。H64 用同一修正重跑 5-class 系列 H58–H61，核对原判定是否复现。

## 内容

- **单头 5-class 循环置换**（A=e_k×3，B=e_{(k+1) mod 5}×3）：control、ewc λ=100、reh、comb λ∈{1,3,10,30,100}（同 H59 臂集）。
  - H59 复跑：avgAcc(ewc100) − avgAcc(control) 是否仍 ≈0（守恒 REFUTED）。
  - H58 复跑：fg_comb100 − fg_ewc100 是否仍 >0（机械互补）。
- **旋转 45°**（B dirs=(e_k+e_{k+1})/√2×3）：同臂集，复跑 H61（avgAcc(ewc) − control 是否仍 >0 显著）。
- **双头**（共享 W1，头 A 冻结，学 B 只训 W1+头 B）：control/reh/ewc λ∈{1,10,100}/comb λ∈{1,10,100}（同 H60 臂集），复跑 H60（是否仍天花板/无头寸）。

## 判据

- **复跑一致** ⇒ H64 SUPPORTED：H59 同样本 avgAcc 不显著>0（ewc − ctrl）；H58 comb100−ewc100 仍 >0；H61 rotated avgAcc(ewc)−ctrl 仍 >0 显著；H60 dual 仍无头寸（reh 不显著>0）。
- 任一翻转 ⇒ 记 CORRECTION 并逐条更正。

## 限制

- 只此 5-class 三变体；隐私防护：上传前 `priv:scan`。
