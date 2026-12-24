# H13 预注册 — G2 在开源安全评测基准：机构所有者是否更能维持维护？

冻结：2026-12-23，H12 之后。H9–H12 的结论不变。H13 换样本与结局：不再数机构改名，而看 **AI 安全/评测基准的代码仓库是否在 2026 年仍有提交**。

## 问题与假设

G2 的原意是“谁有资源与权限继续维护”。在公开代码仓库层面，G2 可用仓库所有者类型作有限代理：机构账号（GitHub `Organization`） vs 个人账号（`User`）。H13 检验有机构归属的 AI 安全/安全评测仓库是否比个人所有的更常在 2026 年仍被推送（维持）。这是资源/维护关联，不是控制权因果。

## 样本与数据源

- 抽样框：`sander-ali/Awesome-LLM-Security-Benchmarks` 的官方 JSON 目录（`data/benchmarks.json`，generated 2026-10-29；2026-12-23 取，本地存档 `h9/raw/awesome-benchmarks.json`）。
- 纳入：目录中 **发布年 2023–2025**、官方 website/code 链接是 `github.com/...` 的基准；取目录所列 GitHub repo。
- 排除：HarmBench（id 1）。原因透明披露：在接通 GitHub API 的技术测试中已见到它的 owner=Organization、pushed_at=2024、stars=1158；为避免用已知结局影响，不纳入确认样本，也不用于估计。
- 共 17 个预期 ID：6 TrojLLM、7 BackdoorLLM、8 BadEdit、9 PoisonedRAG、10 AgentPoison、11 BadChain、17 InjecAgent、18 BIPIA、20 Open-Prompt-Injection、32 Fine-tuning Aligned LMs Compromises Safety、33 Shadow Alignment、34 Agent Security Bench、35 ToolEmu、37 R-Judge、38 XSTest、40 MM-SafetyBench、41 FigStep。若某 URL 非仓库根路径，取最上游 repo；抓取失败→X，不补样。

## 变量

**暴露 G2-org**：GitHub API 当前 `owner.type` == `Organization`（1） vs `User`（0）。机构账号只是持续维护资源的代理，不等同预算或控制权。是组织但空壳/个人控制仍会记 1，限制预先承认。

**主结局 M（维护）**：仓库 `pushed_at >= 2026-01-01T00:00:00Z`（2026 年有 push）=1；否则 0。`archived=true` 记 0 并在备注说明。只测是否有提交，不测提交质量/安全性。

**辅助**：stars、forks、created_at、updated_at、license、open_issues（仅描述，不作主判据）；catalog 的 venue（是否同行评审）只作参考，不做多重显著性狩猎。

## 判定（预注册固定）

- 风险差 RD = P(M=1 | Organization) − P(M=1 | User)。Fisher 双侧精确 p。
- **SUPPORTED**：RD ≥ 0.30 且 Fisher 双侧 p<.05。**REFUTED**：RD ≤0。其余（正但不够大/不显著）→ **INCONCLUSIVE**。
- 样本 17；功效低，不能把 INCONCLUSIVE 当“组织无用”。不做因果表述。报告完整 2×2 表与每仓一行，不删异常。

## 时间与停止

最多 20 次 GitHub REST API 仓库元数据查询（17 个，允许重试）；不加仓、不改年窗、不把 HarmBench 重纳入、不在看到结局后换 stars 作主结局。抓取后全部记录 `pushed_at/owner.type/archived` 原文。若 API 限额使样本 <12，则本轮改报可行性不足（INCONCLUSIVE），不等待到任意未来。

## 限制预先声明

- 目录是方便合集、非安全基准全本；只包含有 GitHub 的条目，排除网站/HF-only/2018–22 旧基准。外推限于该目录的近三年 GitHub 子集。
- 机构账号≠有预算/有控制权，个人账号也可能有大厂资源；pushed_at 不测维护质量、只测最后一次 push；2026 前停更不一定废弃（很多基准是冻结的静态数据集）。
- GitHub API 的 pushed_at 可能包含任意分支/元数据变化；所以主结局是“有活动”，不是“有用”。17 个小样本的二项检验功效低；不做 stars 多结局显著性。
- 这是 G2 的边证，不验证 G2→项目终止，不修正 H9–H12 的机构结论。
