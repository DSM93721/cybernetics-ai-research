# H86 预注册 — 修复 H85 的过粗匹配：小学习率匹配 ctrl 准确率后，N_B 样本量效应是否仍存在？

冻结：2026-12-24，H85 后。H85 用 lr=.1 让 N_B=100 的 B ctrl 早停匹配 N_B=5 长训，但 14/20 个 seed 一步就越过目标（T_B*=1），匹配太粗且 EWC 未训练起来。H86 固定 N_A=100、ind200 Fisher、θ=60，改让 N_B=100 的匹配臂用 **B 学习率 0.01**，逐步走到 control 验证 avgAcc 首次 ≤ N_B=5 长训（T=600，lr=.1）的 ctrl 验证 avgAcc；检查匹配质量后比较 G。

## 1. 设计

- seeds 420–439（20 新）。A 训练组合同 H85：N_A=100，A 训 300 步（lr=.1）；测试/验证集同 H85（测试 200/类、验证 500/类）。所有 Fisher 为 ind200。
- `ref`：N_B=5，B ctrl/EWC 训 600 步、lr=.1。
- `match`：N_B=100；control 从 A 终点开始，lr=.01，逐 5 步检查 A+B 验证 avgAcc，首次 ≤ `ref` 的 ctrl 验证 avgAcc 时停（最大2000步）；记录 T_B*；EWC 从同 A 起点以 **同 lr=.01、T_B*** 训练。 
- 校准（seeds0–1，仅选 lr）：lr=.01 时 NB100 ctrl avgAcc 在100/200/400/800步约 .69/.67/.595/.548；目标通常是 ~.60，所以应停 ~400步，足够 EWC 平台。 

## 2. 判据

- **操纵检查**：`|mean test ctrl avgAcc(match−ref)|≤.02` 且所有 20 个 `T_B*≥50`。若不满足，不确认。
- **H86a（样本量效应超出总 ctrl 准确率）**：`mean[G(match)−G(ref)]≥.03` 且单侧 p<0.05 ⇒ SUPPORTED。
- **H86b（匹配后差消失）**：`|mean[G(match)−G(ref)]|≤.03` 且单侧 greater p≥.05 ⇒ 支持匹配 total ctrl accuracy 足以消掉差。 
- **主判定**：a 成立 ⇒ 样本量有不由总 control avgAcc 解释的贡献；b 成立 ⇒ 本设计下匹配 C 足以；两者都不成立 ⇒ 不确定，报效应量与 CI。 

## 3. 边界

- 匹配的是总 ctrl avgAcc；acc_A/acc_B 组成可能仍不同（H84 已显示 N_B 改组成）。若 H86a 成立，下一项须做 acc_A 或 acc_B 单独匹配，才能说“样本量本身”还是“任务平衡”。
- lr=.01 的 EWC 只训 T_B*（约400）步，与 ref 的 lr=.1/600步不是同一优化路径；即使 C 匹配，学习率也变了。这里测的是“能否用不同 lr/步数实现同 C 后的 G”，不是纯 N_B 干预。 
- 不改 θ/N_A/λ/seeds。不改插件；继续研究。
