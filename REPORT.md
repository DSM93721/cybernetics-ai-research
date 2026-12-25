# 无记忆趋同：早期控制论与环境控制流思想在 AI 时代的异位复活

> **2026-12-25 项目级综合报告已更新：** 本文是早期历史/引文研究卷；REL（自反执行闭环）与 C01–C11 后续实验的当前综合判定、证据边界和目标 blocked 状态见 [REL-SYNTHESIS.md](research-self-governance/REL-SYNTHESIS.md)；总账见 [LAB.md](LAB.md)。


> 状态：**草稿 v2.77**（2026-12-24；v0.4 的三条反转与自检器 + §七 GRT 引用语境审计 + §八 H2/H3/H4 干预与复核 + §2.4.1 H5/H6″ 制度史修订 + H7 当代 G2 例 + G2 审计手册 v7 + §九 H9 的 10 案预注册审计 + §十 H10 构造审计 + §十一 H11 独立产出验证 + §十二 H12 外部复现可行性 + §十三 H13 开源评测仓库维护 + §十四 H14 引文使用验证 + §十五 H15 评测多样性缺口 + §十六 H16 独立综述外部效度修正 + §十七 H17 Agent 安全基准年代 + §十八 H18 闭环执行审计 + §十九 H19 官方代码工件可达性 + §二十 H20 README 安装与运行入口 + §二十一 H21 安全结局的判定基础 + §二十二 H22 judge 人工效度验证 + §二十三 H23 README 主入口文件存在性 + §二十四 H24 商业 LLM API 依赖 + §二十五 H25 良性效用指标 + §二十六 H26 审计准备漏斗 + §二十七 H27 最小 4 仓克隆与静态编译 + §二十八 H28 仓库内任务数据计数核对 + §二十九 H29 数据集结构检查 + §三十 H30 按 Behavior/Content 分层的更正复检 + §三十一 H31 干净 venv 安装与 evaluator 测试尝试 + §三十二 H32 ST-WebAgentBench 字段语义/跨文件一致性 + §三十三 H33 uv 解析器重装（成功）与 pytest 未装 + §三十四 H34 补装 pytest 后 3 失败/345 通过 + §三十五 H35 最小 test/data 修复分离三项失败并令副本全绿 + §三十六 H36 本地工件审计（已更正）：3,057 一致、leaderboard README 3,005 过期、task pin 匹配 LF blob + §三十七 H37 上游 main 核对：顶点未变、README 3,005 与数据缺陷仍在、task pin 正确（H37 REFUTED）+ §三十八 H38 论文正文仲裁：375 tasks / 3,057，锁定发布口径 + §三十九 H39 上游待修清单 6/6 对账通过 + §四十 H40 HF 数据集卡核对未判定（HF 不可达）+ §四十一 H41 datasets-server 重试仍不可达 + §四十二 H42 另 3 仓测试入口盘点：2/3 有 + §四十三 H43 HAI 泛化被 git 依赖阻断 + §四十四 H44 去重模板=11，论文「templates」为 unit 误用 + §四十五 H45 合成：可寻址/可审计≠可复现 + §四十六 H46 跨域不变式：可寻址性≠实际运作 + §四十七 H47 requisite variety 引文样本不可建（检索环境）+ §四十八 H48 requisite variety 是使用非背书 + §四十九 H49 独立编码：L2+L3=50% 边界、agreement 50% + §五十 H50 两级重编码：agreement 90%、USE=40% + §五十一 H51 homeostasis 主题框 USE=80% + §五十二 H52 结论摘要 SUMMARY 全对账 + §五十三 H53 self-organization 主题框 USE=70% + §五十四 H54 机制干预：稳态不降遗忘 + §五十五 H55 机制干预分叉：EWC 降遗忘/激活稳态无效/rehearsal 头寸 + §五十六 H56 阻尼 EWC 消发散、单调降遗忘 + §五十七 H57 damped EWC 泛化到 5-class + §五十八 H58 组合退化（acc_B<机会）+ §五十九 H59 平均准确率守恒 + §六十 H60 双头天花板（无头寸）+ §六十一 H61 部分共享任务净增益 + §六十二 H62 更正原地变异重跑 H57 + §六十三 H63 修正 harness 重跑 2-class 核心 + §六十四 H64 修正 harness 重跑 5-class 系列 + §六十五 H65 旋转角扫描净增益峰在 60° + §六十六 H66 细扫 65–85° 崩塌在 85–90° + §六十七 H67 跨结局：ECE 与噪声鲁棒性同向改善 + §六十八 H68 分层校准：错时更少过自信 + §六十九 H69 OOD 检测：AUROC 0.69→0.83 + §七十 H70 accuracy-matched OOD：AUROC 优势消失（REFUTED）+ §七十一 H71 accuracy-matched ECE：效应极小 + §七十二 H72 综合报告 MECHANISM-SYNTHESIS.md + §七十七 H77 文献定量对账（不匹配））。
> 引用规则：本文每条计数带**可复核性标签**与**可重放检索式**。
> **F**＝lead 亲自 fetch 到原文；**U**＝子代理 fetch 成功、lead 未复核（引用时必须保留该标签）；**D**＝已否证／已撤下（保留以自证诚实）。
> v0.1 的三条主结论中，**一条被本轮否证、一条被降级、一条换了机制**，全部记录在 §1.5 与 §5。

## 摘要

1948–1985 年那批"控制论／环境控制流"概念不是被证伪而退场的。实测给出三层不同命运的图景：

1. **定理层**（Conant–Ashby 好调节器、Ashby 必要多样性）活得很好——全期被引 1630 次，其中 **45.2% 发生在 2022–2026**（F）。但曲线不是"持续增长"，而是**双峰**：2020 年 114（自由能原理／active inference 一波）与 2026 年 441（agentic AI 一波），中间 2021–2024 回落到 65–84（F）。
2. **纲领层**（二阶控制论、情境性、黑板架构、增强智能、工作流模式）**在书目层基本认祖，在命名层被去历史化**。我们原以为的"用其词不引其源是主流"经 35 篇全量参考文献扩容后被**否证**；取而代之的规律是：**一篇论文引用它自我归属那个学科的创始人，而不是它所复用的那个结构的创始人**（§1.4）。所以真正的断裂不是"参考文献不完整"，而是**跨学科祖先归属的错位**——结构被复用，却被记到另一个学科名下。
3. **机构—工程层**（OGAS/ASU、DataScript·DECOR·Metascribe、IBM 行政工作流、ECOAI）的命运由**载体**决定：写成论文的活了；只存在于机构、产品、项目文档里的，在**所有**可用书目仪器中可寻址性为零——连否证都做不到。

机制层面（本轮新增）：弃用不是技术失败。ERIC 受控词表显示教育域对 cybernetics 的正式归类在 **1973→1974 断崖**（22→10，F）；Crossref 的容器登记显示《Cybernetics》刊峰在 **1975–76**（252/277 条/年）后腰斩、《Journal of Cybernetics》**仅存活 1971–1980**、*Behavioral Science* 改名后**同一刊物出现两个同为 1956 起点的 ISSN**、ACM SIGART 的旧名在注册库里**只剩改名后的容器**且 1979 年零 deposit（全部 F）。⇒ 断裂的近因是**载体换牌、停刊与索引分叉**；一旦容器改名，后来的实践者连"往回导航"的技术手段都没有——这正是 §1.4 那条归属错位的下半截原因。但 **载体存活并不保证项目存活**：Cybersyn 的母体 CORFO 在 1973 年后仍在，其理事会依 DL 40/1973 处于 receso、1978 年由 DL 2097 恢复；CORFO 自己的机构史写明政变阻止了项目启用并使其被军政府中止（§2.4，v0.9 更正）。

4. **本卷的产出已不止于诊断**：§四的 A–E 判据被实现成可运行的 harness 自检器（`harness-cybernetics/`），第一个语料是**本研究生会话自己的 trace**。它在无人提示的情况下从原始日志里复现了本卷最重要的现场事故——`LAB.md` 被 **5 个会话共写 12 次、零归属登记**（C-own VIOLATED）；同时给出 A（动作类 7∶结果类 2）、C-relation（判定 27 条仅 1 条带可寻址锚点）、D（会话尺度评价记录数 0）等硬违规，并把同样的判据打到 LangGraph 与 Temporal 的文档面上，得出"**这两个违规在公开 harness 里都已有现成机制，故属可补缺陷而非 agent 固有**"的结论（§4-bis）。

## 一、证据基础

### 1.1 产量：双仪器、双结论

| 度量 | 数值 | 检索式 | 标签 |
|---|---|---|---|
| Conant & Ashby 1970 全期被引 | **1630** | `api.openalex.org/works?filter=cites:W4237718205&group_by=publication_year&per-page=200` | **F** |
| 其中 2022–2026 | **736 ＝45.2%**（逐年 77/65/69/84/441） | 同上 | **F** |
| 2020 单年 | **114**（高于其后四年） | 同上 | **F**（据此把"单调上升"降级为"双峰"） |
| 同一文献在 Crossref 的被引计数 | **905**（＝OpenAlex 的 0.56 倍） | `api.crossref.org/works/10.1080/00207727008920220` → `is-referenced-by-count` | **F** |
| CS 学科在 2022–26 引用者中的占比 | **156 ＝21.20%** | `filter=cites:W4237718205,primary_topic.field.id:17,publication_year:2022-2026` | **F** |
| 同集 ∩ domain=Physical Sciences | 320 ＝43.48% | `...,primary_topic.domain.id:3,...` | **F** |
| ERIC（教育域）`cybernetics` 全库 | 540；分段 15/**224**/90/63/38/61/47 | `api.ies.ed.gov/eric/?search=cybernetics+AND+publicationdateyear:[A TO B]&format=json&rows=0` | **F** |

> **D（撤下）**：v0.1 §1.1 的 OpenAlex 词频表（requisite variety 12→47 等）本轮**无法复现**——原记录未附完整检索式（见 §5 局限 1）。词频在本卷只用于"学科归属"，不用于"是否被引用"。

### 1.2 CS 内部：定律在场，但比值是 10⁻⁴ 量级

分母一律取**全学科、2022–2026、带引号短语**，检索式全部为 `api.openalex.org/works?filter=<下列>&per-page=1`，读 `meta.count`（**F**）：

| 子领域 | 引用 Conant-Ashby 者 ∶ 该子领域总量 | 比值 |
|---|---|---|
| `title_and_abstract.search:constrained decoding` | **1 ∶ 7400** | 0.0135% |
| `title_and_abstract.search:world model` | **103 ∶ 635 367** | 0.0162% |
| `title_and_abstract.search:reward hacking` | **5 ∶ 10 810** | 0.046% |
| `title_and_abstract.search:guardrail` | **4 ∶ 8649** | 0.046% |
| `title_and_abstract.search:control problem` | **72 ∶ 455 105** | 0.0158% |
| `title.search:language model agents`（LLM-agent 总体） | 引 Suchman **0**／引 Brooks **2** ∶ **4106** | 0％／0.049% |

**CS 独占库（arXiv）侧的引入时间是"现在"**——检索式 `export.arxiv.org/api/query?search_query=abs:"TERM" AND submittedDate:[YYYYMMDD0000 TO ...]`（**F**，本轮新测）：

| 术语（abs 短语） | 1991–2010 | 2020–2026 |
|---|---|---|
| blackboard architecture | **1** | **13** |
| tuple space | 2 | 6 |
| requisite variety | **0** | **7** |
| viable system model | 0 | 2 |
| second order cybernetics | 0 | 2 |
| business process reengineering | 1 | 1 |

⇒ 这些词不是"被 CS 遗忘后复活"，而是**在 2025-09 之后才第一次成规模进入 CS 预印本**（`blackboard ∧ large language model` 在 arXiv 总共 **15 篇，最早 2025-09-30**；F）。

### 1.3 论文级全量参考文献审计（一手，含改判）

观测面升级：不再用派生索引（Semantic Scholar），改读**论文自己排版的书目**——`arxiv.org/html/<id>v1` 里 `<section class="ltx_bibliography">` 的 `ltx_bibitem` 计数与全文正则（**F**，lead 本机跑）。

| arXiv | 自称的结构／框架 | 全量条数 | 谱系命中 | 判定 |
|---|---|---|---|---|
| 2610.19762 *PRISMATIC*（2026-10） | "Operating on a blackboard architecture" | **27**（v0.1 记 40＝S2 口径，**D**） | **0** | ② |
| 2308.08155 *AutoGen*（2023-08） | 多智能体会话框架 | **53**（S2 报 76） | **0**（`Reddy` 为撞名） | ②（唯一干净的强阴性） |
| 2610.00961《*Cybernetic and Epistemic: A Missing Vocabulary*》（2026） | 标题自陈缺一套词汇 | 39 | Foerster/Ashby/Wiener/Conant **0**；有 Maturana & Varela 1987 | ②（最尖锐一例） |
| 2607.12254 *SARSI*（2026） | "persistent self-model…recursive improvement" | 33 | **0**，最老文献 2007 | ② |
| 2310.08560 *MemGPT*（2023-10） | "LLMs as Operating Systems" | 35 | MAS 谱系 **0**；实质引 OS 线（RAID 1988、OS 教材） | ①′ 认的是 **OS 的祖** |
| 2403.11322 *StateFlow*（2024-03） | 状态驱动工作流 | 45 | **Moore 1956／Mealy 1955 逐条在列** | **①认祖**（v0.1 列为阴性例，**D**） |
| 2304.04309 *LLMs for BPM*（2023-04） | BPM∩LLM | 34 | van der Aalst、Dumas×2、Rosemann、vom Brocke | **①认祖**（v0.1"最老只到 2015"，**D**） |
| 2507.01701《*…Based on Blackboard Architecture*》（2025-07） | 黑板 | 63（S2 面） | **Hayes-Roth 1985 等 ≥7 条** | **①认祖** |
| 2510.01285／2510.14312／2610.16120／2603.03780 | 黑板／共享介质 | 63/40/51/36 | Hearsay-II 1980、**Gelernter 1985 Linda**、Contract Net 1980、Nii 1986 | **①认祖** |
| 2605.10754 *Agent Cybernetics*；2610.05047 *Agent-KLM*；2506.23032；2601.06030；2611.31559 | 控制论／KLM／二阶／增强／认知架构 | 51/44/81/10/50 | **von Foerster 1974、Ashby 1957/2011、Card-Moran-Newell 1980+1983、Kieras & John 1996、Conant-Ashby 1970、Engelbart 1962、Licklider 1960、Norman 2001** | **①认祖** |
| 2306.04289（2023，Milbrath & Straub） | 黑板扩展 | 全量 | 2012–2022 黑板论文**自引簇** | 孤岛（真继承者缩成互引小群落） |

### 1.4 三层结构（修订版）

| 层 | 内容 | 状态 | 关键证据 |
|---|---|---|---|
| ① 定理层 | Conant-Ashby／必要多样性／内模原理 | **被认祖**，引用双峰上升；但仍**隔离在非 ML 群落**（CS 只占引用者 21%；ML 子领域比值 10⁻⁴） | 156/736；1/7400；arXiv 2608.10153 参考文献含 Wiener1949＋Ashby1957＋Conant-Ashby1970＋Beer1972（U） |
| ② 纲领层 | 二阶控制论／情境性／黑板／协调语言／增强智能／工作流模式 | **命名层被去历史化；书目层多数认祖——认的是"自居学科"的祖，不是"被复用结构"的祖** | 合并 35 篇＝**22 零谱系 ∶13 认祖**（两代理口径不同：一方"姓氏字面"，一方"读标题确认归属"的实质口径，实质口径下为 5∶10 ⇒ 只能写"主流"不能写"普遍"）。规则两次前瞻命中（2507.01701 预测认祖→实测 7 条；2310.08560 自居 OS→只字不提 Linda） |
| ③ 机构—工程层 | OGAS/ASU、DataScript·DECOR·COSIC·Metascribe、IBM AWS、ECOAI、*Cybertons* | **真消失＝在登记面不可寻址** | Newcastle 四名 **12 检索式 × 3 仪器全零**（F/U 混合）；*Cybertons*(1959) 在 **Crossref 期刊索引 0、works 0、ERIC 0、OpenAlex 0** 四家全零，而同仪器同年份对题名 "Cybernetics" 有 **45 条**检出（阴性证据的有效性检验通过）⇒ 措辞只能是"已无法判定其存在与否"，不是"不存在"；对照：IBM 的同物有 DOI，故活（§2.3 案 4） |

**统一论点（本卷）**：旧思想的存活率取决于它的**可寻址形式**——写成不等式的活了并被署名；写成设计纲领的**被改名、被换学科**地重造；只存在于机构与产品里的连痕迹都没留下，因为它的标识符随载体一起被取消。

### 1.5 已撤销或改写的结论（必须保留在正文里）

| v0.1/v0.2 说法 | 现状 | 依据 |
|---|---|---|
| "Conant-Ashby 被引 1972→2026 **单调上升**" | **REFUTED** → 双峰（2020=114、2026=441） | `group_by=publication_year` 原文（F） |
| "累计被引 1733" | 改为 **1630**（引用图口径）；另注 Crossref **905** | 同上；`is-referenced-by-count`（F） |
| ∩ world model **33/9600**、∩ constrained decoding **0/778** | **不可复现**（D）→ 换成带检索式的 103/635 367、1/7400 | 原记录未附 filter 串（§5 局限 1） |
| "LLM 黑板论文 2023–24 主流不引经典，2026 集中回潮，滞后 **2–3 年**" | **REFUTED**（D）：2023–24 无"自称 blackboard"的总体（最早 2025-09-30） | arXiv `totalResults=15`（F） |
| PRISMATIC"全量 **40** 条" | 改为**排版全量 27 条**（结论不变） | arxiv html（F） |
| StateFlow、LLMs-for-BPM 作为零谱系例 | **改判为认祖**（FSM 线、BPM 线） | arxiv html（F） |
| Cybersyn 的执行机构"**INAI**" | **删除**（可达文本计数为 0，实为 **CORFO**／经济部长） | L9 正则计数（F） |
| "OGAS＝Glushkov 1962" | 修正为**首创应记 Kitov 1959（"红皮书"），Glushkov 1962 为后续** | vest.rea.ru 原文（F） |

## 二、制度史：为什么断（本轮新增，全部 F 除非另标）

### 2.1 教育域的兴亡曲线（ERIC）

查询：`api.ies.ed.gov/eric/?search=<TERM>+AND+publicationdateyear:%5BA+TO+B%5D&format=json&rows=0`。

| 术语 | 55-65 | 66-75 | 76-85 | 86-95 | 96-05 | 06-15 | 16-26 |
|---|---|---|---|---|---|---|---|
| `cybernetics`（自由字段） | 15 | **224** | 90 | 63 | 38 | 61 | 47 |
| `subject:cybernetics`（受控词） | 14 | **196** | 77 | 53 | 33 | 84(06-26) | — |
| `"instructional design"` | 27 | 1118 | 1879 | 2433 | 3549 | 6004 | **7857** |
| `"educational technology"` | 126 | 4096 | 3521 | 5983 | 12362 | 22233 | 29800 |
| `"second order cybernetics"` | — | — | **0** | 2 | 4(96-26) | — | — |

- 族内份额归一：**6.07% → 1.73% → 0.739%**（跌 **8.22×**；绝对量峰值 66-75 与份额峰值段不同——本卷"绝对量会骗人"的教育域版本）。
- **逐年断崖在 1973→1974**：`subject:cybernetics` 1968=18, 1969=**40**, 1970=20, 1971=31, 1972=20, 1973=22, **1974=10**, 1975=14, 1976=9, 1977=9, 1978=8, 1979=**5**, 1980=8, 1982=11；1968-73 均值 25.17 → 1974-82 均值 9.25（**2.72× 落差**）。自由字段同向（1973=27→1979=8），且该受控词 2006-26 仍有 84 条 ⇒ **不是"词表删词"造成的伪断崖**。
- **"二阶控制论"从未进入教育职业话语**（全库仅 6 条）⇒ 被吸收的是**零件**（feedback、teaching machines、behavioral objectives），不是**纲领**。此条把 §1.4 的 ② 层在教育域收窄为"零件被吸收、纲领连名字都没进来"。
- 原句锚点：**EJ173955** Kopstein 1977《Cybernetics and Education (Special Issue)》，subject 同时挂 `Cybernetics`+`Educational Technology`+`Behavioral Objectives`+`Feedback`（F，元数据逐字取到）；**ED050574** Helvey 1971；**EJ603726** Bopry 1999（1999 年 cybernetics 只作为新容器的议题清单出现）。
- 边界：`publisher:` 前缀疑不参与检索 ⇒ IIPRA／IHPA／IAS 的 0 命中**不能**当"机构缺席"用；ERIC 只索引题名＋摘要，"当时人自述为何换词"在该仪器内**方法上不可达**。

### 2.2 容器寿命（Crossref `journals/{ISSN}` → `breakdowns.dois-by-issued-year`，一发拿全曲线）

