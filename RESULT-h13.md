# H13 结果：机构账号所有并不更能维持开源安全评测

日期：2026-12-23。预注册：`H13-PREREG.md`；逐仓原始数据：`h13-github.json`；完整分析：`H13-ANALYSIS.md`。

**判定：REFUTED**。17 个 2023–2025 年 GitHub-linked AI 安全/评测基准（排除已见元数据的 HarmBench）：机构账号（GitHub Organization）所有仓库 2026 年有 push 为 **2/6**；个人账号（User）为 **4/11**。风险差 −0.0303，Fisher 双侧 p=1.00。Microsoft 的 BIPIA 已 archived（最后 push 2024），TrojLLM、InjecAgent 等机构 repo 也停在 2024；个人 repo BackdoorLLM、PoisonedRAG、Open-Prompt-Injection、R-Judge 在 2026 仍有 push。

限制：n=17、便利样本；owner.type 仅是资源粗代理；pushed_at 只测有活动，不测质量；静态基准可不更新。不证明 G2 无用，也不外推机构控制；它只否证“机构账号→更常维护”这一公开可测弱假设。
