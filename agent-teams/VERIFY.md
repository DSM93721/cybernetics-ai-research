# VERIFY — 独立 S3* 审计（task-7）

审计者：`vsm-s3-verifier`（fresh 子代理，未参与两份起草；仅写本文件）。
时间：2026-12-24，UTC 审计窗口约 09:48–09:54。对象：`LAB.md`、`PROTOCOL-DRAFT.md`、`THEORY.md`、`r1/team-token-vsm-pilot.json`、`session_tree_cost.mjs`；对照 `research-code-efficiency/r3/RISK-REVIEW.md`、`R3-PREREG.md`、`research-code-efficiency/LAB.md`。

## 结论（先给判定）

**VERIFIED-WITH-CAVEATS（仅限：理论表述/来源、草案结构、无降本宣称这三项）。**
**REFUTED（仅限任何“r1 已按 1.25M 预算合规完成/已达标 pilot”的解读）。**
下一轮 **pilot 条件放行**：先修 M1–M3（预算真实性/口径、可执行且可验证的收口通道、冻结预注册）；M4–M5 是发布前修正项。本 verdict 不证明协议有疗效，也不证明“硬帽”已经能执行。

- 理论主要来源经独立读取原 PDF/论文页后支持 THEORY；未发现张冠李戴。只有少量定位/标签精度问题。
- 两子代理 token 独立复算为 **2,605,050**（协议 629,860；理论 1,975,190），与 r1 JSON 完全一致。它只是 **两个子会话直系合计**，不是本轮 T_all，也不是协议全流程成本。
- r1 **不是**按草案预算冻结后执行的 pilot：LAB 写入 09:36:56Z，两子代理 09:37:11Z 创建，而 PROTOCOL 文件 09:39:00Z 才落盘。1.25M 是草案里的初始默认值；草案自己标“未验证”，所以**不构成虚报**。但若把它算作已受 1.25M 约束的 pilot，则预算未达，且必须明记并重定默认值。
- 协议结构覆盖角色/触发/复用/停止/指标/统计纪律，且明确不宣称降本；但“硬帽/预算闸”尚缺基线、采样点、执行通道与真实请求体证据，不能写成已经可执行。

## 1. 独立复算与口径

### 1.1 两个起草子代理（与 r1 JSON 对账）

只读命令：`node research-agent-cybernetics/session_tree_cost.mjs --parent session-b2fc370b-da97-4ef2-98fe-11bcc00dc2c4 --since 2026-12-24T09:35:00Z`（未写 --out）。

| 子代理 | session | label | input | output | cacheRead | totalTokens | 对草案 S1 300k |
|---|---|---|---:|---:|---:|---:|---:|
| 协议 | e8bc738b-a13e-4cbd-bd5d-7917ed81138d | 起草最小 VSM 团队协议 | 24,392 | 21,404 | 584,064 | **629,860** | 209.95% |
| 理论 | 51fcd87a-297e-4d59-866c-31a709195625 | 核查组织控制论理论源 | 50,232 | 34,526 | 1,890,432 | **1,975,190** | 658.40% |
| 合计 | | | 74,624 | 55,930 | 2,474,496 | **2,605,050** | 434.18%（占两 S1 600k） |

- 复算的两个 total 与 `r1/team-token-vsm-pilot.json:15-21,35-41` 一致；`math:eval` 复核加总 2,605,050，占 1.25M 的 **208.40%**（超出 1,355,050）。cacheRead 占两子合计 **94.99%**；两个子会话的 raw input+output 合计仅 130,554。这不改变协议采用的 totalTokens（含 cacheRead）口径，但说明超帽主要由重复上下文读取贡献；不能同时拿 raw total 当预算、又拿 uncached 数解释成达标。
- 初跑时脚本返回 3 个直系：前两个数值不变，第三个是我本次审计（当时 125,857，created 09:48:05Z）。第三个不计入“两个起草子代理”的 2,605,050。
- 每 S1 300k 是初始默认；即使按草案 ±20% 一次性调剂，单个上限也只到 360k，两任务实测仍显著超出。两 S1 合计与总额均超。

### 1.2 为何不能把 2,605,050 当 T_all 或全流程成本

