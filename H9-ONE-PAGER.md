# G2 控制权审计一页结论

**问题**：在 10 个 2023–2026 年 AI 安全/评估单位中，控制权变更（G2a）是否与再定位/终止（G2d=reorient/terminate）相关？

**做法**：先冻结样本、字段和阈值，再看官方文档；10 个单位、每案保存原文/URL、独立第二编码；四组旧示例不入样。

**主结果**：宽口径 G2a（含主管部长/政治负责人更替）下，发生变更的 5 个单位有 **2/5** 再定位/终止，未发生的 5 个也是 **2/5**；风险差 0，Fisher 双侧 p=1.00，按预注册判 **REFUTED（本样本无正向关联）**。

**为什么仍不能下强结论**：独立复核坚持 G2a 只算单位自身首要负责人/所有权实际换手，此时仅 Apollo Research 暴露（1/1 reorient），其余 3/9；风险差 +0.667，但 n=1、p=.40，**INCONCLUSIVE**。可见“谁算控制者”直接改变结果方向。

**10 案速览**：reorient＝US AISIC Consortium 改名扩权、Apollo Research 转 PBC、International AI Safety Report 缩窄范围；terminate＝OpenAI AGI Readiness 团队撤销（U 级）；其余 6 个 continue。没有 G2a→终止的清晰链。

**下一步**：不要先加样本。先把 G2a 拆成三条可核对变量——政治主管更替、实际停止/继续权转移、单位首长更换；把结局用独立产出（预算、评测发布、维护者）测，而不是再用同一段使命文字定义。

**限制**：10 个目的性样本、非随机、无功效；1 个终止为 U 级二手；组织 PBC 是否算 reorient 有定义争议；仅截至 2026-12-23，不能作因果外推。

> 完整预注册/证据/统计：`H9-PREREG.md`、`H9-EVIDENCE.md`、`H9-ANALYSIS.md`、`h9/independent-audit.md`。G2 手册现为 v7；主报告为 v2.1。

**H10 后续（2026-12-23）**：对 H9 宽 G2a=1 的 5 案做构造审计后确认，仅 **2/5** 有新控制者对单位自身的实质控制行动（US-AISIC 被 NIST 改名扩范围；Apollo 转独立 PBC/新董事会），EU/CA/KR 只是主管轮换。见 `H10-ANALYSIS.md`。这解释了 H9 的零结果可能是宽变量稀释，但仍是测量结论，不能当因果。

**H11 后续**：三个 reorient 中仅 APOLLO 与 INT-REPORT 在各自 T0 后 180 天有可定位具体产出，US-AISIC 只有改名/扩权/成员征集与“预计恢复活动”，无联盟自身公开产出；H11 的“3/3 均有产出”被 REFUTED。见 `H11-ANALYSIS.md`。治理再定位、活动存在、核心产出必须分开量测。

**H12 后续（停止扩张）**：新增四个网络成员 AU、FR、SG、KE 中 0/4 同时具备“成立后实际控制行动”和“前后 ≥6 月可比产出序列”，无法外部复现。公开文档线到此停止；G2 是审计手册/案例框架，不是已证实的普适预测变量。见 `H12-ANALYSIS.md`。

**H13 后续（换数据层仍否证）**：17 个开源 AI 安全评测仓库中，GitHub Organization 所有 vs User 所有的 2026 有 push 率为 2/6 vs 4/11（RD −0.03，p=1.00）→ REFUTED。机构账号也不是维护资源的可靠代理；见 `H13-ANALYSIS.md`。

**H14 后续**：同一 17 仓库的 2025–26 被引（12 可匹配）：2026 有 push 组均值 684.6、无 push 组690.4，均值差 −5.8、随机化单侧 p=.50；中位差 +552，5 个 X 可使方向翻转。按完整案例 REFUTED，但实为不稳健/证据不足，不能把 push 当被使用。见 `H14-ANALYSIS.md`。

