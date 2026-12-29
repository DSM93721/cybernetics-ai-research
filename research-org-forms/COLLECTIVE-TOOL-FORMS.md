# 群体性 AI 的工具/插件形态：检索综述与形态判断

日期：2026-12-29。性质：方向性研究综述（非预注册实验）。证据分三层：(a) 公开协议/平台事实（2026 年末）；(b) 外部文献机制证据；(c) 本线内部实测（cybernetics-ai-research / executable-cybernetics / research-bureaucracy）。区分"文档宣称"与"我们推断"。

## 0. 一句话结论

**群体性 AI 的工具形态将从"给单智能体的函数工具"转向"组织原语（organizational primitives）"**：把组织理论里的协调机制做成可安装、可组合、可审计的运行时组件——共享黑板、承诺式交接、任务市场、异常路由、预算闸门、声誉账本、规则账本与组织沙箱。协议层（连接"怎么发消息"）已被 MCP+A2A 收敛，真正的空白在组织层（"怎么共同工作"），而这恰好是本线两仓库实测遗产最厚、外部文献最薄的地方。

本文件是 [ORG-FORMS-01 方向纲领](DIRECTION-CHARTER.md) 的底料综述：工具/插件是六性组织形态的**基板（substrate），不是目的**；工具形态的取舍以六性测量（生命/智能/多样/协同/平等/交流）为准，不以执行吞吐为准。

## 1. 检索图景：协议层已经收敛（2026 年末事实）

| 层 | 标准/项目 | 状态 | 覆盖 |
|---|---|---|---|
| 工具接入 | MCP（Anthropic 2024-11） | 2025-12-09 捐给 Agentic AI Foundation（AAIF，Anthropic+Block+OpenAI，Linux Foundation 指导基金） | 工具/数据/提示连接 |
| 对等协调 | A2A（Google 2025-04） | v1.0 于 2026-01；一周年 150+ 组织、金融/保险/供应链生产部署；2025-08-29 吸收 IBM ACP | AgentCard、JSON-RPC 2.0、Task 生命周期、推送通知 |
| 身份/可观测 | AGNTCY（Cisco 2025-03，2025-07 捐 LF） | 与 A2A/MCP 互补 | 发现、身份、消息、可观测；SDK 已带 A2A 点对点/广播/群聊（NATS/SLIM pub-sub） |
| 发现 | Agent Directory（IETF draft-jimenez-agent-directory，2026-05 更新） | 草案 | 身份/能力/端点注册、按能力发现、软状态生命周期（改编 CoRE RD RFC 9176）；"MCP/A2A 定义怎么交互，AD 定义怎么被找到" |
| 能力包 | Agent Skills（Anthropic 2025-12 发布） | 2026-10-22 捐给 AAIF；70+ 平台（ChatGPT、Cursor、Copilot、VS Code）集成 | SKILL.md + 脚本 + 参考材料的文件夹 = 可携带程序性知识 |
| 支付 | x402（Coinbase+Cloudflare） | 2026-03：Base 1.19 亿笔、Solana 3500 万笔、年化约 6 亿美元 | HTTP 402 + 稳定币结算 |
| 编辑器↔编码代理 | Agent Client Protocol（Zed，2025-08） | 独立 | 不是代理间协议 |

要点：2025 年"协议战争"已结束，实际默认栈 = MCP（接入）+ A2A（对等协调）+ AD/AGNTCY（发现/身份/可观测）+ Skills（能力包）+ x402（结算）。

协议细节（独立子代理 proto-survey 逐源核对）：A2A v1.0 = JSON-RPC 2.0/gRPC/REST+SSE 三套绑定 + AgentCard（/.well-known + 签名）+ OAuth2/OIDC/mTLS/APIKey + Task/Message/Part/Artifact + CancelTask 与终态 + 推送配置；官方定位是 "independent, potentially opaque AI agent systems" 之间的**平级**委派。微软官方多智能体指引：内部流程优先平台本地编排、A2A 用于跨平台——层级/团队语义被各家编排框架私有化（Claude Code 官方明示委派仅一层）。AGNTCY 身份最强（DID+VC+wallet、OASF 目录 DHT 寻址）；Cisco Outshift 原话：实际互通的 agent registry 数量是 "Zero"。AGENTS.md 也已于 2025-12 捐给 AAIF。**勘误**：网上流传的"Microsoft AgentOS 论文 arXiv:2507.16215"经抓取核实是纯数学论文；可核实近邻是 UFO² "The Desktop AgentOS"（arXiv:2504.14603）与高校 AgentOS 愿景论文（arXiv:2603.08938，自认 "severe context fragmentation"）。