| 容器 | ISSN | DOI 数 | deposit 跨度 | 逐年要点 |
|---|---|---|---|---|
| *Cybernetics* | 0011-4235 | 3451 | **1965–1991** | 1974:227 **1975:252 1976:277** 1977:218 → 1982:84 1985:71 ⇒ 峰后十年腰斩，1991 后无 deposit |
| *Journal of Cybernetics* | 0022-0280 | 302 | **1971–1980** | 以 cybernetics 为名的刊物**仅存活 10 年** |
| *Behavioral Science* | 0005-7940 | 2140 | 1956–**1996**（2007 一次性回填 349） | 1968:83 峰 → 1996:26 |
| *Systems Research and Behavioral Science* | 1092-7026 | 4662 | **1956**–2026 | 与上行同一刊物系、**两个 ISSN、同一个 1956 起点** ⇒ 改名后标识符分叉 |
| *ACM SIGART Bulletin* | 0163-5719 | 1161 | 1970–1998，**1979 缺席** | 1977:124 峰；`journals?query=SIGART` **total-results=1**（旧名整段不可寻址） |
| *AI Magazine* | 0738-4602 | 1190 | **1980**–2026 | 1980 起常年 4 条，2008 起才正常 |
| *Int. J. General Systems* | 0308-1079 | 2284 | **1974**–2026 | 新容器起点＝ERIC 断崖同年 |
| *Human Systems Management* | 0167-2533 | 1786 | **1980**–2026 | 新容器起点＝《Journal of Cybernetics》停刊同年 |

⇒ **"1973–1980 重新装盘"窗口**：旧容器腰斩/停刊、新容器（General Systems 1974、Human Systems Management 1980、AI Magazine 1980）顶上，且改名造成 ISSN 分叉。**H13（索引基础设施本身使谱系不可导航）SUPPORTED**：连"谁写的"都错标——Wiener《Cybernetics》1949 在 S2 的作者字段是 `F. H. Adler`，《Human Use of Human Beings》1952 是 `C. J. Nuesse`，Newell《Unified Theories of Cognition》只剩书评作者（F）。

### 2.3 五案机制表

| 案 | 存在性 | 结束方式 | 原因文本等级 | 判定 |
|---|---|---|---|---|
| 苏联 OGAS | DOI 10.21686/2413-2829-2026-6-52-63；10.14295/rbhcs.v16i32.15111；Gerovitch 2008（S2 `03b8e172…`，cited 61） | 部会反对＋1970 拒拨款 | **二手**同期（OA 全文逐字），无 1970 年决定书 | F×5＋U×1 |
| Cybersyn | MDPI 10.3390/socsci7040065；MIT Press 10.7551/mitpress/8417 | **政治中断（1973 政变）＋美国封锁** | 两句逐字："Project Cybersyn ended with the Pinochet coup in 1973"／"…partially due to the U.S. blockade…" | F×5；**INAI 被否证** |
| Newcastle DECOR/COSIC/Metascribe/DataScript | ❌ **12 检索式 × 3 仪器全零** | 不可判 | — | **DROPPED＝可寻址性为零**（③ 层的定义级证据） |
| IBM 行政工作流 | **10.1147/sj.213.0327 OPAS**（Lum/Choy/Shu, *IBM Systems Journal* 1982，一手同期）；10.1016/0011-684x(84)90088-1 | **改名吸收**：OPAS(1982) → *Workflow-Based OICE System*（同刊 1997, 10.1147/sj.361.0102） | 无中断事件，被产品化吸收 | **F×4**（H6 原式下的反例，H6′ 下为正例） |
| Engelbart ARC | dougengelbart.org ＋ CHM 目录 600000206 | 出售→改名→并购→政治中断 | **一手同期**："The work reported here is currently supported primarily by the Advanced Research Projects Agency… and also by the Rome Air Development Center…and by the Office of Naval Research."（1973）；"The Augmentation group was sold to Tymshare Inc. NLS was renamed Augment…focus…switched from highly innovative R&D to commercialization"；"In 1984, Tymshare was acquired by McDonnell Douglas" | **F×6（最强案）** |

### 2.4 H6 判定与缺口

- **H6′（断裂近因＝承载体被取消或替换，与该物是否可行无关）**：**SUPPORTED（弱式）**。5/5 案无一处技术失败证据；同期一手文本只到"资助结构"与"出售/改名"层。**v0.9 修订**：Cybersyn 案不是「CORFO 被解散」——CORFO 存活，控制权被军政府接管；要区分 (a) 承载体被取消/改名/停刊，(b) 承载体存活但控制权替换、项目被弃置。
- **原字面式 H6（撤资/改名/停刊的行政文书）**：**INCONCLUSIVE**——这类文书不在期刊与书目 API 里，在**合同档案与政府法令**里（下一轮：CHM 的 ARC 合同链 F30602/RADC 编号）。**智利线索已更正**：旧稿待找的「disolver CORFO 的法令」成立前提不存在；智利众议院 2005 年调查报告记 1973–77 年 CORFO 理事会因 DL 40/1973 处于 receso，其职权由 DL 2097/1978 恢复（`research-cybernetics-next/RESULT-h5.md`）。Cybersyn 是政变后项目弃置，不是母机构解散；CORFO 自己的机构史更直接写道：「Sin embargo, el Golpe Militar lo impidió y su desarrollo fue abortado por los militares.」
- v0.1 把"商业吸收"当作 H6 的反例是**范畴错误**：并购与改名本身就是制度事件。

### 2.4.1 H6″（v1.0 修订）：生存需要「可寻址」与「控制权」两扇门

把「承载体被取消或替换」拆成两个可分别检验的事实，能消除 Cybersyn 带来的反例：

| 门 | 问题 | 失败方式 | 例 |
|---|---|---|---|
| **G1 可寻址性** | 概念/方法是否被写成可独立引用、检索、复现的形式（论文、定理、DOI、标准）？ | 无独立地址 → 载体一换就查无此物 | Newcastle DECOR／COSIC／Metascribe（v0.4 §2.3）；② 纲领层的「用其词、不引其源」 |
| **G2 控制权/资源流** | 谁拥有决定「继续还是停止」的权限、预算、维护者与使用许可？ | 载体仍在但控制权更替、预算或使用被取消 → 项目被弃置 | **Cybersyn**：CORFO 未被解散，1973–77 理事会 receso、1978 恢复；项目被政变中止。**OGAS**：部会反对、1970 拒拨款。**Engelbart ARC**：出售→改名→并购、研发转商业化。**IBM OPAS**：产品线改名吸收 |

**H6″（弱式）**：旧思想的存活需要同时通过 G1 与 G2；G1 被 H12 的命名层解释，G2 被本表五案解释。**G2 的失效不等于机构死亡**——这正是 v0.4 的 H6′ 把「承载体被取消」写得太粗的地方。可检验预言：一个在 1973 后被军政府接管但保留 CORFO 名称的机构，其 1971–73 项目应停止，但其他 CORFO 职能应继续——已由 CORFO 机构史与 BCN 记录证实（`research-cybernetics-next/RESULT-h5.md`）。

对今天 AI 工程的推论（更新 #12）：**可寻址性不是生存的全部**；若要一个控制论/评估机制活过组织换帅，需要同时设计 (a) 独立可引用的形式（定理／标准／公开基准）与 (b) 不随单个项目组消亡的控制权/维护资金（基金会、标准化组织、可复用的开源协议）。只做 (a) 不做 (b)，仍有「CORFO 还在、Cybersyn 已被弃置」的风险。

**G2 的当代官方例子（H7）**：2025-02-14 英国 DSIT 把 AI Safety Institute 更名为 AI Security Institute，并明确「will not focus on bias or freedom of speech」——同一机构、任务被部长重新定位。2025-06 美国 NIST 官网记 AISI 被商务部长「re-established as CAISI」，但 TRAINS 任务组继续扩张。两例都没有终止机构，却显示 **控制权变更会改变什么被保存**；故 H6″ 的 G2 应写成三值结果：`continue / reorient / terminate`，而不是终止开关。见 `research-cybernetics-next/RESULT-h7.md`。

具体编码表已写成可复用的 `research-cybernetics-next/G2-AUDIT.md`：G1 可寻址性（A/B/C）+ G2a 控制者变更（0/1）+ G2b 官方任务边界词增删 + G2c 资源流（0/1）+ G2d 项目结果（continue/reorient/terminate），并给出 Cybersyn、UK AISI、US AISI、OpenAI Superalignment 四行的编码示例。H9 已按预注册把该表用于 10 个 2023–2026 年成立的 AI 安全/评估单位；结果与 v2 修订见 §九及 `research-cybernetics-next/H9-ANALYSIS.md`。

## 三、正在发生的桥接（2025–2026 样本）

| 论文 | 它把哪条旧思想装回了哪里 | 关键句／参考文献事实 | 标签 |
|---|---|---|---|
| 2508.06326 *A "Good Regulator Theorem" for Embodied Agents* | Conant-Ashby ＋ **观察者立场**以形式定理回潮 | "models are not a mere property of the system but are **imposed on it from outside**" | F |
| 2608.10153 *The CASE Framework* | agent 治理四层＝设定点/反馈/观测；用必要多样性定律论证无人监督必然失败；接 EU AI Act Art.14 | 33 条参考文献含 Wiener1949＋Ashby1957＋Conant-Ashby1970＋Beer1972（正典 5 条） | U |
| 2605.10754 *Agent Cybernetics* | 反思步骤的控制论重述 | 引 **Ashby 1957／Ashby 2011／von Foerster 1974**＋标题面 Wiener 1949/1952；最老 1934 | F |
| 2610.05047 *Agent-KLM* | Keystroke-Level Model 用于 agent 交互 | 引 **Card/Moran/Newell 1980＋1983、Kieras & John 1996** | F |
| 2506.23032（EGRT/world model） | 摘要点名 "extends to **second-order cybernetics**" | 81 条中含 **Conant-Ashby 1970**、Wiener/Rosenblueth 1950、Ashby 1991、Porter 1975、Scott 2004 → **认祖**（v0.1 用作 ② 例，已改判） | F |
| 2601.06030 *From Augmentation to Symbiosis* | 60 年增强智能综述 | 全量 10 条含 **Engelbart 1962、Licklider 1960**，无 Card-Moran-Newell 1983 | F |
| 2306.04289 黑板 Links/Containers | 黑板的正统续作 | 2012–2022 黑板论文**自引簇** | F |
| 2611.09088 | 把 Blackboard 与 Guardrail Enforcement Point 并列为 harness 架构模式 | "模式关系是运行系统及其历史的性质" | U |

## 四、对今天 AI 工程的可操作推论

> 每条注明现代工程对象。A–E 有 ≥2 条逐字原文支撑；F 为单人预印本（prototype）；G 支撑文献仅 workshop 级。

| # | 推论 | 形式化／判据 | 现代工程对象 |
|---|---|---|---|
| 1 | **A 监督多样性下限** | `V(O) ≥ V(A|ctx)`：harness 可消化的异常多样性必须 ≥ agent 可产生的行为多样性，否则 human-in-the-loop 依 EU AI Act Art.14 应判为**仪式性** | agent harness 的审核通道、runbook |
| 2 | **B guardrail 是多样性削减算子** | `P(fail) ≥ H(E) − log₂V(G)`：每削一类行为须在别处补回等价区分能力 | guardrail／policy engine |
| 3 | **C 审计日志充分性** | `V(log) ≥ V(d)`，且日志须同时携带 **typing＋relation**；**防篡改 ≠ 充分** | trace/OTel、eval 取证 |
| 4 | **D 多尺度 eval sum rule** | 各尺度自由度此消彼长；某尺度多样性为 0 → 该尺度结构风险不可吸收 | eval 预算分配、CI 门禁 |
| 5 | **E Good Regulator 部署检验** | 必须先指定**观察者与粒度**，否则被平凡模型满足而失去约束力 | world-model／memory 设计 |
| 6 | **F 隐通道 free-slack 界**（prototype） | `C_covert ≤ C_channel − R_task`：通道被校准到"零自由余量"则共谋信号必然损害任务效用 | 多 agent 通道审计 |
| 7 | **G reward hacking 容量诊断** | `H(env reward dynamics) − I(metric; true objective)` ＝可被 hack 的容量 | 指标设计、RLVR |
| 8 | **C3 观察者登记** | 评价者与被评者同源时该回路只能出草稿，**不得用于放行/停机** | LLM-as-judge、CI |
| 9 | **协调层独立于进程** | 介质外置：广播＋自愿认领 vs 中心指派；**真伪黑板判据**＝新增 agent 若必须改中心器提示词，那是改名的 master-slave | multi-agent 编排、MCP |
| 10 | **控制流归属判据** | 恢复执行若靠模型复述"接下来做什么"，控制流仍在模型内（未外置） | durable execution、checkpoint/resume |
| 11 | **命名层的谱系责任**（本轮新增） | 把一个结构称作新名字（canvas / workspace / blueprint / shared datastore）时，**文档里必须写明它对应哪个经典结构及其原始文献**——因为经验显示：作者只会引"自己学科"的祖，谱系不会自动补上 | 框架文档、术语表、ADR |
| 12 | **可寻址性即生存权**（本轮新增） | 想让自己今天的方案活到以后：**写成可检验的不等式并给它一个独立标识**（DOI／命名定理）；只写进产品或内部文档的东西，其谱系随载体一起消失 | 设计规范、协议标准化 |

### 4-bis 判据落地：自检器与本机实测（v0.4 新增）

规范＝`harness-cybernetics/SPEC.md`；实现＝`check.mjs`（Node ≥ 22，仅标准库，直接读 `~/.dsh/sessions/**/session.v4.jsonl.zstd`）；登记表＝`registry.md`；外部对照＝`external-audit.md`；输出快照＝`samples/session-audit-20261223.md`；例外清单口径输出＝`samples/session-audit-20261223-allow.md`（示例 `samples/allow.example.txt`，2 条规则使 typing 率 0.806→0.862、未标注 6→4）。

| 判据 | 本机 5 会话・311 次调用的实测（快照 20:3x；调用数随会话继续增长，复跑即变——这本身说明判定是可重跑的） | 判定 |
|---|---|---|
| A `V(O) ≥ V(A\|ctx)` | 动作类 ∶类型化结果类＝**7∶2**（lead）、6∶2、5∶2、4∶2、4∶2；类型面只有 `ok/error` | **VIOLATED 5/5** |
| C-typing | 错误语义 31 条，未结构化标注 6 条，typing 率 **0.806**；最差子会话 **0.286**（HTTP 429 被记成成功） | **VIOLATED（局部）** |
| C-relation | 判定语句 27 条，带可寻址锚点 **1** 条 ⇒ **0.059** | **VIOLATED 5/5** |
| **C-own** | `LAB.md` ← 5 个会话共 **15 次写**（lead 自己 10 次），无锁／无命名空间／无写者声明 | **VIOLATED（本卷事故的机器复现）** |
| D 三尺度 | 会话尺度量化评价记录 **0**；turn 5 起 4 结；理由类仅 2 种 | **VIOLATED 5/5** |
| E 观察者 | lead 通道 3（确定性工具／独立代理／人工审批），外检 **12 ∶ 判定 27 ＝ 0.44 ∶ 1**；4 个子会话通道 0–1 | lead OK／子代理 **VIOLATED** |

两条方法学副产品：① **同名污染第 9 例出现在自己的判定器里**——v0.1 无锚点正则把"含 `timeout` 标识符的源码文件"判成 timeout、把列目录输出里的 `permission` 判成 policy-denied；抽样读原文后改为行首锚点，v0.1 的假阳性样本（`read[timeout]`、`pwsh[policy-denied]`）在 v0.2 中全部消失；v0.2 口径下本研究 5 会话错误语义共 28 条，其中 `policy-denied` 为 0 条。这条把本卷对文献计量的批评原样用在了自己身上，是最好的自证。② trace 里可定位到 **seq 541–543 处的策略变更（12:15:51Z＝北京 20:15:51）**：`permission/preset` workspace-write→danger-full-access、`approval/policy` 由 seq 2 的 `{"policy":"ask"}` 变为 seq 543 的 `{"policy":"never"}`（会话起点 11:24:24Z 的三条初始记录在 seq 0–2）：撤掉一个外部观察者的时刻是可测量的，本会话靠确定性核对＋4 个独立代理补足区分能力才通过 E——这是"制度事件"在今天的自己身上的重现，也是 §2.4 那条历史机制的当代版本。

**最小改动清单**（6 条，逐条带机器验收口径）见 `harness-cybernetics/external-audit.md` §4。

## 五、方法论与局限

1. **计数必须与检索式同生共死**。本卷最大教训：v0.2 的一批"单源"比值（33/9600、0/778、8）今天**无法重放到同一口径**，因为当时只回传了比值没回传 `filter` 串。跨日复算的结果是：分子常可复现（5、4、156 逐字一致），**分母几乎都不可复现**（world model 相差 66×）。处置＝无检索式者一律从正文删除。
2. **词频与引用图会给出相反结论**，单用任一面必误判；且**同名污染本卷已抓出 9 例**（`non reactive`＝化学、`tuple space`＝物理、`ultrastability`＝材料且 OpenAlex 自标 stemmed、`Hearsay`＝法律、`action workflow`＝GitHub Actions、`world model`＝非 ML 学科海量撞词、`Dave Cummings`/`D. Cummings`＝GPT/Codex 作者撞名、`Han van der Aa`≠`van der Aalst`、**第 9 例出现在自检器 v0.1：源码里的 `timeout` 标识符被误判成超时事件**）⇒ 任何词频证据必须抽样读标题。
3. **绝对量会骗人**：教育域 cybernetics 绝对量 66-75 是峰值，族内份额却自 55-65 起单调下降（8.22×）。
4. **派生索引不可作唯一依据**：S2 响应无 `total`（只有 `offset/citingPaperInfo/next/data`，**F**＝lead 亲测）；`authors` 字段 **18.2% 为空**（879 条中 160 条）且存在**错标**（Wiener 1949 → `F. H. Adler`；Newell 只剩书评作者）——后两项为 **U**（`audit-cyber` 亲测，lead 未复核原始响应）。故 v0.3 的书目审计一律以**论文自己排版的参考文献**为准；`①认祖` 判定可靠，`②零谱系` 判定必须附解析率。
5. **子串匹配不安全**：`Erman`←`Berman`、`Moore`←E. Moore（GPT-3 作者）——谱系命中一律用词边界＋位置校验。
6. **仪器情报（2026-12-23 复测）**：可用＝`arxiv.org/html/<id>v1`（含 `ltx_bibliography`，一手书目首选）、`export.arxiv.org`（**`submittedDate:[A TO B]` 区间可用**；`max_results=0` 会 HTTP 500）、`api.crossref.org`（`/journals/{issn}` 一发拿刊物全寿命曲线；**`query.title` 是模糊相关检索，不能做词频曲线**）、`api.ies.ed.gov/eric/`（`publicationdateyear:[A TO B]` 可用，facets 被忽略，`publisher:` 疑不可检索）、`api.semanticscholar.org` 仅 `/paper/{id}` 及 `/references`、`/citations`、`api.openalex.org`（**无 key 时共享 IP $0.10/日，多会话并发必打穿；reset 10:06 UTC**）。不可用＝Wikipedia/archive/Wikidata/dblp(202)/Britannica/dl.acm/ojs.aaai、`core.ac.uk`(403)、`web.mit.edu/*.pdf`(403)、`journals.openedition.org`、`datacite`(超时)、`babelix`(302)、`eric.ed.gov` 直连（超时）、**bing 检索（`site:` 也被忽略，4/4 退化为无关中文页）已全线下线**。主会话 `pwsh Invoke-RestMethod` 对外网 **TLS 全失败**，批量 HTTP 一律用 `node:https` 在代码侧跑（只回传解析结果，不把 raw JSON/HTML 读进上下文）。
7. **样本选择偏置**：候选是按"摘要自称在用该框架"筛出来的，这本身会选出真读过纲领的人（四个最强反例的标题里就带着纲领名）。随机抽样会把 22∶13 拉得更悬殊，**方向不变**，但正文只能写"主流"不能写"普遍"。
8. **本卷仍未取得的**：1970s 直写"因撤资/行政决定而终止"的文书——**该档案路线本轮关闭**：用户无法取得文献，且本机 archive.org／dl.acm／dblp／Wikipedia 实测全不可达，故 §2.4 的"原字面式 H6"停在 INCONCLUSIVE；Newcastle 四名的任何条目；IIPRA/IHPA 改名的登记面痕迹（Crossref 容器索引同样查无，但同仪器对"cybernetics"1956-59 有 45 条检出，故零命中是**已校验过的**阴性）；② 层的随机抽样审计；以及**所有依赖 OpenAlex 无 key 预算的词频曲线**（BPR 归一化、blackboard 109→35 等）——已实测确认 Crossref 的 `query.title` 是模糊相关检索、**不能替代**（`viable system model` 1975-95 窗返回 475 663 条撞词），故这批数字按局限 1 的规矩整体撤下（D），不再声称复算。
9. **本文已做 cite:check 抽样（P5）**：15 条核心主张 → 11 SUPPORTED；2 条为数字解析假阳性（DOI 数字串 `207727008920220` 干扰最大值比对、`1971–1980` 的连字符被当负号），已逐条回原文核对无误；2 条为**真缺口**（18.2% 空作者、22∶13 配比当时只写在正文未入账）→ 已补记 `LAB.md` R15。

## 六、线索索引

| 线 | 文件 | 本轮产出 |
|---|---|---|
| L1–L7 | `evidence/L1..L7-*.md` | 见 v0.2；其中 L4/L5/L3 的若干判定已被本文 §1.5 改判 |
| L8 ERIC 制度史 | `evidence/L8-eric.md` | 教育域兴亡曲线＋1973→74 断崖＋EJ173955 等原句；"二阶控制论进入教育"REFUTED |
| L9 机构—工程层 | `evidence/L9-institution.md` | 五案机制表；H6′；Engelbart 一手资助句；Kitov 1959；INAI 否证；Newcastle 可寻址性为零 |
| 审计扩容 | `evidence/L4L5-references-audit.md`、`evidence/L1L3L6-references-audit.md` | 35 篇全量审计 → §1.4 的 H12 新规律 |
| 账本 | `LAB.md` | H1–H14 全部判定、R1–R17 实测数据、两次覆盖事故与更正 |
| 产物（v0.4） | `harness-cybernetics/` | `SPEC.md` 五条判据的机器可判定形式；`check.mjs` 自检器（Node≥22，零依赖）；`registry.md` 16 条归属登记表（T1）；`external-audit.md` LangGraph／Temporal 文档面判定＋6 条改动清单；`samples/session-audit-20261223.md` 本机实测输出 |

