# H85 预注册 — 匹配 control 准确率后，N_B 的样本量效应是否仍在？

冻结：2026-12-24，H84 后。H84：N_B=100 时 B 训练 50→600 步使 G +6.49pp（ctrl .573→.508、EWC 恒 .665）；T=600 时 N_B100 比 5 的 G 高 +13.34pp。H85 用验证集自适应早停，把 N_B=100 的 B 训练步数选到 control **avgAcc** 与 N_B=5 长训相同，再看净增益是否仍有样本量差。

## 1. 设计

- θ=60°、D=20、C=5、H=32、N_A=100/类（A 训300步）、ind200 Fisher、lr=.1、λ=100、测试 A/B 各200/类；A/B 验证集各500/类（只用于匹配/早停，不用于测试）。20 个新 seeds（400–419）。
- 两条件（同 seed、同 A 起点、同 Fisher、同 B 测试）：
  - `ref`：N_B=5/类，B ctrl/EWC 训 600 步；
  - `match`：N_B=100/类，ctrl 自 A 起点逐步训练（最多 600 步），到 A+B 验证 avgAcc **首次 ≤ ref 的 ctrl 验证 avgAcc** 时停（记 T_B*）；再从同 A 起点以相同 T_B* 训练 EWC。 
- 这样 `match` 的 ctrl avgAcc 被验证集对到 `ref`；如果仍有 G 差，样本量效应不能仅由总体 control 准确率解释。每 seed：1 次 A 训练、ref ctrl、ref EWC、match ctrl（逐步早停）、match EWC；共 5 次训练/seed。`match` 的 ctrl 早停步数每个 seed 记录。

## 2. 判据（配对单侧/等价界，P=20000）

- **操纵检查**：`|mean ctrl avgAcc(match−ref)|≤.03` 且至少一个 seed 的 T_B*<600；若未匹配，H85 不确认。
- **H85a（匹配后仍有样本量效应）**：`mean[G(match)−G(ref)] ≥.03` 且单侧 p<0.05 ⇒ SUPPORTED。
- **H85b（匹配后样本量效应消失/在界内）**：`|mean[G(match)−G(ref)]| ≤.03` 且 match−ref 的单侧 greater p≥.05 ⇒ 支持“主要通过 control 准确率/H 传递”。两者互斥。
- **主判定**：若 H85a 成立 ⇒ 样本量有超出 control avgAcc 的贡献；若 H85b 成立 ⇒ 在本设计中匹配 control 准确率足以消掉 N_B 差；都不成立 ⇒ 不确定，报告效应量与 CI。 

## 3. 边界

- 同时匹配的是**总** ctrl avgAcc，不是 acc_A 与 acc_B 各自；H84 显示 N_B 也改变 A/B 组成。若 G 差仍在，可能来自组成/任务平衡而非“样本量本身”。下一步须拆成匹配 acc_A 或 acc_B。 
- `match` 的 EWC 与 ctrl 都只训 T_B* 步（较短）；H84 的 EWC 在 N_B100 的平台约50步内达到，但 T_B* 可能更短，不能完全排除 EWC 未饱和。报告 T_B* 分布与 EWC acc_B。 
- 只 θ=60°、N_A=100、λ=100、20 seeds；不改变网格。继续研究，暂不改 `dsh-superop`。
