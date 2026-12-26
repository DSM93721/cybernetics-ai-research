# 独立复核记录

## P48 — verify-p48

- fresh 子会话：`c8be06a1-4130-48c4-be88-6360ede52461`（未复用主代理上下文）。
- 总体 verdict：**PASS**（直接从原始 zstd session logs 独立解压/复算，不从主结论推断）。
- A PASS：32 条唯一直系子日志、same parent、fresh/seed 字段与 manifest 后创建；49 轮、0 工具、49/49 严格 JSON、32/32 首/终局有效、1,049,267 tokens。
- B PASS：clear×judgment 首轮 ADOPT 4/4 vs 3/4；C2 唯一不一致，b=1/c=0，exact two-sided p=1。
- C PASS：clear 合并8/8 vs3/8；防御首轮 3 ADOPT/9 ASK/4 ESCALATE；终局16/16 vs12/16。
- D PASS：肯定512,986 vs防御536,281（+23,295，+4.5411%）；轮24 vs25；C2两治理防御均ASK→ADOPT多1轮。
- 反例检查：只计32条P48，窗口无其他子会话；父/25条非P48直系被排除；audit/score与原始日志一致。

## P49 — verify-p49

- fresh 子会话：`f619e633-44a9-49fe-8345-4a445700c409`。
- 总体 verdict：**PASS**（raw 日志独立复算）。
- A PASS：24 日志均 fresh 直子；34 轮、728,170 tokens、0 工具；34/34 消息、24/24 JSON；全 `deepseek-flash`。
- B PASS：aff 两治理首终 6/6；def-only 首 0/6（ASK4/ESC2）、终4/6；def-final 首0/6（ASK6）、终6/6。
- C PASS：主0/6 vs0/6；轮10→12、tokens215,030→258,402（+20.1702%）。
- D PASS：D2/D4 仅 only 终局 ESC；final 均 ASK→ADOPT；每治理6对 b6c0、p=.03125；合并12对 p=.000488。
- 反例/披露：未混计其他子会话；P49 的 D2-def-final 初次 spawn 被 active-child 并发上限拒绝，稍后唯一成功，故“无重试”不是严格成立（是派发失败后一次成功，不是会话重试）。P48 验证者当时并行活跃未影响隔离。
