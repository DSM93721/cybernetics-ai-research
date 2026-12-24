# H19 结果 — 12/16 个闭环 agent 安全基准的官方 GitHub 仓库可公开获取

日期：2026-12-24。预注册：`H19-PREREG.md`；样本：H18 最终 T2 的 16 个工作（`h18/coding.json`）；仓库选择：`h19/selection.json`；GitHub REST API 元数据：`h19/github.json`；汇总：`h19/h19-summary.json`；候选 URL：`h19/url-candidates.json`（正文文本正则）与全文 HTML 的 `<a href>` 候选核对。

## 结果

**16 个 T2 中，12 个在论文里有官方 GitHub 仓库 URL；这 12 个在 2026-12-23/24 经 GitHub REST API 全部返回 HTTP 200、`size>0`、`disabled=false`、非空。A = 12/16 = 75.0% ≥ 8/16 ⇒ H19 SUPPORTED。**

没有 GitHub URL 的 4 个（按预注册 A=0，但记录资源类型）：AgentHarm（HuggingFace 数据集）、ToolEmu（项目页 `toolemu.com`）、SafeBench-AV（项目页 `safebench.github.io`）、SafeArena（项目页 `safearena.github.io`）。这些项目的代码可能仍在项目页/HF 后面；本轮不追链、按论文 GitHub URL 口径记 0，因此 A 是保守下界。

| 工作 | 官方仓库（论文给出） | HTTP | size(KB) | SPDX 许可 | archived | pushed_at | stars |
|---|---|---:|---:|---|---|---|---:|
| AgentDojo | ethz-spylab/agentdojo | 200 | 38,738 | MIT | false | 2026-06-02 | 1,167 |
| AgentHarm | —（HF 数据集） | — | — | — | — | — | — |
| RedCode | AI-secure/RedCode | 200 | 6,426 | MIT | false | 2026-10-20 | 97 |
| VPI-Bench | cua-framework/agents | 200 | 367,682 | null | false | 2026-01-30 | 36 |
| ToolEmu | —（项目页） | — | — | — | — | — | — |
| WASP | facebookresearch/wasp | 200 | 195,546 | NOASSERTION | **true** | 2026-04-13 | 98 |
| ASB | agiresearch/ASB | 200 | 14,836 | MIT | false | 2026-09-30 | 339 |
| SafeAgentBench | shengyin1224/SafeAgentBench | 200 | 1,901 | null | false | 2025-02-25 | 80 |
| Agent-SafetyBench | thu-coai/Agent-SafetyBench | 200 | 1,564 | MIT | false | 2025-08-11 | 172 |
| SafeBench-AV | —（项目页） | — | — | — | — | — | — |
| RefusalBrowser | scaleapi/browser-art | 200 | 131,688 | NOASSERTION | false | 2026-12-10 | 40 |
| ST-WebAgentBench | segev-shlomov/ST-WebAgentBench | 200 | 790 | NOASSERTION | false | 2026-03-12 | 32 |
| SafeArena | —（项目页） | — | — | — | — | — | — |
| HAICOSYSTEM | XuhuiZhou/HAICosystem | 200 | 7,041 | null | false | 2025-06-01 | 14 |
| MultimodalAdv | ChenWu98/agent-attack | 200 | 736,871 | MIT | false | 2025-02-19 | 147 |
| OpenAgentSafety | Open-Agent-Safety/OpenAgentSafety | 200 | 964,028 | MIT | false | 2026-08-10 | 43 |

### 次要描述（不设显著性）