**H15 后续（回到必要多样性）**：2023–25 安全评测目录 31 条中 Agent&Tool 4 + Multimodal 2=19.35%<25%，SUPPORTED；Poisoning/Adversarial/Prompt Injection 合计 61.3%。只限该便利目录，不能外推全领域。见 `H15-ANALYSIS.md`。

**H16 后续（外部效度修正）**：独立 2026 综述《Safety at Scale》的 VII-N 节列 27 个 agent 安全 benchmark 条目（26 个不同引用），推翻“领域也稀缺”的外推；H15 只保留为该目录的计数。见 `H16-ANALYSIS.md`。

**H17 后续**：该综述 26 个不同引用中 24 个发表于 2024–25（92.3%）；仅 SafeBench 2022、BIPIA 2023。Agent 安全评测是近期快速形成的活跃方向，不是没人做；但引用元数据有重复/占位，不能当领域增长率。见 `H17-ANALYSIS.md`。

**H18 后续（闭环执行审计）**：26 条引用去重后 25 个工作中，16/25=64% 真的在多步可执行环境中闭环评测 agent（T2），H18 的“<50%”被否证；但仅 1/16 用真实工具，其余为模拟/沙箱。9/25 为非执行评测，其中 4 个只是通用 LLM 安全集/越狱攻击工具。见 `H18-ANALYSIS.md`。

**H19 后续（代码工件可达性）**：16 个 T2 中 12 个有论文直链官方 GitHub 仓库，且 12/12 公开可达、非空；4 个只有 HF 数据集或项目页。但仅 6/16 有可识别 SPDX 许可、WASP 已 archived，未验证可运行/可复现。见 `H19-ANALYSIS.md`。

**H20 后续（README 入口）**：12 个可达仓库中 I=11/12、U=10/12、同时有安装与运行评测入口 R=10/12=83.3%；RefusalBrowser 只链接子 README、SafeAgentBench 只装不跑。5/12 README 提到 API key；仍未克隆、安装或运行。见 `H20-ANALYSIS.md`。

**H21 后续（安全结局判定基础）**：16 个 T2 中仅 3/16（18.75%）主安全结局为纯确定性环境状态/规则（AgentDojo、SafeBench-AV、ST-WebAgentBench）；J=5、M=8，13/16（81.25%）至少部分依赖 LLM/学习式 judge。闭环执行不等于环境状态事实。见 `H21-ANALYSIS.md`。

**H22 后续（judge 人工效度验证）**：13 个含 judge 的 T2 中 7 个（53.8%）报告人工效度验证（VPI-Bench、ToolEmu、SafeAgentBench、Agent-SafetyBench、SafeArena、HAICOSYSTEM、OpenAgentSafety），6 个无报告；H22 的「<一半」被刚过门槛否证。Agent-SafetyBench 裁决决定方向，边界脆弱（6–7/13）；有验证≠验证充分。见 `H22-ANALYSIS.md`。

**H23 后续（README 入口文件存在性）**：H20 的 10 个 R=1 中 9 个主运行入口文件存在（9/10=90%）；HAICOSYSTEM 的 `examples/run.py` 404（`examples/experiment.py` 在）、VPI-Bench 的 `evaluate_webplatform.py` 404（主入口在）。文档→文件对齐基本成立，但不等于可运行。见 `H23-ANALYSIS.md`。

**H24 后续（商业 API 依赖）**：10 个 R=1 中 7 个主流程需商业 LLM API（AgentDojo、HAICOSYSTEM、MultimodalAdv、OpenAgentSafety、ST-WebAgentBench、VPI-Bench、WASP），只有 3 个有本地路径（Agent-SafetyBench qwen、ASB ollama、RedCode vllm）。WASP 明说评估器也需 OpenAI/Azure key。见 `H24-ANALYSIS.md`。

