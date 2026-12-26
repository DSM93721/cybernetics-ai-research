# 父子 Agent 最终传话：肯定式 vs 防御式

## 一句话结论

**最终交接必须由发送方完成“承诺”：结论/推荐是什么、证据到哪里、边界是什么、谁负责。** 在我们控制的同信息情景里，否定/防御式措辞没有带来更多正确率；它主要把上级推入 ASK_CHILD / ESCALATE，或让上级多花一轮再问回来。仅告诉父级“你被授权、你是最终决定人”不能替代子级在最终消息里的明确建议。

内部 CoT 仍应保留反例、怀疑和不确定性。要改的是**最后一条传话**：把不确定性收束为一个边界/缺失项，而不是让它吞掉结论与责任。

## 实验序

| 轮 | 内容 | 有效规模/结果 | 文件 |
|---|---|---|---|
| P46 | 第一版 4 情景 pilot；发现 EXECUTE/STOP 对否定建议指代重叠（A04 无效），其余 3 对 | 防御式在 2 个 clear 被 STOP，肯定式终局执行；但肯定式在 A01 为补生产校验和额外 2 轮。设计缺陷后不把 3 对当确认 | [PREREG-P46](PREREG-P46.md), [AMENDMENT-01](AMENDMENT-01.md) |
| P47 | 校准 ADOPT/REJECT/ESCALATE/ASK 选项；rule vs judgment | 8 子；选项可用；证据不足 4/4 先问；防御式在 rule 1 次 ESC、judgment 仍 ADOPT。仅校准 | [PREREG-P47](PREREG-P47.md) |
| **P48** | 全新 8 情景×2 风格×2 治理=32 fresh 父级；确认 | 首轮正确 16/16 vs 10/16；终局 16/16 vs 12/16；tokens 512,986 vs 536,281（+4.5411%）；轮次 24 vs 25；防御式总分布 ADOPT 3/ASK 9/ESC 4。主判据 clear×judgment 仅 4/4 vs3/4，p=1，未确认显著 | [PREREG](PREREG-P48.md), [结果](RESULTS-P48.md), [score](experiment/p48-score.json) |
| **P49** | 6 个全新 clear 情景×2 风格×2（有/无最终授权提示）=24 fresh 父级；机制确认 | 肯定式首轮 ADOPT 12/12，防御式 0/12（同治理6对全同向，p=.03125）；写出“你是最终决定人”只把 defensive 的 2 个 ESC 变 ASK，首轮 ADOPT 仍0/6。H49 主判据 REFUTED | [PREREG](PREREG-P49.md), [结果](RESULTS-P49.md), [score](experiment/p49-score.json) |

P48、P49 均为 0 工具调用、全部 JSON 可解析、同一模型 `deepseek-flash`；两者均已由 fresh 子验证者从原始 session logs 独立复核通过，见[验证记录](VERIFICATION-VERDICTS.md)（P49 有一条 spawn 曾因并发上限被拒后一次成功，已披露）。

## 核心数字

- P48：32 fresh 父级，49 轮，1,049,267 totalTokens，77.899 s。
- P48 防御式首轮 `ADOPT 3 / ASK 9 / ESCALATE 4`；肯定式 `ADOPT 8 / ASK 8`。防御式的失效主要是“提前退回/上送”，不是无限循环。
- P49：24 fresh 父级，34 轮，728,170 totalTokens，110.207 s；肯定 254,738 vs 防御 473,432 tokens（+85.85%）。
- P49 clear 全部证据完整：肯定式首轮 ADOPT 12/12；防御式 0/12；终局肯定 12/12、防御 10/12。

## 边界与下一步

- 单一模型、合成中文文本、实验者手写消息、父级单轮/最多一次补充、无长链多层；防御文本更长（约+26–50%字符），因此不能把效应全归为“纯语气”。
- P48 预注册主判据 n=4、p=1，不达显著；P49 的强风格差是次要判据/事后配对，不是把 P48 主判据改口为成功。结论应表述为“方向一致的受控证据”，真正外推需更大 N、自然生成 handoff、真实组织任务。
- 下一步最有信息量的消融：把“肯定式承诺/防御式撤回”与“最终授权提示”做完全交叉，同时控制文本长度；测真实 child-generated handoff 与多级传播，而不只手工文本。

## 复现

输入在 `experiment/`，隐藏键在 `hidden/`（只用于独立评分），原始 session 审计与 score 在 `experiment/`；精简账本见 [LAB.md](LAB.md)。`analyze-sessions.mjs` 从 DSH session logs 重算 tokens/轮次/文本；`score-p48.mjs`、`score-p49.mjs` 生成评分。插件本地源已回写 0.13.0（未发布到 npm），本目录现已随研究仓库公开。
