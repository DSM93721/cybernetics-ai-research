# H93 预注册 — 固定 lr 的真实步数轨迹：层选择性 EWC 的优势随时域衰减吗？

冻结：2026-12-24，H92 中止后。H92 用反向等比改 lr/T 只是重参数化同一轨迹，不能操纵有效时域（前3 seeds D 几乎逐位相同）。H93 固定 **lr=.01、N_B=100、θ60、N_A=100、ind200 Fisher、λ=100**，直接沿一条更长训练轨迹，在真实步数 T 评估。

## 1. 设计

- 20 新 seeds（560–579）；θ=60°、N_A=100、N_B=100、ind200 Fisher、lr=.01、λ=100；H 同前 D=20,H=32,C=5。
- 每条 seed：A 满训300步、快照/Fisher 后，分别从同一起点训练 4 条 B 轨迹到 **T=1600**：
  - `ctrl`（无 EWC）、`all`（W1,b1,W2,b2）、`hidden`（仅W1,b1）、`head`（仅W2,b2），四个轨迹各自真实更新 1600 步。
- 在 **T∈{100,200,400,800,1600}** 对四条轨迹同步评估 A/B test 准确率；`G_mask(T)=avg_mask(T)−avg_ctrl(T)`、`D(T)=G_hidden(T)−G_all(T)`。不早停、不截尾、无反向 lr 缩放；T 就是实际优化步数。head 只作探索。

## 2. 判据（P=20000，配对）

- **操纵检查**：四条轨迹全部有限、无 NaN/发散；T=200 的 ctrl A 均值在 `.60±.04`；记录各 T 的 ctrl/all/hidden/head 的 A/B。若失败则 H93 不确认。
- **H93a（时域变长，hidden 相对 all 的优势衰减）**：`mean[D(200)−D(1600)] ≥ .01` 且单侧 greater p<.05 ⇒ SUPPORTED。
- **H93b（无 ≥1pp 衰减，等效保持）**：该配对差的 90% bootstrap CI（20,000 次、seed=0）完全落在 `[−.01,+.01]` ⇒ SUPPORTED。
- 均不成立 ⇒ INCONCLUSIVE。报告完整 D(T) 曲线与 G_all/G_hidden 曲线；head−all 只探索。

## 3. 边界

- θ60、单一高斯 5-class、单隐层、一个 Fisher；只固定 lr=.01 时的真实 SGD 步数/轨迹长度。更长 T、其他 lr、其他任务族未测。
- T 增大同时改变 control 与 EWC 的遗忘/学习，G(T) 不是固定 ctrl A 的“净增益”；它测的是训练过程中 EWC 的净收益轨迹。若发现衰减，下一步才做“先保护后放开”的时间调度；不改 `dsh-superop`。
