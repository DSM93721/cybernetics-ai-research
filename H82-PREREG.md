# H82 预注册 — A 侧效应是否由 A 的可保留表现（A_before）驱动？

冻结：2026-12-24，H81 后。H81 固定 θ=60°、N_B=100，发现 A 侧收益主要来自 A 学到的表示而非 Fisher 样本量：N_A=5 时把独立 Fisher 从 5/类扩到 200/类只 +0.25pp（p=.152）；固定 ind200 Fisher 后，N_A=100 仍比 5 高 +7.70pp。H82 用早停把 N_A=100 的 A_before 降到 N_A=5 的水平，看净增益是否随之回落。

## 1. 设计

- 固定 θ=60°、D=20、C=5、H=32、N_B=100/类、B 训练 300 步、lr=.1、damped EWC λ=100，测试 200/类。**所有 EWC 都用独立 A 样本每类 200 的 Fisher**，因此三条件的 Fisher 质量都不再随 N_A 变。
- 三条 A 条件：
  - `A5`：N_A=5/类，训练 300 步（H81 的弱 A 基线）；
  - `A100early`：N_A=100/类，早停 T_A=12 步（用校准 seeds 0–2 选为 A_before 约 .73–.79，接近 A5；主实验用新 seeds）；
  - `A100full`：N_A=100/类，训练 300 步（H81/H80 的强 A 锚）。
- 20 个新 seeds（240–259），同一 seed 的三条件用同一测试集；A 训练集嵌套自 100/类池。每条件独立训练 A 得 A_before，再用同一 B 训练样本、独立 ind200 Fisher 跑 ctrl/EWC。共 20×3×3=180 次训练。 

## 2. 判据（单侧配对符号置换，P=20000）

- **H82a（降 A_before 会让 gain 回落）**：`mean[G(A100early)−G(A100full)] ≤ −0.04` 且单侧 p<0.05（greater 形式检验 −diff）⇒ 支持“A_before 水平参与决定净增益”。 
- **H82b（早停后接近弱 A，而非仍像强 A）**：`|mean G(A100early)−mean G(A5)| ≤0.03`（等价界）且 `mean[G(A100early)−G(A5)]` 不显著>0 ⇒ 支持“净增益主要随 A_before 走，而非 N_A 本身”。只报告效应量与 CI；判定用绝对 0.03 界。 
- **操纵检查**：`mean A_before(A100early)−mean A_before(A5)` 的绝对值 ≤.03；否则早停没匹配上，先修校准/审计，不把 H82a/b 当确认。另报 A_before 和 G 的逐 seed 相关（探索性）。
- **主判定**：H82a、H82b 与操纵检查都成立 ⇒ A_before 解释得到支持；否则 REFUTED/部分，按哪条失败写清。 

## 3. 边界

- 早期停止同时改变 A 权重、置信度、激活尺度、Fisher 的偏差/方差；即使 Fisher 样本量固定，也不能把“A_before”与这些完全分离。 
- 只 θ=60°、一个 N_B、一个 λ、20 seeds；只测 A_before 匹配，不同时匹配权重范数。若 A100early 的 G 仍高，说明 N_A 的效果超出 A_before 这个标量。
- 不改 θ/N/λ/seeds；若失败保留首跑。继续研究，暂不改 `dsh-superop`。