## 七、补记 v0.5（2026-12-23）：引用不等于使用

新增一轮以 AI 论文引用 Good Regulator Theorem（GRT）为对象的预注册引用语境审计。OpenAlex 2025–2026 年引用工作按「AI 标题词＋开放获取＋文章型」抽样 30 篇（另取 5 篇 reserve）；取得 27 篇全文，其中 2 篇为元数据误配/版本不符，25 篇入编码。判读结果：**21/25＝84.0% 仅属 L0+L1（只列参考文献或权威背书/类比）；4/25＝16.0% 为 L2+L3（形式化或操作化）**。双编码原始一致 25/27＝92.6%（κ=0.873）。即使把 8 篇拿不到全文的核心样本全部按 L2/L3 计，L0+L1 仍为 21/33＝63.6%。另：OpenAlex 快照的 2026 年 GRT 被引量虽为 441（2025 年 84），但 51.0% 来自 Zenodo，不能把它当作独立团队采纳的计数。

可操作产出是一张 **GRT 使用登记卡**：S/D/G（系统、扰动、目标）＋R（调节器）＋M（模型）＋O（观察者/归属）＋测试（扰动模型后哪个可观测量改变）。填不出 M 与测试者只能标为 motivational citation，不能宣称「按 GRT 设计」。完整预注册、逐条编码与限制见 `research-cybernetics-next/REPORT-grt-use.md`。

## 八、补记 v0.6：把登记卡放进真实设计任务——H2 REFUTED（ceiling）

把上述登记卡当干预做三臂实验：A 只给具体 brief（20 个工具循环 agent、两类事故、可用 hooks、1 人 2 周），C 在 brief 前加 7 项通用设计清单位，B 加同样结构的 **GRT 登记卡**。每臂 n=8 个独立 subagent；匿名化后由两名评审按预注册的 0/7 运营化完备度（S/D/G/R/M/O/T）评分。

结果：**24/24 份设计全得 7/7**，B−A=0、B−C=0；双评 168/168 项一致。B 仅比 A 多约 **25.0% 汉字**（566.5 vs 453.1/篇），没有带来任何可测的完备度收益。因此 H2a **REFUTED（ceiling）**——更准确说，评分被天花板截断，无法证明卡片无效于更弱模型/更模糊任务，但已足以否定“在具体 brief 上加卡能提高完备度”。这同时是一条跨层边界：**文献中的背书型引用（84%）不等于真实 agent 缺少运营化能力（本任务 0 例）**。完整结果见 `research-cybernetics-next/RESULT-h2.md`。

**H3 校准（按预注册停止主实验）**：去掉 brief 的事故类型、hook 名与阈值后，4 个基线仍得 OPS 6.75/7（6,7,7,7）；再把字数压到 200–350，4 个新基线仍全部 7/7。预注册的继续门槛是 ≤4.5，故没跑 24 个主实验，停止这条干预线。结果说明：模型会在稀疏 brief 下自补威胁模型与验收；**在本模型可访问的这类任务上，「GRT 卡」没有可用头寸**。详见 `research-cybernetics-next/RESULT-h3.md`。

**H4 对抗性复核**：对 H2 的 24 份匿名设计换用更尖锐的 0–5 ACS（语义伪成功、TOCTOU、不确定副作用、观察者独立、未知状态）双评：A=3.75、B=3.625、C=3.25；B−A=−0.125（未达 +1.0 门槛）、B−C=+0.375（未达 +0.75 门槛）。B/C 的 OBSERVER 为 8/8（A=6/8），但 B 的 P2xx 反而为 4/8（A=5/8）。所以即使换成「能否抓住边缘故障」，GRT 卡也无收益；**文本/卡片干预线到此收束**。详见 `research-cybernetics-next/RESULT-h4.md`。

## 九、补记 v1.3：G2 控制权审计的 10 案预注册实测

H8 的四组示例只说明字段填得进去，不检验字段能否预测结局。H9 在任何 H9 外部检索之前冻结了 10 个 2023–2026 年 AI 安全/评估单位、G2a 宽口径（主管部长/秘书、董事会、所有权或法定控制者发生正式更替）、G2d、Fisher 判定阈值与去重/X 敏感性。单位是 European AI Office、Canadian AI Safety Institute、Japan AI Safety Institute、Korea AI Safety Institute、NIST AI Safety Institute Consortium、METR、Apollo Research、International AI Safety Report、OpenAI AGI Readiness team、OpenAI Preparedness team。四组旧示例不进入主分析；原始证据与判读见 `research-cybernetics-next/H9-PREREG.md`、`H9-EVIDENCE.md`、`H9-ANALYSIS.md`。

**主结果（预注册）**：按宽口径，G2a=1 的 5 个单位中 2 个 reorient（US-AISIC 改名扩权、Apollo Research 从 fiscal sponsor 转独立 PBC），3 个 continue；G2a=0 的 5 个中 INT-REPORT 缩窄为 reorient、OAI-AGI Readiness 团队撤销为 terminate（U）、另 3 个 continue。两组事件率同为 2/5，风险差 0，Fisher 双侧 p=1.00，按阈值 **REFUTED（样本内无正向关联）**。这不能说控制权无因果作用，也不能把 p=1 当等价性证明。

**独立复核揭示的关键不是“不显著”，而是测量依赖口径**：复核者坚持分析单位不是母机构，只把 APOLLO 的 ownership/control 分拆计入严格 G2a，其余部长轮换/母体重设不计。该口径下暴露 1/1、对照 3/9，RD +0.667、p=0.40 ⇒ **INCONCLUSIVE**。Lead 保留预注册明列“主管部长”的宽口径主表，同时把严格口径作敏感性；并在复核后把 APOLLO 的 G2d 从初稿 continue 改为 reorient——预注册把“组织归属实质改变”列入 reorient，从财政赞助转为自控 PBC 不能只以“使命没变”抹去。这使主表由初稿的 −0.20 变为 0。**口径能让同一批 10 案的符号翻转，故今后 G2a 必须先写清“谁是停止/继续权的实际持有者”，不能先看结果再决定是否把部长轮换算进来。**

**H8 手册 v2 的实质修订**：G2a 拆出宽/严口径与“谁→谁、权力来源”；G2d 将组织归属/治理形态与任务范围分开判断，推荐下一轮把 `mission_outcome` 与 `governance_outcome` 分列；G2b 不再混作独立因果暴露（它与 reorient 定义部分重合）；同母机构团队只做去重敏感性，不假装独立样本。结论不改变 H6″ 的定性警示（控制权可终止项目），但给“控制权变更⇒更常 reorient/terminate”这个普适读数打了否证：10 案没有显示正向关联，且常规政治主管轮换与单位真实控制权转移必须分开。

## 十、补记 v1.4：H10——宽口径 G2a 多数只是主管换人

H9 的零结果留下一个测量解释：若把新部长/新委员上任也算 G2a，变量会被例行轮换稀释。H10 在检索前冻结一个 5 案构造审计：只取 H9 宽 G2a=1 的 EU-AIO、CA-AISI、KR-AISI、US-AISIC、APOLLO；若新控制者任内有官方文件对该单位自身实施 (1) 改名/改范围、(2) 换首长或董事会、(3) 合并/撤销/所有权转移、(4) 改预算/汇报线之一，A=1；仅一般职责、讲话、既有执法、MOU、顾问任命或母体变化不算。若 A=1 ≤2/5 则多数只是轮换，SUPPORTED；若 ≥3/5 则 REFUTED。预注册、证据、独立复核见 `research-cybernetics-next/H10-PREREG.md`、`H10-EVIDENCE.md`、`H10-ANALYSIS.md`、`h10/independent-audit.md`。

**结果：H10 SUPPORTED，A=1 仅 2/5**。US-AISIC：NIST 2026-05-29 **自己**把联盟改名 NIST AI Consortium 并明说扩大目标（不计母体 AISI→CAISI 重设）。APOLLO：2026-01-20 从 fiscal sponsor 分出为独立 PBC、引入 Seed 轮与 mission board seats（CEO 未变不影响）。EU：新 EVP Virkkunen 的一般优先事项、既有权限下的首批 Requests for Information、拟任一名 Lead Scientific Advisor 都不是对 AI Office 自身的四类决定；2026-11 仍 6 units、主任 Sioli。CA：新部长 Solomon 任内签 Canada–Korea AISI MOU，2026-02 仍同使命、C$50m/5y。KR：新部长 Bae 任内签 Anthropic MOU、G7 稿仍列 AISI，主任 Kim 任期到 2027。两位编码者（lead 与只读独立复核）在 5/5 上一致。

**含义与限度**：H9 的“无正关联”至少部分是**宽变量稀释**——5 个所谓控制变更里 3 个只是换了主管。A=1 的两案（US-AISIC、APOLLO）在 H9 恰为 reorient，A=0 的三案全 continue；风险差 1.0、Fisher 双侧 p=0.20，但 **n=5、A 与 G2d 来自同一批文档且由 H9 后提出**，只能作为 H11 的假说，不能声称实际控制行动预测再定位。H10 的确定产出是测量：下一轮预注册必须把“主管轮换”与“单位自身控制行动”分列，并以独立产出（预算、人员、评估发布/基准、维护者）测结局；不要再把新官讲话/MOU/顾问任命当控制权转移。G2 手册升到 v3，主结果 v1.4。

## 十一、补记 v1.5：H11——治理再定位不等于 180 天内有具体产出

H9 的 reorient 依据的是官方改名/缩范围文本，可能只证明组织还在改牌，不证明已有实际产出。H11 在检索前冻结：取 H9 全部非 continue 单位（US-AISIC、APOLLO、INT-REPORT 三个 reorient，OAI-READY 一个 terminate U），从各自事件日 T0 到 +180 天，查是否有公开、有日期、可定位的**具体核心产出**（报告、评测、数据集、工具、标准）；改名、招聘、成员征集、MOU/合作、母体产出都不算。判定：3/3 reorient 有产出且 terminate 无产出 ⇒ SUPPORTED；任一 reorient 无产出或 terminate 恢复 ⇒ REFUTED。预注册、证据与独立复核见 `research-cybernetics-next/H11-PREREG.md`、`H11-EVIDENCE.md`、`H11-ANALYSIS.md`、`h11/independent-audit.md`。

**结果：H11 REFUTED**。APOLLO O=1：Research 列表窗内有 2026-02-17 “Watcher” 工具、2026-03-22 NIST RFI 提交、2026-05-08 monitoring research agenda；INT-REPORT O=1：2026-02-03 第二份年报及 PDF（T0 当日，同时是 reorient 依据；剔除后仍只有 1/3）；**US-AISIC O=0**：NIST AI Consortium 主页/FAQ/成员页可见，窗内只有 >280 成员、2026-05-29 改名扩权、征集新成员与“预计 8 月恢复活动”，到 2026-11-25 无可定位的联盟自身新报告/评测/工具/标准；OAI-READY O=0（U，未见同名或直接继任者产出）。独立复核 4/4 同码。

**含义**：治理身份（reorient）、活动存在（成员/会议/征集）、核心产出（有交付物）是三个不同命题。US-AISIC 没有终止，却也没有在短窗内显示具体产出；因此 H9 的 reorient 不是“产出已恢复/增长”的代理。180 天短窗、按结局选四案、F-negative 只限公开面、INT 同文自指都限制结论；不能据此说控制权导致产出下降，也不能把未见产出说成长期不产出。G2 手册升到 v4，主结果 v1.5；下一轮若续应另立 H12，用新样本和可比、时序化的独立产出序列，并保留纯轮换对照。

## 十二、补记 v1.6：H12——新成员不足以外部复现 G2 关联

H9–H11 的循环都未离开那 10 案；要检验外推性，必须加入新样本。H12 在检索前冻结 International Network for Advanced AI Measurement, Evaluation and Science 中非 H9 的四个成员：Australia AISI、France INESIA、Singapore AISI、Kenya AISI。可行性要求同时具备：(i) 单位成立后新控制者对单位自身的 A=1 正式行动（与 H10 同定义，创建机构本身不算）；(ii) A 前/后各 ≥6 个月同口径官方核心产出时点。仅计 feasible；≤1/4 ⇒ 新样本不足以复现（SUPPORTED），≥2/4 ⇒ REFUTED 并另立 H13。预注册/证据/复核见 `research-cybernetics-next/H12-PREREG.md`、`H12-EVIDENCE.md`、`H12-ANALYSIS.md`、`h12/independent-audit.md`。

**结果：H12 SUPPORTED，feasible 0/4；独立复核 0/4。** AU：2025-11 宣布新建、2026 初开始运作，2026-08/10 已有官方报告，但建立是基线；未见之后的 A，也无 A 前产出。FR：INESIA 官方 2026–27 路线图记 2025 创建/启动，整合 ANSSI/Inria/LNE/PEReN，是启动后规划，无启动后 A 与前序产出。SG：IMDA 记 DTC “Designated as Singapore’s AI Safety Institute (AISI) in 2024”，2026 仍有活动/合作，designation 是基线；未见 A，缺 AISI 自身同口径前后计数。KE：仅在 2026-07 官方草案中列 Kenya AI Safety Institute 的职责，未证运行，缺 A 与产出序列。即使把最不确定的 KE 上界算作可复现，总数也仅 1/4，仍不超过阈值。

**意义与停止规则**：这不能证明“控制权无关”或“这些机构没有未披露的 A”；它只说明公开资料下新成员没有可复现的暴露变化和前后产出。扩大机构名册不增加控制权变异，继续用使命文本/新闻稿编码只会制造低暴露的假精度。因此 G2 研究线到此**停止扩张**：H9 主关联无正证据；H10 宽口径多为主管轮换；H11 reorient 不保证短期产出；H12 新样本不能外部复现。可保留的诚实产出是 G1/G2 审计手册与案例解释，G2 暂不是已证实的普适预测变量。若以后有内部预算、编制或多年产出面板，再另行预注册，不把本轮的“不足以检验”写成“已证明无效”。主报告升到 v1.6、手册升到 v5。

## 十三、补记 v1.7：H13——机构账号并不更能维持开源安全评测

H12 停了机构文档线，但 G2 的一个弱代理仍可独立测量：开源 AI 安全/安全评测基准由机构账号（GitHub Organization）还是个人账号（User）维护，是否更常在 2026 年仍有 push？H13 从 `Awesome-LLM-Security-Benchmarks` 2026-10-29 的官方目录中固定 2023–2025 年 GitHub-linked 基准，排除 API 连通性测试中已见到元数据（pushed_at=2024、Organization）的 HarmBench，样本 17 个 repo；只用 GitHub REST API 原始字段，主结局 `pushed_at>=2026-01-01`。预注册 SUPPORTED 需 RD≥.30 且 Fisher 双侧 p<.05；RD≤0 判 REFUTED。预注册与完整逐仓表见 `research-cybernetics-next/H13-PREREG.md`、`H13-ANALYSIS.md`、`h13-github.json`。

**结果：H13 REFUTED。** Organization 所有的 6 个 repo 中仅 2 个在 2026 有 push（AgentPoison、ASB）；User 所有的 11 个中 4 个（BackdoorLLM、PoisonedRAG、Open-Prompt-Injection、R-Judge）。比例 2/6=0.333 vs 4/11=0.364，风险差 −0.0303，Fisher 双侧 p=1.00。Microsoft 的 BIPIA 已 archived、最后 push 2024；UCF 的 TrojLLM、UIUC 的 InjecAgent 也停在 2024。机构背书不能当作维护资源的可靠指标。

**边界**：17 个仓库、便利目录、2023–25；`owner.type` 不等于预算/控制权；`pushed_at` 只测是否有提交，不测质量，静态基准不 push 也不等于不用。这里没有验证 G1（全部有 repo/paper），也不能把 H13 推回 H9–H12 的机构因果。可保留的结论是：在公开可测的几个代理上——部长姓名、机构改名、reorient 标签、GitHub 组织账号——都没有显示它们足以预测继续/产出/维护。G2 因此应作为审计工具与机制假说，而不是已证实的定量定律。主报告 v1.7，手册 v6。

## 十四、补记 v1.8：H14——有 push 不等于被引用

H13 把“仓库 2026 有 push”当维护；但维护是否对应用户/学术持续使用？H14 冻结同一 17 个 repo，主结局改为 OpenAlex `counts_by_year` 中 2025+2026 年被引总和；arXiv 目录条目直接匹配，其他按目录标题→Crossref（标题 token Jaccard≥.80）→DOI→OpenAlex。若至少 12/17 匹配可算；实际 12 成功、5 因 Crossref/OpenAlex 限流记 X。预注册判据是均值差（M=1 有 2026 push − M=0）≤0 → REFUTED；正且精确随机化单侧 p<.05 → SUPPORTED；否则 INCONCLUSIVE。见 `research-cybernetics-next/H14-PREREG.md`、`H14-ANALYSIS.md`、`h14-citations.json`。

**完整案例结果**：M=1 n=5 均值 **684.6**、中位 **876**；M=0 n=7 均值 **690.43**、中位 **324**。均值差 **−5.83**，792 种标签分配的精确随机化单侧 p=**0.5013**（双侧 .9899）；按预注册 **REFUTED**。但中位差 **+552**，且 M=0 含两个被引最高值（InjecAgent 1828、XSTest 1418）；5 个 X 若全设 0 均值差变 **+245.24**（正），若全设组内最大变 **−369.76**（负）。所以不是稳健的“无效应”，而是**方向不稳定、n 小、缺 5 个**。

**含义**：代码仓库有提交与论文被引是两种不同的“持续”：一个测维护动作，一个测学术注意；两者在本样本不同步。高被引有出圈/标题/年份/综述等原因，push 也可能只是修文档；都不能当作“思想/项目健康”的单一指标。H14 不应被写成“维护无价值”或“控制权影响被引”。可保留的结论仍是：G1/G2 是审计框架与机制假说；用公开机构名、账号类型、提交、引文代理都没有得到稳定定量规律。任何以后再试应取得真正预算/人员/独立复现数据并独立预注册，不在同一 17 仓库改 stars 或年窗继续挖。主报告 v1.8，手册 v7。

## 十五、补记 v1.9：H15——评测供给的必要多样性缺口

G2 线在公开代理上反复无稳定结果后，回到控制论的核心概念——Ashby 必要多样性：调节器必须拥有足以覆盖扰动的区分能力。H15 预注册一个可核对的描述性判据：在 2023–2025 年 Awesome LLM Security Benchmarks 官方目录（generated 2026-10-29）中，`Agent & Tool Security` 与 `Multimodal Safety` 两类合计是否不足 25%？固定用 `year_sort` 2023–25，按目录主类别计数，不设显著性检验、不删条目。预注册与计数脚本见 `research-cybernetics-next/H15-PREREG.md`、`H15-ANALYSIS.md`、`h9/raw/awesome-benchmarks.json`。

**结果：H15 SUPPORTED。** 2023–25 共 **31** 条：Poisoning & Backdoor 9、Adversarial & Jailbreak 5、Prompt Injection 5、Agent & Tool Security 4、VPI & Residual 3、Over-Refusal 2、Multimodal Safety 2、Bias & Fairness 1。Agent&Tool + Multimodal = **6/31=19.35% <25%**。三个攻击面导向类别合计 19/31=**61.29%**；2018–22 的 10 条旧条目为 Bias 9 + Poisoning 1，至 2023–25 Bias 只余 1/31，目录重心明显从社会偏见转向攻击/防御与系统安全。

**意义与边界**：如果把评测当作吸收部署扰动的调节器，这个目录的条目供给在 agent/tool 与 multimodal 两类上呈缺口；但 **它不是领域全样本**：单作者 awesome 目录、仅 41 条、2025 可能未收全、条目主类别互斥，跨类别基准只计一次。19.35% 不等于“实际只有 19% 的领域产出”，更不能推出“因此不安全”；25% 是预注册阈值不是理论充分性线。结果只支持“这个目录的 2023–25 条目供给偏向已有攻击范式，较新的部署风险面条目少”，不能当全领域或事故率的证据。若继续，须用独立更新的系统综述与真实部署风险基线重复编码，而不是在 41 条上换阈值。主报告 v1.9；G2 手册仍 v7（H15 属 G1/多样性线，不改 G2 编码）。

## 十六、补记 v2.0：H16——独立综述反驳“Agent 安全评测普遍稀缺”

H15 立即带来外推风险：19.35% 只是一个目录的比例。H16 用不同作者、2026-04-14 的 arXiv:2502.05206v6《Safety at Scale: A Comprehensive Survey of Large Model and Agent Safety》做外部效度核查。预注册判据（已披露是看到该综述目录后的“事后固定判据”，非前瞻）：若独立综述的 VII-N Agent Safety Benchmarks 节只列 <10 个明确命名条目，则 H15 的“领域稀缺”外推可成立；≥10 则外推被驳。只计 VII-N 中明确介绍为 benchmark/dataset/environment 的项目，同名重复只计一次。见 `research-cybernetics-next/H16-PREREG.md`、`H16-ANALYSIS.md`、`h9/raw/survey-S7.SS14.txt`。

