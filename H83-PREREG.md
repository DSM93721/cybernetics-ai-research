# H83 预注册 — 用验证集早停严格匹配 A_before，再检验 A 侧增益是否随 A_before 走

冻结：2026-12-24，H82 后。H82 用固定 12 步早停，A_before 只到 .691（A5 .748），未过 ±.03 操纵检查，故不作确认。H83 改为每个 seed 用独立验证集自适应早停：A100 训练到验证准确率首次达到该 seed 的 A5 验证准确率，再跑 B；全部用同一 ind200 Fisher。20 个新 seeds（260–279）。

## 1. 设计

- θ=60°，D=20，C=5，H=32，N_B=100/类（300 步），lr=.1，λ=100 damped EWC；测试 A/B 各 200/类。A 验证集独立 500/类（只用于早停，不用于测试/训练）。所有 EWC 用独立 A 样本 200/类的 Fisher。 
- 每个 seed 三条 A 条件：
  1. `A5`：N_A=5/类，训练 300 步；
  2. `early`：N_A=100/类，从同一初始权重开始，逐 step 评估 A 验证集，首次 `val_acc ≥ val_acc(A5)` 即停（上限 300 步）；记录实际 stop step；
  3. `full`：N_A=100/类，训练 300 步；与 early 同初始权重。
- 三条件都从同一 A 训练池取（N_A=5 是嵌套前 5/类），B 训练/测试相同，EWC Fisher 都来自独立 ind200 样本在各自 A 模型处的 Fisher。共 20×3×3=180 次训练。

## 2. 判据

- **操纵检查**：`|mean A_before(early)−mean A_before(A5)|≤.03` 且 `mean A_before(full)−mean A_before(A5)≥.08`。否则仍视为没匹配上，不确认。 
- **H83a（降低 A_before 使 gain 回落）**：`mean[G(early)−G(full)]≤−.04`，单侧 less p<.05 ⇒ 支持 A_before 水平参与决定 gain。
- **H83b（early 的 gain 接近 A5）**：`|mean G(early)−mean G(A5)|≤.03`，且 early−A5 不显著>0（单侧 greater p≥.05）。 
- **主判定**：操纵检查、H83a、H83b 全过 ⇒ 支持“A 侧效应随 A_before 水平走，而不只是 N_A”；否则 REFUTED/部分，按哪条失败报告。

## 3. 边界

- 验证早停依赖验证集抽样；目标 A5 的验证准确率本身有噪声。H83 用 500/类验证降低噪声，但不同 seed 的停止步不同。 
- 与 H82 一样，早停同时改变权重几何、置信度、激活尺度、Fisher 的偏差/方差；ind200 只固定 Fisher 样本量，不分离这些。 
- 只 θ=60°、N_B=100、20 seeds、一个 λ；不再改阈值/网格。若失败，保留原判定；考虑改测 B 侧而不是继续调早停。
