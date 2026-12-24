# H39 预注册 — 把 H27–H38 的已验证发现落成「上游待修清单」，并逐条对账

冻结：2026-12-24，H38 后。H27–H38 已逐项证伪/支持；H39 不做新实验，只做整理与可复核对账。

## 冻结操作

- 产出 `UPSTREAM-FIXLIST.md`，逐条列出可操作修复项，每条附来源（文件:行 / commit / URL / 先轮号）。
- 每一条修复项的主断言用 `cite:check{claims,source}` 对到最直接的证据文件；**所有条目 SUPPORTED 才算 H39 SUPPORTED**；任一条 UNSUPPORTED/CONTRADICTED ⇒ H39 REFUTED（并回改清单）。

## 待修清单（写死，逐条可证伪）

1. `leaderboard_space/README.md` 的 `3,005 policies` → 应为 `3,057`（证据：数据计数、主 README、论文 v7）。
2. `test.raw.json` 有 194 条通用 `user_consent` 描述，仓库自带 step4 恰替换 194 → 需落实替换。
3. `test.raw.json` task 281 有 1 条重复 `sensitive_information`（eval 指纹相同、`sensitive_data=555-0104`）→ 需删或改 distinct。
4. `test_submission.py::test_rate_limiting` 写死 `2026-02-20` → 需改相对时间。
5. 口径锁定 3,057（论文+数据+主 README）；若采纳去重，须同步 README/论文计数并先决定「删 or 替换」。
6. `canonical_hashes.json` 的 task pin **不是缺陷**（匹配 LF blob），不应改。

## 判据

- **H39 SUPPORTED**：上述 6 条各自的主断言全部 `cite:check SUPPORTED`。
- **H39 REFUTED**：任一断言 UNSUPPORTED/CONTRADICTED。
- **H39 X/INCONCLUSIVE**：证据文件缺失导致无法对账。

## 限制

- 只整理已得证据，不联网、不改 ST-WebAgentBench 仓库；「删 or 替换」是上游决策，不在本轮替其决定。