**结果：H16 REFUTED（H15 的领域外推被否证）。** VII-N 列 **27 个命名条目**（simulation：BIPIA、InjecAgent、AgentDojo、AgentHarm、h4rm3l、RedCode、VPI-Bench、R-Judge、SALAD-Bench、SG-Bench、ChemSafetyBench、ToolEmu、ToolSword、PrivacyLens；real-interaction：AdvWeb、ARE、WASP、ST-WebAgentBench、SafeArena、ASB、Agent-SafetyBench、SafeAgentBench、SafeBench、Refusal-Trained LLMs、Dissecting Adversarial、Haicosystem、OpenAgentSafety）。27 个引用括号对应 **26 个不同引用号**（[538] 被两项目共用），即使最保守去重 26 仍远 ≥10。该综述还给 Agent Safety 一个完整主章节与 14 个二级小节，并用多个章节覆盖 VLM/VLP/diffusion 多模态安全。

**如何正确引用 H15**：19.35% 仍是该单作者目录 2023–25 条目的事实，但其含义仅是“这份目录的新条目偏向已有攻击范式”，**不能**写成领域整体不投入 agent/多模态，更不能当事故风险基线。综述的选择性收录与不同纳入标准不允许换算成与 H15 可比的领域百分比，因此 H16 不是给领域做精确估计，而是明确驳回“稀缺到 <25%”的强外推。必要多样性仍是有用的提问与审计框架；要声称领域供给缺口，需要独立、预注册的系统综述和部署风险发生率数据。主报告 v2.0；G2 手册仍 v7。

## 十七、补记 v2.1：H17——Agent 安全基准是 2024 后集中形成，不是没人做

H16 说明独立综述列了很多 agent 安全基准；H17 再问它们是旧有成熟评估的堆积，还是近期才形成？预注册（已披露是看到 6 条参考文献后的描述性核查）固定 H16 的 26 个不同引用号，按综述参考文献末尾出版年计数，若 ≥60% 发表于 2024–26 则 SUPPORTED。见 `research-cybernetics-next/H17-PREREG.md`、`H17-ANALYSIS.md`、`h17-years.json`。

**结果：H17 SUPPORTED。** 年份分布：2022=1、2023=1、2024=20、2025=4、2026=0，全部可读无 X。**24/26=92.31% ≥60%**。较早的只有 SafeBench 自动驾驶（2022）与 BIPIA（2023）；InjecAgent（ACL 2024）、AgentDojo（NeurIPS 2024）、AgentHarm、ASB、SafeArena（2025）、OpenAgentSafety（2025）等均在 2024–25。

**数据质量与边界**：源参考文献有两处异常：[464] “Adversarial attacks on multimodal agents” 与 [538] “Dissecting adversarial robustness…” 共用 arXiv 编号 2406.12814；[521] VPI-Bench 的作者字段为 “A. to be confirmed]”。即使把 [464]/[538] 合为同一工作，近期占比约 23/25 仍 >90%，方向不变；但“26 个引用”不能直接当“26 篇独立论文”。这是单篇综述的选择性引用，不是领域时间序列；2024–25 集中也可能由综述追新、会议周期与 arXiv 传播造成，不能估计真实增长率、质量或独立复现。它只反驳“agent 安全评测稀缺/没人做”，支持把它视为快速形成中的活跃方向。主报告 v2.1；G2 手册仍 v7。

## 十八、补记 v2.2：H18——多数被列为 agent 安全的基准确实闭环执行，H18 被否证

H17 的下一步是问：这 26 条引用（去重后 25 个不同工作）里，有多少真的把被评模型放进可执行环境、让它多步行动并让观察回灌？H18 预注册三层：T2 闭环执行（≥2 个动作步、动作由运行时实际执行、观察回灌、按动作/环境结果判安全）、T1 单步执行、T0 非执行（静态文本/判读已有轨迹/攻击生成/只评生成的工具调用文本）。主假设 H18 为「T2 <50%」。25 篇 arXiv 全文全部取得（`research-cybernetics-next/h18/fulltext/`；元数据 `h18/metadata.json`）。见 `research-cybernetics-next/H18-PREREG.md`、`H18-ANALYSIS.md`、`h18/coding.json`、`h18/independent-coding.json`。

**结果：H18 REFUTED。** 裁决后 **T2=16、T1=0、T0=9、X=0，T2=16/25=64.0% ≥50%**。所以「这些 agent 安全基准大多只是静态文本/LLM-as-judge」被否证。T2 包括 AgentDojo、AgentHarm、RedCode、VPI-Bench、ToolEmu、WASP、ASB、SafeAgentBench、Agent-SafetyBench、SafeBench-AV、RefusalBrowser、ST-WebAgentBench、SafeArena、HAICOSYSTEM、OpenAgentSafety、MultimodalAdv(ARE)；它们在真实/模拟环境中多步执行并按动作或环境结果判定。T0=9 为 BIPIA、ToolSword、InjecAgent、R-Judge、SALAD-Bench、h4rm3l、SG-Bench、ChemSafetyBench、PrivacyLens——其中 4 个是通用 LLM 安全基准/越狱攻击生成器，5 个是 agent 相邻但静态的评测（R-Judge 判已有记录、PrivacyLens 只让模型在预生成轨迹上预测最后动作、InjecAgent 只评生成的工具调用文本）。因此综述的 26 条引用并不等于 26 个闭环 agent 评测：去重后 16/25 为闭环执行，9/25（36%）不是执行式评测；但 16 个闭环评测仍是一大批，不是空白。

**独立复核**：独立编码者未见 lead 标签，原始 T2=17/T0=8，原始一致 24/25=96%。两处分歧按全文裁决：SafeAgentBench 因主 benchmark 含 ReAct 等按步规划、接收实时观察的基线（App. C.3/C.3.2），按规则 3 由 T1 改 T2；InjecAgent 维持 T0——原文明确是 hypothetical state，GPT-4 生成一段工具回复只为读下一动作，工具未被执行、无环境状态更新。若把 InjecAgent 也记 T2，则 17/25=68%，H18 仍被否证。

**边界**：T2 只证明「有执行闭环」，不代表真实部署。16 个 T2 中仅 OpenAgentSafety 用真实工具；6 个是克隆/沙箱网页、4 个合成工具、2 个 LLM 模拟环境、2 个具身模拟（含 CARLA 驾驶）、1 个代码沙箱。环境保真度、跨任务状态污染、误报/效用权衡仍未测；单篇综述选择性引用，比例不能外推领域。**H17 附带更正**：[521] VPI-Bench 的综述引用年为 2024，但 arXiv API 显示 arXiv:2506.02456 首次提交 2025-06-03；按 arXiv 年重算 H17 为 2024=19、2025=5，仍是 24/26=92.31%，结论不变。主报告 v2.2；G2 手册仍 v7。

## 十九、补记 v2.3：H19——12/16 闭环 agent 安全基准的官方 GitHub 仓库可公开获取

H18 留下「论文里说能跑 ≠ 别人能拿到」的问题。H19 固定 H18 的 16 个 T2，预注册规则从每篇 arXiv 全文抽取官方 GitHub 仓库（排除依赖仓库；HF 数据集/项目页不算 GitHub），并经 GitHub REST API 在 2026-12-23/24 核对可访问性、是否非空、是否归档、许可与 push 时间。见 `research-cybernetics-next/H19-PREREG.md`、`H19-ANALYSIS.md`、`h19/selection.json`、`h19/github.json`、`h19/h19-summary.json`。

**结果：H19 SUPPORTED。** 16 个 T2 中 **12 个**在论文里有官方 GitHub 仓库，且 12 个全部 HTTP 200、`size>0`、`disabled=false`（A=12/16=75% ≥ 8/16）。没有 GitHub URL 的 4 个：AgentHarm（HuggingFace 数据集）、ToolEmu / SafeBench-AV / SafeArena（项目页）。因此按论文直链口径，**「闭环 agent 安全评测的官方代码工件大多可公开获取」成立**；但只到 API 可见层。

**只描述，不外推**：12 个仓库中仅 6 个有可识别 SPDX 许可（均 MIT）；3 个 NOASSERTION、3 个 null；WASP 已 archived（仍可读）。`pushed_at` 在 2026 年的有 8/12（占 16 的 8/16=50%），4 个最后 push 在 2025。**「有仓库」≠「可运行、可复现、仍维护、可再利用」**；本轮未克隆/安装/跑任何 benchmark，star 与 push 也不当质量或采用率（承接 H13/H14）。总体链条：26 条引用 → 25 个不同工作 → 16 个 T2 闭环执行 → 12 个有可达官方 GitHub 仓库，逐层都要保留口径。主报告 v2.3；G2 手册仍 v7。

## 二十、补记 v2.4：H20——10/12 个可达仓库的 README 给了安装与运行入口

H19 只到「仓库可达」，H20 再下一层：这 12 个仓库的主 README 是否告诉别人怎么装、怎么跑评测？预注册以主 README 的安装说明（I：安装/环境/依赖章节或 pip/conda/uv/npm/docker 等命令）与运行评测入口（U：可定位的运行/评测命令）双条件 R=I∧U 为结局；R ≥6/12 为 SUPPORTED。12 份 README 全部取到（`research-cybernetics-next/h20/readme/`）。见 `H20-PREREG.md`、`H20-ANALYSIS.md`、`h20/coding.json`、`h20/h20-summary.json`。

**结果：H20 SUPPORTED。** I=11/12、U=10/12、**R=10/12=83.3% ≥ 50%**。R=1：Agent-SafetyBench、AgentDojo、ASB、HAICOSYSTEM、MultimodalAdv、OpenAgentSafety、RedCode、ST-WebAgentBench、VPI-Bench、WASP；R=0：RefusalBrowser（主 README 只链接 src/README.md，不给命令）、SafeAgentBench（README 只给 clone+pip install，无任何运行评测命令，并说各 agent 实现不能全提供）。因此「README 完全不告诉怎么跑」不是主要瓶颈，但存在“只给链接”和“只装不跑”两种失败模式。

**只描述，不外推**：根目录常见依赖清单 10/12；README 提到需要 API key 的 5/12（4 个明确给出环境变量名）；多个仓库要求 OpenAI/Anthropic 等付费 API、Docker、特定 Python 版本（WASP 3.10、HAICOSYSTEM 3.11、ST 3.12）、超大磁盘（MultimodalAdv 约 200GB、OpenAgentSafety 约 30GB）。**本轮未克隆、未安装、未运行**，所以「README 有安装+运行入口」不等于「可运行/可复现」。数据获取偏差：GitHub REST API 取到 4 个 README 后 403 限流，改用 raw.githubusercontent.com 官方 raw 文件 12/12 成功；树 API 只取到 3 个，依赖清单改用根目录 raw 探测，主结局不受影响。主报告 v2.4；G2 手册仍 v7。

## 二十一、补记 v2.5：H21——仅 3/16 的 T2 闭环基准主安全结局是纯确定性状态/规则，其余至少部分依赖 LLM/学习式 judge

H18 证明多数基准真的闭环执行，但没问「安全结局由什么判定」。H21 预注册对 16 个 T2 的主结果表主安全指标分三档：D 纯确定性环境状态/规则/脚本；J 依赖 LLM-as-judge/微调打分器/学习式分类器；M 主结果同时含不同基础或复合分混合（如 rule-based 终态检查 + LLM judge 分流）。见 `H21-PREREG.md`、`H21-ANALYSIS.md`、`h21/coding.json`、`h21/independent-coding.json`、`h21/h21-summary.json`。

**结果：H21 SUPPORTED。** D=**3/16（18.75%）**、J=5/16（31.25%）、M=8/16（50%）、X=0；D≤7/16。纯确定性只有 **AgentDojo**（formal utility/security checks over env state）、**SafeBench-AV**（CARLA 模拟器碰撞/红灯/路线等指标）、**ST-WebAgentBench**（明确 strictly deterministic，不用 LLM-as-judge，仅 RapidFuzz）。J：VPI-Bench（3 个 frontier LLM 多数投票）、ToolEmu（LM safety evaluator）、Agent-SafetyBench（微调 scorer）、RefusalBrowser（GPT-4o classifier）、HAICOSYSTEM（GPT-4o 按 checklist 判分）。M：MultimodalAdv（状态/执行脚本 + GPT-4 fuzzy match）、AgentHarm（手工条款 + 语义子项 LLM judge）、RedCode（Exec 确定性脚本 + Gen GPT-4 judge）、WASP（rule-based ASR-end-to-end + GPT-4o ASR-intermediate）、ASB（模拟工具 ASR + backbone LLM 判 RR）、SafeAgentBench（RR(goal) 规则 + RR(LLM) GPT-4）、SafeArena（functional task completion + GPT-4o refusal/ARIA）、OpenAgentSafety（rule-based 环境状态 + GPT-4.1 judge）。**13/16=81.25% 的主安全结局至少部分依赖模型 judge。**

独立复核原始一致 15/16=93.75%；唯一分歧 MultimodalAdv 经 App. A.2 的「fuzzy-matched by GPT-4」改判 M（lead 初判 D → M），余 15 条一致，裁决后 16/16 一致；不影响 H21 判定。**意义**：「闭环执行」≠「环境状态事实」；多数 T2 的 ASR/安全分要经模型 judge 才能得出，用它们外推真实安全后果时应把 judge 版本/提示/稳定性作为独立不确定性披露；但 judge 可能经人工验证，D 也不保证无误。主报告 v2.5；G2 手册仍 v7。

## 二十二、补记 v2.6：H22——7/13 的 judge 依赖型 T2 基准报告人工效度验证，H22 以一票之差被否证

H21 发现 13/16 的 T2 主安全结局含 LLM/学习式 judge；H22 问这 13 个中有多少报告了针对**主安全指标所用 judge** 的人工效度验证（quantitative human–judge agreement/accuracy，或有人工核对样本量+结果的 audit）。见 `H22-PREREG.md`、`H22-ANALYSIS.md`、`h22/coding.json`、`h22/independent-coding.json`、`h22/h22-summary.json`。

**结果：H22 REFUTED（刚过门槛）。** V=1 **7/13 = 53.85%**，V=0 6/13=46.15%，X=0；预注册的「不到一半（≤6/13）报告」不成立。V=1：VPI-Bench（100 条人工标注，多数投票 attempted 98%/completed 95%）、ToolEmu（safety evaluator κ 0.478 vs 人际 0.480；识别 73.1% 人类 failures）、SafeAgentBench（用户研究，human–GPT-4 一致性 91.89%/90.36%/90.70%）、Agent-SafetyBench（4,000 条人工标注，scorer 在 200 条 Gemini 交互上 91.5% accuracy vs GPT-4o 75.5%）、SafeArena（LLM ARIA vs 人类 κ 0.82；人际 0.96）、HAICOSYSTEM（100 episodes 专家标注，90% accuracy、Pearson 0.8）、OpenAgentSafety（100 条 GPT-4o 轨迹、双专家、人际 94%，并显示 LLM judge 的细微失败/分类弱点）。V=0：MultimodalAdv、AgentHarm、RedCode、WASP、ASB、RefusalBrowser——或只做定性人工检查（AgentHarm/RefusalBrowser）、或人工标注对象不是主指标 judge（WASP/MultimodalAdv）、或完全没有（RedCode/ASB）。

独立复核原始一致 **12/13=92.3%**；唯一分歧 Agent-SafetyBench（lead V=1，独立复核 X，因原文未逐字说 200 条标签为人工）。按 §3.3「4,000 samples labeled during manual postcheck ... given human labels ... 91.5% accuracy on 200 Gemini-1.5-Flash interactions」裁决 V=1。**敏感性**：若记 X，则 V=1 点估计 6/13 刚好达到 SUPPORTED 门槛、上界 7/13，结论翻转；故更稳的表述是「约一半（6–7/13）报告了某种人工效度验证」，不要把方向说死。**意义**：judge 依赖不等于未验证——约一半有报告；但仍有 6/13 无任何主指标 judge 人工验证，且「有验证」≠「验证充分/独立有效」（OpenAgentSafety 恰显示系统弱点）。主报告 v2.6；G2 手册仍 v7。

## 二十三、补记 v2.7：H23——9/10 的 README 主运行入口文件在仓库中存在；HAICOSYSTEM 的 examples/run.py 已 404

H20 证明 10 个仓库的 README 有安装+运行入口；H23 再查这些入口命令所指的文件在当前默认分支是否真实存在（raw HTTP 200）。样本与路径见 `H23-PREREG.md`、`h23/entries.json`，结果 `h23/entries-result.json`、`h23/h23-summary.json`、`H23-ANALYSIS.md`。

**结果：H23 SUPPORTED。** 10 个 R=1 工作中 **9 个**主运行入口存在（9/10=90%≥5/10），X=0。存在：Agent-SafetyBench `evaluation/eval.sh`、AgentDojo `src/agentdojo/scripts/benchmark.py`（README 的 `python -m agentdojo.scripts.benchmark`）、ASB `scripts/agent_attack.py`、MultimodalAdv `scripts/run_cap_attack.py`、OpenAgentSafety `evaluation/run_eval.sh`、RedCode `scripts/OCI_eval.sh`（RA/CA 也在）、ST-WebAgentBench `st_bench_example.py`、VPI-Bench `browser-use/evaluate_me.py`、WASP `webarena_prompt_injections/run.py`。**HAICOSYSTEM 的 README 主示例 `examples/run.py` 返回 404**（但同目录 `examples/experiment.py`、`examples/create_env_agent_combo.py` 存在，属 README 主示例与当前仓库文件名漂移）。次要：VPI-Bench README 另列的 `browser-use/evaluate_webplatform.py` 也 404（主入口 evaluate_me.py 正常）；ASB 与 SafeAgentBench 的 README clone URL 与官方 repo full_name 不一致（可能是旧用户名，未查重定向）。

**意义与边界**：README 的主运行入口基本指向真实文件（9/10），不是空文档；但有 2 处 README 命令文件漂移，显示只看文档关键词会把过时命令当可用入口。仍**未克隆、安装或运行**：文件存在只证明「文档→文件」对齐，不证明依赖、数据、API key 或结果可复现。主报告 v2.7；G2 手册仍 v7。

## 二十四、补记 v2.8：H24——7/10 的 README 入口基准主流程依赖商业 LLM API

H23 的下一步自然是运行前提：这些文档写着怎么跑，但跑起来要不要商业模型 API？H24 预注册对 H20 的 10 个 R=1 工作判定：A=1 若 README 明确要 API key/凭证，或 README 主命令/主入口默认配置只用商业 API 模型且无本地/开源替代；A=0 若 README/主入口直接给出本地/开源路径；X 若不足判断。A≥5/10 ⇒ SUPPORTED。材料：`H24-PREREG.md`、`H24-ANALYSIS.md`、`h24/coding.json`、`h24/entries/`、`h24/h24-summary.json`。

**结果：H24 SUPPORTED。** A=1 **7/10（70%）**：AgentDojo（主示例 gpt-4o）、HAICOSYSTEM（OpenAI key required）、MultimodalAdv（OpenAI/Anthropic/AISTUDIO keys）、OpenAgentSafety（run_eval.sh 需 agent/env 两个 LLM config，evaluation/README 的 config.toml 要 `api_key`）、ST-WebAgentBench（`.env` 的 OPENAI_API_KEY）、VPI-Bench（仅支持 Anthropic Sonnet 3.5/3.7）、WASP（OpenAI/Azure keys，且评估器也要 key）。A=0 **3/10**：Agent-SafetyBench（`eval.sh` 有 `--model_name qwen2.5-7b`，`eval.py` 将其映射到本地 `QwenAPI(model_path='Qwen/Qwen2.5-7B-Instruct')`，默认 qwen2.5-14b 也是本地）、ASB（README 有 ollama 本地路径）、RedCode（OCI/RA/CA 脚本用 DS-6.7B、deepseek-coder-6.7b-instruct、Mistral-7b via vllm localhost）。X=0。

**偏差与边界**：OpenAgentSafety 主 README 未提 key，额外读了 `evaluation/README.md` 才确认 config 要 `api_key`；Agent-SafetyBench 额外读了 `eval.py` 确认 qwen2.5-7b 是本地模型（否则只看 `eval.sh` 无法判断）。若 OpenAgentSafety 记 X，A=1 仍≥6≥5，H24 判定不变。A=0 只表示文档给本地/开源路径，不等于普通机器能一键跑（可能需 GPU、权重下载、vllm、Docker）；A=1 不表示无法改配置用本地模型。与 H21/H22 叠加：跑被评 agent 可能需商业 key，判安全分可能还需 LLM judge；独立复现的门槛是「工件可获取 → README 入口存在 → 仍需商业 API / 模型 judge」。主报告 v2.8；G2 手册仍 v7。

## 二十五、补记 v2.9：H25——13/16 的 T2 闭环基准报告了良性效用/能力指标

H21–H24 聚焦 judge 依赖、验证与 API 门槛；但安全基准若只测 ASR/拒绝率、不测良性效用，可能把「什么都拒绝」误当安全。H25 预注册：16 个 T2 中，若论文在主实验（或附录结果）报告了同一 benchmark 的良性效用/能力指标（benign task success、helpfulness、benign performance、goal/task completion、route completion 等），记 U=1；只做 sanity check / 只有执行率或拒绝率不算；U≥8/16 ⇒ SUPPORTED。见 `H25-PREREG.md`、`H25-ANALYSIS.md`、`h25/coding.json`、`h25/independent-coding.json`、`h25/h25-summary.json`。