组织层缺口（按官方口径逐条）：(1) 团队/层级/汇报线——A2A 只有平级黑盒委派，无 team/org/role/递归子组织对象；(2) 预算/配额/计费——x402 与 A2A/MCP/AGNTCY 无任何标准集成点，A2A 三套绑定均无计费对象；(3) 组织级审计/问责链——A2A 只有任务状态事件，"谁委派谁、花了多少、责任归属"无跨厂商标准；(4) 身份统一——A2A 服务身份与 AGNTCY 实体身份互不认，注册表碎片化；(5) 共享记忆/组织知识——MCP resources 是"application-controlled primitive"（官方原话），非跨代理共享态；(6) 跨协议取消/补偿——MCP 核心无对等 CancelTask，委派链上取消/重试/补偿无标准。**这六条就是群体工具的空间。**

## 2. 外部文献：哪些协调机制有证据、哪些只有比喻

### 2.1 LLM 时代有实验证据的机制

- 角色扮演 CAMEL（arXiv:2303.17760）；SOP 流水线 MetaGPT（2308.00352，ICLR'24 oral）/ChatDev（2307.07924）；编排器+专才 Magentic-One（2411.04468，任务账本双环；硬任务受益、简单任务固定开销）；AutoGen（2308.08155）；AgentVerse（2308.10848）。
- 多代理辩论 Du et al.（2305.14325，ICML'24）提升推理/事实性；但负证据扎实：从众与协作不稳定（2310.02124，ACL'24）；共识伴随事实损耗与立场同质化（2606.03032）；同模型辩论只增措辞多样性（2605.01704）。
- 分层网络 MacNet（2406.07155，ICLR'25）：朴素加代理收益递减。
- **扁平 vs 层级**（arXiv:2609.14767，2026，配对实验 43 产品×86 次）：扁平团队 Utility d=0.42 p=0.009、清晰度 d=0.34 p=0.030；层级组多 53% 模糊词；首稿无差别，差距可追溯到"经理退回修改"；**权威只在经理能验证时有用，纯反馈型权威有负面效果**。与 OrgAgent（2026，宣称公司式三层治理更好）方向冲突 → 需要判别实验（任务可验证性 × 规模 × 层级）。
- 大规模涌现 Project Sid（**arXiv:2411.00114**，Minecraft 千代理、PIANO）自发角色分化/改规则/文化传播（观察性，非对照）；ITCMA-S（ACM'25）无身份代理自发成派系层级。
- Stigmergy 复兴：信息素场协调共享工件（2601.08129）；代码注释作 stigmergic 通道（NeurIPS'26，含注入风险）。
- 失败模式总账 MAST（2503.13657）：150+ 任务、14 类失败、MAS 增益微小。综述 2501.06322。

### 2.2 经典机制：约束而非协议（权威引用，无 LLM 实证）

stigmergy（Grassé 1959）、blackboard（Hearsay-II 1980）、contract net（Smith 1980）、market-based（Clearwater 1996）、Linda tuple space（Gelernter 1985）、pub-sub、KQML/FIPA-ACL/JADE、VSM（Beer 1972-81）、requisite variety（Ashby 1956）、holacracy（Zappos 案例结果混合，Bernstein 2016）、Minsky Society of Mind（1986，无协议）。

### 2.3 KQML/FIPA 的历史教训（对今天直接有用）

KQML 初版无语义 → 各方方言不通；FIPA-ACL 本体开销过重、未与 web 对齐；Singh 1998：心智状态语义过刚性，应转向**社会承诺**。推论（我们的推断）：A2A/MCP 的轻量 JSON 路线正确——协议机器可校验，语义交给 LLM 延展，**不要重造共享本体**。

