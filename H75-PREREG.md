# H75 预注册 — 同一个 1 bit，放在哪里才形成有效 variety？

冻结：2026-12-24，H74 后。H74 发现同为 V=2 的加性 1-bit id 与任务专属头差距 44.8pp；H74 的宽泛解释是 effective variety。H75 固定 bit 数、数据和训练制度，只改这个 bit 进入控制器的位置，并用无标签的 output leverage 检验它是否预测 ctrl 表现。

## 1. 固定系统

- H59/H60 的 90° 循环标签 5-class 任务：D=20，H=32，C=5，类先验相等、协方差 I；A 均值 `3e_k`，B `3e_{k+1 mod 5}`。每类 n_tr=100、n_te=200，lr=0.1，全批量 300 步，30 种子；先 A 后 B。
- 每 seed 的上下文臂重置同一 RNG、复用同一数据；EWC 为 damped `λF/(1+λF)`、λ=100、Fisher 只在 A 上算；每臂 ctrl 与 EWC 都从 A 终点的显式 copy 出发。4 个上下文臂，共 30×4×2=240 次训练。

## 2. 四个上下文臂

| 臂 | 上下文如何进入 | 说明 |
|---|---|---|
| none | 无 | V=1 基线，单个头 |
| add | `z1=XW1+b1+s·c`，`a1=relu(z1)` | H74 的加性标量：s=−1(A)/+1(B)，共享单头 |
| gate | `z1=XW1+b1`，`a1=relu(z1)·σ(s·g)` | 同一个 s 做逐隐单元乘性门控；g 可学，q=σ(sg)∈(0,1) |
| select | 用 s 选择两个读出头 W2_A / W2_B | H74 的 head 结构：共享 W1，A 头在学 B 时冻结；选择头本身即 1-bit |

四个臂严格同为 1 bit（none 为 0 bit）；select 的额外读出头是结构，不是更多 bit。gate 的 Fisher 也含 g；add 的 Fisher 含 c；select 只正则共享 W1,b1。

## 3. 有效 variety 的操作化（无标签）

对每个训练好的控制器，在固定测试输入混合体 `D_mix=Xte_A∪Xte_B` 上，用正确 s=−1/+1（select 则 A/B 头）算两类输出分布 `p_-`、`p_+`，定义

`L = E_{x∼D_mix}[ 1/2 Σ_k |p_+(k|x)−p_-(k|x)| ]`。

这是翻转 task bit 时输出策略的平均 TV 变化（label-free），作为 **task-context leverage / effective variety proxy**；none 按定义 L=0。它不是在数输入 bit，也不是看输出是否真的正确。除 ctrl 外也报 EWC 模型的 L。

## 4. 预注册判据

主结局仍是 `avgAcc=(acc_A+acc_B)/2` 与 `G=avgAcc_ewc−avgAcc_ctrl`；L 在主结局之外算。

- **H75a（有效 leverage 预测 ctrl 表现）**：汇总 4 臂×30 个 ctrl 模型（n=120）的 `(L, avgAcc)` Spearman ρ≥0.80 ⇒ SUPPORTED。另报臂均值相关（n=4）作为去聚类检查；它不替代前者。
- **H75b（乘性门控能否让 1-bit 变有效）**：gate 臂 ctrl avgAcc≥0.85，且比 add 臂高≥0.20、配对单侧 p<0.05 ⇒ SUPPORTED。
- **H75 主判定**：H75a 且 H75b ⇒ effective variety 解释得到支持；否则 REFUTED，并分别报两项。
- **H75c（旧义净增益，独立报告）**：gate 与 select 的 EWC G 是否同向为正/负；不设“V 够就正增益”的强判据（H74 已否证）。报告每臂 G 的均值、27/30 方向与 p。

判据阈值在跑前固定；配对 p 用 `math:permtest`（单侧，P=20000）。若 gate 或 select 出现数值散点/NaN，先把该参数列判定为不稳定并停下审计，不静默保留。

## 5. 头寸与守卫

- none/add/select 复跑应复现 H74 的 ctrl：.47253/.47742/.92583。
- `L` 在 none 必须严格为 0；在 add/gate/select 必须非负。若某臂 L≈0 却声称有效，判为“bit 未被使用”。
- 同时报正确上下文与错误/交换上下文的平均准确率差 `D_ctx=avg(correct)−avg(swapped)`，用来检验 L 是否对应用任务可读的行为控制。
- 报每臂 acc_A/acc_B，不让 avgAcc 的再分配伪装成双项能力（H58/H74 教训）。

## 6. 预期与反例空间

若 effective variety 是机制，gate 若真的让同一 bit 控制不同的隐藏响应集，应提高 ctrl 且 L 排序性能；若 gate 仍像 add 一样只有 .48、L 也低，则“它在计算上不是一个可调用的响应选择器”。无论哪种，都不把“有 1 bit”当成有效 variety。