- 草案 `PROTOCOL-DRAFT.md:6,70` 的 T_all 明确含 root + 全部后代；r1 JSON 只有 `directChildTotalTokens`（`:47-48`），**没有 root 或 verifier**。所以 2.605M 是已核实的部分成本，不是 T_all。
- 审计时只读解码同一 root：session-b2fc370b… 从 08:30:40Z 创建到 09:53:51Z 的**全历史累计**为 54,331,303。它包含本次课题之前/之外的工作，直接当 pilot 成本会把历史账算进来；也说明协议若按“持久 root 的 totalTokens”量预算，会一启动就“超帽”。因此必须先定窗口或新 root。
- 以 LAB 落盘 09:36:56.820Z 为**未经预注册的近似起点**，只读汇总该时刻后各 assistant usage：root 7,472,653；协议 629,860；理论 1,975,190；审计中 verifier 2,359,594；合计 **12,437,297**（09:53:51Z 快照；audit 尚未结束，故还会增加）。这是 1.25M 的 **994.98%**，已超 11,187,297。root 窗口为 300k 的 2,490.88%，verifier 为 200k 的 1,179.80%。
- 该 12.437M 是**近似窗口诊断**，不是正式 T_all：窗口起点取自文件 mtime，root 增量归因也未预注册。但它足以说明“本轮默认 1.25M 已被遵守/验证”不成立；精确最终 T_all 仍需 Lead 按冻结窗口重算。审计后数值会继续增长。

### 1.3 诚实性与应记状态

- **不虚报**：`PROTOCOL-DRAFT.md:3` 明说“未验证，不宣称降本”“初始默认值（无本地实测支撑），首轮试点后按实测重设”；r1 没有声称达标；`LAB.md:5` 是不降本的目标，`:11` 仍 PENDING。时间顺序也表明 1.25M 不可能在两次派活前作为冻结帽生效。
- **必须改记**：r1 的两步只是两份 S1 起草交付（没有 Lead 合成、S3* 原定门、修正复验、最终交付），且是在草案尚未存在时派出的；可当**预算标定/草案评审**，不得称“已按协议完成的 pilot”或“预算内 pilot”。默认 1.25M/75min、300k/200k 对这类任务**未标定且已被实测击穿**；下一轮要么按标定重设并写 Amendment，要么明确改用更小 scope/更早 PARTIAL，不能延续“硬帽已可用”的默认叙事。
- 若领导层把 75min 从 09:37 起草起算，截至审计快照未满 75min；**token 已超，时间未超**，两者不要混写。批准/验收仍未完成，也不能用时间未到掩盖预算未达。

## 2. 理论来源独立核查

