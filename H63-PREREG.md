# H63 预注册 — 用修正 harness（每臂 .copy() 同起点）重跑 2-class 核心 H54–H56

冻结：2026-12-24，H62 后。H62 发现 h54–h61 的 train() 原地改 ndarray，多臂共用同一数组；已用 h62 修正并确认 H57 结论稳健。H63 用同样修正重跑 2-class 核心 H54–H56，核对原判定是否一致。

## 系统

- 与 H54–H56 相同：D=20，H=32，C=2，lr=0.1，300 步，30 种子；`dir_a=[1,1,0…]`，`dir_b=[1,−1,0…]`。
- 修正：每臂 `.copy()` 从同一个学完 A 的 W 出发（不复用被改数组）。
- 臂：control；rehearsal；clamp（H54 权重范数稳态）；homeo λ∈{0.1,0.3,1}（H55a 激活稳态）；vanilla EWC λ∈{0.1,0.3,1}（H55b）；damped EWC λ∈{1,3,10,30,100}（H56）。

## 判据

- 复跑一致 ⇒ H63 SUPPORTED：H54 clamp 的 R≤0（原 REFUTED 仍成立）；H55a homeo 无显著正（原 REFUTED 仍成立）；H55b ewc λ=1 R>0 显著（原 SUPPORTED 成立）；H56 damped λ 网格 30/30 方向一致且 p<0.05（原 SUPPORTED 成立）。
- 任一原判定翻转 ⇒ 记 CORRECTION，并在分析里逐条更正。

## 限制

- 只重跑 2-class 核心（H54–H56）；h58–h61 仍需另轮重跑。隐私防护：上传前对 135 个研究文件 `priv:scan` 命中 0。