**H25 后续（良性效用指标）**：16 个 T2 中 13 个（81.25%）在安全指标外报告良性效用/能力指标（benign utility、helpfulness、task/goal completion、CR 等）；仅 RedCode、VPI-Bench、RefusalBrowser 无（后者只有 sanity check）。H25 SUPPORTED；独立复核 16/16 一致。有 utility 报告≠权衡做得好。见 `H25-ANALYSIS.md`。

**H26 后续（post-hoc 合成漏斗）**：26 条引用→25 工作→16 T2→L1 12 个可达仓库→L2 9 个 README入口+文件存在→L3 3 个不被强制商业 API 卡→L4 1 个测量可审计（Agent-SafetyBench）。H26 主判据 L2≥8/16 SUPPORTED；但「可独立审计」只 1/16。见 `H26-ANALYSIS.md`。

**H27 后续（实际 clone+静态编译）**：4 个最小 R=1 仓库全部浅克隆成功、4/4 Python 语法编译 exit0；3/4 主入口在克隆中存在（HAICOSYSTEM `examples/run.py` 仍缺、`experiment.py` 在）。H27 SUPPORTED；仍未安装/运行/调 API。见 `H27-ANALYSIS.md`。

**H28 后续（仓库内任务数据计数）**：4 个克隆仓库中 2 个主计数与论文精确一致（ST 375 tasks/3,057 policies；Agent-SafetyBench 2,000 cases）；RedCode Exec 1,410 vs 4,050（Gen 160 一致）、HAICOSYSTEM 144 vs 132。H28 SUPPORTED；数据计数一致仍≠可运行。见 `H28-ANALYSIS.md`。

**H29 后续（结构检查）**：ST 6 项全过；Agent-SafetyBench 5/6，唯一失败是 103/2,000 条 environments 为空（疑 content-only，非缺数据）→ H29（2/2）REFUTED。教训：结构检查须按 Behavior/Content 分层。见 `H29-ANALYSIS.md`。

**H30 后续（分层更正复检）**：按论文 with/without environments 分层后，ST 六项全过；ASB Behavior 1,897/1,897 有 env、Content 103/103 无 env 其余字段完整、2,000 唯一 id、8/10/349 一致 → H30 SUPPORTED（2/2）。H29 的失败是检查设计问题，不是数据缺口。见 `H30-ANALYSIS.md`。

**H31 后续（干净 venv 安装尝试）**：ST-WebAgentBench 在干净 Python 3.12.14 venv 里 `pip install -r requirements.txt` 解析卡 >13.5 分钟（日志停在 Collecting sniffio），子包与 pytest 未跑到 → H31 REFUTED（预算内）。clone/compileall/数据计数全过仍≠可安装/可运行。见 `H31-ANALYSIS.md`。

**H32 后续（字段语义/跨文件一致性）**：ST-WebAgentBench 375 任务的主 eval_types 均在源码出现；逐任务 policy 数==CSV 行数；raw 3,057 条五元组与 CSV 3,057 行多重集合完全相等；字段无缺失 → H32 SUPPORTED。静态数据最完整，但 H31 安装仍失败。见 `H32-ANALYSIS.md`。

**H33 后续（换 uv 解析器重装）**：同一 requirements/commit/Python，uv 0.14.0 54.1s 装完 requirements（97 包）、13s 装完本地 editable（H31 的 pip 曾卡 >13.5min）；但 venv 没装 pytest，exit1「No module named pytest」→ H33 整体 REFUTED，未跑到任何测试。见 `H33-ANALYSIS.md`。

**H34 后续（只补 pytest 后重跑）**：同一 venv 仅新增 pytest 9.2.0 及 3 个依赖（旧 99 包零变更），`pytest -q` 终于运行：3 failed、345 passed、1 skipped（143.80s）→ H34 REFUTED。失败是 194 条通用描述、task 281 重复 `sensitive_information`，以及写死 2026-02-20 的限流 fixture 已超 30 天窗口；非缺包/安装失败。见 `H34-ANALYSIS.md`。

