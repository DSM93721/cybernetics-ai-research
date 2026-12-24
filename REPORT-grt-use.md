# 引用了 ≠ 用上了：Good Regulator Theorem 在 2025–2026 AI 文献中的使用层级

> 续《无记忆趋同》v0.4。日期：2026-12-23（Asia/Shanghai）。状态：**一轮完成（pilot）**。
> 预注册：`research-cybernetics-next/PREREG.md`；编码：`coding.json`；原始上下文：`data/contexts.json`。

## 问题

上一版找到了一批在摘要或参考文献里「认祖」的 AI 论文。但**承认一个定理**和**把它变成可检验的建模前提**是两回事。本问：2025–2026 年 AI/agent 领域引用 Conant & Ashby (1970) 的论文，是在使用 Good Regulator Theorem（GRT），还是仅在文中给它一个权威位置？

## 结论（pilot）

- 从 OpenAlex 当前快照拉到 `cites:W4237718205, publication_year:2025-2026` 共 525 篇（2025: 84；2026: 441；2024: 69 未入本问）。
- 预注册抽样框（AI 标题词、开放获取、article/preprint/conference/review）有 61 篇；固定种子抽 30 篇，另按同一 shuffle 顺序取 5 篇替补。最终拿到 **27 篇全文**（30 篇核心中 22 篇），其中 **2 篇是 OpenAlex 误配**（#10 下载到的版本不含 GRT；#19 只引 Ashby 1956，不引 Conant–Ashby），**25 篇进入编码**。
- **21/25 = 84.0% 属 L0+L1（只列参考文献、转述、权威背书或类比）；4/25 = 16.0% 属 L2+L3（形式化或操作化）。** 预注册判据为 L0+L1 ≥60% ⇒ SUPPORTED，故 **H1 SUPPORTED**。Wilson 95% CI：65.3%–93.6%。
- 敏感性：把 8 篇因全文拿不到而缺失的核心样本**全部按 L2/L3 计**，L0+L1 仍为 21/33 = 63.6%（仍过预注册门槛）；缺失样本若多数是背书型，实际比例只会更高。
- 按年份：2025 年 9/10 是 L0+L1（90.0%；L2=1，L3=0）；2026 年 12/15 是 L0+L1（80.0%；L2=1，L3=2）。描述上 2026 年的形式/操作使用有抬头，但仍只占两成左右。

## 分类表

| 等级 | 标准 | 2025 | 2026 | 合计 |
|---|---|---:|---:|---:|
| L0 | 只有参考文献，主文无可定位的论证性使用 | 3 | 1 | 4 |
| L1 | 转述/权威背书/类比，无 GRT 的形式定义、映射或可检验设计 | 6 | 11 | 17 |
| L2 | GRT 进入定义、定理重述、证明或形式模型 | 1 | 1 | 2 |
| L3 | 在具体系统/设计/实验里给出 GRT 条件的映射或可执行检查 | 0 | 2 | 2 |
| X | 版本不符/不含 GRT（不计入分母） | 1 | 1 | 2 |

（分母：2025 年 10，2026 年 15，共 25。完整 27 行编码见 `coding.json`。）

### 表现最好的例子

- **L2 形式化/改造**：Virgo 等 *A “Good Regulator Theorem” for Embodied Agents*（2025）把经典 GRT 的「模型」定义换成 observer-relative 的信念解释，并证明新定理；#22 *Beliefs in feedback* 称其 Corollary 2 是 GRT 在 predictive-state setting 下的 formal refinement。
- **L3 操作化**：*The Anatomy of a Blind Spot* 把 GRT 落成 h:S→R 的 adequacy 条件（h(w)=h(w′) ⇒ a(y,w)=a(y,w′)），然后用于 LLM judge 的输入信息实验；*The CASE Framework* 把监督者「必须含被监管者的模型」落成具体设计——supervisors 读的是 intents / envelopes / deviation scores，而不是 raw traces。
- **L1 的典型样貌**：「According to the Good Regulator Theorem... every effective regulator must embody a model」（为模型/干预背书）；「resonates with the Good Regulator Theorem」（为实验结果加注）；「classical statement ... Recent work develop this」（相关工作的历史注脚）。

## 方法学发现

