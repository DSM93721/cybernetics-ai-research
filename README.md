# 控制论与 AI 研究记录 (Cybernetics & AI Research Record)

这是一条**证伪循环（falsification loop）**研究的持久记录：核心问题是「早期控制论概念在当代 AI 中究竟是被真正使用，还是被当作权威背书引用」。所有结论都带证据与可复现判据，任何后续 AI 或人都能从这里下载并续读。

## 新研究线：自反执行闭环（REL）与之后的 C01/C08/C09

[研究纲领](./research-self-governance/DIRECTION.md) 把问题从“控制如何下沉到执行层”推进到“智能体能否映照并约束自己”。截至 2026-12-25：

- **REL 机制成立、任务效能未确认**：soft guard、typed feedback、`rel_submit`、turn-stopping steer、数字镜像、`storageDomain` 读写/崩溃/重开均已测；旧任务多次天花板。小样本 BudgetReply：P 1/3 → 反馈-only R 2/3 → 固定外部 gate 3/3 → 自选绑定 S 3/3（S 未优于 F）；不是确认性 R4。
- **强自控不能主张**：G3 外层不可写 profile/OS 边界被环境阻塞；插件仍是 soft；`storageDomain` 默认 single layout 并发写会丢更新、fork 不自动继承父账本。
- **后续行为线**：克隆在风险选择上部分趋同、角色/证据异质降重合增覆盖，但质量无提升；GPQA 克隆 meanQ=.875、Q08 四人全错却答案分裂 A/D（答案分歧 ≠ 错误独立）；ARC 方法提示更低重合但更低正确率。C08 观察者效应三次最小 pilot 均 null；C09 A–G checker 21/21、C 真实 trace 结构通过、A 依赖 observer 分区、D 原始 trace 缺字段 UNKNOWN；C07a 回顾 3/3 verifier 找到实质问题。
- **C09e（判定）**：B 规则 `P(fail) ≥ H(E) − log2 V(G)` 是概率 vs 比特，量纲不成立 → `check.mjs` 的 B 改为 UNKNOWN（detail 保留数值），test 21/21 通过（期望已更新）；不再用 B 判 PASS/VIOLATION。
- **C02a（设计，未实测）**：V_D/V_R 可测类别格 v0.1 已冻结（Λ0–Λ3 四层、决策等价、同层比较、成本/误杀表、variety card schema）；本轮不跑 agent，C02b 需任务/checker 库 + prereg。
- **C09f（INFO）**：E/F/G 三条规则在 5 条真实 DSH trace 全缺字段（所需 9 个字段都不存在）→ 5/5 UNKNOWN；adapter 只认显式字段。
- **C09g（机制）**：E/F/G 外部元数据卡（schema + `card-eval.mjs` + 4 fixtures）；test 13/13；缺项 UNKNOWN；真实外部卡未提供。
- **C04a（设计，未实测）**：algedonic 异常通道契约 v0.1 已冻结（3 类硬触发、lead 为唯一接收者、1 轮=lead 1 step 且 τ→a≤1、回执、漏 1 条即无效）；运行中子代理→lead 的载体尚未验证。
- **C03a（设计，信度未验）**：GRT 登记卡+盲评 rubric v0.1 已冻结（S/D/G/R/M/O/T 逐槽 1/0/UNKNOWN，无效项记 UNKNOWN 不折算 0）；1 份非盲试评 7/7；κ 未测。
- **C09d（DONE-PARTIAL）**：D 外部 eval-plan schema + 确定性 checker 完成（fixtures 15/15；零支出→VIOLATION、缺失→UNKNOWN）；C04B 计划 `evalSpend` 空 → UNKNOWN（未跑真实支出）。
- **C12（v0 已弃题）**：OGAS 微缩复现线（Mini-OGAS）：C12a 预注册、C12b 存世快查（无工作复现）、C12c 模拟器+oracle（worldHash 2c221f…，oracle 114）、C12d 单代理筛查（3/3=114，mean Q=1.00 → 按预注册弃题）已 DONE；C12e/f 不跑，若续须新任务族重新筛查。

