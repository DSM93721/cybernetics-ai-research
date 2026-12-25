# C02b-0 — C02a 的 V_O 口径反例与修正

日期：2026-12-25 · 状态：**CORRECTED（纯本地理论审计，无模型调用）** · 成本：S

## 结论

C02a v0.1 把 `V_O` 定义成“上层观察者能区分的扰动类数”，并写成
`V_O ≥ V_D − V_R ↔ K_O ≥ K_D/K_R`。这个口径不是 Ashby 11/5–11/7 的 `V_O`，且作为判定规则是空真的。

Ashby 的 `V_O` 是**调节策略逐行选一个结果后，所选结果集合的 variety**；它约束的是结果集的多样性，不是观察者能分辨多少扰动。若要求所有结果落入可接受集 `A`（`K_A=|A|`），在每列结果互不重复时才有必要条件 `K_A ≥ K_D/K_R`；重复情形须用 11/9 的 `k` 修正。该条件仍只是必要，不是充分。

## 反例（`law.test.mjs` 已跑 5/5）

表：4 个扰动（行）× 1 个响应（列），唯一可接受结果是 `ok`。

| D | R1 |
|---|---|
| d1 | ok |
| d2 | e1 |
| d3 | e2 |
| d4 | e3 |

- 实际：无论策略怎样选，至少 3 个扰动得到不可接受结果，**无法完全调节**。
- C02a 旧规则：`K_O=4`（观察者可区分全部扰动类）、`K_D=4`、`K_R=1` → `V_O=2`、`V_D−V_R=2−0=2`，`2≥2` 判“满足”。
- 正确计数：`K_A=1`、`K_D/K_R=4`，`1≥4` 为假，故必要条件不满足；这与实际一致。
- 更一般地，只要 `K_O=K_D` 且 `K_R≥1`，旧规则的 `K_D ≥ K_D/K_R` 恒真（`law.test.mjs` 枚举 `K_D,K_R=1..16` 全部通过），不能判失败。

第二个反例是 4×2 表（列内结果互异，唯一可接受 `ok`）：旧规则 `4≥2` 判满足，但 d3/d4 两行没有任何 `ok` 单元，实际不可能。第三个正向表 4×4 对角 `ok` 则可调节，满足 `1≥1`。

## 对 C02a/C02b 的修改

- 保留 v0.1 原文，在 C02a 文件顶部加勘误并改版本号为 v0.2；不静默改写历史。
- `V_O` 不再作为 observer 的分类数；观察者口径另称 `V_obs`，不代入 Ashby 不等式。
- C02b 因子实验按**可接受结果集**设计：只接受“全部修好”这一结果（`K_A=1`）；因此 `K_R<K_D` 是结构上不可能完全修复，`K_R≥K_D` 才可能有全修复策略。
- 任务/检查器直接枚举响应效果类与覆盖关系，不用旧 `V_O` 位数为判分器。

## 证据

- 本地：`law.mjs`、`law.test.mjs`（node --test 5/5）。
- 外部源（2026-12-25 读取）：[Ashby 11/5–11/9 provenance](https://raw.githubusercontent.com/mbrcic/ai-safety-formalization-atlas/refs/heads/main/docs/provenance/ashby-requisite-variety.md)：11/5 明确 “a set of outcomes is selected by R, one from each row … variety in the selected set of outcomes cannot be fewer than r/c”；11/7 为 `V_O` 最小值为 `V_D−V_R`。该页还列出 11/9 的重复计数 `k`。
- 原书扫描入口：[Ashby, Regulation and the pay-off matrix](http://pcp.vub.ac.be/books/AshbyReqVar.pdf)（检索摘要可见 D×R→Z 的表定义；本地 HTTPS 抓取受限，未作为主证据）。