| THEORY 表述 | 本次独立打开的原始证据 | 判定 |
|---|---|---|
| S1–S5 是功能（S1 运营、S2 抑振荡、S3 内部当下、S4 外部未来、S5 平衡/身份）；S3* 是审计；algedonic 是通道，不是第六系统 | Leonard 2016 原 PDF，slides 7–8 列各系统，slide 10 列 S3 audit；同页列七条通信渠道含 algedonic；slide 13 举 fire 直达顶层。`THEORY.md:10-12` 与原文一致 | **SUPPORTED**。把审计译为“间歇”是功能概括，不是原词逐字；不构成误引。 |
| VSM 声称存续的 necessary and sufficient conditions；递归为每层重复功能 | 同 PDF slide 10 原文有该两句；Beer 1984 DOI 的题名/摘要（检索索引与 Crossref）称解释 systems viable/capable of independent existence | **SUPPORTED**。Beer 1984 本条只有摘要级，THEORY 已用 ‡；其标签[原]宜改[摘]，不能称全文已读。 |
| POSIWID：“purpose ... is what it does” | Archive.org 第 224 页检索摘录出现 Hofmeyr 引 Beer 原句；本次直接抓取 Archive 页失败，只取得索引摘录 | **SUPPORTED（二手/检索摘录；全文未独立抓取）**。不构成张冠李戴；保留证据级别限制。 |
| Ashby：无重复列时，r 行 c 列表所选结果多样性 ≥ r/c；数取自表 p.206–207 / 文件标签 110–111；“only variety in R can force down the variety due to D; variety can destroy variety” | 直接读原书 PDF：p.206 定理与 only-variety 句；p.207 的 VO≥VD−VR 与 “variety can destroy variety” | **SUPPORTED**。THEORY 的“必要条件、非充分、无 token 成本项”与原文边界一致。链接标 p.110 略糊：原文页码是 206–207（文件页标签 110–111）；改定位即可。 |
| Conant–Ashby：很宽条件下，“maximally both successful and simple”的 regulator 必须与受调系统同构；良好调节器有受调系统模型 | Sussex PDF 第 1 文件页（其第 2 张 slide）原文引句，正含 “maximally both successful and simple” 与 “isomorphic”；随后给出 brain 须形成 model(s) 的 corollary | **SUPPORTED，措辞需保留条件**。THEORY 已写“最优、最简”并承认 LLM 不保证有好模型。引用“p.2”实为 PDF 第 1 页内第 2 slide，建议改。 |
| 二阶控制论：一阶研究 observed systems，二阶研究 observing systems；该区分于 1974 | Scott, CEPA PDF 第 153 页（文件标签 2）原句，明确 1974 | **SUPPORTED**。THEORY 已标为认识论/设计框架，不产降本预测。 |
| 同质多代理误差相关 0.910；审议未可检测地提高汇总准确率 | ACL Anthology 2026.realm-1.85 页面摘要：189 resolved snapshots，mean residual-error correlation 0.910；deliberation 无可检测 aggregate accuracy 提升 | **SUPPORTED**。限定为预测 poll 任务，不能外推为团队质量或成本。 |
| 辩论不稳定优于 self-consistency/多路集成 | arXiv:2311.17371 摘要原话：in current form, do not reliably outperform self-consistency and ensembling | **SUPPORTED**。 |
| MAS 收益常很小；1600+ traces/7 框架/14 failure modes/3 类 | NeurIPS 2025 页面摘要逐项吻合，含 “performance gains ... are often minimal” | **SUPPORTED**。 |
| 克隆并非零价值；More Agents 的 sampling-and-voting 可提升，含同质 LLM 采样 | arXiv:2402.05120 摘要支持 Agent Forest/规模提升；HTML 正文 Method 说单 LLM 多次 query 与 homogeneous LLMs self-ensemble | **SUPPORTED**。作为反方证据恰当。 |

- **总体没有发现错误归属或理论→成本的偷换。** THEORY 的“总判断”与 §5 边界明确说没有任何来源证明 VSM 多代理更省 token，实证只覆盖其任务。POSIWID 的一手全文本次未读到；Beer 1984 仍只是摘要级。维持原文的“未独立复核”不再准确——本次已独立复核，但属**同能力 fresh 上下文**，不是异质模型复核，仍需在最终稿准确标这种限制。
- 引用精度小修：`THEORY.md:13` 的 [原]→[摘]（Beer 1984 仅摘要）；`:18` Ashby 页定位改原文印刷页 206–207 / 文件标签 110–111；`:24` Sussex p.2 改“PDF 第 1 页内第 2 slide”或附摘句。它们不影响命题真伪。

## 3. 协议可执行性与 R3 对照

