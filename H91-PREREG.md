# H91 预注册 — 只保护共享隐层（W1/b1）而放开读出层（W2/b2），能否降低 EWC 的 B 侧代价并提高净增益？

冻结：2026-12-24，H90 后。H90 表明 λ 调参只能小幅移动 A 保护与 B 代价的权衡；下一步直接改“哪些权重受 Fisher 保护”。网络为 D=20→H=32→C=5，单隐层 MLP；任务 A/B 共用 W1,b1,W2,b2。

## 1. 设计

- θ=60°、N_A=100、ind200 Fisher、N_B∈{5,100}、两臂均 lr=.01、burn-in 100、ctrl 对 A 验证准确率首次 ≤.60（上限8000）即停；20 新 seeds（520–539）。同 H89 control 生成方式，同一 seed 两臂共享初始化/A/Fisher。
- EWC 强度固定 λ=100，damped 系数 `λF/(1+λF)`；三种条件：
  - `all`：W1,b1,W2,b2 全部加 Fisher 惩罚（H89/H90 默认）；
  - `hidden`：只惩罚 W1,b1，W2,b2 不加 EWC（允许读出层适配 B）；
  - `head`：只惩罚 W2,b2，W1,b1 不加 EWC（探索性，作为反方向对照）。
- 每条 seed：1 次 A + 2 次 control（NB5/NB100） + 2 臂×3 条件 = 9 次训练；所有 EWC 用该臂 control 的停机步数。记录 ctrl/EWC 的 A、B、avg、G、ΔA=EWC_A−ctrl_A、ΔB=EWC_B−ctrl_B。

## 2. 判据（主判 NB100；P=20000，配对）

- **操纵检查**：NB5/NB100 的 test ctrl A 均值差绝对值 ≤.02；各 control T≥100、≤8000，报告截尾。否则不确认。
- **H91a（隐层专用提高净增益）**：`mean[G_NB100(hidden)−G_NB100(all)] ≥ .03` 且单侧 greater p<.05 ⇒ SUPPORTED。
- **H91b（等效于 all，无 ≥3pp 改善）**：均值差的 90% bootstrap CI（20,000 次、seed=0）完全落在 [−.03, +.03] 内 ⇒ SUPPORTED（等效界 ±3pp）；不再用“不显著=等效”。
- 若 a/b 都不成立 ⇒ INCONCLUSIVE。NB5 同条件差异与 `head` 条件均为探索性，不作确认。

## 3. 边界

- 只此 5-class 高斯/单隐层/θ60；只改 EWC 的层级 Fisher 掩码，不改 control/Fisher/样本预算。
- 若 hidden 改善，仍需跨 θ/真实任务复核才可考虑通用算子；不论结果都不直接改 `dsh-superop`。
