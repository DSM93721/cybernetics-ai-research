# H9 结果 — G2 控制权变更×项目结局的 10 案预注册审计

日期：2026-12-23。预注册：`H9-PREREG.md`；证据：`H9-EVIDENCE.md`；独立复核：`h9/independent-audit.md`。**预注册主判定：H9 REFUTED**（按阈值“风险差≤0”；指本样本没有正向关联，不是普适因果否定）。

## 结果一句话

发生 G2a 控制者变更的 5 个单位中，2 个出现 reorient/terminate；无 G2a 的 5 个单位中，也是 2 个。**风险差 = 0，Fisher 双侧 p = 1.00**。按预注册阈值判 REFUTED；但独立复核采用更严格的 G2a 口径后，方向变为正且很不显著（1/1 vs 3/9），故本研究的可靠结论是**没有足够证据支持“控制权变更预测再定位/终止”**，而非证明不存在效应。

## 逐案主编码

G1 仅作描述记录；G2a 主口径为**有官方证据的该单位主管/所有者更替**（H9 明列主管部长）；G2b 是官方任务词增删；G2c=1 仅指正式资源方向/数字，X=取不到可比信息，不能当 0；G2d 是**分析单位**的结局，不是母机构。

| ID | 单位 | G1 | G2a（主管/所有者变更） | G2b 增/删 | G2c | G2d | 证据 |
|---|---|---|---|---|---|---|---|
| EU-AIO | European AI Office | A | **1**：2024 启动由 Vestager/Breton 主管；2025 起 EVP Virkkunen 主管，主任为 Sioli | 无边界变化 | X：2024 拟聘 >140；2026 页面实列 >125 | **continue** | F |
| CA-AISI | Canadian AI Safety Institute | B | **1**：Champagne（2024）→ AI 部长 Solomon（2025） | 无 | 0：仍记 initial C$50m/5y；无新数字 | **continue** | F |
| JP-AISI | Japan AI Safety Institute | B | **0**：主任仍 Murakami；多省厅+Director 的公开治理未变 | 无 | X：无专项预算序列 | **continue** | F |
| KR-AISI | Korea AI Safety Institute | B | **1**：MSIT 部长 Yoo Sang-im（2024）→ Bae Kyung-hoon（2025）；主任 Kim 任期未变 | 无 | X | **continue** | F |
| US-AISIC | NIST AI Safety Institute Consortium | A | **1**：Commerce Secretary Raimondo→Lutnick；NIST 明记 Lutnick 重设 AISI 为 CAISI（对联盟/母体治理面计 1，有争议见敏感性） | 增：innovation, adoption, investment | X | **reorient** | F |
| METR | METR | A | **0**：2023-12 分拆时已独立，Beth Barnes 仍任 CEO | 无 | X | **continue** | F |
| APOLLO | Apollo Research | B | **1**：2026-01-20 fiscal sponsor→独立 PBC；新董事会席位/外部投资人；CEO 未变 | 增：AGI safety products / 产品臂 | 1：Seed round；金额未披露 | **reorient** | F |
| INT-REPORT | International AI Safety Report | A | **0**：Chair Bengio 连任到 2026，治理未换手 | 删：bias, environment, privacy, copyright；缩到 emerging frontier risks | X | **reorient** | F |
| OAI-READY | OpenAI AGI Readiness team | B | **0**：负责人离任、团队撤并；无新控制者上任 | X | X | **terminate（团队层面）** | U |
| OAI-PREP | OpenAI Preparedness team | B | **0**：团队仍在 Safety Systems；无外部主管更替 | 删：persuasion 移出框架；增：research categories | X | **continue** | F（团队页；另有 U 报道争议） |

> 编码修订留痕：lead 初稿把 APOLLO 记 continue；独立复核者指出预注册明确把“组织归属实质改变”列为 reorient，从 fiscal sponsor 分拆为独立 PBC 符合该条件。Lead 采纳改为 **reorient**，并保留 G2a=1。这是组间同向的真实案例，不能把“研究使命没变”误当“未再定位”。独立复核还倾向更严格地不计常规政治主管轮换；lead 依据预注册明列“主管部长”而保留宽口径，并把严格口径列为敏感性。

## 预注册主分析

G2a=1：EU、CA、KR、US-AISIC、APOLLO。其中 US-AISIC=reorient、APOLLO=reorient，其余三个 continue。→ **2/5 = 0.40**。  
G2a=0：JP、METR、INT-REPORT、OAI-READY、OAI-PREP。其中 INT-REPORT=reorient、OAI-READY=terminate（U），其余三个 continue。→ **2/5 = 0.40**。

| 暴露 | G2d continue | G2d reorient/terminate | 事件率 |
|---|---:|---:|---:|
| G2a=1 | 3 | 2 | 0.40 |
| G2a=0 | 3 | 2 | 0.40 |

- 风险差（算式经 `math:eval`）：`2/5 − 2/5 = 0`。
- Fisher 双侧精确（固定 10 行、4 事件、5 暴露；组合计数经 `math:eval`）：2×2 表在各边际下的概率分别为 `6/252, 60/252, 120/252, 60/252, 6/252`；观测表概率 `120/252`，所有表的概率都不超过观测表，双侧和 `(6+60+120+60+6)/252 = 1.00`。
- 按预注册“风险差 ≤0 ⇒ REFUTED”：**REFUTED（无正向关联）**。不能写成“控制权变更导致 continue”，也不能把不显著当成等价性证明。