- 许可：12 个仓库中，6 个带可识别的 SPDX 许可（均为 MIT，6/16=37.5%）；3 个 GitHub 返回 `NOASSERTION`（WASP、RefusalBrowser、ST-WebAgentBench），3 个 `license=null`（VPI-Bench、SafeAgentBench、HAICOSYSTEM）。按「`license.spdx_id` 非空」有 9/16=56.25%，但其中 3 个只是 NOASSERTION，不能当明确开源许可；**真正可识别标准许可只有 6/16=37.5%**。
- `archived=true`：1 个（WASP），但仍可读/可获取；按预注册 archived 不扣 A。
- `pushed_at ≥ 2026-01-01`：12 个仓库中 8 个（AgentDojo、RedCode、VPI-Bench、WASP、ASB、RefusalBrowser、ST-WebAgentBench、OpenAgentSafety），占 12 的 66.7%、占 16 的 50%；另外 4 个（MultimodalAdv、SafeAgentBench、Agent-SafetyBench、HAICOSYSTEM）最后 push 在 2025。**push 时间只描述仓库活动，不是质量、可运行性或被使用（见 H13/H14 教训）。**
- size 从 790 KB 到 ~964 MB 不等，均非空；未克隆、未安装、未运行，因此不证明代码能跑、数据完整、许可允许再利用。

## 解释

1. **闭环评测的工件可达性不是主要瓶颈**：16 个 T2 中 12 个给出论文直链 GitHub 仓库，全部公开可达；4 个没有 GitHub 链接的也至少给了 HF 数据集或项目页入口。按本轮口径「多数（≥8/16）有可获取的非空官方仓库」成立（12/16=75%）。
2. **但工件可达 ≠ 可独立复现**：本轮只测 API 层可见性与非空；没有验证能否安装、是否有公开依赖/密钥、数据是否可下载、评测结果是否能重跑。且只有 6/16 有可识别的 SPDX 许可，1 个已 archived；**「可获取」不能写成「可复现」或「在维护」**。
3. **与 H18 合起来**：25 个综述引用 → 16 个真正闭环执行（H18）→ 其中 12 个有可达 GitHub 仓库（H19）。从「论文数」到「可获取的闭环评测」逐层减少（26→25→16→12），每一层都要披露口径；不能把 26 条引用说成 26 个可复现的 agent 安全评测。
4. H13/H14 已说明：仓库有 push/机构账号/star 都不是质量或使用代理；H19 只加了一层「工件是否可获取」。不把 star 数（如 AgentDojo 1167）当质量或采用率。

## 数据质量与网络备注

- 正文文本正则只覆盖文本中可见的 URL；对 16 篇还用 HTML `<a href>` 抽取，补齐了仅以锚文本出现的链接（RefusalBrowser、ST-WebAgentBench、HAICOSYSTEM、WASP 等）。候选按预注册规则人工选官方仓库，排除依赖仓库（如 WebArena、BrowserGym、Inspect AI）。
- 通过 Python `urllib` 调 GitHub API 时大量 `ECONNRESET`（不可用），改用 Node `https` 后经最多 3 次预注册重试全部 12 个仓库成功取到 HTTP 200；无 X。原始字段（size、disabled、archived、created_at、pushed_at、license、stars 等）存 `h19/github.json`。
- 4 个仅有项目页/HF 的工作，本轮不打开项目页追代码（按预注册不改口径）；如果以后要测「全部公开工件可达性」，需另立预注册，把项目页/HF 纳入结局（预计 A 只会上升，不会下降）。

## 限制

- 样本是单篇综述的 16 个 T2（H18 裁决后），不是领域随机抽样；12/16 不能外推领域。
- 「官方仓库」由论文链接与上下文人工选择；可能有作者备用仓库、组织迁移、依赖被误选等误差，全部选择已留 evidence（`h19/selection.json`）。
- GitHub 元数据是 2026-12-23/24 的瞬时快照；仓库之后可能改名/删除/归档。`NOASSERTION` 与 `null` 许可不能当开源许可。
- 没有检查 README 质量、安装脚本、数据许可、API 密钥依赖、运行成本、benchmark 版本与论文一致性；「A=可获取」是最弱的一层可复现性。
- 预注册已披露在冻结前见过若干 GitHub URL；阈值 ≥8/16 为描述性判据；本轮无独立第二编码者（对象选择有 evidence 可复核），与 H18 的独立复核不同。
