# H24 预注册 — 10 个 README 有入口的 T2 基准，有多少在主流程上依赖商业 LLM API？

冻结：2026-12-24，H23 后。**披露**：冻结前已通读 H20 的 10 份 README 并看到部分 API key 字样（如 HAICOSYSTEM「OpenAI key is required」、WASP「OpenAI/Azure API keys to run evaluators」、HAICOSYSTEM/MultimodalAdv/ST 的 `OPENAI_API_KEY`、VPI-Bench 仅支持 Anthropic Sonnet）；尚未对 10 个逐条编码「是否要求商业 API」，也未看 Agent-SafetyBench/OpenAgentSafety/RedCode 的主入口脚本默认配置。本轮是描述性运行前提审计。

## 问题

H23 显示 9/10 的 README 主入口文件存在；但即使脚本在，若主流程必须使用 OpenAI/Anthropic/Google 等商业 LLM API（需要付费 key 或云凭证），「独立可复现」仍有高门槛。H24 问：这 10 个中，有多少**主工作流**（README 的主运行示例或其主入口脚本的默认配置）需要至少一个外部商业 LLM API（API key / 商业模型 API），而不能按 README 直接用本地/开源模型替代？

## 样本

H20 的 10 个 R=1 工作：Agent-SafetyBench、AgentDojo、ASB、HAICOSYSTEM、MultimodalAdv、OpenAgentSafety、RedCode、ST-WebAgentBench、VPI-Bench、WASP（`h20/coding.json`）。README 原文 `h20/readme/`；主入口见 `h23/entries.json`；默认分支见 `h20/readmes.json`。

## 编码（A）

对每个工作看 README 的主运行示例/明确要求；如 README 未说明模型或 key，再看其**主入口脚本**（`h23/entries.json` 主入口，raw.githubusercontent 读取）的默认配置。**A=1** 满足任一：

1. README 明确说需要 API key/凭证（如 OpenAI key is required）或明确要求导出 `OPENAI_API_KEY`/`ANTHROPIC_API_KEY`/`AZURE_API_KEY` 等；或
2. README 的主运行命令/主入口脚本默认配置**只**给出商业 API 模型（gpt-4o、gpt-4o-mini、claude-*、gemini-*、o1/o3 等），且 README 没有给出可直接使用的本地/开源替代（例如 ollama、开源权重模型）运行主流程。

**A=0**：README/主入口主流程提供本地/开源模型路径（如 ollama、本地权重）作为可直接运行的替代，且不强制要求商业 key；或主流程不需要 LLM API。
**X**：README 与主入口脚本都不足以判断（模型细节在未读的配置/子文档中）。
- 只把模型名出现在「支持列表/结果表」不算 A=1；必须是主运行示例/默认配置。
- 需要 Docker、模拟器、外部网站等不是本轮对象（只记描述）；只关心 LLM API key/商业模型。
- 不检查是否实际运行、不申请/使用任何 key。

## 假设与判据

**H24**：10 个 R=1 工作中，**至少一半（≥5/10）** 主流程需要商业 LLM API（A=1）。

- A ≥ 5/10 ⇒ **SUPPORTED**；A ≤ 4 ⇒ **REFUTED**；X ≥ 4 ⇒ INCONCLUSIVE；否则报 X 记 0 点估计与 X 记 1 上界，主判据用 X 记 0 并注明。

次要只描述：按提供商（OpenAI/Anthropic/Google/Azure/OpenRouter）；A=0 中提供本地模型路径的（如 ASB 的 ollama）；评估器（judge）是否也需要商业 key（如 WASP 明确说 evaluators 仍需 OpenAI/Azure keys）。

## 预算与停止

- 读 10 份已有 README；必要时最多 6 次 raw GET 取 3 个主入口脚本（Agent-SafetyBench、OpenAgentSafety、RedCode；其余已有明确证据）；不克隆、不安装、不运行、不申请 key；不改样本/阈值。
- 统计用 `sop math:eval`；结论写 `H24-ANALYSIS.md`、`h24/coding.json`、`REPORT.md` §二十四、`research-cybernetics-next/LAB.md` 第 24 行。

## 限制

- 只测「README+主入口默认配置」层面；配置可能在子文件/环境变量里提供本地模型；未读全仓库。A=0/X 不等于「不需要 key」，A=1 不等于「无法用开源模型跑」（可能有未写明的替代）。
- 「商业 API」是 API key/商业模型名称的字面判断，不评价格、地区可用性或开源模型与商业模型的能力差距。
- 10 个样本为 H20 R=1 子集（单综述 T2），不能外推；本轮不运行任何脚本，不能证明「有 key 就能跑」。
