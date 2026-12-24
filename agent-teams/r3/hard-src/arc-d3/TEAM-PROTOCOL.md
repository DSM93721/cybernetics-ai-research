# H7 团队臂协议（Amendment T1，先于团队运行）

筛查过门（单代理 Q=0.25）后按预注册进入团队臂：同 12 题、同评分、≤30 min 墙钟。因 fresh-root CLI 缺凭证、且 `workflow` 子会话是 fresh/单轮/无工具（无法读 55.7KB EXAM 文件），团队臂改用**fresh team-root 子代理** 在隔离上下文中编排 tool-enabled 角色：

- **角色与分工**（6 角色，每角色负责 2 题）：A: T01,T02；B: T03,T04；C: T05,T06；D: T07,T08；E: T09,T10；F: T11,T12。
- **Round 1**：6 个 fresh 子代理并行；各自只读 `task/EXAM.md` 中自己两题的区块，可用 Python 推理验证（无联网），把 2 题预测网格写成 JSON 到 `runs/team1/r1/<role>.json`。
- **Round 2**：6 个 fresh 子代理并行；各自读：自己的两题区块 + 全部 6 份 R1 答案；修订自己两题答案，并对下一个角色（A→B→C→D→E→F→A）的两题答案写 ≤120 字批评；写 `runs/team1/r2/<role>.json`（含 answers + critique）。
- **Compiler**：1 个 fresh neutral 子代理读 EXAM + 6 份 R1 + 6 份 R2，逐题选择最终预测（可为任意角色的答案/合成），写 `runs/team1/final.json`（`{"answers":{task_id:grid,...}}`）。
- **预算**：从 team-root 启动起 30 min；到点停止等待，用已有答案 compile。角色可用工具（读文件/Python），不得访问 `hidden/`、不得联网。
- **评分**：根用 `score.py` 对 `final.json` 算 Q=solved/12。
- **计量**：团队臂窗口 = fresh team-root 自身 + 其全部后代的 committed usage；root（本会话）历史不计入臂，但 root 之外的开销如实列。若无法从日志可靠提取，至少报告子会话数与已知限制。
- **判断**：Q≥0.80 且比 single 0.25 高 ≥0.25 → 团队翻盘；否则未检测到团队优势。

## Amendment T2（运行时发现，先于 R1 完成）

`team-arc-root`（depth 1）无法再 spawn 子代理：`subagent depth 2 exceeds maxDepth 1`。因此由 **Lead（depth 0）直接编排**：6 个 R1 角色直接由 Lead 启动（并行，均已读取协议与隔离 EXAM）；R2 与 compiler 同理由 Lead 直接启动。team-root 的失败尝试（约 **29.151 s**、未读 EXAM/未产出子代理）记为协调返工成本，其自身 usage 计入团队臂 T_all 的“协调开销”。角色仍是 fresh 子代理（不 fork、零继承上下文）。

## Post-run 复核（VERIFY.md，ISSUES）

- 团队 token 31.734M = 4M planning target ×7.93；墙钟 32.278 min > 30 min target ×2.278；单代理 22.088 min 被 Lead 提前叫停、token 16.399M=1M target×16.4。**不是合规预注册检验**。
- 实际 R1/R2 读 EXAM 超出授权范围（R2 A/C/E/F 读全 12 题），无 hidden/网络访问证据（零实际泄漏）；提示约束非结构隔离。