| 检查项 | 判定 | 依据 / 缺口 |
|---|---|---|
| 角色、唯一交付、禁越权、S3* 不作者自兼 | **PASS（设计层）** | `PROTOCOL-DRAFT.md:11-20` 清晰：Lead 兼 S2/S3/S5、S4 折叠为模式、S3* fresh 非 fork；§8 再禁作者自验。 |
| 开班触发、默认单代理、并发上限、记录 SPAWN | **PASS（规则可判）** | `:22-28` 有 (a)–(c)/不做清单/≤4 agents；实际 r1 用两 S1 + 一 S3*，数量未越界。 |
| 预算、提前停、降级、团队停 | **部分 PASS；硬执行未证** | `:31-44,59-67,97` 有明确表与触发。但“累计 totalTokens”缺冻结起点/采样频率/谁能中断；`PROTOCOL-DRAFT.md:41` 的 100%“硬停交 PARTIAL”没有通道。不能把它等同于已实现 hard cap。 |
| algedonic 触发、格式、ACK | **部分 PASS** | `:46-51` 有 P0/P1、格式、ACK、直达用户。此会话的委派工具只能向 lead 发消息/最终回传父代理，未暴露“S3* 直连用户”；需采用可用的 relay 或平台原语并实测，不能假定直达有效。 |
| 复用 inactive / fresh 边界 | **PASS（需去歧义）** | `:53-57` 与 `:80,84`：默认复用、S3* 初验/new batch fresh、改后同 claim 复验可复用。§1 的“fresh verifier”与§5“默认复用”应写清“初验必须 fresh”。 |
| 度量 T_all、V、C、Δ、返工、延迟 | **PASS（定义）；成本证据未齐** | `:69-74` 全树/分项/未知不记0/零解未定义/只描述是正确方向。r1 只有子合计、无 V/Δ/最终 T_all；LAB 仍 PENDING，不能称已计量 pilot。root 历史累计问题见 §1.2。 |
| 统计功效/对照纪律 | **PASS，与 R3 不冲突** | `:74,94-95` 明说无对照只报绝对量、pilot 不报 p、3 次不当 n=9、降本须重做 A/B/聚类。与 `r3/RISK-REVIEW.md:36-41,105-106` 一致；本轮没有宣称降本。 |
| R3 G1：提醒/停令须在**模型真实请求体**可见 | **缺口，必须补门** | `research-code-efficiency/LAB.md:13,23`：落盘 user/message 不等于模型收到，G1 未过，须抓请求体或等价证据。草案 §3 的百分比闸/§4 stop 没有要求此类证据；不能从 Lead 读过 LAB 就假定自己的协议也过关。 |
| R3 G3：hard stop 前保最终答复 | **缺口，必须补门** | `r3/RISK-REVIEW.md:43-48`：pre-step reject 不带 messages，可能无最终答复；`R3-PREREG.md:103-105` 要求真实请求体与拒绝后 finalization。草案只说“交 PARTIAL/最终≤5行”，未规定拒绝前如何让模型看见收口指令或提供用户可见 `budget_exhausted`。若用 DSH 原生硬拒绝实现，这是实质阻断；若仅靠 Lead 消息收口，也要证明送达且模型有步骤产出答复。 |
| R3 全树成本/缓存/无美元 | **口径对齐，执行待补** | `r3/RISK-REVIEW.md:50-57`；草案 §0/§7 已纳全树、分项、失败/返工、无美元。实测 94.99% cacheRead，进一步说明既要保留 raw total，也不得把 token 当账单；需价目才能谈金额。 |
| 防偷换：无“理论→已降本” | **PASS** | `PROTOCOL-DRAFT.md:3,8,74,95`、`THEORY.md:6,32,41,59`、`LAB.md:5` 均明确未验证/不报节省。全文 grep 未见肯定式“已验证降本”。但“硬帽/硬停”宜加“待执行验证”，否则读者可能当成已获得的能力。 |
| 验证包/独立性 | **本轮程序性偏差；结论仍由原源支撑** | `PROTOCOL-DRAFT.md:80,91-92` 要求≤15行验证包、verifier只看 pack+原源。本次委派不是封装的短包，且给了待判问题/已测数字；我重读原源、独立复算，未把提问当证据。下轮应严格执行；verdict正文明示本次是同能力独立上下文，不冒称异质。 |

## 4. 放行下一轮 pilot 的必须修正项

**M1（P0，预算真实性与口径）：** 在 LAB 与协议加 Amendment：① 记录 r1 两子=2,605,050、分别=629,860/1,975,190，均已超 300k；它们是两个 S1 草稿成本，不是全流程 T_all；② 官方表述改为“1.25M/75min 是未标定的初始草案帽，未在派活前冻结，r1 不作已合规 pilot”，如留 r1 数据仅作标定；③ 定死计量窗口：新专用 root，或冻结前 checkpoint 到冻结后终点的逐会话 usage 增量；T_all 必须同时纳 root+两 S1+verifier（含失败/返工），排除 root 08:30–09:36 历史及无关工作；也禁把历史 53–54M 全扣到本轮，更不能用直系 2.605M 代替 T_all；④ 按实测重定/否决 1.25M 和每人 200–300k 默认，或缩 scope 到预算内；不管选哪种，写清 raw total（含 cacheRead）与 budget 的关系，若谈钱另加价目，不能换口径躲超支。**验收：** LAB 有时间戳/修订记录和可复算表；不会再出现“2.605M 低于 1.25M”或“预算内”的表述。

