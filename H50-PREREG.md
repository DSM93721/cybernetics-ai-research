# H50 预注册 — 用清晰两级方案（CITE/USE + 裁决规则）重编码 H48 的 10 条

冻结：2026-12-24，H49 后。H49 显示 L0–L3 四层边界歧义导致 agreement=50%。H50 换清晰两级，并预写裁决规则。

## 编码方案（两级，写死）

- **USE（使用）**：该工作 (a) 给出定律的量化/信息论/复杂度形式（如 V_E ≥ V_D、「regulator 响应数 ≥ 扰动数」等不等式或公式），或 (b) 把它应用到具体方法/实验/可执行代码/系统架构/evaluator 设计判据。
- **CITE（引用/背书）**：仅提及/背景/权威背书/定性论证，未满足 (a) 或 (b)。

## 裁决规则（针对 H49 三个边界）

1. 「把定律当预测依据，但未给出任何量化形式」→ **CITE**（是背书，不是形式化）。
2. 「基于 VSM/variety 的结构重设计，但未陈述定律形式、无由定律推出的可测设计判据」→ **CITE**。
3. 「只谈 diversity/variety，未真正调用 Ashby's law」→ **CITE**。

## 操作与判据

- lead 与独立 subagent 各自用上述方案对同一 10 条（同一证据 quote）编码；比对 raw agreement 与 USE 占比。
- **H50 SUPPORTED**：USE ≥ 50% **且** raw agreement ≥ 80%（requisite variety 稳健为「被使用」）。
- **H50 REFUTED**：USE < 50%（稳健为「被引用」）。
- **H50 INCONCLUSIVE**：USE ≥ 50% 但 agreement < 80%（仍边界模糊）。

## 限制

- 仍只测编码一致性（同 quote），不取全文、不扩样；两级方案牺牲 L2/L3 细分，换取可复现。
