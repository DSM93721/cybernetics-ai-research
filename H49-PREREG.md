# H49 预注册 — 独立复核 H48 的 10 条编码：L2+L3≥50%（REFUTED）是否稳健

冻结：2026-12-24，H48 后。H48 由 lead 单人编码 N=10，得 L2+L3=70%（REFUTED）。H49 用独立第二编码者复核同一 10 条（只看同一证据片段+四层定义，不看 lead 层级）。

## 冻结操作

- 将 H48 的 10 条（title/year/url + 一段证据 quote）与 L0–L3 定义交给独立 subagent，令其逐条独立判 L0/L1/L2/L3 并附一句依据，返回 JSON。
- 比对：原始层级一致率（raw agreement）与独立编码的 L2+L3 占比。

## 判据

- **H49 SUPPORTED（H48 稳健）**：独立编码 L2+L3 ≥ 50% **且** 逐条层级 raw agreement ≥ 70%。
- **H49 REFUTED（H48 不稳健）**：独立编码 L2+L3 < 50%，或 raw agreement < 50%。
- **H49 X/INCONCLUSIVE**：subagent 未返回可解析编码。

## 限制

- 只测编码一致性（同证据片段），不重新检索、不取全文；四层边界本身有主观性，agreement 阈值已放宽到 70%。
