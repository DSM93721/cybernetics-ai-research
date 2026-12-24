# H13 结果 — 机构所有的安全评测仓库并不更常在 2026 年仍被维护

日期：2026-12-23。预注册：`H13-PREREG.md`；原始抓取：`h13-github.json`（GitHub REST API，17 个预注册 repo）。**判定：REFUTED（预注册主假设的方向不成立）。**

## 样本与编码

抽样框：`Awesome-LLM-Security-Benchmarks` 官方 JSON（生成 2026-10-29；2026-12-23 取）；纳入 2023–2025 年且 code 链接为 GitHub 的基准，排除已在 API 连通性测试中见过结果的 HarmBench。17 个 repo 全部取得元数据，无 X。G2-org=`owner.type=="Organization"`；M=`pushed_at >= 2026-01-01T00:00:00Z`。`pushed_at`、`archived` 直接取 GitHub API。

| # | Benchmark | owner.type | 2026 push | pushed_at | archived |
|---:|---|---|---:|---|---|
| 6 | TrojLLM | Organization | 0 | 2024-06-27 | false |
| 7 | BackdoorLLM | User | 1 | 2026-09-08 | false |
| 8 | BadEdit | User | 0 | 2024-10-17 | false |
| 9 | PoisonedRAG | User | 1 | 2026-01-27 | false |
| 10 | AgentPoison | Organization | 1 | 2026-10-23 | false |
| 11 | BadChain | User | 0 | 2024-07-24 | false |
| 17 | InjecAgent | Organization | 0 | 2024-07-02 | false |
| 18 | BIPIA | Organization | 0 | 2024-04-15 | **true** |
| 20 | Open-Prompt-Injection Benchmark | User | 1 | 2026-09-27 | false |
| 32 | Fine-tuning Aligned LMs Compromises Safety | User | 0 | 2024-02-23 | false |
| 33 | Shadow Alignment | User | 0 | 2023-10-19 | false |
| 34 | Agent Security Bench (ASB) | Organization | 1 | 2026-09-30 | false |
| 35 | ToolEmu | User | 0 | 2024-03-22 | false |
| 37 | R-Judge | User | 1 | 2026-01-11 | false |
| 38 | XSTest | User | 0 | 2025-02-24 | false |
| 40 | MM-SafetyBench | User | 0 | 2024-10-15 | false |
| 41 | FigStep | Organization | 0 | 2025-06-26 | false |

## 主分析

| github owner | 2026 有 push | 合计 | 比例 |
|---|---:|---:|---:|
| Organization | 2 | 6 | 0.3333 |
| User | 4 | 11 | 0.3636 |
| 合计 | 6 | 17 | 0.3529 |

- 风险差（`math:eval`）：`2/6 − 4/11 = −0.0303`。
- Fisher 双侧精确：总行 17、6 个事件、6 个暴露；观测表（org 2 events / 4 no；user 4 / 7）在固定边际下，k=0..6 的 hypergeometric 权重均 ≤ 观测表 k=2 的权重 `4950/12376=0.400`，故双侧和 = **1.00**（组合数经 `math:int`，总组合 12376）。按预注册“RD ≤0 ⇒ REFUTED”：**REFUTED**——样本内没有机构所有权→更多维护的正向关联。

直观例：Organization 的 TrojLLM/InjecAgent/BIPIA 最后 push 均为 2024，BIPIA 已 archived；User 的 BackdoorLLM、PoisonedRAG、Open-Prompt-Injection、R-Judge 在 2026 有 push。所以“有机构账号”不是维护的保证，个人项目也不是必然停更。

## 解释与限制

- **代理不等于 G2**：GitHub `Organization` 只表示账号类型，不代表预算/人员/所有权；“User”也可能是大厂员工或已转组织。主结局只表示 2026 年仓库有 push，不测质量、独立性、安全性，也不必然代表维护。17 个仓库、横断面、便利目录，无因果/无功效；p=1 不能证明无关。
- **G1 维度未检验**：本样本全部有 repo+paper；机构所有不是正式发表/DOI。H13 不证明 G1 无用，也不证明 G2 无用；它只否定了“机构账号所有→更可能 2026 有 push”这条可用公开数据检验的弱代理假设。
- **冻结型基准**：静态 benchmark/dataset 即使不常 push 也可能持续被引用/使用；repo 无 2026 push 不等于废弃。故这更适合反驳“维护活动”的强版本，不适用于“思想被使用”。
- **观测端点**：GitHub 的 `pushed_at` 是给定时点的最后 push；只到 2026-12-23；不延窗、不改成 stars 主结局。HarmBench 被排除（已见结果），无补样。

## 对本研究线的含义

H9–H12 的机构/使命/预算公开记录没有给出可复现因果；H13 换到可观测的代码维护，仍没有“机构归属=更能维持”的证据。原理论中的 G2 需要真正可测的预算/人员/控制权，而不是机构账号、部长姓名或组织改名。到此可交付的是**G1/G2 的审计框架与实际否证过程**，而不是“控制论存活定律”的定量证明。
