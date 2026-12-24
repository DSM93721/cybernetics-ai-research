# H58 预注册 — damped EWC + rehearsal 是否互补（5-class）

冻结：2026-12-24，H57 后。H57 显示 damped EWC 在 5-class 降遗忘 +62.7pp（λ=100），rehearsal +45.9pp。H58 测两者叠加是否超过最佳单臂（互补性/超加性）。

## 任务与系统（与 H57 相同）

- C=5 5-class 2-task：A 类均值 `e_k×3`，B 循环置换 `e_{(k+1) mod 5}×3`；D=20、H=32、lr=0.1、A/B 各 300 步、30 种子。
- 结局 `fg = acc_A(学 B 后) − acc_A(学 B 前)`；`R_arm = fg_arm − fg_ctrl`（R>0 = 降遗忘）。

## 臂（4）

1. control（纯 CE）。
2. damped EWC λ=100（H57 最优）。
3. rehearsal（B 步批次拼 A 全批）。
4. damped EWC λ=100 + rehearsal（两者同时）。

## 判据

- **主判据（互补性）**：`R_comb − max(R_EWC, R_reh) > 0` 且配对单侧符号置换 p<0.05 ⇒ SUPPORTED（叠加超出最佳单臂）；否则 REFUTED（无互补增益）。
- 具体：按均值定 best∈{EWC,reh}，每种子 `d_i = fg_comb,i − fg_best,i`，检验 mean(d)>0（`math:permtest`，P=20000）。
- 次要：报告 `acc_B`，检查权衡。

## 限制

- 同 H57 最小系统；只测 λ=100 的一个叠加点，不对「所有组合」下结论。
