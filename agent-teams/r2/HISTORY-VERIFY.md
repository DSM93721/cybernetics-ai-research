# HISTORY-VERIFY — 对 HISTORY-SCAN 关键史实的独立复核

日期 2026-12-24 · 复核者 history-verifier（fresh 独立 S3*，task-10）· 只写本文件，未改 HISTORY-SCAN 或其它文件，未开子代理。
**总判定：VERIFIED-WITH-CAVEATS。** 关键史实方向正确；推荐 S-lite 的“最小可测性”成立，但“代表性/外部效度”只支持“设计启发式实验”，不支持“验证 Syntegrity 或非层级治理”的推断。

## 1. 复核方式与限度（先声明）

- **直接重开 HTTP 200 的页面（2 个）**：[bpb, "Die Kybernetische Revolution und das Projekt Cybersyn"](https://www.bpb.de/shop/zeitschriften/apuz/chile-2023/539264/die-kybernetische-revolution-und-das-projekt-cybersyn/)（权威科普/学术综述）；[NBER WP 35002 摘要页](https://www.nber.org/papers/w35002)（Edwards 2026，作者工作论文，非同行评审期刊）。
- **原文 PDF 抓取受限，改以搜索引擎索引到的原文 PDF 片段核对（4 份）**：Ahmad 1999 LJMU 博士论文、HU Berlin 博士论文、Frictions（OAPEN 2023）、Medina 2006（docshare 转录）。本机直连 PDF 超时/0 字节，DeepSeek fetch 对 PDF 返回 404/504；以下对这几份的引用标注“原文片段”，不等同于逐页精读。bpb 全文抓取也在中段被截断。
- 因此本复核属“多源对账”，不是对每篇论文的方法学审稿；未覆盖 Ahmad 全文、未逐一核 HISTORY-SCAN 的每个脚注。

## 2. 逐条核对

| # | HISTORY-SCAN 主张 | 判定 | 独立证据（原文摘录） |
|---|---|---|---|
| 1 | 1971 智利全国约 57 台计算机，多数被大学/行政机关占用（L21） | **已证实（原文片段）** | [Frictions PDF](https://library.oapen.org/bitstream/handle/20.500.12657/88720/978-3-95796-217-1-_Frictions.pdf?sequence=1) 索引片段：“By 1971, Chile had only 57 computers; most of them being mainframes heavily used by either universities or administrative institutions (Álvarez and Gutiérrez 2012b, 28; Medina 2011, 60)”。 |
| 2 | 目标接入 100+ 企业（L21） | **已证实，但须注明是 1973-05 的“计划”上限，不是已接入数** | [Medina 2006 转录](https://docshare.tips/designing-freedom-regulating-a-nation-socialist-cybernetics-in-allende39s-chile_5776bd16b6d87ff29f8b49cf.html)：“planned to have thirty enterprises on line by August 1972, a figure that would rise to include 26.7 per cent of all nationalised industries by May 1973 (more than 100 industries)”。HISTORY-SCAN 用“目标”一词可接受，但读者不能把它读成已联网规模。 |
| 3 | 算力、通信与数据流程：翻新旧电传机、统计滤波，有效算力有限（L21） | **已证实** | [bpb](https://www.bpb.de/shop/zeitschriften/apuz/chile-2023/539264/die-kybernetische-revolution-und-das-projekt-cybersyn/)：ECOM 当时共 4 台大型机、只给 Beer 一台；“Interventors”经电传把生产数据送到 ECOM，经**打孔卡**录入主机；“Ein Statistikprogramm”比较新旧数据寻找显著偏差；ENTEL 有 400 台库存未安装电传机可挪用。即：**人工转录＋批处理统计＋电传**，不是在线实时闭环。 |
| 4 | 已实现：部分 Cybernet 链路、Cyberstride 异常筛查、Opsroom 实体与展示（L22） | **已证实为“有限实现”** | bpb 同上（Cyberstride 统计程序、电传网络、控制室计划）；[HU Berlin 论文](https://edoc.hu-berlin.de/server/api/core/bitstreams/3f644d17-d2e9-4444-9cdf-769fe9f387d6/content) 索引片段（注 87，引运营负责人 Espejo）：Opsroom “was unable to receive and send data directly; it was simply not equipped with any telex connection, and all the information it operated on came from labor intensive, diagrammatic processes”。故 Opsroom 是展示/讨论空间，不是直连控制台。 |
| 5 | 未实现：全国企业完整接入、实时闭环、Opsroom 直接驱动的自动调节（L22） | **方向已证实；“自动调节”未被任何来源证明存在过，属合理否定** | 由 #2–#4 可推：计划规模未达、数据靠人工转录与批处理统计、控制室无直连。注意这是“实现程度”的推断，而非某文献明说“未实现清单”。 |
| 6 | 1972-10 全国卡车司机罢工期间，Cybernet 与应急中心被实际动员用于协调/信息分流（L22） | **已证实；但行动主体与效果须精确** | [NBER WP 35002](https://www.nber.org/papers/w35002) 摘要：Cybersyn 在 “the October 1972 national truckers' strike, which cut aggregate industrial output by roughly 9 percent” 期间被动员；PDF 索引片段（Flores）：罢工开始 24 小时内 “messages were flowing … at the rate of two thousand telexes a day”，设 “an emergency operations center … divided into eight functional commands”，并在地域上设类似中心；“some signals were algedonic, requiring instant decisions, while others could be attenuated”。**纠正**：罢工由卡车业主行会（truck owners）领导并波及专业行会，不应当作左翼工人罢工；NBER 摘要称 “a nationwide general strike led by truck owners”。 |
| 7 | 1973-09-11 政变终止项目；不能把政治中断当技术失败（L23） | **已证实** | HU Berlin 论文片段：1973 年 9 月政变 “had made both individual and collective dreams unviable”，并引 Anderton 1973-10-10 信 “There is nothing adequate to say about the Chile debacle”。历史叙述与“政治中断≠技术不可能”的判断一致。 |
| 8 | Team Syntegrity 原设计：30 人、12 议题、每队 5 人、3–5 天；Ahmad 1999 说许多组织难满足条件（L31–32） | **已证实（原文片段）；“5 人/队”为几何推论，文献未直接写成一句** | [Ahmad 1999 PDF](https://researchonline.ljmu.ac.uk/id/eprint/5054/1/310097.pdf) 摘要：“many organisations are not able to match the requirements of the protocol … The 30 edges of the model are mapped to 30 participants and the 12 vertices for 12 teams”；正文片段：“thirty participants … in an informal, intensely engaging and enjoyable three to five days”；“30 edges represent the 30 participants (infoset), each a member of two teams out of the 12 teams … Each vertex is the root of five braces”。30×2/12 = 5（`math:eval` 输出 5），故每队 5 人是 30/12/每人两队 的必然结果。 |
| 9 | Ahmad 说“许多组织无法满足 30 人与连续 3–5 天，TSI 因此发展不同版本”（L32） | **前半已证实；“TSI 因此发展不同版本”本轮未在 Ahmad 原文中证实** | Ahmad 摘要支持“match the requirements”；“three to five days”见正文。TSI 自述短版本确有其事，但属另一来源：[TSI Shortforms](https://metaphorum.org/wp-content/uploads/2023/05/TSI-Coherent-Architecture.pdf)：“very difficult for groups of thirty people to free up five full days … ways of shortening the duration and decreasing the number of people”。HISTORY-SCAN 把“TSI 发展版本”归给 Ahmad，属**二手归因未核**，应改为“Ahmad 指出适配困难；TSI 文献另证短版本”。同理，标准形 30/12/3–5 天不是唯一形制：其他文献记 “versions can be run for from twelve to forty-two participants and from two to five days”。 |
| 10 | 已实现：小范围/研讨式 syntegration；未实现：成为日常治理结构（L33） | **部分证实；“未成为主流/缺少优越性实证”本轮未核** | 存在多次实际应用可证；[unsg 论文](https://alexandria.unisg.ch/bitstreams/7246e505-97fd-40dd-a5f6-10f9da649d3a/download) 记 2000 年代“30 cyberneticians”实际举行会议（含在线议程阶段）。但“绝大多数组织未采用”“缺少优于层级制的可靠实证”是文献综述性否定，本轮未检索到系统评价，**应标注为未独立验证的解释性判断**，不能当作已证实事实。 |
| 11 | Cyberfolk 仅有方案/局部试验，无全国部署（L44–45） | **已证实；“只在 Tome/Mejillones 小实验”为二手** | HU Berlin 论文片段：1973-06 Beer 带上一台由 Simon Beer 在英国制造的 prototype（概念 1972-03 提出），做了一次 “preliminary experiment”，约 “15 participants” 向一位讲者提供 algedonic feedback。这直接支持“只有原型/初步试验、未全国部署”。[卢布尔雅那论文](https://repozitorij.uni-lj.si/Dokument.php?id=189383&lang=slv) 亦记 Cyberfolk “剩下理论，仅有在 Tomé 与 Mejillones 的小实验例外”（二手）。 |
| 12 | Cyberfolk 随 1973 政变失去落地机会；即使无政变也有基础设施/成本/效度障碍（L44–45） | **合理但属反事实判断，未独立验证** | 原型、初步试验在被政变终止的项目框架内，方向合理；但“若无政变会怎样”无法由现有史料判定。应保留为作者判断，不作史实。 |

## 3. 过度外推与应修改之处（按严重度）

1. **“已实现 Opsroom”易被读成“控制室实时管经济”**（L22）。证据只支持：控制室存在、有展示，但无直连电传，数据经绘板/人工流程。见 #4、#5。建议加一句：Opsroom 的决策功能主要是**会议/情景展示**，不是自动控制回路。
2. **“目标 100+ 企业”**（L21）来自 Medina 的 “planned … by May 1973”。它是**计划**，不是运行规模；并且到 1972-08 的计划值仅 30 家。见 #2。
3. **“1972-10 罢工证明 Cybernet 有效”**：NBER 摘要本身是**有保留的肯定**——“priority sectors outperform … 17 index points … p = 0.100”“Mitigation was selective … Cybersyn was more effective at protecting the sectors it was easiest to protect … a partial vindication and a realistic assessment of its limits”，且食品饮料部门无显著保护。故只能说“被真实动员、形成信息分流机制”，不能说“实时控制成功”。另外行动方为卡车业主行会（#6）。
4. **把 Ahmad 的适配困难判读成“TSI 随之推出多版本”**（L32）属归因外推；多版本有 TSI 自己的文献支撑，但不应挂在 Ahmad 名下。另“每队 5 人”是 icosahedron 的数学推论，Ahmad 片段未逐字写，建议加“（由 30 边×2 端点/12 顶点推得）”。
5. **“未成为常规治理/缺少优于层级制的可靠实证”**（L33）无法从 3 个来源证实为普遍事实；宜写成“本轮未检索到系统性比较证据”，而不是判定其无效。
6. **Cyberfolk 的“随政变失去机会”**是反事实；可写“项目在 1973 政变后终止，只留下原型与一次 15 人初步试验”，不要写“若无政变就能如何”。

## 4. 对“推荐 Team Syntegrity 最小 S-lite 试点”的 verdict

**VERIFIED-WITH-CAVEATS**（只针对“值得做、可测的下一步”，而非“它会有组织效能”）。

**可测性：成立（较高）。**
- 12 agents、6 topics、每 topic 4 人、每人 2 topic + 1 次跨队批评、2 轮陈述—批评—修订、1 个无裁决权汇编者：成员/议题/批评/轮转都是可编程的角色与消息图；每臂同题、同模型、同 token/墙钟帽、独立 seed 可执行。
- 结果量可操作化：预注册 D2 任务的 10 条显性约束 + 隐藏边界条件可自动判定；盲评 rubric（0–1）、不同有效提案数、full-tree tokens、墙钟、Lead 消息/裁决数、协议偏离率均可记录。这是它比 Cybersyn 全形或 Cyberfolk 福利论更可落地之处。
- 但 **3 seeds/臂的统计功效很低**，判定阈值 δ=+0.10、隐藏约束通过率等必须在跑前写死；建议把种子从 3 提高到可承受的最大值，或至少把 3 seeds 定位为定性可行性筛查而非效应估计。裁判盲评需预注册 rubric、保留原始输出、报告评分者一致性；否则“Q 提升”可被评分噪音或冗长偏好污染。

**外部效度：成立但很窄（主要风险）。**
- **构念效度**：S-lite（12/6/4）不是 Beer 的 30/12/5 原形，也非 TSI 的短版；它只保留“多议题、每人两归属、轮转、批评”等结构元素。失败不能证伪完整 Syntegrity（HISTORY-SCAN 自己也承认），成功也不能证明“非层级治理有效”。
- **主体效度**：同模型多角色共享先验，角色轮转可能只改措辞；同一批 agent 若在两个臂重复使用会有泄漏/顺序效应（HISTORY-SCAN 写“同 12 人同模型同预算”，建议改为每臂独立的 12 个相同配置实例）。
- **任务与生态效度**：D2 合成设计题、隐藏约束、盲评只能测“给定协议下的 idea coverage/质量/效率”；无法检验人类在场、承诺、信任、合法性，也无法检验 3–5 天群体动力。任何“民主管理模型”“参与感”的结论都超出数据。
- **推断边界**：应在报告中写明 “in this configuration, on this task class, under this model and budget”（HISTORY-SCAN 的 H1 已如此限定，但结论段要重复此限定）；不写“Syntegrity 有效/无效”，只写“S-lite 轮转结构在该配置下是否提升盲评质量”。

**结论**：可以按最小 S-lite 试点推进，推荐度维持；但须把“历史已证实”降级为“历史启发”，把声称能回答的问题收窄为“给定 12-agent 配置下的结构化轮转是否有可测收益”，并在预注册中写清同质化风险、种子数与裁判一致性。完整原形（30/12/5、3–5 天）不是当前预算能验证的对象；不要用 S-lite 的成败替代对它的评价。

## 5. 本次复核的快速来源清单

- [bpb: Die Kybernetische Revolution und das Projekt Cybersyn](https://www.bpb.de/shop/zeitschriften/apuz/chile-2023/539264/die-kybernetische-revolution-und-das-projekt-cybersyn/)（直接抓取，200；截断）
- [NBER WP 35002: Edwards (2026), Networked Information and Industrial Output](https://www.nber.org/papers/w35002)（摘要页直接抓取，200；PDF 片段来自索引）
- [Ahmad (1999), A Pluralist Perspective of Team Syntegrity, LJMU PhD](https://researchonline.ljmu.ac.uk/id/eprint/5054/1/310097.pdf)（索引原文片段）
- [HU Berlin dissertation（Cyberstride/Opsroom/Cyberfolk）](https://edoc.hu-berlin.de/server/api/core/bitstreams/3f644d17-d2e9-4444-9cdf-769fe9f387d6/content)（索引原文片段）
- [Gómez-Venegas (ed.), Frictions, meson press 2023](https://library.oapen.org/bitstream/handle/20.500.12657/88720/978-3-95796-217-1-_Frictions.pdf?sequence=1)（索引原文片段，57 台计算机）
- [Medina (2006), Designing Freedom, Regulating a Nation](https://docshare.tips/designing-freedom-regulating-a-nation-socialist-cybernetics-in-allende39s-chile_5776bd16b6d87ff29f8b49cf.html)（转录页，计划 30→100+ 企业）
- [TSI Coherent Architecture / TS Shortforms](https://metaphorum.org/wp-content/uploads/2023/05/TSI-Coherent-Architecture.pdf)（短版本）
- [A. Leonard, Team Syntegrity Background](http://library.uniteddiversity.coop/Effective_Organising/Team_Syntegrity/Team%20Syntegrity%20Background.pdf)
- [ISSS: Walking the Line（VSM and Team Syntegrity）](https://journals.isss.org/index.php/proceedings50th/article/download/307/182?inline=1)（12–42 人、2–5 天变体）
- [unsg paper: First Electronic Syntegration](https://alexandria.unisg.ch/bitstreams/7246e505-97fd-40dd-a5f6-10f9da649d3a/download)（实际应用记录）
- [卢布尔雅那论文（Cyberfolk/Tomé/Mejillones）](https://repozitorij.uni-lj.si/Dokument.php?id=189383&lang=slv)（二手）

**未独立复核（明确标记）**：Ahmad 全文中的“TSI 多版本”表述、Team Syntegrity 未成为主流/缺少优越性证据、Cyberfolk 的“若无政变”、HISTORY-SCAN L38 的“同质预测残差相关 0.910”（来自 THEORY，不在本任务核对范围）、以及 J-STAGE/ZEIT 链接内容。