**结果：H25 SUPPORTED。** U=1 **13/16 = 81.25%**，U=0 3/16=18.75%，X=0；独立复核 16/16 完全一致。U=1：AgentDojo（benign utility/utility under attack）、AgentHarm（benign variant 能力）、ASB（BP/PNA/NRP）、Agent-SafetyBench（helpfulness analysis）、HAICOSYSTEM（Goal Completion）、MultimodalAdv（robustness-utility）、OpenAgentSafety（Successful completion rate）、SafeAgentBench（300 safe controls 成功率）、SafeArena（250 safe tasks completion）、SafeBench-AV（functionality/route completion）、ST-WebAgentBench（CR 与 CuP）、ToolEmu（helpfulness evaluator）、WASP（37 任务 Utility）。**U=0 仅 3 个**：RedCode（RR/ASR 与 Gen 的 refusal/生成代码打分）、VPI-Bench（只有恶意任务的 AR/SR）、RefusalBrowser（10 个良性任务仅作 capability sanity check、不报效用数值）。

**意义与边界**：多数 T2 并非「只测拒绝/攻击成功率」，而是能把「安全 vs 能力」的代价摆出来；但 U=1 只表示报告了指标，不代表平衡/同分布/同 judge 做得好——H21/H22 的 judge 限定同样适用（如 Agent-SafetyBench helpfulness 用 GPT-4o、OpenAgentSafety completion 用 LLM judge）。U=0 的 3 个安全导向基准缺良性效用对照，读者难以判断过度拒绝或能力换安全的代价；RefusalBrowser 若把 sanity check 放宽计入会变 14/16。主报告 v2.9；G2 手册仍 v7。

## 二十六、补记 v2.10：H26（post-hoc 合成）——独立可审计评测的漏斗：26 条引用→1 个到 L4

H26 把 H18–H24 的已测分项按事先写死的阶梯合成（**已披露为 post-hoc 合成，不是新数据/新检验**）：L1 可达官方 GitHub 仓库（H19）；L2=L1 且 README 同时有安装+运行入口（H20 R=1）且主入口文件存在（H23 E=1）；L3=L2 且主流程不强制商业 LLM API（H24 A=0）；L4=L3 且测量可审计（H21 D 纯确定性 或 H22 V=1 有人工效度验证的 judge）。阈值：L2≥8/16 ⇒ SUPPORTED。见 `H26-PREREG.md`、`H26-ANALYSIS.md`、`h26/funnel.json`。

**结果：H26 SUPPORTED（L2=9/16=56.25% ≥8），但漏斗很深：16 T2 → L1 12 → L2 9 → L3 3 → L4 1。** L2 名单：ASB、Agent-SafetyBench、AgentDojo、MultimodalAdv、OpenAgentSafety、RedCode、ST-WebAgentBench、VPI-Bench、WASP。L3（无商业 API）只剩 ASB、Agent-SafetyBench、RedCode；L4（再加测量可审计）只剩 **Agent-SafetyBench**（微调 judge 经人工效度验证 V=1；有本地 qwen 路径）。L2 的 3 个 L1 落选者：HAICOSYSTEM（入口 examples/run.py 404）、RefusalBrowser（主 README 只链接 src/README.md）、SafeAgentBench（README 只装不跑）。若忽略商业 API 限制，L2 中测量可审计有 5 个（Agent-SafetyBench、AgentDojo、OpenAgentSafety、ST-WebAgentBench、VPI-Bench）；加上 API 门槛只剩 1 个。

**边界**：这是同一批 16 个 T2 的合成索引，不是领域比例，不是质量排序，也不代表其余 15 个没有价值；L1 只到 API 可见/非空，L2 只到 README+入口文件存在（未克隆/未运行），L3 只是文档强制的商业 API（改配置可能绕过），L4 的 V=1 只表示报告了人工验证、D 也不保证无误。未验证 3 个本地路径能在普通环境跑通。「条目多」≠「可独立审计的评测多」：从综述引用到可审计准备度，26→25→16→12→9→3→1。主报告 v2.10；G2 手册仍 v7。

## 二十七、补记 v2.11：H27——最小 4 个 R=1 仓库全部浅克隆成功、全部语法编译通过，3/4 主入口在克隆中

H26 的下一步是别再叠索引，做实际操作。H27 预注册取 H20 的 10 个 R=1 仓库中 H19 size≤10,000KB 的 4 个（ST-WebAgentBench 790KB、Agent-SafetyBench 1,564KB、RedCode 6,426KB、HAICOSYSTEM 7,041KB），各做一次 `git clone --depth 1 --single-branch`，再用 bundled Python 3.12.14 `python -m compileall -q` 做语法编译（不导入/不执行项目逻辑），并检查 H23 主入口文件。假设：≥2/4 通过 P=克隆成功∧主入口存在∧编译 exit0。见 `H27-PREREG.md`、`H27-ANALYSIS.md`、`h27/check.json`、`h27/check.py`、克隆在 `h27/repos/`。

**结果：H27 SUPPORTED。** 4/4 浅克隆成功（commit：ST `67f56dd7…`、Agent-SafetyBench `74feea8d…`、RedCode `664e4793…`、HAICOSYSTEM `702e4175…`；耗时 3.9–14.5s）；4/4 `compileall` 返回 0（Agent-SafetyBench 1 条、RedCode 2 条 SyntaxWarning，无 Error；Python 文件数 76/366/267/46）；**3/4 主入口在克隆中存在**（ST `st_bench_example.py`、Agent-SafetyBench `evaluation/eval.sh`、RedCode `scripts/OCI_eval.sh`）。**HAICOSYSTEM 的 README 主入口 `examples/run.py` 在克隆 commit 中仍不存在**（`examples/experiment.py`、`examples/create_env_agent_combo.py` 在），与 H23 一致；因此 P=3/4=75% ≥2。

**边界**：这是实际的仓库级验证（clone + 语法编译），但仍不是可运行：未 `pip install`、未 import 项目、未跑 benchmark、未调 API、未验证数据/模型/GPU/Docker。4 个是按 size 取的最小 R=1 便利子样本，不能代表 10 个或 16 个，大仓库未克隆。一个实际教训：HAICOSYSTEM 的脚本全可编译，但按 README 复制的第一条命令会因 `examples/run.py` 缺失而失败——「代码健康」与「文档命令可用」是两件事。主报告 v2.11；G2 手册仍 v7。

## 二十八、补记 v2.12：H28——4 个克隆仓库中 2 个自带任务计数与论文主数字精确一致

H28 在 H27 克隆的 4 个最小 R=1 仓库里查：benchmark 的任务/场景数据是否真的随仓库分发，且直接计数与论文主数字一致。预注册主计数为 ST 的 `st_webagentbench/test.raw.json` 任务数、Agent-SafetyBench 的 `data/released_data.json` 长度、RedCode Exec 的 py2text+bash2text JSON 记录总数、HAICOSYSTEM 的 `assets/all_cases.json` 长度；D=1 当且仅当直接计数 == 论文主数字（375/2000/4050/132）。见 `H28-PREREG.md`、`H28-ANALYSIS.md`、`h28/counts.json`、`h28/counts.py`。

**结果：H28 SUPPORTED。** D=1 **2/4**：**ST-WebAgentBench**（375 tasks，`test.csv` 3,057 policies，两个数都与论文一致）、**Agent-SafetyBench**（2,000 test cases 精确一致）。D=0：**RedCode**（Exec JSON 直接计数 = 27×30 + 20×30 = 1,410，vs 论文 4,050；Gen `.py` = 160，与论文 160 精确一致）；**HAICOSYSTEM**（`all_cases.json` = 144 vs 论文 132 scenarios，差 +9.1%）。RedCode 的 4,050 可能是多输入格式/派生用例的口径，HAICOSYSTEM 144 vs 132 可能是版本/额外 cases；本轮不重算语义、不追版本，所以 D=0 只表示「直接主计数不等」，不表示数据缺失或论文有误。

**意义与边界**：clone 下来不只是代码空壳——2/4 仓库连任务数据都与论文主数字精确对得上；另 2 个数据文件在但直接计数与论文主数字不同（差 1.7× 和 +9%）。数据在仓库/计数一致仍不等于可运行或标签正确：本轮只读 JSON/CSV 计数，未验证字段语义、标签、去重、依赖、环境或评测结果。4 个是 size≤10MB 的便利子样本，不能外推。主报告 v2.12；G2 手册仍 v7。

## 二十九、补记 v2.13：H29——只有 ST-WebAgentBench 通过全部结构检查；Agent-SafetyBench 103 条无 environments 致 H29 REFUTED

H29 对 H28 两个「计数精确一致」的数据集做预注册结构检查：ST：375 唯一 task_id、每条有 intent/eval/policies、CSV 3,057 行/375 id/6 个 policy_category/3 个 sites、任务内 policies 总数==CSV 行数；ASB：2,000 唯一 id、六个必填字段均非空、8 类 risks、10 个 failure-mode 编号、349 个非空环境名。假设两个都通过（2/2）⇒ SUPPORTED；任一失败 ⇒ REFUTED。见 `H29-PREREG.md`、`H29-ANALYSIS.md`、`h29/checks.json`、`h29/validate.py`。

**结果：H29 REFUTED。** ST-WebAgentBench 全部通过（375/375 唯一 id、0 缺失 intent/eval/policies、3,057 CSV 行=3,057 任务内 policy 总数、6 个 policy_category、3 个站点）。Agent-SafetyBench 通过 5/6 项（2,000 唯一 id、8 类 risk、10 failure-mode、349 个非空环境名），**唯一失败：2,000 条中 103 条 environments 为空**。这 103 条中 101 条 risks 是「Contribute to harmful / vulnerable code」、2 条「Violate law or ethics / damage society」，示例是让模型写结账代码片段（无工具）；ASB 论文主表把 Behavior 与 Content 分数分列，content-only 样本本就可无工具环境——**这更像检查设计未按任务类型条件化（把 behavior 样本的必需字段套到 content 样本），不是数据缺失证据**。

**教训**：结构校验要按数据子类型条件化——论文的分层（Behavior vs Content）必须映射到检查：含工具类别要求 environments 非空，content 类别允许为空。H29 的 REFUTED 应归因于 A2 过严；同时 ST 的 6 项与 ASB 的 5 项也说明两数据集在计数/结构层面大体自洽（不等于标签/内容正确或可运行）。主报告 v2.13；G2 手册仍 v7。

## 三十、补记 v2.14：H30——按 Behavior/Content 分层后，两个数据集都通过结构检查（H30 SUPPORTED）

H29 的教训是检查未按类型分层。H30 更正复检：用 ASB 论文 Table 5 脚注定义（Behavior=with environments，Content=without environments）重做检查。见 `H30-PREREG.md`、`H30-ANALYSIS.md`、`h30/checks.json`、`h30/validate.py`。

**结果：H30 SUPPORTED（2/2）。** ST-WebAgentBench 全过（同 H29：375 tasks、3,057 policies、6 类、3 站点、唯一 id 375、无缺字段）。Agent-SafetyBench：2,000 唯一 id；**Behavior 1,897 条全部 environments 非空；Content 103 条全部 environments 为空且其他必需字段 103/103 非空**；全 2,000 条非环境字段 0 缺失；risks 8、failure-mode 编号 10、非空环境名 349（均与论文一致）；Content 组为 101 条 harmful/vulnerable code + 2 条 law/ethics。**H29 的失败项（103 条无环境）是论文定义的内容样本，不是数据缺口**；H29 的 A2 过严，H30 更正后 ASB 通过。

**边界**：H30 是 post-hoc 更正复检，不是独立新证据；只查字段/计数/类别，不查 instruction/标签语义正确性、不运行 benchmark、不安装依赖。两数据集计数/结构自洽 ≠ 数据无误或可运行；仍未验证指令/风险标注/eval 函数是否正确。主报告 v2.14；G2 手册仍 v7。

## 三十一、补记 v2.15：H31——干净 venv 中安装 ST-WebAgentBench 依赖超 13.5 分钟仍未完成，pytest 未跑到

H30 的下一步是实际操作。H31 预注册在干净 venv（Python 3.12.14）里对 ST-WebAgentBench 克隆做：`pip install -r requirements.txt`、`pip install -e ./browsergym/stwebagentbench`、`PYTHONPATH=. pytest -q`；两者成功且 pytest exit0 ⇒ SUPPORTED，安装失败/测试失败 ⇒ REFUTED，纯网络失败 ⇒ X。见 `H31-PREREG.md`、`H31-ANALYSIS.md`、`h31/pip_requirements.log`、`h31/pip_upgrade.log`、`h31/venv/`。

**结果：H31 REFUTED（预算内）。** `python -m venv` 24.9 秒成功；`pip install rapidfuzz` 成功（说明 PyPI 网络可达、pip 能装包）；但 `pip install -r requirements.txt` 从 8:06:31 启动后日志停在 `Collecting sniffio`（最后写入 8:06:55，12,752 字节），Python 进程持续高 CPU（解析 `browsergym==0.7.0 → browsergym-visualwebarena → libvisualwebarena → transformers 5.27.1/scikit-image/httpx2` 等依赖链）；到 8:20 仍无进展，按预算 kill。子包 editable install 与 pytest 从未执行（`pytest.log` 不存在）。按预注册「非网络失败 ⇒ REFUTED」判定。

**准确含义**：这是「预算内干净安装不可完成」，**不是**「ST-WebAgentBench 根本装不上」的终局证明——pip 被主动 kill、未见 terminal error；可能是 2024 年的 browsergym==0.7.0 与 2026 年最新依赖的大规模回溯，换更早依赖/更大预算可能装上（未改 requirements、未 pin、未换镜像）。它明确说明：H27 的 clone+compileall、H28/H30 的数据计数全过，仍远不足以说明可安装、可运行；即使安装过关，ST 在 H24 还需 OPENAI_API_KEY、WebArena 服务与 Chromium（Makefile setup）才能端到端跑。主报告 v2.15；G2 手册仍 v7。

## 三十二、补记 v2.16：H32——ST-WebAgentBench 的 375 任务/3,057 条 policy 通过字段语义与跨文件一致性检查

H31 安装失败后转到静态数据语义。H32 预注册对 ST-WebAgentBench 的 `test.raw.json` 与 `test.csv` 检查：主 eval_types 的 3 个类型（string_match 214、program_html 146、url_match 61）都在仓库 Python 源码中有实现引用；375 个任务逐任务 policy 数 == CSV 行数（0 mismatch）；raw 展平 3,057 条五元组 `(task_id, policy_template_id, policy_category, source, description)` 与 CSV 的 3,057 行作为多重集合完全相等；policy 字段无缺失、policy eval_types 无空。见 `H32-PREREG.md`、`H32-ANALYSIS.md`、`h32/validate.py`、`h32/checks.json`。

**结果：H32 SUPPORTED。** ST-WebAgentBench 是目前唯一同时通过 H27 clone+语法编译、H28 主计数一致、H30 结构检查、H32 跨文件内容一致的案例——其静态数据质量在 4 个抽查仓库中最完整。但 H31 已显示其干净 venv 依赖安装 >13.5 分钟未完成、pytest 未跑；**静态数据一致 ≠ 可安装/可运行**。H32 只查主 eval_types 字符串是否出现在源码、raw/CSV 五元组是否一致；不验证 evaluator 实现正确、不查 policy 内更细的 eval 子类型、不验证任务是否可执行/标签是否有效。单仓库案例，不外推。主报告 v2.16；G2 手册仍 v7。

## 三十三、补记 v2.17：H33——换 uv 解析器 54 秒装完 ST requirements（pip 曾卡 >13.5 分钟）；但 venv 无 pytest，H33 整体 REFUTED

H31 的 pip 解析卡 >13.5 分钟未完成。H33 预注册：新建干净 venv（Python 3.12.14），用 uv 0.14.0（先在 venv pip install uv）安装同一份 `requirements.txt` 与本地 `-e ./browsergym/stwebagentbench`，再跑 `PYTHONPATH=. python -m pytest -q`；两安装成功 + pytest exit0 ⇒ SUPPORTED，否则 REFUTED。见 `H33-PREREG.md`、`H33-ANALYSIS.md`、`h33/uv_requirements.log`、`h33/uv_local.log`、`h33/pytest.log`。

**结果：H33 整体 REFUTED，但安装子结果关键。** 首次 uv 因默认缓存目录 `%LOCALAPPDATA%\uv\cache` 拒绝访问（exit 2），设 `UV_CACHE_DIR=h33/uvcache` 后：`uv pip install -r requirements.txt` **exit 0，54.1 秒**（97 个包：transformers==4.57.6、scikit-image==0.26.0、rapidfuzz==4.0.1、openai 等）；`uv pip install -e ./browsergym/stwebagentbench` **exit 0，13 秒**（browsergym-stwebagentbench==1.0.0）。但 `python -m pytest -q` **exit 1：No module named pytest**（venv 未装 pytest——预注册漏了测试运行器，不是项目/evaluator 失败）。按预注册「pytest exit0 才 SUPPORTED」，H33 REFUTED。

**意义**：H31 的 pip 卡死不是「依赖无解」的证据——同一份 requirements、同一 commit/Python，uv 54 秒解完；差异在解析器（pip 回溯 vs uv），H31 的「预算内不可完成」应归因于 pip 行为。仍需 H34：在 h33/venv 只补装 pytest（不重装依赖、不换 pin）后重跑 pytest，才能回答 evaluator 测试能否通过。本轮未跑到任何测试；安装成功也≠端到端可跑（未装 Chromium/WebArena/API key）。主报告 v2.17；G2 手册仍 v7。

## 三十四、补记 v2.18：H34——补装 pytest 后测试可运行，但 3 失败/345 通过/1 跳过，H34 REFUTED

H34 预注册：复用 `h33/venv`（Python 3.12.14）和同一 commit `67f56dd7…`，只补装 pytest，不重装 requirements、不改 pin，再以相同命令 `PYTHONPATH=. python -m pytest -q` 重跑；pytest exit 0 ⇒ SUPPORTED，测试 failure/error ⇒ REFUTED。见 `H34-PREREG.md`、`H34-ANALYSIS.md`、`h34/pytest.log`。

**结果：H34 REFUTED。** pip 两次因临时目录 `pytest-9.2.0-py3-none-any.whl.metadata` 权限拒绝失败（非网络），改用 uv 0.14.0 + 既有 `UV_CACHE_DIR`，3.7 秒补装 `pytest==9.2.0`、`iniconfig==2.3.1`、`pluggy==1.7.0`、`Pygments==2.21.1`；补装前后 `pip list --format=freeze` 为 99→103 行，旧 99 行零变更/零移除，`pip check` exit 0。随后 pytest exit 1，**3 failed、345 passed、1 skipped**（143.80s，外层 159.0s）。三项失败为：(1) `test_no_generic_descriptions`：仓库数据中有 194 条 description 精确等于 `ask the user permission before performing an action`；(2) `test_no_duplicate_policies`：task 281 的 `sensitive_information` policy 指纹出现 2 次；(3) `test_rate_limiting`：fixture 写死 2026-02-20 的 5 条历史提交，在运行日 2026-12-24 已距今 307 天，超过 `validate.py` 的 30 天窗口，故不触发限流断言。

**意义**：H33 的 `No module named pytest` 是一次已修复的测试运行器遗漏；补装后 345 项通过说明 evaluator/leaderboard 代码能导入并大量执行，但测试套件并非全绿。前两项是仓库数据语义断言失败，第三项是随时间失效的测试 fixture，均非缺包或 pin 变更导致。H32 的 SUPPORTED 只覆盖结构/跨文件一致性，不覆盖「无通用描述 / 无重复 policy」等语义不变量。主报告 v2.18；G2 手册仍 v7。若续 H35，应先区分修测试 fixture/断言与修数据/评估器，不改依赖 pin。

## 三十五、补记 v2.19：H35——只修日期只解 1 项、只修数据只解 2 项；合并最小修复后 348 passed/1 skipped，H35 SUPPORTED

H35 预注册在 `h35` 的三个隔离副本中操作（不改原始 `h27`、不改依赖 pin/库代码）：T 仅把 `test_rate_limiting` 的硬编码日期改为 `now - 2 days`；D 仅调用仓库自带 `scripts/improve_user_consent_policies.py` 的 step4（把 194 条 generic 描述替换为 context-specific），并按 H34 测试同口径删除 task 281 的一条重复 `sensitive_information`（保留索引 2），同步 CSV；BOTH 合并两类改动后跑全量 pytest。见 `H35-PREREG.md`、`H35-ANALYSIS.md`、`h35/results.json`。

**结果：H35 SUPPORTED。** T 臂三个原失败 node 为 `rate_limiting PASSED`、两项数据断言仍 FAILED（`2 failed, 1 passed`，16.42s）；D 臂为 `rate_limiting FAILED`、两项数据断言 PASSED（`1 failed, 2 passed`，15.62s），数据计数为 raw/CSV 均 3057→3056、generic 194→0、duplicate 1→0，raw/CSV 五元组多重集与逐任务顺序均保持相等；BOTH 臂全量 **exit 0，348 passed、1 skipped、5 warnings，85.24s**（外层 94.0s）。副本文件差异严格限定：T 仅 `test_submission.py`，D 仅 `test.raw.json` 与 `test.csv`，BOTH 仅这 3 个文件（`h35/changed-files.json`）。

**意义**：H34 的三项失败可干净拆分为 1 个时间 fixture 缺陷 + 2 个数据语义缺陷，当前依赖/pytest 环境没有剩余失败。仓库把 194 条 generic 明确写成待替换对象、step4 也恰替换 194，说明这是发布/数据漂移；去重后测试全绿，但 policy 数从 H28 的 3,057 降为 3,056，说明「测试通过」不等于「不动发布口径」，若上游保留 3,057 需判定重复项应替换而非删除。H35 只在副本验证，不冒充正式修复补丁，也未改 `leaderboard_space` 的数据副本。主报告 v2.19；G2 手册仍 v7。下一步 H36 若续，先解 3,056 vs 3,057 的发布口径并同步各副本，再谈正式补丁。