## 敏感性（含预注册后独立复核口径）

| 分析 | G2a=1 事件/总数 | G2a=0 事件/总数 | 风险差 | Fisher 双侧 p | 判定 |
|---|---:|---:|---:|---:|---|
| **主分析（宽 G2a）** | 2/5 | 2/5 | 0 | 1.00 | REFUTED |
| 每个母机构只留 OAI-PREP，移去 OAI-READY | 2/5 | 1/4 | 0.15 | 1.00 | INCONCLUSIVE |
| **严格 G2a：只看单位的首要负责人/法定控制者实际换手；仅 APOLLO 暴露** | 1/1 | 3/9 | 0.667 | 0.40 | INCONCLUSIVE |
| OAI-PREP 按二手“职责分散”改记 reorient | 2/5 | 3/5 | −0.20 | 1.00 | REFUTED |

- 严格 G2a 是独立复核者偏好的口径：它不计 EU/CA/KR 的部长轮换，也不由母机构 USAISI 的 CAISI 改设推得 US-AISIC 暴露；只有 APOLLO 的 ownership/control 分拆是明显换手。该口径下唯一暴露案例发生 reorient，但暴露组只有 **n=1**、Fisher p=0.40，不能当支持；按预注册为 INCONCLUSIVE。
- 去重分析也变为正但不显著（+0.15），说明“同母机构的 OAI-READY 终止”对分母有影响；n=10、1 个 U 级终止案例不足以定向。
- 预注册要求的两 OpenAI 团队同母去重只保留 OAI-PREP、移去 OAI-READY，结果如上。

## G2b 探索性旁证（非主暴露）

G2b 有任务词增删的 4 案：US-AISIC（reorient）、APOLLO（reorient）、INT-REPORT（reorient）、OAI-PREP（continue）→ **3/4**。无边界的 6 案：EU/CA/JP/KR/METR 均 continue、OAI-READY terminate → **1/6**。风险差 `3/4 − 1/6 = 0.583`；Fisher 双侧 p=`(15+24+1)/210 = 0.190`。但**不能把这个当独立因果发现**：reorient 定义本就包含任务边界改变，G2b 与 G2d 由同一批文本编码。最多提示下一步应把「官方明确删/加任务词」当机制变量、用独立的产出量测（预算/产出/人员）测 G2d。

G2c 只有 APOLLO 有明确正向资源（undisclosed seed round），其余多为 X 或未变；信息不足，不做效应推断。G1：A=EU/US-AISIC/METR/INT-REPORT，B=6；没有预注册 G1 效应检验。

## 双编码与裁议

- 独立复核见 `h9/independent-audit.md`：其 G2a 除 APOLLO 外全 0（宽口径可 1 的 EU/CA/KR/US 已注明）；G2d 与最终主表一致（APOLLO=reorient、INT=reorient、OAI-READY=terminate U、OAI-PREP=continue）。
- Lead 采纳其 APOLLO 结局，保留预注册宽 G2a 主表并公开严格口径反例。二者分歧不是“数据证据不同”，而是把“主管部长轮换”算不算控制权变更的测量选择；结论依赖这个选择本身，正是 G2 目前最大的测量问题。

## 限制

1. **口径歧义比样本量更关键**：宽口径下常规主管轮换是普遍事件，把 G2a 变成低特异度变量，主估计 0；严格口径只认单位自身控制权/法定负责人换手，估计方向变正但仅 1 个暴露、p=0.40。今后必须预先写清“谁有权决定停止/继续”的具体角色（首长、董事会、所有权人、预算签字人），不能只看 parent/部长姓名。
2. **n=10 目的性样本、无功效**：不能外推总体；p=1 不能证明无效。无随机化/匹配/外部冲击控制。所有结果只是截至日的描述。
3. **结局有判断成分**：Apollo 的 PBC 被记 reorient（组织归属改变），INT 缩题被记 reorient；两者都不是 terminate。若把 Apollo 改回 continue（只看研究使命未变），主表会变回暴露 1/5 vs 对照 2/5、−0.20；所以“组织归属”阈值必须在下一轮预先操作化。此处采用独立复核的 reorient 并保留原初稿分歧。
4. **U 与争议**：OAI-READY terminate 依据负责人公开说明+CNBC 等二手，不是 OpenAI 正式声明（U）；OAI-PREP 的 2026 拆组报道被公司否认，主用 live 官方团队页，记为 continue + disputed。若把 OAI-PREP 改 reorient，见敏感性。
5. **缺失/时点**：EU 的 staff 数字来自 2024 拟聘与 2026 页面实际列出，口径不同；没有拿无法全文取得的 EP 2026 答复 PDF 支撑主判断。无 G2c 可比时间序列，不能把 X 当 0。公开页面更新晚于事件或已改版，存证仅为抓取日事实。
6. **因果**：例如 US-AISIC 改名扩权与总统政府更替同期，不能区分“谁换人”vs预算/政治周期；APOLLO 的 PBC 是其自主选择，不是外部罢免。这里只检验样本内预测关联，不作因果推断。
7. **停止规则已执行**：没有为凑显著补案例；若继续，应另立 H10、先用真正有权力的控制者换手+独立量测的续存产出，而非在原 10 案上改码。
