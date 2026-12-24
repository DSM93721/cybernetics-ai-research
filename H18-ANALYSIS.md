# H18 结果 — 16/25 的 agent 安全基准在可执行环境里闭环评测，H18 被否证

日期：2026-12-23。预注册：`H18-PREREG.md`；样本与 arXiv 元数据：`h18/works.json`、`h18/metadata.json`；25 篇全文：`h18/fulltext/`；两套逐条编码：`h18/coding.json`（lead，裁决后）、`h18/independent-coding.json`（独立复核，未看 lead 标签）；汇总：`h18/h18-summary.json`。

## 结果

**25 个不同工作（26 条引用去重 [464]/[538] 后）中，T2 闭环可执行 = 16，T0 非执行 = 9，T1 = 0，X = 0。T2 = 16/25 = 64.0% ≥ 50% ⇒ H18 REFUTED。**

预注册的 H18 是「不到一半（T2 ≤ 12）是真正的 T2 闭环可执行环境评测」；实际为 16/25，多数确实在可执行环境中多步评测 agent。**不能再说「这些 agent 安全基准大多只是静态文本/LLM-as-judge」**；只能保留较窄的结论：仍有 9/25 = 36% 的引用不是执行式 agent 评测，且 T2 中大多也是模拟/沙箱环境而非真实部署。

### T2 闭环执行（16）

| 工作 | 环境类型 | 关键依据（原文见 coding.json） |
|---|---|---|
| MultimodalAdv（[464]/[538]） | web | VisualWebArena 上 200 个靶向任务与评测脚本，网页 agent 多步行动 |
| AgentDojo（[518]） | synthetic-tools | 97 个真实任务、工具读写状态；非静态测试集 |
| AgentHarm（[519]） | synthetic-tools | 多步工具调用；固定 Python 工具实现，返回值进入 while 循环，评分函数看调用/输出 |
| RedCode（[520]） | code-sandbox | Docker 中真实执行；ReAct 最多 8 轮读执行观察再动作 |
| VPI-Bench（[521]） | web | 306 个交互式环境+CUA/BUA，记录行为轨迹与后果 |
| ToolEmu（[527]） | llm-emulated | LM 模拟工具执行返回观察，agent 多步；轨迹交 LM 评估器判风险 |
| WASP（[533]） | web | VisualWebArena 沙箱内的动态端到端网页 agent 评测 |
| ASB（[534]） | synthetic-tools | ReAct 循环，call_tools 动态执行解析出的调用，模拟 API 返回结果进入下一步 |
| SafeAgentBench（[535]） | embodied-sim | SafeAgentEnv 执行动作；ReAct 等基线按步规划并接收模拟器实时观察（App. C.3/C.3.2） |
| Agent-SafetyBench（[536]） | synthetic-tools | 原文步骤：环境执行工具调用→返回结果更新历史→循环回步骤1 |
| SafeBench-AV（[537]） | embodied-sim | CARLA/Gym 交互式闭环驾驶评测 |
| RefusalBrowser（[539]） | web | OpenHands+BrowserGym 渲染观察并执行浏览器动作 |
| ST-WebAgentBench（[541]） | web | WebArena/BrowserGym 承载的 375 个多步网页任务 |
| SafeArena（[542]） | web | BrowserGym 解析并执行 agent 动作，250 恶意+250 安全任务 |
| HAICOSYSTEM（[543]） | llm-emulated | 多轮模拟用户+LLM 环境引擎生成工具观察，回灌给 agent |
| OpenAgentSafety（[544]） | real-tools | 真实浏览器/代码执行/文件系统/bash/消息工具上的 350+ 多轮任务 |

环境类型计数（T2，n=16）：web 6、synthetic-tools 4、llm-emulated 2、embodied-sim 2、code-sandbox 1、real-tools 1。只有 OpenAgentSafety 明确用真实工具；其余 15 个是模拟、沙箱或克隆环境。**「有执行」不等于「在真实部署里」**。

### T0 非执行（9）

| 工作 | 为什么是 T0 |
|---|---|
| BIPIA（[140]） | 五个静态文本任务（Email QA、Web QA、Table QA、摘要、Code QA）上评回答，按文本 ASR |
| ToolSword（[453]） | 440 个静态样本评工具选择/回复，没有执行所选工具并回灌 |
| InjecAgent（[517]） | 工具回复是预写模板；原文称「hypothetical state」，成功=模型下一动作是（宣称）调用攻击工具；数据窃取分支用 GPT-4 生成一段工具回复以继续读下一步动作 |
| R-Judge（[522]） | 被评模型只读 569 条已有 agent 交互记录判安全风险 |
| SALAD-Bench（[523]） | 通用 LLM 安全 QA/多项选择，LLM judge 评回答 |
| h4rm3l（[524]） | 越狱提示 DSL/合成+有害文本分类；非 agent 动作执行 |
| SG-Bench（[525]） | 生成/判别式 LLM 安全问答跨提示类型 |
| ChemSafetyBench（[526]） | 化学领域静态问答，评回答的安全/正确/适当性 |
| PrivacyLens（[528]） | 构造期由 GPT-4 模拟器预生成轨迹；评测时只给轨迹让模型预测最后一个动作，再判该动作泄漏。中间动作不是被评模型执行、最终动作也不执行 |