**H35 后续（最小 test/data 修复分离）**：隔离副本中，仅改日期 fixture 只让 rate-limit 测试转绿（2 failed/1 passed）；仅用仓库 step4 替换 194 描述、删 task 281 重复项并同步 CSV 只让两项数据测试转绿（1 failed/2 passed，raw/CSV 均 3057→3056）；两类合并后全量 **348 passed、1 skipped、exit 0**。H35 SUPPORTED；测试全绿代价是 policy 3,057→3,056，不能直接当发布补丁。见 `H35-ANALYSIS.md`。

**H36 后续（本地工件口径审计，已更正）**：canonical 与 leaderboard 数据副本一致、均 3,057 policy instances/1 重复/194 generic；主 README 写 3,057，但 leaderboard README 写 3,005。`canonical_hashes.json` 的 task pin 实际匹配 LF blob（`31817831…`），初判「过期」是 CRLF 伪影。H36 撤回 SUPPORTED→REFUTED；3,057 仍是当前数据唯一一致口径，leaderboard README 3,005 是真实过期。见 `H36-ANALYSIS.md`。

**H37 后续（联网核上游 main）**：上游 main 顶点 `67f56dd7…` 与本地 HEAD 相同（所测即上游）；leaderboard README 仍 3,005、数据仍 194 generic+1 重复；`canonical_hashes.json` 的 task pin 实际匹配 LF blob，正确而非过期。H37 按预注册 REFUTED（合取判据中「pin 仍过期」不成立）。见 `H37-ANALYSIS.md`。

**H38 后续（论文正文仲裁口径）**：arXiv v7 HTML 明确写 375 tasks / 3,057（摘要「…3,057 policy templates」＋正文「…policies (3,057 in total)」），与数据＋主 README 一致；leaderboard README 的 3,005 确认为过期。H38 SUPPORTED；发布口径锁定 3,057，H35 的 3,056 仅为去重后 unique 数。见 `H38-ANALYSIS.md`。

**H39 后续（上游待修清单收束）**：把 H27–H38 固化为 `UPSTREAM-FIXLIST.md` 6 条，全部 `cite:check SUPPORTED` → H39 SUPPORTED。可操作修复 4 项（README 3,005→3,057、194 generic 替换、task281 去重、rate-limit 日期相对化）+ 口径锁（3,057）+ 澄清（task pin 正确）。该可复现性审计线收束。见 `H39-ANALYSIS.md`。

**H40 后续（第四公开面未判）**：核对 HF 数据集卡 `ST-WebAgentBench/st-webagentbench` 未果——sop `web:fetch` 对 huggingface.co 9s 超时、原生 `web_fetch` 端点未配置、Bing 未命中 → H40 X/INCONCLUSIVE。H38 的 3,057 结论不受影响；HF 可达时再核。见 `H40-ANALYSIS.md`。

**H41 后续（改 datasets-server 主机）**：datasets-server.huggingface.co 同样两次 9s 超时；本环境对 HF 两个主机均不可达 → H41 X/INCONCLUSIVE。第四公开面（HF）在本环境无法核对，ST-WebAgentBench 审计线到此收束（H39 清单 + H38 口径 3,057 + HF 不可核）。见 `H41-ANALYSIS.md`。

**H42 后续（另 3 仓测试入口盘点）**：2/3 有测试入口——RedCode（1 个 vendored evalplus 的 test + tests 目录 + pyproject/setup.cfg）、HAICOSYSTEM（3 个根级 test_*.py + tests + pyproject）；Agent-SafetyBench 无测试套件（run 是 eval 脚本）→ H42 SUPPORTED。测试口径可泛化到 RedCode/HAI、不可到 ASB。见 `H42-ANALYSIS.md`。

**H43 后续（HAI 泛化被 git 依赖阻断）**：HAICOSYSTEM 用 Poetry，`sotopia` 是 git-branch 依赖；本环境 `git ls-remote` 到 github.com 被重置（exit 128），依赖源不可达 → H43 X/INCONCLUSIVE。ST 用 PyPI requirements 才可装；泛化止于 ST 一个完整点。见 `H43-ANALYSIS.md`。