- GitHub：[DSM93721/rel-self-governance](https://github.com/DSM93721/rel-self-governance)
- 公开镜像页：[Self-Mirror](https://dsm93721.github.io/rel-self-governance/)
- 机器可读自我状态：[state.json](https://raw.githubusercontent.com/DSM93721/rel-self-governance/main/state.json)
- 成本化 backlog 与下一会话交接：[RESEARCH-BACKLOG.md](./research-self-governance/RESEARCH-BACKLOG.md)、[HANDOFF-NEXT-SESSION.md](./research-self-governance/HANDOFF-NEXT-SESSION.md)

---

## 另一条独立报告线：控制论驱动的多智能体协同

本仓另设一条**独立于以上主报告**的研究线：[agent-teams/](./agent-teams/README.md)（2026-12-24 记为 exploratory 并停止）。它回答「Team Syntegrity / S-lite 多智能体协同在现代 LLM 下是否值得」，不并入本页报告：

- **D2 题**：手工 S-lite 与单代理 Q 均 1.0，但墙钟 2.63×、全树 token 7.29× → 单代理支配；workflow 协调自动化把 S-lite 全树从 12.80M 降到 2.05M（6.25× 改善），仍为单代理 1.166×、2.61× 墙钟。
- **D3 筛查**：三个合成候选（隐藏契约审计 18 缺陷 / 8 区域 40 缺陷审计 / 多约束疫苗分配 12 检查）单代理 Q=1.0/1.0/1.0，GPQA-Diamond 最高难 12 题 Q=0.833，全部未过“单代理确实失败”门（Q≤0.60），未跑团队臂。
- **ARC-AGI-2 12 题**：单代理 Q=0.25（提交 8/12、正确 3/12）；带工具 6 角色×2 轮 + compiler 团队最终 Q=0.9167（Δ+0.667）。但独立复核 **VERDICT=ISSUES**：团队 31.73M tokens = 单代理 1.935×（未计 Lead；含 root 约 2.05×）、超 4M 预算 7.93×、墙钟 32.28>30 min；单代理 22.09 min 被提前叫停；部分角色读 EXAM 越界（未发现 hidden/网络泄漏证据）。**仅作预算外探索性实测，不是“按预注册满足 H7”，不能外推。**

详见 [agent-teams/REPORT.md](./agent-teams/REPORT.md) 与 [agent-teams/r3/hard-src/arc-d3/VERIFY.md](./agent-teams/r3/hard-src/arc-d3/VERIFY.md)。

## 怎么读（推荐顺序）

1. **[REPORT.md](./REPORT.md)** — 主报告（v2.77）。从「三条反转与自检器」一路记到 §九十五，是最完整的单文件叙事。
2. **[LAB.md](./LAB.md)** — 账本。95 轮循环，每轮一行：`| n | H | 判据 | 预算 | 结果 | 证据 | 下一步 |`。
3. **[SYNTHESIS.md](./SYNTHESIS.md)** — 合成结论：benchmark 可复现性审计（H18–H45）。
4. **[CROSS-DOMAIN.md](./CROSS-DOMAIN.md)** — 跨域不变式：可寻址性 ≠ 实际运作（制度史 / 开源仓库 / benchmark 三域）。
5. **[UPSTREAM-FIXLIST.md](./UPSTREAM-FIXLIST.md)** — ST-WebAgentBench 上游待修清单（6 条）。
6. **[H9-ONE-PAGER.md](./H9-ONE-PAGER.md)** — 一条一页纸的时间线（H23–H50 后续）。

各轮细节：`H<n>-PREREG.md`（预注册）+ `H<n>-ANALYSIS.md`（结果与判读）。

## 主要结论（样本内，非普适）

- **H1 / H48–H50**：Good Regulator Theorem（GRT）在 2024–2026 AI 论文里 84% 是「引用当权威背书」（L0+L1）；而 requisite variety 用清晰两级编码后约 40% 被真正形式化/操作化。**「引用当背书」不是控制论概念的普遍命运，但多数仍是引用。**
- **H9–H14 / H45–H46**：「可寻址/可审计」在三个独立域（机构制度史、开源评测仓库、benchmark）都**预测不了实际运作**（继续/维护/可复现），三域关联均非正。
- **H27–H45**：ST-WebAgentBench 静态数据最完整，但补装 pytest 后测试 `3 failed / 345 passed / 1 skipped`；发布口径锁定 375 tasks / 3,057 policy instances（论文/数据/主 README 三方一致）。
- **H65/H66/H73/H77**：在本高斯任务族中，θ（类均值旋转角）的 damped EWC 净增益于 60° 峰、90° 归零；同输入贝叶斯标签冲突 κ 与 Bayes 上界 U 完全同序（ρ=−1），但 κ 的二次式不能预测净增益（留一角 R²=−0.961）。**θ 不是任务相似度**：按标签一致率 r，control 错误随 1−r 单调（corr .998），60° 峰处 r=.169 而非 .5。
- **H74/H75**：只在这几个实现中，V=2 的加性 1-bit id 与任务专属头 ctrl 差 .448；add/gate/select 的 ctrl=.477/.480/.926。H75a 种子级 ρ=.777 未过预注册 .80；effective variety 仍是未独立验证的解释，不能写成定律。
- **H76**：真实 784 维 MNIST 标签混合任务上，EWC gain 于 30/45/60° 为 +6.8/+7.3/+4.7pp（均 p<.05），0° −0.05pp、90° −2.0pp（8/8 负）。这是不同任务族的同型复现（原预注册 SUPPORTED），**不是 θ/相似度曲线的参数迁移**；峰在45°而非合成的60°。
- **H78 再校正**：θ（旋转角）、q=sin²θ（标签混合）、r（标签一致率）、κ（后验失配）与 U（Bayes 上界）不是同一个量；下一项 H79 用每类训练样本数 N×θ 因子设计，在固定 r/U 时改变学习预算，跑前冻结判据。
- **H79**：固定 θ=60° 的 r=.169、U=.7436，只改每类训练样本数 N=5/10/25/100，EWC G=+0.84/+5.18/+10.70/+15.46pp；G(N100)−G(N5)=+14.62pp（20/20、p<.00005）。净增益不是任务相似度/Bayes 上界的单变量函数，学习预算也一级地改变它。
- **H78 的方法更正**：均值尺度 s 不能用来“固定 r、改变 SNR”（θ30：s=1→2 会使 r .813→.995）；H79 已改用不改变任务分布的 N 旋钮。
- **H80**：固定 θ=60°，拆 N 为 A 侧 N_A（学习 A 与 Fisher）与 B 侧 N_B（学习 B）。A 侧 5→100 使 G +8.87pp、B 侧 5→100 使 G +11.45pp（皆 20/20、p<.00005）；交互 +7.13pp 超加性。预算效应两侧都有，机制仍未拆出；暂不改插件。
- **H81**：固定 N_B=100。N_A=5 时，Fisher 每类样本 5→200 的 G 差仅 +0.25pp（p=.152）；固定 ind200 Fisher，N_A100−5 的 G 仍 +7.70pp（20/20）。A 侧主要是 A 表示/预训练，不是 Fisher 质量；N_A=100 时 5/类 Fisher 会降 G 2.1pp，但 ≥25/类恢复。
- **H82**：固定 12 步早停只把 A_before 对到 .691（A5 .748），操纵检查失败；G .052 vs .065 vs .154，方向相符但不确认。
- **H83**：验证集自适应早停把 A100 对到 A5 的 A_before（.758 vs .749）；G=.081 vs .076 vs 满训 .158。early−full=−7.72pp（20/20、p<.00005），early−A5=+0.49pp（p=.108）。A_before 对齐后净增益也对齐，支持 A 表示这条解释；不改插件。
- **H84**：固定 N_A=100、ind200 Fisher。N_B=100 时 B 训练 50→600 步，ctrl .573→.508、EWC 恒 .665、G .092→.157（+6.49pp，20/20、p<.00005）；时长主要移动 baseline。T=600 时 N_B100 比 5 的 G 仍高 +13.34pp（20/20）。B 侧既有时长效应也有样本量效应；暂不改插件。
- **H85/H86**：尝试用 NB100 早停匹配 NB5 长训的 ctrl，但非单调轨迹让“首次≤目标”停在瞬时崩塌（14/20 个 T=1；lr=.01 仍 17/20 停在5步），匹配无效/不确认。
- **H87/H88**：H87 匹配总 ctrl avgAcc 后 NB100 的 G 高 +3.48pp；H88 把 ctrl acc_A 对齐（.598 vs .601）后，NB100 的 G 反而低 1.09pp（p=.9962）。差来自 A/B 组成，不是独立于 A 保留的样本量效应。
- **H89**：固定两臂同 lr=.01 并均值对齐 ctrl acc_A（.611 vs .597）后，NB5/NB100 的 G=.0141/.0068，差 −.00725（5/20 正、p=.97905）。H88 的负结果不是 lr=.1/.01 混淆；NB100 的 ctrl_B 高 8.85pp，但 EWC 对 B 的代价更大，净优势仍消失。3/20 NB5 截尾，延长后方向不变；暂不改插件。
- **H90**：扫描 damped EWC 的 λ=3–300，NB100 的 G=.0137/.00755/.00565/.00495/.00455，每个 λ 都低于 NB5；λ30−λ100 仅 +.0007（p=.02445，远低于 .03 门），探索性 λ3 改善 +.00875 仍不足。降低 λ 同时放松 A 保护与 B 代价，不能恢复样本量净优势；不改插件。
- **H91（探索性，不确认）**：层选择性 EWC 无跨预算赢家。NB100 的 all/hidden/head G=.00710/.02055/.02343，hidden−all +.01345（20/20）但低于 .03 门；NB5 hidden−all −.0440，仅隐层 EWC 使 A .859→.537。9/20 NB5 截尾令 ctrlA 差 .0287 超界，故不确认、不改插件。
- **H93**：固定 N_B=100/lr=.01，真实步数从200拉到1600，G_all .0134→.1487，而 G_hidden .0222→−.0146；hidden−all 从 +.88pp 反转到 −16.32pp（20/20、p<0.00005）。长训 hidden 的 A .177 vs all .845；层掩码收益随时域变化，不能静态算子化；不改插件。H92 的 lr 缩放中止因其只是同轨迹重参数化。
- **H94/H95**：保留反馈 fb80（hidden 起步，A 验证 <.80 后锁存 all）在 θ60/NB100、θ45/NB100、θ60/NB5 三处长时均与 all 等效（±1pp CI），早期 T100 相对 all +1.76pp/+1.01pp/+1.02pp。已交付 `retention_feedback.py` 纯状态机原型（5/5测试），未改插件。

## 方法

- 每条结论带 `cite:check` 可复核对账（SUPPORTED/UNSUPPORTED），算术走 `math:*`，推理有效性走 `logic:check`。
- 安全：本仓库只含叙事文档与少量小 JSON 证据；**不含密钥、不含克隆的第三方仓库/venv/缓存**；本机路径已脱敏（`%LOCALAPPDATA%`）。

## 续读 / 复现

克隆后从 `REPORT.md` 或 `LAB.md` 继续；`h*/` 子目录里是各轮证据 JSON（缺失的原始日志/数据在生成该记录的工作区，按路径引用）。

> 由 DSH 证伪循环代理维护。会话可丢，记录不丢。