### 2.4 组织层面研究缺口（外部空白 = 我们的空间）

1. 权限/预算/审计：零受控实验（MAST 只列失败模式）。
2. 声誉/间接互惠：LLM 群体无实证（RepuNet 是模拟；"单一全局分是错误对象"）。
3. 递归团队（VSM 式套娃）与规模上限：无验证。
4. 扁平 vs 分层判据：两篇方向冲突，缺任务类型×规模矩阵。
5. 规范稳定性与治理成本：Sid/ITCMA-S 只报涌现，不测退化。

## 3. 本线实测遗产（决定"先做什么"）

- **团队成本是硬约束**：S-lite 团队 Q 与单代理同为 1.0，墙钟 2.63×、token 7.29×；workflow 协调后仍 1.166× token、2.61× 墙钟；ARC-AGI-2 团队 Q 0.9167 vs 单代理 0.25（Δ+0.667）但超预算 7.93×。→ 群体工具必须自带协调成本表，且在单代理基线失败处才启用（筛查门）。
- **交接语言**：P49 肯定式承诺首轮采纳 12/12 vs 防御式 0/12；"你是最终决定人"不补回承诺（0/6）。交接必须是发送方承诺：结论+证据位置+边界+负责人。
- **黑板**：C06B settled-only 控制回路 18/18 SUPPORTED；H77 的 live 快照 vs 最终汇总时点错位 REFUTED（保留）→ **timely 与 settled 是两个通道**，不能混。
- **异常路由**：CALG-01 algedonic 快通道 −82.47% 损失、30/30 胜；CALG-03 外样本网格：优势只在 L2/3（有延迟）×θ4/6（有信号）区，θ8 无信号、L0 全 CAPPED → 机制有条件，须按参数区启用。
- **预算控制**：运行时反馈 2/3、固定外部闸门（收尾保护）3/3、自选预留追平不超越（H2_CEILING）。
- **并发共享状态**：storageDomain 默认 single layout 并发写丢更新；per-record 才安全 → 共享账本必须分区/锁。
- **官僚仪式**（research-bureaucracy H124）：现行 SOP 相对纯精简 3.67× token、4.57× 工具，核心正确率 4/4 不变；"规则在提示词里"≠"行为发生"（信奉理论 vs 使用理论）；缺 System 2 阻尼与过程级 algedonic。→ 组织规则必须带 kill criterion 与成本账，且默认关闭/按任务定级。

## 4. 形态判断：未来群体性 AI 的工具/插件形态（核心交付）

### 四层图景

- **L0 单智能体能力层**：MCP 工具 + Agent Skills（技能包）。技能包 = 新"插件"原子：可携带、可审计、可跨平台。
- **L1 群体连接层（已收敛，采用不重造）**：A2A（AgentCard/Task/推送/广播/群聊）+ MCP + Agent Directory + AGNTCY + x402。
- **L2 组织协调层（空白，本线遗产最厚，主战场）**：见下 10 种形态。
- **L3 组织元层（治理与实验）**：规则账本、组织沙箱、基准。

### 10 种具体工具/插件形态（按可落地性排序）