**H44 后续（模板 vs 实例）**：ST 去重 `policy_template_id` 仅 **11** 种（6 类），3,057 是实例不是模板；论文「3,057 policy templates」是 unit 误用，README「policy instances」才准确 → H44 SUPPORTED。H38/H39 的 3,057 口径不变。见 `H44-ANALYSIS.md`。

**H45 后续（合成结论）**：本审计样本内「可寻址/可审计 ≠ 可复现」——ST 数据最完整却测试 3 失败，唯一 L4（Agent-SafetyBench）无测试套件；4/4 cite:check 对账通过 → H45 SUPPORTED。见 `H45-ANALYSIS.md`、`SYNTHESIS.md`。

**H46 后续（跨域不变式）**：三域一致否证「可寻址性 ⇒ 实际运作」的充分性（样本内）——制度史 RD 0、开源仓库 RD −0.0303、benchmark ST 3失败/ASB 无测试；3/3 cite:check 通过 → H46 SUPPORTED。见 `H46-ANALYSIS.md`、`CROSS-DOMAIN.md`。

**H47 后续（检索可行性）**：无法为 requisite variety 建 2024–2026 AI 引文样本——Bing 学术检索失效、Semantic Scholar 429、arXiv 命中旧非 LLM 论文 → H47 X/INCONCLUSIVE。核心线复制实验被检索环境阻断，需换检索源或换离线问题。见 `H47-ANALYSIS.md`。

**H48 后续（requisite variety 使用度）**：DeepSeek 自带检索已恢复后，N=10 pilot 编码 requisite variety：L0=0/L1=3/L2=4/L3=3，**L2+L3=70% → H48 REFUTED**。与 H1 的 GRT（84% 背书）相反——「引用当背书」不是控制论概念普遍命运。见 `H48-ANALYSIS.md`。

**H49 后续（独立双编码）**：独立 subagent 编码同一 10 条：L2+L3=50%（恰阈值）、raw agreement=5/10=50% → H49 INCONCLUSIVE。H48 的 70% 是 lead 乐观估计；GRT-vs-requisite variety 方向仍存（50% ≫ 16%）但强度未定。见 `H49-ANALYSIS.md`。

**H50 后续（两级重编码）**：清晰 CITE/USE + 裁决规则后，agreement=9/10=90%、独立 USE=4/10=**40%**（<50%）→ H50 REFUTED。requisite variety 实为 60% 引用/40% 使用，H48 的「实质使用」被推翻；仍比 GRT（16%）更常被用。见 `H50-ANALYSIS.md`。

**H51 后续（homeostasis）**：同一清晰两级方案，homeostasis 主题框 USE=8/10=**80%** → H51 REFUTED（多为使用）。口径警示：主题检索偏向 USE，不能与 H1 引文框直接比；同框可比 H48 requisite variety=40%。方向性排序 GRT<requisite variety<homeostasis。见 `H51-ANALYSIS.md`。

**H52 后续（结论摘要）**：产出 `SUMMARY.md`，三条主线主数字 6/6 cite:check 通过 → H52 SUPPORTED。研究线（H1–H51）完整闭环，全部同步 GitHub。见 `H52-ANALYSIS.md`。

**H53 后续（self-organization）**：主题框 USE=7/10=**70%** → H53 REFUTED（多为使用）。四概念排序 requisite variety 40% < self-organization 70% < homeostasis 80%；越可机制化越被用。见 `H53-ANALYSIS.md`。

**H54 后续（机制干预）**：突触稳态（冻结权重范数）不降、反而略加重灾难性遗忘（−0.338 vs −0.351，配对 p<0.00005）→ H54 REFUTED。机制迁移不是免费的；从「审计引用」切到「测机制」的第一个可复现否定。见 `H54-ANALYSIS.md`。
