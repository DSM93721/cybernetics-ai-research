# S-lite 探索性试点预注册（2026-12-24）

状态：**单次 D2、单次 run、无确认性推断；只验证 Team Syntegrity 核心结构在现代最小多智能体中的可执行性与初步质量/代价。** 受 `r2/EVALUATION.md` 与 `PROTOCOL.md` v0.2 约束：不只看 token；报 Q/L/E/R；预算只写 planning target，不冒充已验证硬帽。

## 1. 对现代的最小改编

- **S-lite**：6 个执行 agent，3 个议题（T1 早期预警与沟通、T2 脆弱人群与降温中心、T3 医疗扩容与后勤），每人属于两个议题（3 个议题 × 4 人 / 每人 2 队 = 6 人）。Round 1：每个 agent 对自己的两队各写 ≤120 字建议，互不看。Round 2：Lead 将 Round 1 汇总成 bundle，每个 agent 读后对自己的两队各写 ≤100 字修订，并对“不属于的那一队”写 ≤80 字跨队批评。之后一个不参与议题的新鲜 neutral compiler 根据 Brief + 两轮材料写 ≤800 字最终方案。
- **Control**：1 个 fresh 单代理，只读同一 Brief，写 ≤800 字最终方案。
- 两者同模型/工具限制（不联网、不读 rubric、不读其他实验臂文件）、同一题面、同一中文 ≤800 字约束。S-lite 有角色轮转与跨队批评；Control 没有。S-lite 是**改编**，不等于 Beer 的 30 人/12 议题原形。

## 2. 这次只回答的可证伪问题

- **H-feasible**：S-lite 是否能在可接受墙钟内真正完成两轮轮转、产出可盲评方案（而不是空答/协议偏离/无限等待）？若任一角色未交回、编译缺项或无法盲评 → 该次 S-lite 判 FAIL/BLOCKED，不以它证明原形有效。
- **H-quality（探索）**：在盲评 10 项 rubric 上，S-lite 的 Q 是否高于单代理至少 0.10（1 分）？若不高于（≤0 或差 <1 项），只能说**本次配置没有检测到质量优势**，不说所有多智能体无效。
- **H-cost（多目标）**：同时报 actual full-tree T_all（冻结窗口）、root/child 分项、墙钟 L、Lead 注意力（发给 Lead 的消息数/交付轮次）、返工/格式失误 R。只报描述，不据 token 单独判胜；即使 S-lite Q 高，也须看 L 和 E 的增量是否值得。
- n=1 任务/1 次 run，不报 p 值、非劣、置信区间。未来如需确认性比较，必须另行预注册更多任务/重复/盲评。

## 3. 计量与冻结

- 时间窗：每个臂单独运行并记录墙钟（从派活消息到可评分最终方案或判定失败）；Lead 的汇总/编译时间计入该臂 L；工具等待/限流也计入。准确 epoch 从 session 日志取。
- T_all：`window_cost.mjs` 按各臂临时 checkpoint 到计时结束窗口，汇总 root + 该臂全部后代 sessions 的 committed `assistant/message.usage`（含提醒/重试/失败；无提醒功能）。脚本能跨子会话，但单次任务 root 的会话身份以实际日志为准。r1 的 15.74M 追溯值不作本次基线。
- E 的辅助：child tokens 与 root tokens 分列；cacheRead share；消息/通话次数手动从日志计；不折美元。
- 盲评：把两个最终方案复制为 `judge/plan-1.txt`、`judge/plan-2.txt`，映射只记在 `mapping.json`（judge prompt 不提供）。fresh judge 只读 RUBRIC 与两份匿名方案，输出每项 PASS/FAIL 与证据；judge 不得执行方案或改文件。Q 取 rubric 通过数/10。Judge 若无法盲评或明显泄漏，实验标记 INCONCLUSIVE。

## 4. 执行顺序与停止

1. 先冻结此文件、BRIEF、RUBRIC 的 mtime/哈希；创建任务。
2. **Control 臂**先单独运行一次（便于干净计时），完成后保存 `control-plan.md`。
3. **S-lite 臂**随后单独运行：6 个角色 Round 1 → Lead bundle → 同一 6 个角色 Round 2 → fresh neutral compiler。任何角色失败/超时即记 R 失败；不无限重试。
4. Lead 写方案匿名副本并派 fresh judge；judge 结果与方案一起保留。
5. 独立 S3* 复核文本产物、盲评映射、时间/usage 口径和本预注册的边界；未复核前只写“待独立复核”。

## 5. 反例/边界

- 同模型 6 角色可能只是同质措辞，Q 提升可能是噪声或更长文本；judge 盲评与等字数约束只降低不能消除。
- 单次 D2 任务不能推广到 D3、其他模型或人类组织；失败不定罪原版 Syntegrity，成功不证明原版民主合法性。
- 本试验的 S-lite 是 6 人/3 议题改编，不是原 30 人/12 议题/3–5 天。历史约束见 `r2/HISTORY-VERIFY.md`。