1. **引用计数不是使用率。** OpenAlex `cites:` 只证明参考文献出现在机器可读的引用关系里；至少 2/27 的全文根本不含 GRT，或只引 Ashby (1956)。任何「某定理回到 AI」的结论，必须再往前做一步：全文引用语境审计。
2. **「认祖」也可能只是学术礼俗。** 21/25 的用途是：说明为什么需要模型、把实验结果与经典对齐、给一个框架贴祖先标签。真正提出 observer / mapping / adequacy condition 的只有 4/25。
3. **有两条不同的使用路线，不能合成一个比例。** 一条是形式化：把 GRT 重新定义/证明（2025 年的 Virgo 等）；另一条是工程设计：把 GRT 变成监督者需要「结构化行为模型」的要求（2026 年的 CASE）。前者产定理，后者产检查表。
4. **引用量在 2026 年暴涨，但里面混着书章与平台化预印本。** 探索性旁证：OpenAlex 快照中 2026 年有 441 篇引用工作（2025 年 84 篇，×5.25）；其中 225/441 = 51.0% 来源是 Zenodo（2025 年 6/84 = 7.1%）；有 113/441 = 25.6% 的论文出自「2026 年有 ≥5 篇引用工作」的作者。这提醒我们：**不能把 2026 年的 441 当成 441 个独立研究团队的采纳证据**（该段是探索性，不在 H1 的预注册判据中）。

## 可操作判据：GRT 使用登记卡

以后在设计文档、论文或 harness 文档里看到「good regulator theorem / 好调节器定理」，先填这五个槽：

1. **S / D / G**：被调节系统、扰动、目标/必需变量集合；
2. **R**：调节器（监管者/agent/evaluator）的动作与传感器；
3. **M**：模型的对象与粒度（状态、分区或预测关系）；
4. **O**：观察者与模型归属（谁把 M 归给 R；是系统内含还是外部解释）；
5. **测试**：若把 M 合并/扰动/替换，哪个可观测量会改变？（不能填这条 ⇒ 只是 L1。）

**判定规则（建议）**：填不出 M 与测试 ⇒ 只能写「motivational citation」，不得写「我们按 GRT 设计了系统」；能填 S/D/G/R/M 但填不出 O ⇒ 按第一版 GRT 用，必须声明忽略了 observer/二阶性；能填全 ⇒ 才可进入 L2/L3 设计。这个登记卡与 v0.4 的 E（Good Regulator 部署检验）是同一根轴，但把它变成了一页可逐项检查的准入表。

## 局限

- 抽样框要求标题出现 AI 词、开放获取、文章型（排除书章）；这是**可读性/主题过滤后的便利样本**，不是 594 篇的随机样本。不能把 84% 当成全库流行率。
- 30 篇核心只拿到 22 篇全文，另用了 5 篇预注册的 shuffled reserve；8 篇拿不到（SSRN/Zenodo/TLS 或 404）。缺失的 8 篇全算作 L2/L3 后，比例仍为 63.6%，但这是**最坏情形**而非普遍保证。
- 分类边界：L1 vs L2 看「是否作为形式模型的一部分」，L2 vs L3 看「是否有具体系统映射/可执行检查」。若作者的定理只是借 GRT 的直觉而非 GRT 本身，保守记 L1（例如 #30：虽有 formal selection theorems，但 GRT 未进入其假设/证明，双编码分歧后从 L2 降为 L1）。
- 双编码：第二编码员在未见第一份编码的情况下独立评了 27 条；原始一致 25/27 = 92.6%，Cohen's κ=0.873。两处分歧：#30（第二编码员记 L1，采纳，降为 L1）；#59（第二编码员记 L0，仍保留 L1——正文有一个可定位的 in-text 历史谱系句 "Similar ideas also appeared in control theory and model-based decision-making (Conant and Ashby, 1970; ...)"，不属于「只有参考文献」）。编码与原始意见见 `coding.json`、`coding-b.json`。
- OpenAlex 的 cited-by 含元数据误配与新预印本；2026 为当前快照年份，OpenAlex 收录偏好（Zenodo、书章重复）会放大计数。所以探索性引用量段只说明「不能把计数当独立采纳」。

## 下一步

- H2：把「使用登记卡」放到一个真实 agent harness/eval 设计任务里做预注册 A/B：强制填写 S/D/G/R/M/O 是否改变设计的具体性与鲁棒性（而不是只改变文字长度）。
- H3：对外部来源做 **observer attribution** 的可重复性测试：两个独立读者对同一引用片段编码的 κ≥0.8；若达不到，说明此分类只适合作为个案证据，不能承担大规模统计。
- H4：对 2026 引用量做去重：按 book DOI / 作者簇 / 平台合并后重算「独立工作」数，估计 441 篇中真正的独立学术工作是多少。