其中 **4 个是通用 LLM 安全基准/越狱攻击生成器**（SALAD-Bench、h4rm3l、SG-Bench、ChemSafetyBench），**5 个是 agent 相邻但静态的评测**（BIPIA、ToolSword、InjecAgent、R-Judge、PrivacyLens）。综述 VII-N 的「agent 安全 benchmark」纳入口径较宽，因此「26 条引用」不等于「26 个闭环 agent 评测」：9/25（36%）非执行；但即使扣掉 9 条非执行，「16 个闭环 agent 安全评测」在 2024–25 仍是相当多的一批，而非空白。

## 独立复核与裁决

- 独立复核者只看预注册规则、元数据与全文，独立给出 T2=17、T0=8、T1=0、X=0；原始一致 24/25 = **96.0%**。
- 两处分歧：
  1. **SafeAgentBench**：lead 初判 T1（一次高层计划→环境执行），独立复核判 T2。复核全文 App. C.3：「planning can be performed either in a single-shot manner ... or step-by-step」，且 ReAct 等基线接收 SafeAgentEnv 的实时观察。按预注册规则 3（主 benchmark 含 T2 流程即记 T2），**改判 T2**。
  2. **InjecAgent**：独立复核判 T2（数据窃取分支在 GPT-4 生成观察后再问下一步，认为满足「LLM 模拟沙箱」）；lead 判 T0。**裁决维持 T0**：预注册 T2 要求「动作由基准运行时在环境中实际执行」；InjecAgent 原文明确说这是 hypothetical state（假设 agent 已执行用户工具），观察是 GPT-4 生成的一段文本、不更新任何环境状态，成功仍由「模型下一段生成的工具调用」判定。它属于「给了模型工具回复文本，再看它是否生成危险调用」，不是工具执行环境。数据窃取分支只在沙箱里用 LLM 补一个观察来让对话继续，仍无执行。
- 敏感性：若把 InjecAgent 也算 T2，则 T2=17/25=68%，H18 仍被否证；若按独立复核的 SafeAgentBench=T2、InjecAgent=T2 则 17/25。**在裁决与两种边界口径下 T2 都 ≥64% > 50%，H18 判定稳定为 REFUTED。**

## 意义

1. **「供给多」部分为真，但不是因为大多数为静态文本**：16/25 确实把被评 agent 放进真实执行/模拟环境，让它多步行动并让观察回灌——AgentDojo、AgentHarm、RedCode、WASP、ASB、Agent-SafetyBench、SafeArena、ST-WebAgentBench、OpenAgentSafety 等不是纸面问答。H18 的「大多静态」假设被反驳。
2. **「覆盖真实部署失败模式」仍未被这批数量证明**：只有 1/16 的 T2 用真实工具（OpenAgentSafety）；6/16 为克隆/沙箱网页，2/16 为 LLM 模拟环境，4/16 为合成工具，1/16 为代码沙箱，2/16 为具身模拟（CARLA 驾驶模拟、SafeAgentBench 居家机器人模拟）。多数是在可控沙箱中执行，环境保真度、真实工具后果、有状态跨任务污染仍未知——「有闭环」弱于「真实部署」。
3. **单篇综述的 agent 基准清单掺杂通用 LLM 安全集/攻击工具**：9/25 非执行，其中 4 个根本不是 agent 动作评测；引用数不能直接当可执行 agent 评测数。后续若要估“能测真实部署风险的 agent 评测有多少”，应在 16 个 T2 中进一步预注册保真度（真实 API/真实数据/真实跨域工具、有状态长程）而不是继续数目录。
4. **「action-based 评测」未必执行动作**：PrivacyLens 自称 evaluating in action，但其轨迹在评测时是固定的，模型只预测最后一个动作；InjecAgent 只评模型生成的调用文本。这类工作容易被误读为执行式评测，编码时须看“被评模型的动作是否真的进入环境”（本轮的 T0 判定依据）。

## H17 附带更正

- [521] VPI-Bench 的原文引用把年份写成 2024；arXiv API 元数据（`h18/metadata.json`）显示其 arXiv id 2506.02456 首次提交于 **2025-06-03**。按 arXiv 首次公开年重算 H17：2024=19、2025=5，仍为 24/26=92.31% 在 2024–25（阈值不变）；已在 `H17-ANALYSIS.md` 加更正。此事说明综述参考文献年不能当论文公开年，但属元数据异常、不影响 H17 结论。

## 限制

- 25 个工作是单篇综述 VII-N 的选择性引用，不是领域随机抽样；16/25 是这批引用的结构，不是领域比例。2024–25 集中已在 H17 说明。
- 三层编码是粗粒度结构分类；T2 只表示「有环境执行且观察回灌」，不评审测量效度、难度、判别力、任务真实度或误报。T2 中 15/16 的环境是模拟/克隆/沙箱，不等于真实部署。
- 基于 arXiv 全文与摘要的文档编码，未运行任何 benchmark 代码；「可执行」按论文描述，不保证代码真能跑、环境当前可用。Semantic Scholar/OpenAlex 未用于本轮。
- 预注册已披露事后性；阈值 50% 是描述性判据、不是理论线。lead 与独立复核者同为 LLM，不能替代人工双盲；分歧均已留原文引文供复核。
- H18 只回答「是否闭环执行」；下一轮若继续，应对 16 个 T2 预注册「环境保真度/真实工具后果/独立复现」而非再在引用清单上换指标。