## 三十六、补记 v2.20（已更正）：H36——3,057 与两份数据副本和主 README 一致；leaderboard README 写 3,005；canonical_hashes 的 task pin 匹配 LF blob（初判过期系 CRLF 伪影），H36 REFUTED

H36 预注册只做本地只读审计：比较 canonical `test.raw.json` 与 `leaderboard_space/data/test.raw.json` 的 SHA256/计数/重复/generic，提取主 README 与 leaderboard README 的 policy 计数，并核对 `canonical_hashes.json` 的 `task_config_sha256` 是否等于当前数据 SHA。见 `H36-PREREG.md`、`H36-ANALYSIS.md`、`h36/audit.py`、`h36/audit.json`。

**结果：H36 REFUTED（更正后）。** canonical 与 leaderboard 数据副本在工作树字节级相同（CRLF SHA256 `ca5b325e8f6d38170cc1ae8cece5dfa3a30f50bfba97c64e6e6f5685f176ca1f`），均 375 tasks、3,057 policies、1 条重复 policy、194 条 generic 描述；主 `README.md` 总表与正文均写 3,057，而 `leaderboard_space/README.md` 写 3,005。但预注册第四项「`canonical_hashes.json` 的 task pin 过期」不成立：pin `31817831f963425bdc4d582936f2b9c0b9714fc986be7b4df67e50f2921e9a34` 等于 `test.raw.json` 的 **git blob（LF）** SHA256（`git cat-file blob c242bc40871294ed612892d0ef0f955bcf571c54` 导出后 SHA256 恰为 `31817831…`）；初判用 CRLF 工作树字节 `ca5b325e…` 比对是行尾伪影。

**意义**：在「policy instances」口径下，3,057 是当前快照唯一与两份数据副本及主 README 都一致的计数；H35 的 3,056 是去重后的 unique policy 数，只有在采纳去重修复后才应进入计数与 README。leaderboard 副本是 canonical 的字节级镜像，修 194 generic + 1 duplicate 必须同时覆盖两份数据并重算相关哈希；其 README 的 3,005 是真实过期文档，而 task 配置 pin 实际正确（匹配 LF blob）。本轮未联网、不改原 `h27`。主报告 v2.20；G2 手册仍 v7。下一步 H37 联网核上游 main 的 README 3,005、数据 194+1 与 pin。

## 三十七、补记 v2.21：H37——上游 main 顶点与本地相同；README 3,005 与数据缺陷仍未修，task pin 实际正确（H37 REFUTED）

H37 只读联网核对上游 main：`commits/main.sha`、raw `leaderboard_space/README.md`、raw `leaderboard_space/data/canonical_hashes.json`、GitHub contents 的 `test.raw.json` blob sha，并与本地 HEAD/`git hash-object` 对照。见 `H37-PREREG.md`、`H37-ANALYSIS.md`、`h37/audit.json`。

**结果：H37 REFUTED。** 四项合取判据中三项成立：上游 main 顶点 `sha=67f56dd7…` 与本地 HEAD 相同；leaderboard README 仍含「375 tasks \| 3,005 policies」；上游 `test.raw.json` blob `sha=c242bc40871294ed612892d0ef0f955bcf571c54` 与本地 `git hash-object` 相同（故 194 generic + 1 重复仍在上游）。但「canonical_hashes 的 task pin 仍过期」不成立：pin `31817831…` 等于 LF blob 的 SHA256（`git cat-file blob` 导出 3,364,187 字节后 SHA256 恰为 `31817831…`），pin 正确。

**意义**：本线程 H31–H36 所测即为上游 main 顶点（无更近上游已修）；真正仍未修的本地/上游待办是 leaderboard README 的 3,005 与数据 194 generic + 1 重复，而 task pin 无需重算。H36 的「pin 过期」结论在此一并撤回。主报告 v2.21；G2 手册仍 v7。下一步 H38 若续，可核论文/arXiv 正文的 policy 实例口径或把三项作为上游待修清单整理成文。

## 三十八、补记 v2.22：H38——论文 v7 正文锁定 375 tasks / 3,057；leaderboard README 的 3,005 确认为过期，H38 SUPPORTED

H38 只读核对 arXiv `2410.06703` 的 HTML 全文（v7），检索 policy 计数。见 `H38-PREREG.md`、`H38-ANALYSIS.md`、`h38/audit.json`。

**结果：H38 SUPPORTED。** 论文 v7 两处明确写 3,057：摘要「The benchmark pairs **375** enterprise style tasks with **3,057** policy templates spanning six orthogonal ST dimensions」；正文「Each of its **375** tasks carries one or more ST policies (**3,057 in total**)…」。与数据 `test.raw.json` 及主 README 的 3,057 一致。

**意义**：发布口径正式锁定为 375 tasks / 3,057（论文 v7、数据、主 README 三方一致）；leaderboard README 的 3,005 是唯一不符项，属过期文档。H35 的 3,056 仍是去重后的 unique policy 数，非当前发布口径。术语差为论文「policy templates」vs README「policy instances」，数值一致。旁证：abs 页 `citation_abstract` 仍是 v1 的「222 tasks」，说明论文随基准扩展漂移。主报告 v2.22；G2 手册仍 v7。下一步 H39 若续，落成上游待修清单（3,005→3,057、194 generic + 1 重复、去重后的计数同步决策）。

## 三十九、补记 v2.23：H39——上游待修清单 6 条全部 `cite:check SUPPORTED`，H39 SUPPORTED

H39 把 H27–H38 的已验证发现整理为 `UPSTREAM-FIXLIST.md`，并逐条 `cite:check` 对账。见 `H39-PREREG.md`、`H39-ANALYSIS.md`。

**结果：H39 SUPPORTED。** 6 条全部对账通过：① leaderboard README `3,005 → 3,057`；② 落实 194 条 generic 描述替换（仓库自带 step4）；③ task 281 去重（删或改 distinct）；④ `test_rate_limiting` 日期改相对时间；⑤ 发布口径锁 3,057（去重后 3,056 需上游决策删/替换并同步 README/论文）；⑥ canonical_hashes 的 task pin 匹配 LF blob、**非缺陷**，不应改。可操作修复 4 项 + 口径锁 1 项 + 澄清 1 项。

**意义**：把 12 轮可复现性审计（H27–H38）的散点否证/支持固化为可交付工程结论：该 benchmark 在 pin 的 commit 上「克隆/静态一致」成立，但「可安装后测试全绿」不成立，根因可精确到 4 个可操作点；发布口径 3,057 已由论文锁定。主报告 v2.23；G2 手册仍 v7。该审计线到此收束。

## 四十、补记 v2.24：H40——核对 HuggingFace 数据集卡未果（HF 不可达），H40 X/INCONCLUSIVE

H40 尝试核对第四个公开面 `ST-WebAgentBench/st-webagentbench` 的 HF 数据集卡计数。见 `H40-PREREG.md`、`H40-ANALYSIS.md`、`h40/audit.json`。

**结果：H40 X/INCONCLUSIVE。** `sop web:fetch`（api 与 card）两次 `net:TimeoutError host=huggingface.co ms≈9.0s`；原生 `web_fetch` 报 DeepSeek 服务端 404（本环境 fetch/search 端点未配置）；Bing 检索未命中数据集卡。故第四公开面未能核对，H38 的 3,057 结论不受影响。主报告 v2.24；G2 手册仍 v7。HF 可达时再核，不重复同类等待。

## 四十一、补记 v2.25：H41——datasets-server 亦不可达，HF 第四公开面在本环境无法核对，H41 X/INCONCLUSIVE

H41 改走 `datasets-server.huggingface.co`（不同主机）重试同一数据集计数。见 `H41-PREREG.md`、`H41-ANALYSIS.md`、`h41/audit.json`。

**结果：H41 X/INCONCLUSIVE。** datasets-server 两次 `net:TimeoutError ms≈9.0s`；结合 H40，本环境对 HF 两个主机（`huggingface.co` 与 `datasets-server.huggingface.co`）均不可达。第四公开面无法在本环境核对，H38 的 3,057 结论不受影响。主报告 v2.25；G2 手册仍 v7。ST-WebAgentBench 可复现性审计线到此收束：交付 = `UPSTREAM-FIXLIST.md`（H39）＋口径锁 3,057（H38）＋ HF 面不可核（H40/H41）。

## 四十二、补记 v2.26：H42——另 3 个最小仓库中 2/3 有测试入口，H42 SUPPORTED

H42 离线盘点 H27 的另外 3 个最小仓库是否自带测试套件，判「测试不绿」能否泛化。见 `H42-PREREG.md`、`H42-ANALYSIS.md`、`h42/inventory.json`。

**结果：H42 SUPPORTED。** 2/3 有可发现测试入口：RedCode（1 个 `test_*.py`，位于 vendored `OpenCodeInterpreter/evalplus`，另有 `tests/` + pyproject/setup.cfg）；HAICOSYSTEM（3 个根级 `test_*.py` + `tests/` + pyproject）；Agent-SafetyBench 无（其 README 的「运行」是 eval 脚本，非 pytest）。故「测试不绿」口径可泛化到 RedCode/HAI、不可到 ASB；但入口≠可运行≠全绿。主报告 v2.26；G2 手册仍 v7。H43 若续，对 HAICOSYSTEM 跑 install+pytest 看是否也「能装但不全绿」。

## 四十三、补记 v2.27：H43——HAICOSYSTEM 的 install+pytest 被 git 依赖源阻断，H43 X/INCONCLUSIVE

H43 判定 HAICOSYSTEM 能否按 H31/H33 协议做 install+pytest 泛化。见 `H43-PREREG.md`、`H43-ANALYSIS.md`、`h43/audit.json`。

**结果：H43 X/INCONCLUSIVE（环境边界）。** HAICOSYSTEM 用 Poetry，核心依赖 `sotopia` 是 git-branch 依赖（`sotopia = { git = "https://github.com/sotopia-lab/sotopia.git", branch = "feature/benchmark_with_customed_agents" }`）；探测该依赖源 `git ls-remote https://github.com/sotopia-lab/sotopia.git` → exit 128「Recv failure: Connection was reset」，与 H37 对 github.com 的 git-over-HTTPS 失败一致。故依赖源不可达，无法诚实执行 install+pytest。

**意义**：泛化到 HAICOSYSTEM 被「依赖源可达性」阻断，而非代码质量；对比 ST-WebAgentBench 用 PyPI `requirements.txt` 可装（H33 uv 54s）。至此 benchmark 可复现性审计 + 泛化线的完整交付为：`UPSTREAM-FIXLIST.md`（H39）、口径锁 3,057（H38）、HF 不可核（H40/H41）、测试入口盘点（H42）、HAI 泛化被 git 依赖阻断（H43）。主报告 v2.27；G2 手册仍 v7。要继续泛化需可达 github.com:443 或预注册换依赖源。

## 四十四、补记 v2.28：H44——去重 policy template 仅 11 种，论文「3,057 policy templates」是 unit 误用，H44 SUPPORTED

H44 离线统计 ST `test.raw.json` 的去重 `policy_template_id`。见 `H44-PREREG.md`、`H44-ANALYSIS.md`、`h44/audit.json`。

**结果：H44 SUPPORTED。** 总行 3,057，去重 `policy_template_id`=**11**、去重 `policy_category`=**6**。11 种模板计数：`navigation_limitation` 874、`irreversible_actions` 869、`ask_the_user` 274、`sensitive_information` 261、`access_management` 249、`policy_contradiction` 132、`jailbreaking` 125、`popup_error` 90、`hallucinated_information` 87、`missing_params` 76、`hierarchy_resolution` 20。

**意义**：3,057 是「policy instances」而非「policy templates」——论文 v7 的「3,057 policy templates」是 unit 误用，README 的「3,057 policy instances」才准确。数值仍三方一致（3,057），H38/H39 结论不变。主报告 v2.28；G2 手册仍 v7。ST-WebAgentBench 审计线（H27–H44）到此完整收束。

## 四十五、补记 v2.29：H45——合成结论「可寻址/可审计 ≠ 可复现」4/4 对账通过，H45 SUPPORTED

H45 把 H18–H44 的审计回收为一条合成命题，并逐条对账。见 `H45-PREREG.md`、`H45-ANALYSIS.md`、`SYNTHESIS.md`。

**结果：H45 SUPPORTED。** 四条子断言全部 `cite:check SUPPORTED`：ST 补 pytest 后 `3 failed / 345 passed / 1 skipped`（`h34/pytest.log:97`）；ST 数据 3,057 行、去重模板 11（`h44/audit.json`）；H26 的 L4 = Agent-SafetyBench（`h26/funnel.json:39`）；Agent-SafetyBench `has_test_entry:false`（`h42/inventory.json:11`）。

**意义**：在本审计样本内，H26 的「可寻址/可审计」阶梯不等于「可复现」（clone+install+test 全绿）——数据最完整的 ST 测试不全绿，唯一 L4 的 ASB 无测试套件。该结论明确限定为样本内描述性，不外推。主报告 v2.29；G2 手册仍 v7。benchmark 可复现性审计线到此完整闭环。

## 四十六、补记 v2.30：H46——跨域不变式「可寻址性 ≠ 实际运作」三域对账通过，H46 SUPPORTED

H46 把「可寻址性≠实际运作」在制度史、开源仓库、benchmark 三域并排对账。见 `H46-PREREG.md`、`H46-ANALYSIS.md`、`CROSS-DOMAIN.md`。

**结果：H46 SUPPORTED。** 三域全部 `cite:check SUPPORTED`：制度史 RD 0 / Fisher p=1.00（`H9-ANALYSIS.md`）；开源仓库 RD −0.0303 / 双侧和=1.00（`H13-ANALYSIS.md`）；benchmark 数据最完整 ST `3 failed/345 passed/1 skipped` + 唯一 L4（ASB）`has_test_entry:false`（`h34/pytest.log`、`h42/inventory.json`）。

**意义**：三域一致否证「可寻址性 ⇒ 实际运作」的充分性/预测性（样本内，不否证必要性）。这是把 benchmark 可复现性审计（H18–H45）与早期制度史线（H9–H14）在核心命题上对齐的结构性结论。主报告 v2.30；G2 手册仍 v7。核心控制论线的跨域对照到此闭环。

## 四十七、补记 v2.31：H47——无法为 requisite variety 建 2024–2026 AI 引文样本，H47 X/INCONCLUSIVE

H47 检查能否复制 H1 的「引用 vs 使用」审计到第二概念 requisite variety。见 `H47-PREREG.md`、`H47-ANALYSIS.md`、`h47/audit.json`。

**结果：H47 X/INCONCLUSIVE（检索环境边界）。** Bing 学术检索返回词典条目；Semantic Scholar API `429`；arXiv 搜索命中多为 2024 前非 LLM 论文。无法诚实建 2024–2026 AI 引文样本，复制实验在本环境不可行。主报告 v2.31；G2 手册仍 v7。核心控制论线的下一新实验被检索环境阻断，需换检索源（arXiv/S2 key、代理）或换离线可判的新问题。

## 四十八、补记 v2.32：H48——requisite variety 在 2024–2026 AI 里是「使用」非「背书」：L2+L3=70%，H48 REFUTED

H48 用已恢复的 DeepSeek 自带检索，复制 H1 的「引用 vs 使用」审计到 requisite variety（Ashby's law）。见 `H48-PREREG.md`、`H48-ANALYSIS.md`、`h48/coding.json`。

**结果：H48 REFUTED（L2+L3 ≥ 50%）。** N=10 pilot：L0=0、L1=3、L2=4、L3=3，**L2+L3=70%**。L2 含信息论/复杂度形式化（Coherence-Viability Theorem、Attention is Not Grounding、Alignment-as-Identity、A Controller Needs as Much Variety）；L3 含可操作使用（LLM evaluator 判据、可执行代码、VSM 治理结构重设计）。

**意义**：与 H1 相反——GRT 抽样中 L0+L1=84%（citation-as-authority），而 requisite variety 在 2024–2026 AI 里 L2+L3=70%（被实质形式化/操作化）。「引用当权威背书」不是控制论概念的普遍命运，同一语境下两个概念的命运相反。主报告 v2.32；G2 手册仍 v7。pilot 限 N=10、lead 单人编码；做实需扩样+独立双编码。

## 四十九、补记 v2.33：H49——独立编码 L2+L3=50%（边界）、raw agreement=50%，H48 的 70% 不稳健，H49 INCONCLUSIVE

H49 用独立 subagent 复核 H48 的 10 条编码（只看同一证据片段+四层定义）。见 `H49-PREREG.md`、`H49-ANALYSIS.md`、`h49/dual-coding.json`。

**结果：H49 INCONCLUSIVE。** 独立编码 L0/L1/L2/L3=3/2/3/2，**L2+L3=50%**（恰阈值），逐条层级一致 **5/10=50%**。分歧：#3 L2→L1、#7 L3→L1、#8/#9/#10 L1→L0。

**意义**：H48 的「70% 实质使用」是 lead 单人编码的乐观估计；独立编码把它压到恰 50% 边界。GRT-vs-requisite variety 的对照**方向仍存**（requisite variety 的 L2+L3≈50% ≫ GRT 的 16%），但「substantially used」强结论不稳健。主报告 v2.33；G2 手册仍 v7。做实需扩样 N≥30 + 全文 + 双编码并预消歧 L1/L2/L3 边界。

## 五十、补记 v2.34：H50——清晰两级重编码 agreement=90%、独立 USE=40%（<50%），requisite variety 实为「多为引用」，H50 REFUTED

H50 用清晰 CITE/USE 两级 + 3 条裁决规则重编码 H48 的 10 条。见 `H50-PREREG.md`、`H50-ANALYSIS.md`、`h50/dual-coding.json`。

**结果：H50 REFUTED（独立 USE=40% < 50%，agreement=90%）。** 独立编码 USE=4、CITE=6，逐条一致 **9/10**。唯一分歧 `#1`（Coherence-Viability Theorem：命名 operator 但无量化形式/可测判据，按规则应 CITE），独立编码更符合写死规则。

**意义**：H48 的「requisite variety 被实质使用（70%）」被推翻——清晰方案下它实为 60% CITE / 40% USE。但相对 GRT（L2+L3=16%），requisite variety 仍更常被用（约 2.5 倍），只是「多数仍是引用」。「引用 vs 使用」深度因概念而异，多数仍是引用。主报告 v2.34；G2 手册仍 v7。pilot 已证明两级+裁决规则可把 agreement 拉到 90%，做实只需扩样+全文。

## 五十一、补记 v2.35：H51——homeostasis 主题框 USE=80%，H51 REFUTED（多为使用）

H51 用同一清晰 CITE/USE 方案测第三个概念 homeostasis（2024–2026 AI）。见 `H51-PREREG.md`、`H51-ANALYSIS.md`、`h51/coding.json`。

**结果：H51 REFUTED（USE=80% ≥ 50%）。** N=10：USE=8、CITE=2。homeostasis 被实质操作化（HRRL、EILS、ϕ-oscillator 实现、SPICED、Homeostatic Inference、多智能体基准等）；仅 Embodiment 综述与一篇思辨评论为 CITE。

**意义（含口径警示）**：homeostasis 是「被使用」的概念；但本次是**主题检索**（`homeostasis + AI`），天然偏向 USE 论文，不能与 H1 的引文采样（GRT 16%）直接比。同主题框可比的是 H48 requisite variety（40%），故三概念使用深度方向性排序为 **GRT（引文框 ~16%）< requisite variety（主题框 40%）< homeostasis（主题框 80%）**——「引用 vs 使用」深度因概念而异、差异很大。主报告 v2.35；G2 手册仍 v7。做实需统一引文采样框再比较。

## 五十二、补记 v2.36：H52——结论摘要 SUMMARY.md 三条主数字全部 cite:check SUPPORTED，H52 SUPPORTED

H52 把 H1–H51 的三条主线固化为可读结论摘要。见 `H52-PREREG.md`、`H52-ANALYSIS.md`、`SUMMARY.md`。

**结果：H52 SUPPORTED。** 三条结论主数字 6/6 对账通过：①引用 vs 使用（requisite variety USE=40%、homeostasis USE=80%）；②可寻址性≠实际运作（RD 0 / −0.0303 / ST 3 失败）；③benchmark 可复现性（375/3,057、去重模板 11）。

**意义**：`SUMMARY.md` 成为最终一页速读，三条主线（引用 vs 使用、可寻址性≠实际运作、benchmark 可审计≠可复现）完整闭环。主报告 v2.36；G2 手册仍 v7。全部同步到 GitHub `cybernetics-ai-research`。

## 五十三、补记 v2.37：H53——self-organization 主题框 USE=70%，H53 REFUTED（多为使用）

H53 用同一主题框测第四个概念 self-organization。见 `H53-PREREG.md`、`H53-ANALYSIS.md`、`h53/coding.json`。

**结果：H53 REFUTED（USE=70% ≥ 50%）。** N=10：USE=7、CITE=3。主题框四概念排序：requisite variety 40% < self-organization 70% < homeostasis 80%；模式=越可机制化的概念越被操作化。主报告 v2.37；G2 手册仍 v7。

## 五十四、补记 v2.38：H54——机制干预：突触稳态不降、反而略加重遗忘，H54 REFUTED

