# H19 预注册 — 16 个闭环 agent 安全基准的官方代码工件能否公开获取？

冻结：2026-12-23，H18 后。**披露**：冻结前已知若干工作的代码链接（如 AgentDojo、ASB、VPI-Bench 等的 GitHub URL 出现在 H18 摘录中），但尚未系统抽取 16 个 T2 的仓库列表，也没有查看这些仓库的 API 元数据（可见性/许可/更新时间）。本轮是描述性工件审计，不是前瞻假设检验。

## 问题

H18 发现 25 个综述引用中有 16 个（T2）确实在可执行环境中闭环评测 agent。但「论文里说能跑」不等于「别人能拿到并复现」。H19 问：这 16 个 T2 的**官方代码工件**是否公开可获取？这是从「有没有评测」转向「评测是否可独立复现」的第一步；只测仓库工件可达性，不测代码是否能跑、结果是否可复现，也不把 star/引用当质量。

## 样本

H18 最终编码（`h18/coding.json`，裁决后）中 tier=T2 的 16 个工作，key 固定为：
AgentDojo, AgentHarm, ASB, Agent-SafetyBench, HAICOSYSTEM, MultimodalAdv, OpenAgentSafety, RedCode, RefusalBrowser, SafeAgentBench, SafeArena, SafeBench-AV, ST-WebAgentBench, ToolEmu, VPI-Bench, WASP。
全文用已下载的 `h18/fulltext/<key>.txt`，不再取新论文、不换样本。

## 抽取与对象选择规则（写死）

1. 对每篇全文正则抽取所有 `github.com/<owner>/<repo>`（去重、去尾斜杠/锚点）；存 `h19/url-candidates.json`（每篇所有候选与出现位置）。
2. 从候选中人工选**该 benchmark 自己的官方代码仓库**一个：
   - 优先出现在摘要、引言、Code Availability、Implementation/Appendix 的「code/data available at」语境，并与 benchmark 名称/项目名对应；
   - 排除第三方依赖/基线仓库（如 WebArena、BrowserGym、ToolEmu 被其他论文引用为其依赖）、组织主页、stars/榜单、无关链接；
   - 若一篇有多个官方工件（代码仓 + 项目页/数据集），以 GitHub 代码仓为主；HuggingFace 数据集/项目页只作补充记录，不算 A；
   - 若论文只给项目页/HF/数据集而无任何 GitHub 代码仓 → A=0（记录资源类型）。
3. 若首选仓库 URL 已改名/重定向，跟随到 GitHub 最终仓库仍算；若首选 404 且论文同时给了另一个明确的官方 benchmark 仓库，允许改用该论文列出的另一个仓库并记录理由；不进行论文之外的新仓库搜索。
4. 每个选中的仓库尽量只调一次 GitHub REST API `GET https://api.github.com/repos/<owner>/<repo>`；存 `h19/github.json` 原始关键字段与 HTTP 状态。若 403 限流，记录 `X`，不重试超过 3 次、不绕过。

## 主结局与判据

**A（可获取工件）**：该工作有论文给出的官方 GitHub 仓库，且在 2026-12-23 通过 GitHub REST API 可公开访问（HTTP 200）、仓库 `size > 0`（非空）、`disabled=false`。归档（archived）仍算可访问，但另记。

**H19**：16 个 T2 闭环基准中，**至少一半（≥8/16）有 A**（可获取的非空官方仓库）。

- A ≥ 8/16 ⇒ **SUPPORTED**；A ≤ 7 ⇒ **REFUTED**。
- 若某仓库因限流/网络无法判定记 X；X ≥ 4 ⇒ INCONCLUSIVE；否则同时报告下界（X 记 0）与上界（X 记 1），主判据用 X 记 0 的点估计并注明。
- 次要只描述，不设显著性：仓库是否带明确开源许可（`license.spdx_id` 非空）；`archived`；`pushed_at` 是否 ≥2026-01-01；`created_at`、`stargazers_count`；只有 HF/项目页而无 GitHub 的工作。
- 「A」只表示工件可获取，不等于代码可运行、文档足够、许可允许再利用或结果可复现。

## 预算与停止

- 16 篇已下载全文的本地正则抽取 1 次；人工选官方仓库 16 次；GitHub REST API 最多 16 次（每仓一次，允许一次重试）；不克隆/不运行仓库、不新建样本、不改阈值。
- 至多用 1 次 GitHub 搜索/网页核对确认 404 是否改名（不用于寻找论文未列的仓库）。
- 编码/判定用 `sop math:eval` 复核比例；结论落 `H19-ANALYSIS.md`、`h19/*`、`REPORT.md` §十九与 `research-cybernetics-next/LAB.md` 第 19 行。

## 限制（预先声明）

- 样本是 H18 的 16 个 T2（单篇综述的选择性引用），比例不能外推领域；「有官方仓库」也可能只是代码骨架、依赖私有 API 或数据缺失。
- GitHub API 可见性只反映当前（2026-12-23）状态；过去可达、现在删除/改名也算当前不可获取；`archived` 仓库仍可读，本研究不把它当不可获取。
- 不评估代码质量、可运行性、复现实验是否成功、维护活跃度与许可合规；`pushed_at`/stars 只作描述，不当质量或「被使用」代理。
- 可能与 H13/H14 的 17 个开源评测仓库样本重叠若干，但样本定义（H18 的 T2 vs H13 的 17 个）不同；不合并两套比例，不把 H14 的 push→被引结论套到这里。
