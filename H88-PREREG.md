# H88 预注册 — 匹配 ctrl 的 **acc_A**（不是总 avgAcc）后，N_B 的样本量效应是否仍在？

冻结：2026-12-24，H87 后。H87 用总 ctrl avgAcc 匹配后，NB100 的 G 仍比 NB5 高 +3.48pp；但 NB100 的 ctrl acc_A 更低、acc_B 更高，总 avgAcc 相同并不等于遗忘组成相同。H88 用同一 burn-in 早停方式匹配 **ctrl 的 accuracy on A**，检验样本量效应是否由 A 的保留程度解释。

## 1. 设计

- θ=60°、N_A=100、ind200 Fisher、20 新 seeds（460–479）；test/val 类别 balanced 500/类。`ref`=NB5 lr=.1 训600步；`match`=NB100 B lr=.01，burn-in 100 步，之后每5步检查，首次 A 验证准确率 ≤ `ref` 的 ctrl A 验证准确率即停（上限2000步）；match ctrl/EWC 同 lr=.01、T_B*。
- 记录 ref/match 的 ctrl/EWC 的 avgAcc、acc_A、acc_B 与 T_B*。 
- 校准 seeds0–2（仅选方法）：lr=.01 时 NB100 ctrl acc_A 从100步~.78 降到200步~.56、400步~.36；可以跨过 NB5 约 .55–.60 的目标。

## 2. 判据（P=20000，配对）

- **操纵检查**：`|mean test ctrl acc_A(match−ref)|≤.02`；所有 T_B*≥100 且 mean T_B*≥150。否则 H88 不确认。另报 ctrl acc_B 与 C 的差（不要求匹配）。
- **H88a（匹配 A 保留后样本量效应仍在）**：`mean[G(match)−G(ref)]≥.03` 且单侧 greater p<.05 ⇒ SUPPORTED。
- **H88b（匹配 A 足够）**：`|mean[G(match)−G(ref)]|≤.03` 且 greater p≥.05 ⇒ 支持 N_B 的差主要通过 A 保留/组成传递。 
- **主判定**：a 或 b 按成立项报告；均不成立 ⇒ 不确定。H87 与 H88 是同一问题的不同匹配轴，不互相替代。

## 3. 边界

- 只匹配 ctrl acc_A；match 的 acc_B、总 C、lr/步数仍不同。若 H88a 成立，可能来自 B 侧组成或 EWC 的 B 平台，不叫“纯 N_B 因果”。 
- 目标 acc_A 的验证值有采样噪声；burn-in 后单独看 A 的轨迹是否跨目标应报告。 
- 不改 θ/N_A/λ/seeds。不改插件；继续研究。
