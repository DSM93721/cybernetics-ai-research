# C11b 全 60 篇数据扫描 — 结果

日期：2026-12-25 · 状态：**DATA-SWEEP（60 篇摘要/被引标题；零命中；不是双编码/κ）** · 成本 M（OpenAlex API；无 LLM）

## 结果

按 [expand-all.mjs](expand-all.mjs) 对 C11a 的 60 篇样本扫描：

- **60/60** 篇取到 OpenAlex `abstract_inverted_index` 并重建摘要；
- 60 篇共有 **1853 个唯一被引 work**，其中 **1806/1853** 取到 title/year（47 缺失，约 2.5%）；
- 用两套词表做**信号扫描**（不是编码）：
  - self-named（标题/摘要）：cybernetic/cybernetics/control theory/requisite variety/viable system/good regulator/Ashby/Stafford Beer/Wiener/von Foerster/feedback control/self-regulat → **0 篇命中**；
  - structural（被引标题）：cybernetic/Design for a Brain/Introduction to Cybernetics/Heart of Enterprise/Brain of the Firm/viable system/requisite variety/good regulator/Sciences of the Artificial/Architecture of Complexity/general system theory/feedback control → **0 篇命中**。

因此在这个 C11a 框内，**没有显式的控制论/控制理论“祖先”信号**（至少在摘要与被引标题层面）；若后续按这两个二值标签双编码，结果将是全 0、κ **UNDEFINED**（零变异），不得写 1。

## 边界（不要把零命中写成不存在）

- 词表/标题-摘要层面有限；经典祖先可能通过更宽的概念（feedback、self-correction、regulation、stability、systems）出现，或被引标题未包含上述词；没有读全文/引用上下文，不能断言“没有结构祖先”。
- 47 个被引元数据缺失（约 2.5%），可能影响边界；样本是 C11a 的 arXiv cs.AI/CL/MA + 摘要字面 “LLM agent” 框，不外推全领域。
- 没有做“自称学科祖先 vs 结构祖先”的**双人独立编码**；因此 C11b 仍未完成，只把数据扫描和零变异风险钉死；若要回答 C11b 需在更合适/定向的样本上做全文上下文编码。

## 证据

[signals-all.json](signals-all.json)、[expanded-all.json](expanded-all.json)、[expand-all.mjs](expand-all.mjs)、`raw/all/`。
