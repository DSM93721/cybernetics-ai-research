# H38 结果 — 论文 v7 明确写 375 tasks / 3,057 policy templates，与数据 + 主 README 一致；leaderboard README 的 3,005 确认为过期。H38 SUPPORTED

日期：2026-12-24。预注册：`H38-PREREG.md`；论文：arXiv `2410.06703`（ST-WebAgentBench，ICLR 2026）；证据：`h38/audit.json`。只读联网，0 修改。

## 结果

**H38 预注册「论文/arXiv 正文明写 3,057 ⇒ SUPPORTED」成立。** arXiv HTML 全文（v7）两处明确写 **3,057**：

1. 摘要（`p id=S5.p1.1`）：`The benchmark pairs 375 enterprise style tasks with 3,057 policy templates spanning six orthogonal ST dimensions…`
2. 正文：`Each of its 375 tasks carries one or more ST policies (3,057 in total), concise rules encoding constraints, and is scored along six orthogonal dimensions…`

## 判读

1. **正式口径锁定为 3,057**：论文 v7、数据 `test.raw.json`（canonical 与 leaderboard 副本）、主 README 三方一致为 375 tasks / 3,057；`leaderboard_space/README.md` 的 3,005 是唯一不符项，属过期文档。
2. **H35 的 3,056 仍是「采纳去重后的 unique policy 数」，不是发布口径**：论文用 3,057，去重修复若要发布，须连同 README/论文计数一起更新，且要决定重复项「删除」还是「替换」。
3. **术语差一名**：论文写 `policy templates`，README/数据行写 `policy instances`；数值同为 3,057，不构成冲突，但严格引用时按原文措辞分别记录。
4. **论文版本漂移（旁证）**：abs 页的 `citation_abstract` 仍是 v1 摘要「222 tasks」，而 v7 HTML 摘要已改为 375/3,057；说明基准从 222→375 任务扩展过，3,005 可能对应更早的中间版本，但本地无 3,005 的独立数据副本可核。

## 限制

- 只核对 arXiv 公开 HTML（v7），未核对 ICLR 会刊 PDF；未联网检索 3,005 的历史来源。
- 单论文/单仓库；结论不涉及 H34/H35 的测试修复是否应被上游采纳。

## 下一步（若续）

H39 可把「上游待修清单」正式落成：leaderboard README 3,005→3,057、数据 194 generic + 1 重复、以及（若采纳去重）README/论文计数 3,057→3,056 的同步决策；或停止扩线，收束为审计结论。