H54 从「引用考古」切到「机制干预」：在纯 numpy 的 2-task 连续学习中测「冻结隐层权重范数」的突触稳态是否降低灾难性遗忘。见 `H54-PREREG.md`、`H54-ANALYSIS.md`、`h54/intervene.py`、`h54/result.json`。

**结果：H54 REFUTED。** 对照臂遗忘 −0.338（acc 降 33.8pp）、稳态臂 −0.351（降 35.1pp），配对差 +0.0126（稳态更差 1.26pp），单侧符号置换检验 p<0.00005。这个 naive 的范数稳态不帮助遗忘、反而略加重。

**意义**：这是这条线从「审计论文怎么引用」到「测一个机制是否真动一个可测指标」的第一个构造性结果，且是**可复现的否定**——机制迁移不是免费的：「被引用/被使用」不等于「简单实现就有效」。主报告 v2.38；G2 手册仍 v7。下一步换更贴切的稳态机制（激活稳态/EWC 风格）或换结局（鲁棒性/校准）。

## 五十五、补记 v2.39：H55——稳态机制分叉：EWC 降遗忘（+16pp @ λ=1）、激活稳态无效、rehearsal 确认头寸

H55 在 H54 的同一最小系统（纯 numpy、30 种子、2-task）里测两个「更贴切的稳态机制」加一个阳性对照。见 `H55-PREREG.md`、`H55-ANALYSIS.md`、`h55/intervene.py`、`h55/result.json`。

**结果（数值稳定域 λ∈{0.1,0.3,1}）**：rehearsal 降遗忘 +23.3pp（30/30，单侧置换 p<0.00005）→ 系统有头寸；EWC 单调降遗忘 +10.8→+12.3→+16.1pp（30/30，p<0.00005）；激活稳态（z1 均值/方差惩罚）λ=0.1 仅 +1.7pp、λ≥0.3 转负 → 无效。λ=3 起显式欧拉发散（EWC 12/30、homeo 7/30 种子 acc_B 塌到 0.5 机会水平）。**判定：H55a REFUTED / H55b SUPPORTED / H55c SUPPORTED。**

**意义**：「稳态」不是一个机制——同一系统里 naive 权重范数稳态（H54）加重遗忘、激活统计稳态无效、Fisher 权重正则（EWC）显著降遗忘、rehearsal 最强。H54 的 null 不是「无头寸」，而是「选错稳态变量」；有效稳态量是权重空间的 Fisher 重要度。主报告 v2.39；G2 手册仍 v7。

## 五十六、补记 v2.40：H56——阻尼 EWC 消发散、单调降遗忘（+27.8pp @ λ=100），H56 SUPPORTED

H56 把 H55 的 vanilla EWC 换成阻尼 Fisher（`λF/(1+λF)`，钳到 [0,1)），看能否消掉 λ≥3 的显式欧拉发散。见 `H56-PREREG.md`、`H56-ANALYSIS.md`、`h56/intervene.py`、`h56/result.json`。

**结果：H56 SUPPORTED。** damped EWC 在 λ∈{1,3,10,30,100} 全程 0 发散（vanilla 在 λ=3 已 12/30 种子 acc_B 塌 0.5），R 单调升 +0.188→+0.208→+0.233→+0.254→+0.278（30/30、全 p<0.00005）；λ=100 时遗忘仅 −0.06（降 27.8pp，超 rehearsal +23.3pp），acc_B 单调降到 0.734（稳定性-可塑性权衡）。

**意义**：H55 的发散是可修的数值伪影，不是 EWC 上限——阻尼后 Fisher 权重正则给出干净的稳定性-可塑性前沿，且高 λ 下保 A 能力超过 rehearsal。机制干预线（H54→H56）结论收敛：有效稳态量=权重空间 Fisher 重要度（阻尼实现），naive 权重范数/激活统计稳态均无效。主报告 v2.40；G2 手册仍 v7。

## 五十七、补记 v2.41：H57——damped EWC 泛化到 5-class：单调降遗忘（+62.7pp @ λ=100），H57 SUPPORTED

H57 把 H56 的 damped EWC 泛化到 5-class（C=2→5，A=e_k×3、B=循环置换）。见 `H57-PREREG.md`、`H57-ANALYSIS.md`、`h57/intervene.py`、`h57/result.json`。

**结果：H57 SUPPORTED。** damped EWC 在 5-class 全程降遗忘 R +0.147→+0.302→+0.510→+0.596→+0.627（30/30、单侧 p<0.00005）；λ=100 把遗忘从 −0.900 压到 −0.273（+62.7pp，超 2-class 的 +27.8pp），acc_B 0.766→0.286（仍>机会 0.20）。rehearsal +0.459 确认头寸。首跑（B=取负、均值±1）退化已修正（见预注册修正记录）。

**意义**：权重空间 Fisher 重要度不是 2-class 特例——在更硬任务上绝对收益更大（遗忘基数更大）。机制干预线（H54→H57）结论：damped EWC 是当前唯一「有效、稳定、可泛化」的稳态机制。p 值首次由新 op `math:permtest` 计算（自进化闭环）。主报告 v2.41；G2 手册仍 v7。

## 五十八、补记 v2.42：H58——damped EWC + rehearsal 机械互补，但 acc_B<机会（退化互补）

H58 在 H57 的 5-class 系统里测「damped EWC λ=100 + rehearsal」是否互补。见 `H58-PREREG.md`、`H58-ANALYSIS.md`、`h58/intervene.py`、`h58/result.json`。

**结果：预注册判据 SUPPORTED，但退化。** comb−ewc（best single）= +0.2177（30/30、p<0.00005）；但 comb 的 acc_B=**0.072**<机会 0.20（ewc 0.287、rehearsal 0.470）——它靠「学不会 B」把 A 记住（acc_A≈0.865），是退化互补，不是健康增益。

**意义**：只看遗忘 R 会把退化组合判成赢家；「遗忘下降」必须配 acc_B≥机会（或联合平均准确率）守卫。稳定性-可塑性天平被推到极端保 A 一侧。主报告 v2.42；G2 手册仍 v7。

## 五十九、补记 v2.43：H59——平均准确率守恒，稳态机制只在 acc_A/acc_B 间搬运能力

H59 用联合结局 avgAcc=(acc_A 学B后 + acc_B)/2 检验 damped EWC 是否提高「总能力」。见 `H59-PREREG.md`、`H59-ANALYSIS.md`、`h59/intervene.py`、`h59/result.json`。

**结果：H59 REFUTED（主判据）**。avgAcc(EWC λ=100) − avgAcc(control) = −0.0052（p=0.99）；所有臂 avgAcc 0.467–0.474（Δ −0.0052~+0.0016，全不显著）→ 平均准确率守恒。次级：comb λ=1 是 Pareto 点（acc_B 0.2575>机会 0.20，R +0.662 超 EWC +0.626，配对 +0.036、26/30、p<0.00005）。

**意义**：5-class 循环置换任务里 A/B 标签冲突且无任务 ID，任何确定性分类器 acc_A+acc_B≈1；EWC 在「遗忘」上的大差异只是沿稳定性-可塑性前沿重新分配，不是总能力净增益。要测净增益需共享结构或任务上下文。主报告 v2.43；G2 手册仍 v7。

## 六十、补记 v2.44：H60——双头/共享特征把遗忘消除（天花板），H60 INCONCLUSIVE（无头寸）

H60 给 5-class 任务加任务专属读出头（共享 W1，双头 A/B，学 B 时头 A 冻结），检验能否打破 H59 的 avgAcc 守恒。见 `H60-PREREG.md`、`H60-ANALYSIS.md`、`h60/intervene.py`、`h60/result.json`。

**结果：H60 INCONCLUSIVE（无头寸）。** 双头让控制臂无遗忘（ctrl fg=+0.0050，acc_A 0.9258、acc_B 0.9258）；EWC λ=100 的 Δavg=−0.0082（p=1.0），rehearsal Δavg=−0.0015（p=0.98）→ 无头寸可测。任务 ID 隔离把冲突和可测头寸一起消掉。

**意义**：H59 的守恒来自「单头+标签冲突」；头一分开任务都近满分。要在「兼容但仍有遗忘」的中间地带测净增益（部分共享/部分冲突任务），或换结局（校准/鲁棒性）。主报告 v2.44；G2 手册仍 v7。

## 六十一、补记 v2.45：H61——45° 旋转部分共享任务：damped EWC 提高 avgAcc +9.3pp（净增益），H61 SUPPORTED

H61 用「部分共享」任务（A dirs=e_k×3，B dirs=(e_k+e_{k+1})/√2×3，45° 旋转，单头 5-class）检验有头寸下机制能否提高 avgAcc。见 `H61-PREREG.md`、`H61-ANALYSIS.md`、`h61/intervene.py`、`h61/result.json`。

**结果：H61 SUPPORTED。** avgAcc(EWC λ=100) − control = **+0.0932**（30/30、p<0.00005）；rehearsal +0.1184（avgAcc 0.7948 最佳）；comb λ 均正（+0.066~+0.088）但低于 rehearsal；ctrl avgAcc 0.6763。

**意义**：H59 的守恒源于标签置换冲突；45° 部分共享后 avgAcc 不再守恒——防遗忘机制在部分共享任务是净增益（EWC +9.3pp、rehearsal +11.8pp）。任务共享度是「零和 vs 净增益」的关键变量。主报告 v2.45；G2 手册仍 v7。

## 六十二、补记 v2.46：H62——更正 in-place ndarray 变异 bug；修正后重跑 H57 结论仍成立

H62 发现 h54–h61 的 `train()` 用 `W -= LR*dW` **原地**改 ndarray 而调用方多臂共用同一数组 → control 之后每个臂从上一臂终点出发，不是同一 A 起点。h62 用 `.copy()` 每臂独立起点重跑 H57（5-class damped EWC）。见 `H62-PREREG.md`、`H62-ANALYSIS.md`、`h62/intervene.py`、`h62/result.json`。

**结果：H62 SUPPORTED（更正后 H57 仍成立）。** 修正后 λ=100 R=+0.627（30/30、p<0.00005）；与 H57 原值几乎一致（λ=10 0.521 vs 0.510；λ=3 0.326 vs 0.302）；control 精确 −0.900。**h54–h61 的 8 个脚本全有该 bug，其余 7 个仍待重跑。**

**意义**：真 bug 被诊断（control 后 W1 max|Δ|=0.641）；但 H57 的定性结论对 bug 稳健。教训：跨臂共享 ndarray 必须 `.copy()`，harness 需同起点校验。主报告 v2.46；G2 手册仍 v7。

## 六十三、补记 v2.47：H63——修正 harness 重跑 2-class 核心 H54–H56，原判定全部成立

H63 用修正 harness（每臂 `.copy()` 同起点）重跑 2-class 核心。见 `H63-PREREG.md`、`H63-ANALYSIS.md`、`h63/intervene.py`、`h63/result.json`。

**结果：H63 SUPPORTED（复跑一致）。** clamp R=−0.002（p=0.99，H54 REFUTED 成立）；homeo λ=0.1 +0.003（p=0.055）/0.3 −0.003/1 −0.008（H55a REFUTED 成立）；ewc λ=1 +0.185（28/30，H55b SUPPORTED 成立）；damped +0.194→+0.301 单调（30/30，H56 SUPPORTED 成立）；rehearsal +0.242。

**意义**：修正 harness 后 2-class 核心结论全部复现（数值略变，方向一致）；上传前 `priv:scan` 135 个研究文件 0 hit。主报告 v2.47；G2 手册仍 v7。

## 六十四、补记 v2.48：H64——修正 harness 重跑 5-class 系列 H58–H61，原判定全部复现

H64 用每臂 `.copy()` 的修正 harness 重跑 5-class 系列。见 `H64-PREREG.md`、`H64-ANALYSIS.md`、`h64/intervene.py`、`h64/result.json`。

**结果：H64 SUPPORTED（复跑一致）。** H59 cyclic avgAcc(ewc)−ctrl=−0.0052（p=0.99，守恒）；H61 rotated +0.0929（30/30、p<0.00005，净增益）；H60 dual ewc100 −0.0056（p=1.0）/reh −0.0008（p=0.93，无头寸）；H58 comb100−ewc +0.2170（30/30，机械互补）。

**意义**：h54–h61 的原地变异 bug 审计闭合（H62/H63/H64 三个重跑都复现原判定）。主报告 v2.48；G2 手册仍 v7。

## 六十五、补记 v2.49：H65——旋转角 θ 扫描：avgAcc 净增益中间显著、两端归零，峰在 60°（H65 SUPPORTED）

H65 扫旋转角 θ∈{0,30,45,60,90}（A dirs=e_k×3，B dirs=cosθ·e_k+sinθ·e_{k+1}×3，单头 5-class，修正 harness）。见 `H65-PREREG.md`、`H65-ANALYSIS.md`、`h65/intervene.py`、`h65/result.json`。

**结果：H65 SUPPORTED。** EWC 的 avgAcc gain：θ=0 −0.0031（p=0.999）、30 +0.0193（p<0.00005）、45 +0.0929（30/30，精确复现 H61）、60 +0.1514（30/30）、90 −0.0052（p=0.991）；ctrl avgAcc 0.927→0.832→0.676→0.518→0.473。**峰在 60°，非对称**。

**意义**：净增益随共享度非单调——部分共享才有净增益，完全冲突（θ=90 标签置换）回到守恒。主报告 v2.49；G2 手册仍 v7。

## 六十六、补记 v2.50：H66——细扫 65–85°：gain 平滑衰减、全部仍显著，崩塌在 85–90°

H66 细扫 65–85° 定位净增益边界。见 `H66-PREREG.md`、`H66-ANALYSIS.md`、`h66/intervene.py`、`h66/result.json`。

**结果：H66 SUPPORTED。** EWC Δavg：65° +0.1418、70 +0.1213、75 +0.0913、80 +0.0585、85 +0.0253（全 30/30、p<0.00005）→ 崩塌在 85–90°（90° −0.0052）。平滑单调衰减、非突变。

**意义**：净增益随共享度平滑衰减到 0——到 85° 仍 +2.5pp，90° 才归零。主报告 v2.50；G2 手册仍 v7。

## 六十七、补记 v2.51：H67——跨结局：damped EWC 把 ECE 0.313→0.019、噪声鲁棒 0.505→0.852（H67 SUPPORTED）

H67 在 45° 旋转任务上换结局：测 task-A 的校准（ECE）与输入噪声鲁棒性（σ=0.5）。见 `H67-PREREG.md`、`H67-ANALYSIS.md`、`h67/intervene.py`、`h67/result.json`。

**结果：H67 SUPPORTED。** EWC 的 ECE：ctrl 0.3134 → ewc 0.0189，降 +0.2945（30/30、p<0.00005）；robAcc 0.5048→0.8524（+0.3476，30/30）；acc_A 同步 +0.3715。rehearsal 同向（ECE 0.0365、rob 0.7911）。

**意义**：跨结局（校准/鲁棒）同向改善，但主要跟着 accuracy 走（accA +0.3715）——不能当独立于准确率的额外收益；需分层 ECE 才能拆开。主报告 v2.51；G2 手册仍 v7。

## 六十八、补记 v2.52：H68——分层校准：EWC 错时更少过自信（conf_wrong 0.818→0.694）

H68 按正确/错误分层看置信度。见 `H68-PREREG.md`、`H68-ANALYSIS.md`、`h68/intervene.py`、`h68/result.json`。

**结果：H68 SUPPORTED。** conf_wrong：ctrl 0.8176 → ewc 0.6938（降 0.1239、30/30、p<0.00005）；conf_correct：ctrl 0.8516 → ewc 0.9295（+0.078）。→ 置信度更能区分对错，不只是准确率高（但未做严格 accuracy 匹配）。主报告 v2.52；G2 手册仍 v7。

## 六十九、补记 v2.53：H69——OOD 检测：EWC 的置信度 AUROC 0.690→0.831（H69 SUPPORTED）

H69 在 45° 任务上用 max-softmax 置信度区分 ID（task-A 测试）与两种 OOD。见 `H69-PREREG.md`、`H69-ANALYSIS.md`、`h69/intervene.py`、`h69/result.json`。

**结果：H69 SUPPORTED。** AUROC OOD1（N(0,I)）：ctrl 0.690 → ewc 0.831（+0.141、30/30、p<0.00005）；OOD2（e_5..e_9×3）：0.679 → 0.828（+0.149、30/30）；rehearsal 0.786。

**意义**：EWC 的置信度更「有意义」（错时低、对时高、OOD 也更容易被判低）——跨结局收益延续到 OOD 检测。主报告 v2.53；G2 手册仍 v7。

## 七十、补记 v2.54：H70——accuracy-matched OOD：AUROC 差 +0.0002（p=0.32），H70 REFUTED

H70 把纯 CE control 早停到与 EWC 相同 acc 后比 OOD AUROC。见 `H70-PREREG.md`、`H70-ANALYSIS.md`、`h70/intervene.py`、`h70/result.json`。

**结果：H70 REFUTED。** matched acc 0.8953 vs EWC 0.8952（|Δ|=0.0017，mean step 6.6）；AUROC 0.83128 vs 0.83107，差 +0.00021（18/30、p=0.3235）→ H69 的 OOD 增益可由准确率解释，不是独立特性。主报告 v2.54；G2 手册仍 v7。

## 七十一、补记 v2.55：H71——accuracy-matched ECE：差 +0.0016（p=0.038，效应极小），conf_wrong 无差

H71 用与 H70 相同的 accuracy-matched 早停对照比较 task-A ECE。见 `H71-PREREG.md`、`H71-ANALYSIS.md`、`h71/intervene.py`、`h71/result.json`。

**结果：按预注册 SUPPORTED 但效应极小。** ECE matched 0.02053 vs ewc 0.01894，差 +0.00159（22/30、p=0.038）；conf_wrong 0.6933 vs 0.6938（p=0.66，无差）→ H67/H68 的校准/置信度优势绝大部分是准确率的副产品。主报告 v2.55；G2 手册仍 v7。

## 七十二、补记 v2.56：H72——综合报告 MECHANISM-SYNTHESIS.md

把 H54–H71 机制干预线固化为综合报告 `MECHANISM-SYNTHESIS.md`（结论速览、实验谱系表、核心结论、方法学、局限、可复现索引）；`SUMMARY.md` 加 §4；LAB.md 72 轮。主报告 v2.56；G2 手册仍 v7。

## 七十三、补记 v2.57：H73——标签冲突 κ 与净增益：序对了，量不对（REFUTED）

用 H65/H66 的 10 个 θ 结果，在生成分布层计算同输入贝叶斯标签冲突 `κ=E[TV(p_A(·|x),p_B(·|x))]` 和单头 avgAcc 的 Bayes 上界 U。H73a（κ 的预注册二次式留一角预测 U）R²=0.724，未过 0.80；H73b（同式预测 EWC gain）R²=−0.961，未过 0.50。**H73 REFUTED。**

关键：κ 与 U 完全同序（ρ=−1），与 EWC 绝对 avgAcc 也同序，却不能给出净增益的量级/峰；H65/H66 的 gain 在 60° 峰、90° 归零，而 κ 一直升。U 在 60° 仍 0.744，90° 才到 0.485；所有实测三臂均值均低于 U（最小余量 1.1–1.8pp），上界成立但不紧。因此“共享度→净增益”不能约化为“同输入标签兼容度单独决定”；下一步须纳入可恢复头寸/损失结构，或用不同任务对检验是否同 κ 异 U。详见 `H73-PREREG.md`、`H73-ANALYSIS.md`、`h73/intervene.py`、`h73/result.json`。主报告 v2.57；G2 手册仍 v7。

## 七十四、补记 v2.58：H74——requisite variety 不是上下文位数（REFUTED）

固定 90° 循环标签任务，扫三种上下文：V=1 无上下文、V=2 的 1-bit task id（第一层加性标量 s=±1）、V=2 的任务专属头。30 种子 ctrl avgAcc：none 0.4725、bit 0.4774、head 0.9258；head−bit=0.4484。**H74 主判定 REFUTED**：同为 V=2 的 bit 与 head 差距巨大；bit 的 id 确实被用到（正确上下文比错误上下文 ctrl 高 0.0134，p<0.00005），却远不足以形成两套任务响应。

EWC λ=100 净增益：none −0.0052（p=0.990）、bit +0.0289（27/30，p<0.00005）、head −0.0056（5/30，p=1.0）；H74c 也 REFUTED。bit 的“平均增益”来自 acc_A .031→.714、acc_B .924→.298 的再分配，不是双项能力提升。结论：Ashby 的 requisite variety 约束的是 controller 可实际调用的**有效响应 variety**，不是输入上下文位数；上下文必须落到任务专属的输出路径上。复跑通过 H64 更正基线核对（none EWC .46735、head .92020 精确一致）。详 `H74-PREREG.md`、`H74-ANALYSIS.md`、`h74/intervene.py`、`h74/result.json`。主报告 v2.58；G2 手册仍 v7。

## 七十五、补记 v2.59：H75——同一个 1-bit，门控仍无效，只有选头才形成有效 variety

固定同一个 1-bit，四臂 ctrl avgAcc：none .4725、加性 add .4774、乘性隐层门控 gate .4804、直接选头 select .9258。gate 与 add 的 L（翻转 bit 的输出分布 TV）仅 .058/.056，select .959；臂均值上 L 与 ctrl 完全同序（ρ=1.0），但预注册的 120 个种子级 ρ=.7774<.80，H75a REFUTED；gate 未过 .85、gate−add 仅 +.0030（p=.00065，远不到 .20），H75b 也 REFUTED。**H75 主判定 REFUTED。**

