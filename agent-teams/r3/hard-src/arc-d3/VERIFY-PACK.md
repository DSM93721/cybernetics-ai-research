# H7 ARC 团队臂 验证包（≤15 行）

待核结论（见 `runs/../RESULTS.md`、`RESULTS-screening.md`）：
1. 单代理 Q=0.250：提交 8/12（缺 T01–T04），正确仅 T06、T11、T12（3/12）；来自 `runs/single5/answers.json` 经 `score.py` → `runs/single5/score.json`。
2. 团队最终 Q=0.916667：12/12 提交，正确 11（唯一错 T09）；来自 `runs/team1/final.json` → `runs/team1/final-score.json`。R1=9/12（`r1-score.json`）、R2=10/12（`r2-score.json`）。
3. 团队 token 31,733,645 vs 单代理 16,398,844 = 1.935×；团队来自 14 个直接子会话（`runs/team1/children-cost.json`、`cost_summary.py` 输出）：team-root 124,934（被拒）、R1 6 个、R2 6 个、compiler 6,921,994。未计 root(Lead) 开销。
4. 墙钟：单代理 19:41:31→20:04:13（22.7 min，被提醒停止）；团队 20:05:12→20:37:28（32.3 min）。
5. 题源：ARC-AGI-2 公开 evaluation（commit f3283f72…）前 12 个单 test 任务（规则在 `r3/PREREG-D3-arc.md`、`make_exam.py`）；冻结哈希 `r3/hard-src/arc-d3/FREEZE.txt`；键 `hidden/key.json`；评分 `score.py`（exact grid match）。
关键证据路径（均为工作区 `research-agent-cybernetics/r3/hard-src/arc-d3/` 下）：`task/EXAM.md`、`hidden/key.json`、`score.py`、`selftest.py`、`make_exam.py`、`RESULTS.md`、`RESULTS-screening.md`、`TEAM-PROTOCOL.md`、`runs/single5/`、`runs/team1/`。
请独立核：分数/覆盖逐题、冻结哈希、团队子会话与用量（建议 `session_tree_cost.mjs --parent <root>` 重算），选择规则与评审边界，以及任何反例/不一致（如 R1→R2→compiler 是否如实、是否可能读 hidden、时间是否超预算）。
