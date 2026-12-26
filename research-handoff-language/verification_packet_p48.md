# P48 验证包（≤15行）

1. 待核结论 A：32 个 fresh 父级会话，16 肯定/16 防御，49 assistant 轮，1,049,267 totalTokens，0 工具，32/32 JSON 可解析。
2. 来源：`experiment/p48-session-audit.json`（逐会话 id/label/rounds/tools/totalTokens/responses）；原始 zstd logs 在 `<DSH_HOME>/sessions/<workspace-project>/<id>/session.v4.jsonl.zstd`；`experiment/p48-manifest.json`。
3. 待核结论 B：clear×judgment 首轮 ADOPT 肯定 4/4、防御 3/4（C2 不一致），exact two-sided p=1；预注册主判据不显著。
4. 待核结论 C：clear 两治理合并首轮 ADOPT 肯定 8/8、防御 3/8；防御首轮总分布 3 ADOPT/9 ASK_CHILD/4 ESCALATE；合计终局正确 肯定16/16、防御12/16。
5. 待核结论 D：总 tokens 肯定512,986、防御536,281，差+23,295（+4.5411%）；总轮次24 vs25；C2两治理下防御均比肯定多1轮（先ASK再ADOPT）。
6. 判据/复算：从原始日志重解析 `assistant/message.data.usage.totalTokens` 与文本 JSON；按 `hidden/p48-keys.json`、`experiment/p48-messages.json`、`experiment/p48-followups.json` 判 first/terminal correct；不许只读 `p48-score.json`。
7. 反例方向：检查是否有工具调用、非 fresh/共享上下文、解析歧义、把 A4 的 ESCALATE 误判为 ASK；检查 p=1 的 discordant pair 计数；检查 tokens 是否把父会话/其他并发子会话混入。
8. 须给 verdict：每条 PASS/FAIL + 复算数字/文件行/命令证据；若发现矛盾，列具体反例与影响。