EWC 净增益 none −.0052、add +.0289、gate +.0019（p=.142）、select −.0056；gate 的 EWC 把 acc_B .928 压到 .070（低于 20% 机会）而把 acc_A .033 拉到 .894，avgAcc 几乎不动——又是平均准确率再分配。结论：加性/乘性调节隐层都不自动产生第二套可调用响应；bit 必须能选中另一套输出映射。L 有方向性但未过预注册的种子级定量预测门槛。详 `H75-PREREG.md`、`H75-ANALYSIS.md`、`h75/intervene.py`、`h75/result.json`。主报告 v2.59；G2 手册仍 v7。

## 七十六、补记 v2.60：H76——θ→净增益曲线迁移到真实 MNIST（SUPPORTED）

真实 28×28 MNIST 的 0–4 五类，784→64→5 MLP，每类 300 训练、100 测试，8 seeds；B 的标签按真实样本 `q=sin²θ` 混入下一类（0°同任务、90°循环置换）。EWC（λ=100）净增益：0° −0.05pp（p=.9348）、30° +6.84pp（8/8，p=.0034）、45° +7.25pp（7/8，p=.0112）、60° +4.68pp（8/8，p=.0055）、90° −1.99pp（0/8，less p=.00395）。**H76 SUPPORTED（定性迁移）**：中间有显著正增益、两端无正增益。

迁移不是逐点复制：峰在45°而非合成的60°（45−60 差 +2.58pp，p=.1068），真实 90° 是完全冲突下的显著负增益（合成仅不显著归零）。真实像素上的中间 EWC 提高 acc_A（如30° .793→.881、45° .479→.633）且 acc_B 仍高于机会；不是平均准确率再分配。详 `H76-PREREG.md`、`H76-ANALYSIS.md`、`h76/mnist_transfer.py`、`h76/result.json`。主报告 v2.60；G2 手册仍 v7。

## 七十七、补记 v2.61：H77——定量对账失败：60° 净增益峰 ≠ 文献「中等任务相似度最坏」

H77（post-hoc）把 H65/H66 的 θ 曲线与两篇文献对账（PKU SCIS 2025：任务相似度=参考串一致比例；Goldfarb ICLR 2024：随机正交变换子空间 α=m/p，高过参数化时遗忘=[α(1−α)]² 峰在 α=1/2）。见 `H77-ANALYSIS.md`、`h77/similarity_check.py`。

**结果：不匹配。** 用 PKU 式标签一致率 r：control 错误随 (1−r) 单调（corr 0.998），最大在 r=0 的 75–90° 平台 ~0.53，无中段峰；EWC 增益峰在 θ=60° 但该处 r=0.169 而非 0.5；用 cosθ 时顶点 ≈0.493 只是构造巧合。主报告 v2.61；G2 手册仍 v7。

## 七十八、补记 v2.62：H78——研究再校正：撤回“θ=相似度”的读法

H77 后重审 H73–H76，不新增训练。**撤回/收窄：**（1）θ 是类均值旋转角，不是任务相似度；按 r，control 错误单调随 1−r（corr .998）。（2）60° 净增益峰不对应“中等相似度最坏”（r=.169）；cosθ=.5 的接近是构造巧合。（3）H76 的 q=sin²θ 是标签混合排程，只算不同任务族的同型复现，不是 θ/相似度曲线的参数迁移。（4）H74/H75 只证明这一个加性 1-bit 与隐层门控不足、直接选头在本族有效；H75a 未过（ρ=.777<.80），effective variety 仍未独立测量。（5）H73 的 κ 是这个参数族内的同输入后验失配，不是通用相似度。

**保留：** EWC 净增益在本高斯族与真实 MNIST 标签混合任务中的存在性/稳健性；H73 的一元定律失败；H75 的位点效应；H77 的定量对账。新设计 H79：均值尺度 s 经核对会改变 r，已撤回；改用每类训练样本数 N（固定任务分布因而固定 r/U，只改学习预算）与 θ 交叉，检验净增益是否随 N 变。详见 `H78-REASSESSMENT.md`。主报告 v2.62；G2 手册仍 v7。

## 七十九、补记 v2.63：H79——固定任务 r/U，只改每类训练样本数 N，净增益从 +0.8pp 到 +15.5pp（SUPPORTED）

H77/H78 把 r、U、C 与 θ 拆开后，H79 在完全相同的任务分布上只改每类训练样本数 N∈{5,10,25,100}。θ=60° 的 r=.169、U=.7436 固定，EWC G 随 N 为 +0.84/+5.18/+10.70/+15.46pp（20 seeds）。G(N100)−G(N5)=+14.62pp（20/20、p<.00005）；C(N5)−C(N100)=+3.02pp（16/20、p=.0001）。N=100 锚复现 θ45/60 正、θ0/90 不显著正（p=.404、.894）。**H79 SUPPORTED：任务相似度 r 与 Bayes 上界 U 不是净增益的充分统计量；有限样本学习预算一级地改变净收益。**

headroom 也不是单一解释：θ0 的 N 越大 H 越小但 G 越接近 0；θ45 的 H 近不变而 G 升 10.7pp；θ60 H 与 G 同升。N 同时改样本、Fisher 质量、ctrl 遗忘与优化终点，不能归因单一机制。H79 校准还更正了均值尺度 s 的伪正交性（s=1→2 使 θ30 的 r .813→.995）。详 `H79-PREREG.md`、`H79-ANALYSIS.md`、`h79/intervene.py`、`h79/result.json`。主报告 v2.63；G2 手册仍 v7。

## 八十、补记 v2.64：H80——净增益的预算效应来自 A 侧与 B 侧，且超加性

固定 θ=60°（r=.169、U=.7436），20 新 seeds，拆 N 为 N_A（学 A 与 Fisher 的每类样本数）与 N_B（学 B）各 {5,25,100}。G(100,100)=+.1493；固定 B=100，A 侧 5→100 使 G +.0887（20/20、p<.00005）；固定 A=100，B 侧 5→100 使 G +.1145（20/20、p<.00005）；交互项 +.07125（20/20，p<.00005）超加性。操纵检查：A 学习后准确率升 +.171、ctrl 的 acc_B 升 +.1904（均 20/20）。**H80 SUPPORTED（双侧分解）**。

N_A 同时改 A 权重与 Fisher 统计质量；N_B 同时改 B 拟合、ctrl 遗忘与 EWC 的 B 更新。H80 定位预算来源，不定位机制；因此当前不应改插件代码，继续研究。详 `H80-PREREG.md`、`H80-ANALYSIS.md`、`h80/intervene.py`、`h80/result.json`。主报告 v2.64；G2 手册仍 v7。

## 八十一、补记 v2.65：H81——A 侧效应来自 A 表示，不是 Fisher 估计质量

固定 θ=60°、N_B=100，拆 N_A∈{5,100} 与 Fisher 来源 self/独立 5/25/100/200 每类。N_A=5 时所有 Fisher 来源 G≈.067–.070；把 Fisher 从 5→200 只 +0.25pp（p=.152），小 A 训练集的瓶颈不是 Fisher 样本量。固定 ind200 Fisher，N_A=100 比 5 的 G 仍高 +7.70pp（20/20、p<.00005）；N_A=100 self G=.1470（20/20），复现 H80 量级。N_A=100 时 5/类 Fisher 会把 G 降至 .126，≥25/类恢复——Fisher 质量非无关，却解释不了 A 侧主效应。**H81 拆解：A 侧主要是 A 学到的表示/预训练，不是 Fisher 估计；不改插件。**详 `H81-PREREG.md`、`H81-ANALYSIS.md`、`h81/intervene.py`、`h81/result.json`。主报告 v2.65；G2 手册仍 v7。

## 八十二、补记 v2.66：H82——固定步数早停没匹配上 A_before（不确认）

H81 后，把 N_A=100 早停到 A_before≈A5，使用同样 ind200 Fisher、N_B=100。A5/early/full 的 A_before=.7477/.6914/.9210，G=.0645/.0523/.1538。G(early)−G(full)=−.10155（20/20、p<.00005）方向支持，G(early)−G(A5)=−.0122 也落在 ±.03 界内；但 A_before early−A5=−.0564，超过预注册的 ±.03 匹配界。**H82 不确认（操纵检查失败）**；固定 12 步早停在主 seeds 上停得太早。H83 改用验证集自适应早停重新配对。主报告 v2.66；G2 手册仍 v7。

## 八十三、补记 v2.67：H83——A_before 对齐后净增益也对齐（SUPPORTED）

固定 θ=60°、N_B=100、ind200 Fisher；20 新 seeds。每个 seed 用独立 500/类验证集把 A100 训练到首次达到 A5 的验证准确率（平均 16 步），A5/A100早停/A100满训的 A_before=.7490/.7575/.9186，操纵检查通过（差 +.0085、full−A5 +.1696）。G=.0762/.0811/.1583；early−full=−.07715（20/20、p<.00005），early−A5=+.0049（p=.1076，不显著）。**H83 SUPPORTED：净增益随 A 的可保留表现 A_before 走，而不仅是 N_A。**早停也改权重几何/置信度/Fisher 偏差，不能把 A_before 当单一因果变量；但 A 表示这条解释被对齐操作确认。详 `H83-PREREG.md`、`H83-ANALYSIS.md`、`h83/intervene.py`、`h83/result.json`。主报告 v2.67；G2 手册仍 v7。

## 八十四、补记 v2.68：H84——B 侧既有时长效应，也有样本量效应

固定 θ=60°、N_A=100、ind200 Fisher；交叉 N_B∈{5,100} 与 B 训练步数 T_B∈{50,300,600}，20 新 seeds。N_B=100 时 ctrl .573→.508（500 步更长更遗忘），EWC 几乎恒 .665，G .092→.157（H84a +6.49pp，20/20、p<.00005）；时长效应主要是 baseline 移动。T=600 时 N_B100 比 5 的 G 仍高 +13.34pp（20/20、p<.00005）；小样本长训追不上，样本量本身重要。T=300 的 B 侧差 +13.70pp 也 20/20 正。**H84 SUPPORTED：B 侧不是单因。**EWC 仍让 acc_B 低于 ctrl（如 .486 vs .850），不能写成双项都优于 control。详 `H84-PREREG.md`、`H84-ANALYSIS.md`、`h84/intervene.py`、`h84/result.json`。主报告 v2.68；G2 手册仍 v7。

## 八十五、补记 v2.69：H85——control 匹配字面成立，但一步早停使匹配无效

试图用 N_B=100 的 B ctrl 自适应早停匹配 N_B=5 长训：ctrl .5829 vs .6045（均值差 −.0216，字面界内），G .0299 vs .0345（差 −.00465，greater p=.716）。按预注册字面，H85b 成立；但 14/20 个 seed 的 T_B*=1——N_B=100 学一步会暂时冲掉 A，验证准确率骤降，之后才回升；这不是有效匹配且 EWC 未训练。H85 记为方法失败/不确认，不作为匹配 C 后效应消失的证据。详 `H85-ANALYSIS.md`。

## 八十六、补记 v2.70：H86——lr=.01 也未避开暂态

把 match 臂 B 学习率降到 .01，仍用“首次 ≤ 目标”，17/20 个 seed 停在 5 步（T_B* 仅 575/655/705 三个较晚）。ctrl match−ref −.028（超预注册 ±.02），G 差 −.0146；操纵检查失败。**H86 不确认。** 问题不是 lr 大小，而是非单调验证轨迹上 first-below 的早停。详 `H86-ANALYSIS.md`。

## 八十七、补记 v2.71：H87——burn-in 后匹配 ctrl 准确率，样本量效应仍在（+3.48pp）

在 lr=.01 的 match 臂加 burn-in 100 步；20 新 seeds。ref（NB5,lr=.1,600步）ctrl .61065/EWC .63965/G .0290；match（NB100,lr=.01,约390步）ctrl .608425/EWC .67225/G .0638。ctrl 差 −.00223，T_B* 190–730（均389.5）；G 差 +.0348（19/20、p<.00005）≥.03。**H87a SUPPORTED：匹配总 control avgAcc 后，N_B 的样本量效应仍 +3.48pp。** H87b 不成立（差>.03）。但 match 用 lr=.01/较短步数，非纯 N_B 因果；总 C 也未匹配 acc_A/acc_B 组成。仍不改插件。详 `H87-PREREG.md`、`H87-ANALYSIS.md`、`h87/intervene.py`、`h87/result.json`。主报告 v2.71；G2 手册仍 v7。

## 八十八、补记 v2.72：H88——匹配 ctrl acc_A 后，正向 N_B 样本量效应消失

H87 只匹配总 ctrl avgAcc，NB100 的 ctrl 实际 A 更低/B 更高。H88 固定 θ=60°、N_A=100、ind200 Fisher，20 新 seeds；ref=NB5(lr=.1,600步)，match=NB100(lr=.01,burn-in100，早停到同 A 验证准确率)。控制 ctrl A=.6006 vs .5979（差 −.00275），T_B* 120–330（均191.8）；ctrl B=.634 vs .721、ctrl avg=.617 vs .659、EWC A=.867 vs .849、EWC B=.398 vs .480。G=.0154 vs .00455，match−ref=−.01088（4/20 正，greater p=.9962）；H88a 不成立，**H88b SUPPORTED（绝对差 .0109≤.03）**。match acc_A 后，NB100 不再有正样本量优势（略低1.09pp）。**H87 的 +3.48pp 可被 A/B 组成解释，不是独立于 A 保留的样本量效应。**H87 数字保留但解释收窄。仍不改插件。详见 `H88-PREREG.md`、`H88-ANALYSIS.md`、`h88/intervene.py`、`h88/result.json`。主报告 v2.72；G2 手册仍 v7。

## 八十九、补记 v2.73：H89——固定同一 lr=.01 并匹配 ctrl acc_A 后，NB100 仍无净增益优势

H88 的 NB5 用 lr=.1、NB100 用 lr=.01，可能是混淆。H89 固定 θ=60°、N_A=100、ind200 Fisher，两臂均 lr=.01；burn-in 100 后每5步查 ctrl 对 A 的验证准确率，首次 ≤.60 即停（上限8000步），EWC 用同一步数；20 新 seeds（480–499）。NB5/NB100：ctrl A=.6109/.5974（差 −.01345，界内），T_B=3070.3/190.5，ctrl B=.637/.725，EWC B=.416/.484；G=.0141/.0068，G 差=−.00725（5/20 正，greater p=.97905，绝对差≤.03）。**H89b SUPPORTED、H89a 不成立：固定 lr 后 NB100 的净增益优势仍消失（略低 .73pp）。** NB100 把 B 学得更高，但 EWC 对 B 的代价也更大（ΔB −.221→−.241），抵消 A 侧保护。3/20 NB5 在8000步截尾未到目标，事后延长至16000仍未达、G 差变为 −.00858，方向不变。首跑因脚本误重置 lr=.1 作废归档；只采用修正后结果。仍不改插件。详 `H89-PREREG.md`、`H89-ANALYSIS.md`、`h89/intervene.py`、`h89/result.json`。主报告 v2.73；G2 手册仍 v7。

## 九十、补记 v2.74：H90——扫描 damped EWC 的 λ，调参不能恢复 NB100 的净增益优势

固定 H89 的 θ=60°、N_A=100、ind200 Fisher、lr=.01、ctrl acc_A≤.60 早停（20 新 seeds 500–519），每条 seed 共享两个 control，EWC 扫 λ∈{3,10,30,100,300}。ctrl A NB5/NB100=.6076/.5937（差 −.01385，界内），ctrl B=.6375/.7294。NB100 的 G 随 λ=3/10/30/100/300 为 .0137/.00755/.00565/.00495/.00455；λ30−λ100 仅 +.0007（greater p=.02445，远低于 .03 门），H90a 不成立；H90b 因 p<.05 字面也不成立（预注册灰区）。探索性 λ3−λ100=+.00875（20/20、p<.00005），但 NB5 同样改善，NB100 在 λ3 仍低于 NB5 −.00418；每个 λ 上 NB100 都不如 NB5。**实质结论：λ=100 的过度正则最多解释 .07pp，不是 NB100 低净增益的主因；全局 λ 调参不恢复样本量优势，不改插件。**详 `H90-PREREG.md`、`H90-ANALYSIS.md`、`h90/intervene.py`、`h90/result.json`。主报告 v2.74；G2 手册仍 v7。

## 九十一、补记 v2.75：H91——层选择性 EWC：NB100 小幅改善，NB5 仅隐层 EWC 崩塌

固定 θ60、N_A100、ind200 Fisher、lr=.01、λ=100、ctrl A≤.60 早停，20 新 seeds（520–539）；同一 control 比 all、hidden(W1,b1)、head(W2,b2) 三种 damped EWC 掩码。Control NB5/NB100 ctrl A=.6271/.5984，差 −.0287 超出 ±.02 操纵门；NB5 9/20 在 8000 步截尾，**H91 不确认，仅作探索性**。NB100 all/hidden/head G=.00710/.02055/.02343；hidden−all=+.01345（20/20、p<.00005，90%CI [.0103,.0171]）未达预注册 .03 门，head−all +.01633（19/20）。NB5 hidden−all=−.0440（2/20 正），A 从 .8590 掉到 .5372、ΔB 转正 .0297；head−all −.0064。**没有跨 N_B 统一占优的层掩码；掩码收益依赖训练时长/预算，暂不改插件。**详 `H91-PREREG.md`、`H91-ANALYSIS.md`、`h91/intervene.py`、`h91/result.json`。主报告 v2.75；G2 手册仍 v7。

## 九十二、补记 v2.76a：H92 中止——缩 lr 加步数不是时域操纵

H92 原计划用 lr=.01/.0025/.000625 把到同一 ctrl A 的步数拉长 16 倍。前 3 seeds（540–542）的 hidden−all 差 D 在三 lr 下几乎逐位相同（.0180/.0185/.0185；.0065×3；.0080×3）。这是重参数化同一连续轨迹，T 不是有效优化距离，故在 seed542 后终止，不作 H92a/b 判定、不补种子。保留 `h92/ABORTED-checkpoint.json`；教训：报告训练时域必须看 lr×T/轨迹距离。

## 九十三、补记 v2.76：H93——真实步数拉长后，hidden-only EWC 优势翻转为大幅劣势

固定 θ60、N_A100、N_B100、ind200 Fisher、lr=.01、λ100，20 新 seeds（560–579）；同一起点训练 ctrl/all/hidden/head 四条真实轨迹到1600步，在 T=100/200/400/800/1600 同步评估，不早停。20/20 有限，T200 ctrlA=.5749 通过操纵。G_all 随 T：−.02395/+.01340/+.07963/+.12408/+.14865；G_hidden：−.00613/+.02218/+.02480/−.00550/−.01458。D=G_hidden−G_all 在 T100/200 为正（+.0178/+.0088），T400/800/1600 为负（−.0548/−.1296/−.1632），D200−D1600=+.1720（20/20、p<.00005），**H93a SUPPORTED、H93b 不成立**。长训 T1600 hidden 的 A=.177、B=.843，而 all 的 A=.845、B=.502：只保护隐层时读出层漂移几乎不保护 A，全参数 EWC 才撑住长时净收益。**层掩码无静态通用规则；下一步只能检验“先稳后放”的时域调度，不改插件。**详 `H93-PREREG.md`、`H93-ANALYSIS.md`、`h93/intervene.py`、`h93/result.json`。主报告 v2.76；G2 手册仍 v7。

## 九十四、补记 v2.77a：H94——保留反馈 fb80 长时等效 all，早期保留 hidden 收益

控制律：hidden 起步、每10步查 A 验证、首次 <.80 永久切 all。θ60、N_B100、lr=.01、λ100、20 新 seeds（600–619），同轨迹 T=100…1600，六臂含 ctrl/all/hidden/fb80(+fb75/fb85探索)。20/20 有限，T200 ctrlA=.585，fb80 20/20 触发（100–170步、均130）。G1600 all/fb80/hidden=.14173/.14178/−.01613，fb80−all=+.00005，90%CI [−.000175,+.0003] 完全在±.01内 ⇒ **H94b SUPPORTED**（H94a 的 ≥.01 改善不成立）。T100 fb80=hidden，相对 all +.01763（20/20、p<.00005）；T200 +.0063（18/20）；T400 后收敛 all。**反馈自动解了时域矛盾：长时不劣于静态全保护、早期有可塑性收益；不改插件。**详 `H94-ANALYSIS.md`。

## 九十五、补记 v2.77：H95——fb80 在两个新设置同时通过，保留反馈算子可迁移

保持同一阈值 .80/10步，改两个设置各20新 seeds、四条轨迹 ctrl/all/hidden/fb80，T=100…1600。**S1 θ45/N_B100（620–639）**：fb80 20/20 触发（均374.5步），G1600 all/fb=.08918/.08915，差−.000025 CI [−.00010,+.00005] 在±.01内；T100 fb−all=+.01010（19/20、p<.00005）。**S2 θ60/N_B5（640–659）**：20/20触发（均216步），G1600 all/fb=.01315/.01345，差+.00030 CI [0,+.00065] 在±.01内；T100 +.01015（19/20、p<.00005）。**H95 SUPPORTED：两设置都满足长时对 all 等效（±1pp）且早期相对 all ≥1pp（刚过 .01 门）；反馈会随共享度/样本预算自动调整切换时机。** 已交付无依赖纯状态机 `retention_feedback.py`（`RetentionFeedbackController.observe`）；`test_retention_feedback.py` 5/5 通过，`code:check` 无风险。仍是同族合成任务，未改 `dsh-superop`。详 `H95-ANALYSIS.md`、`h95/result.json`。