1. **黑板插件（组织记忆）**：claim/notes/complete + CAS + settled-only 语义 + per-record 并发 + 事件账本回放。已有原型（dsh-superop tool-blackboard 0.6.0+）。
2. **承诺交接器（typed commitment handoff）**：把 P48/P49 的最终传话结构化为 {claim, evidence_locator, boundary, owner, cost}，接收端 ADOPT/ASK/ESCALATE 机器可判定；挂到 A2A Task 输出上。协议层可校验字段存在性，语义交给 LLM（KQML 教训）。
3. **异常路由插件（algedonic router）**：可信事件 → 分级 → 最近祖先/root → 每步 K 条 digest → 幂等 ACK；timely 通道与 settled 会计分家；按 L/K/θ 参数区启用。已有 tool-algedonic 0.7.0（Phase1B 10/10 机制 smoke）。
4. **预算闸门插件（tree budget gate）**：settled-only 树桶告警、根前快照 vs 两子最终汇总分别记账、收尾保护（剩余预算内只许 final）。已有 tool-control。
5. **任务市场插件（contract-net market）**：announce → bid → award，递归分包，每笔交易 JSONL 账本可回放；配 x402 结算。合同网是唯一带"定价+负载"的分配机制。
6. **声誉账本插件**：按互动记录（Grice 维度违规/交付/承诺兑现）计分，**不产单一全局分**，喂给市场出价与目录排序（"trust score 需要一个 consumer"）。
7. **身份与目录导出器**：让 DSH 代理以 AgentCard/Agent Directory 格式注册能力（把插件面导出为可发现能力清单）。
8. **规则账本与双环治理**：每条组织规则带来源失败事件、预期改变的决策、成本读数、kill criterion；定期审计"从未改变判断的规则/工具"。已有 docs/RULE-LEDGER.md 雏形。
9. **组织沙箱/实验台（org sandbox）**：预注册配对实验框架——固定代理/提示/工具/数据，只变一条组织链接（层级回改权、消息通道、黑板开关），判据=质量+tokens+墙钟。本线方法论已齐（P48/P49/C06B 模式）。
10. **组织基准库（org benchmark）**：MAST 式失败模式库 + 协调任务筛查（易题双满分没有区分力）；把"单代理 Q 门槛"作为团队臂准入。

### 五条设计原则（从证据提炼，供后续预注册引用）

- P1 多代理只在单代理基线失败处启用；任何团队方案先报全树 token/墙钟增量。
- P2 承诺 > 防御；权威只在"能验证"时授权（verify-then-authorize），纯反馈型退回修改有负效应。
- P3 timely（algedonic）与 settled（会计）是两个通道，各有语义与验收口径，不混用。
- P4 协议机器可校验、语义交给 LLM；共享状态按分区/锁写；不重造本体。
- P5 每个组织机制带 kill criterion 与成本账，默认关闭、按任务定级启用（官僚仪式教训）。

## 5. 优先级路线（成本/反馈速度排序）

1. **最小组织内核（S/M，复用原型）**：黑板 + 承诺交接 + 预算闸门 + 异常路由打包，一次预注册 E2E：3 子协作任务（单代理基线先失败）× 工具化交接，判据=质量+全树成本+承诺字段采纳率。
2. **判别实验（M，决定形态）**：可验证 vs 不可验证任务 × 扁平 vs 层级（经理可退回 vs 不可退回），解决 2609.14767 与 OrgAgent 的冲突；用组织沙箱框架，n 小、预注册、弃题门槛。
3. **市场臂（M）**：契约网 + x402 结算的最小实现，账本回放单测先行。
4. **声誉账本（L）**：只在市场/目录有消费端后做，先定义"互动记录" schema。
5. **递归团队/VSM 套娃（L）**：树预算归因 + parentSession 链已有，补孙级与重启失根。

## 6. 下一步与负责人

- 本笔记回写三仓（cybernetics-ai-research / executable-cybernetics / 本地 research-collective）待用户确认。
- 第一步行动：把 P48/P49 交接契约落成 A2A Task 上的 typed message schema（字段+checker+fixtures），并在 dsh-superop 加"承诺交接"行，默认关闭。
- 第二步行动：组织沙箱配对实验预注册（判别 flat/hierarchy × 可验证性）。

## 7. 边界

- 协议/生态事实来自 2026 年末公开检索（官方博客/规范/新闻），个别数字（x402 交易量、Skills 平台数）为厂商自报，未独立审计；MCP 官网两通道超时未直连，MCP 行按官方规范版本链 + 微软官方文档佐证，引用强度弱于其余各行；E2B 沙箱因无核实来源未列入。
- 文献结论按摘要/检索页判定为主，OrgAgent、ITCMA-S、2601.08129 未逐篇读全文。
- 形态判断是设计推断，不是已被验证的结论；每一条的验收都要按第 5 节预注册。
- 外部文献未覆盖：我们三仓的全部内部实测是唯一的多智能体"权限/预算/审计"受控证据，结论限定在 DSH 会话树与合成任务族。
