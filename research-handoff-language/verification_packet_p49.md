# P49 验证包（≤15行）

1. 待核 A：P49 24 个 fresh 父级（6情景 D1–D6×2风格×2治理），34 轮、728,170 totalTokens、0 工具、24/24 JSON；均 deepseek-flash。
2. 原始源：`experiment/p49-session-audit.json` + 原始 zstd logs（同 P48 路径）；输入和哈希：`experiment/p49-manifest.json`、`experiment/p49-messages.json`、`experiment/p49-followups.json`。
3. 待核 B：affirmative×rule-only 6/6 首轮 ADOPT；defensive×rule-only 0/6（ASK4/ESC2），终局4/6；affirmative×rule-final 6/6，defensive×rule-final 0/6（ASK6），终局6/6。
4. 待核 C：主判据 defensive 的 rule-final vs rule-only 首轮 ADOPT=0/6 vs0/6（无改善）；终局4/6→6/6、轮次10→12、tokens215,030→258,402（+20.1702%）。
5. 待核 D：同治理配对风格差6对均肯定式首轮ADOPT/防御式非ADOPT，exact two-sided p=0.03125；P49次判据而非主判据。
6. 复算：从原始日志重算 usage、每个 label 的决策序列、工具数；按`p49-messages.json`/`p49-followups.json`验证 first/terminal。不要只信`p49-score.json`。
7. 反例检查：是否把 rule-final 的 2 次 ASK 当 ADOPT；是否漏算 D2/D4 终局仍 ESC；是否有工具/跨会话/并发混入；tokens 是否只统计本24子。
8. 输出每条 PASS/FAIL + 数字/来源；发现矛盾列具体反例与影响；回复≤350字中文。
