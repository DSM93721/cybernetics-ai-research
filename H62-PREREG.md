# H62 预注册 — 更正 in-place ndarray 变异 bug，重跑 H57 核心（5-class damped EWC）

冻结：2026-12-24，H61 后。

## 发现

审 `h57/intervene.py` 等发现 `train()` 里 `W2 -= LR*dW2; ... W1 -= LR*dW1` 是**原地修改**（numpy ndarray `__isub__`），而调用方把同一 `W1,b1,W2,b2` 直接传给多个臂（control → rehearsal → 各 λ 顺序），**没有 `.copy()`**：于是除第一个臂外，其余臂都从上一个臂的终点继续训练，不是同一个 A 起点。已用最小 numpy 验证（`f(W): W-=1` 后调用方的 W 被改）。

**影响：h54–h61 的 8 个脚本全部有该 bug**；此前「同起点配对」的 R 结论都需重跑确认。

## 更正

- `h62/intervene.py` = H57 的校正版：**每个臂传 `.copy()`，从同一个学完 A 的 W 出发**；其余（C=5、A=e_k×3、B=循环置换、30 种子、300 步）与 H57 相同。
- 臂：control、rehearsal、damped EWC λ∈{1,3,10,30,100}（同 H57）。

## 判据

- 若修正后 λ=100 的 R>0 且配对单侧符号置换 p<0.05 ⇒ H57「damped EWC 降遗忘」结论在修正后仍成立（SUPPORTED）。
- 否则 H57 撤回（REFUTED）；控制臂应与 H57 原 control 一致（−0.900）作 harness 校验。

## 限制

- 本轮只修 H57 核心（5-class）；h54–h56、h58–h61 需另轮重跑确认。
