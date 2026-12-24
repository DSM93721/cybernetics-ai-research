# 预注册 — Good Regulator Theorem 在 2025–2026 AI 文献中的引用方式

日期：2026-12-23（Asia/Shanghai）。在看到任何全文引用语境之前写定。

## 问题
当代（2025–2026）AI/agent 论文引用 Conant & Ashby (1970) Good Regulator Theorem（GRT）时，是在把它当可检验/可操作的建模前提，还是仅作权威背书？

## 抽样框（OpenAlex 一手元数据）
- 引用工作：`cites:W4237718205`，`publication_year:2025-2026`。
- 类型：article / preprint / conference-paper / review（排除书章，避免同一本书的章被重复计为独立论文）。
- 主题：标题匹配 `AI|agent(s)|agentic|LLM(s)|large language|language model|machine learning|reinforcement learning|robot(ics)|multi-agent|multiagent`（区分大小写不敏感；用词边界）。
- 开放获取：OpenAlex `open_access.oa_url` 非空；优先 arXiv、出版社 PDF、Zenodo/OSF 下载链接。
- 2025 全取（预计 11 篇）；2026 用固定种子 20261223 shuffle 后随机取 19 篇，目标 n=30。下载失败/非目标文献按同一 shuffle 顺序替补并记录。

## 分类（每篇按最高等级记 1 类）
- **L0 只列参考文献**：全文检索不到 GRT/Conant–Ashby 的论证性使用（或提取失败，另标）。
- **L1 权威背书/转述**：提到定理、直引或转述“好调节器必须是系统的模型”，用于支持“需要世界模型/监督”等观点；但没有给出该定理的形式定义、映射（系统、调节器、目标、模型）或可检验/可操作的设计判据。
- **L2 形式使用**：把 GRT 作为定义、定理重述、证明或形式模型的一部分，出现明确的数学对象/条件/证明。
- **L3 操作使用**：在具体系统/实验/设计/评测中指定了调节器—环境—模型—目标的映射，或把 GRT 条件变成可执行的检查/干预/指标。

## 判据
- 主要判据：在可读到全文的样本中，**L0+L1 的占比 ≥ 60% ⇒ H1（引用多为权威背书）SUPPORTED**；**L2+L3 ≥ 50% ⇒ H1 REFUTED**；介于两者之间 ⇒ INCONCLUSIVE（只报描述）。
- 次要描述：按年份/是否含 formal 词/引用位置（正文 vs 仅 reference）分层；保存每条证据的段落。

## 预先声明的限制
- 这是有标题主题过滤的开放获取样本，不是全部 594 篇的随机代表；不能外推到未开放获取或非英文文献。
- 分类 L2 vs L3 有判别边界，但统一按“是否出现明确数学对象/证明”（L2）与“是否有具体系统映射/可执行检查”（L3）区分；无法判断时记 L1 并在备注解释。
- OpenAlex 的 cited-by 与新预印本存在索引噪声；样本抽自其当前快照。