**M2（P0，把 hard cap 变成可验证机制）：** 在任何“硬帽/硬停”表述前，协议需规定：实时预算读数与采样点（从哪个日志/事件算到谁）；60/85/100 的信号实际怎么送达；DSH `allow:false`/reject 前为模型保留最终答复（或由 runner 生成用户可见的 budget_exhausted/PARTIAL）；停止后不改文件/不再派生代理；失败/空答复计 unsolved/PARTIAL。参照 `r3/RISK-REVIEW.md:43-48` 与 `r3/R3-PREREG.md:103-105`：必须捕获模型实际请求体（或等价序列化证据）并验证非空最终答复/可见阻塞，不可只看 governor 日志或 user/message 落盘。**验收：** 至少一条边界压测实据（强制越预算仍收口、可见最终答、无空答复、无继续调用）；未测就改叫“目标阈值/软提醒”。

**M3（P0，冻结后才算 pilot）：** 派下一轮前按 `PROTOCOL-DRAFT.md:87` 在 LAB 写死：目标与可判验收、§1–§9 九项判定、两写入路径、角色/上限/窗口和起点时间戳、V 清单上限/Δ 定义、SPAWN/复用记录、各会话基线 usage 与 hash。当前 LAB 只有目标+一行 PENDING，缺完整冻结、无哈希/预算/Δ 清单；在补齐前不要把任何下一轮称为“按协议 pilot”。给 S3* 的委派另用≤15行 pack（claim/来源定位/需复算项/反例方向），不含作者结论；明确它是 fresh 同能力复核还是异质复核。

**M4（P1，algedonic 可达性）：** 在本 runtime 中 S3* 无已证“直连用户”通道；协议改成“有直达原语则直达，否则 Lead 必在给用户的最终答复中原文保留未决 P0”，并明确不能静默丢；验证至少一个 P0 单测/演练。否则 `PROTOCOL-DRAFT.md:50` 不可执行。

**M5（P2，发布前文案）：** 按 §2 修 THEORY 定位/标签；把“已验证/未独立复核”改为“本次同能力 fresh 独立复核（非异质）”；协议 r1 旁注明 2.605M child tokens vs 1.25M 未适用；明确“硬帽”尚待 M2；如谈完整 pilot 说明 r1 缺 S3* 原定门/Lead 合成/验收，不能以本轮审计替代下一轮协议执行。

## 5. 放行判定

- **理论：可保留。** 主要原文支撑与边界诚实，只有定位/证据级别小修；不据其推疗效。
- **协议：作为“未验证草案”可保留。** 结构与 R3 的统计、全树原则同向；但预算默认与本轮实测冲突，执行通道（G1/G3）未闭合，未完成 §9 第0步冻结。
- **下一步：** 完成 M1–M3 后，才可放行**新的、明确预算和收口能力的 pilot**；结果仍只报描述统计，不称降本。r1 仅作为“两点预算标定 + 理论源草案”的输入，不给合规通过。

## 6. 审计留痕

源文件 SHA-256（审计起点；SHA256 为小写 hex）：
- `LAB.md` 9f67455a959a96b78bde40bb58efa92fcd3677d0e567ba3433d8207daf7d93cf
- `PROTOCOL-DRAFT.md` 3bfaf6ef861c2bd6163cdcbcd4d042312573a27034205411eb8be7a84429f518
- `THEORY.md` 22403b516fd7f2f71ef932940d62a7ea7b9605d2e5f8643dc1adf5d0333bf61e
- `r1/team-token-vsm-pilot.json` 42f099a3ce5b07ea5af1de3f09a80113a3faad2fddf71d27ce13cea54e3cd63c
- `session_tree_cost.mjs` dae89f07a81f24138d48b48684ae05e67e95ea1eeb5b519ae6e992a2eb88fd6c
- `research-code-efficiency/r3/RISK-REVIEW.md` 3a1b38f8952da0278d56f3927c03559694a273a73f5d2329061352b8f8605f3c

原始来源访问日期均为 2026-12-24；PDF 由临时目录只读抽取，不改工作区其它文件。来源 URL 已在 THEORY 中给出；本次实际抓取了 Leonard、Sussex、Scott/CEPA、Ashby 原 PDF 与 REALM、arXiv、NeurIPS 页面。
