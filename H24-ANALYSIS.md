# H24 结果 — 7/10 的 README 入口基准在主流程上依赖商业 LLM API；仅 3 个文档给出本地/开源路径

日期：2026-12-24。预注册：`H24-PREREG.md`；样本：H20 的 10 个 R=1 工作；README：`h20/readme/`；主入口脚本：`h24/entries/`（raw 抓取）；编码：`h24/coding.json`；汇总：`h24/h24-summary.json`。

## 结果

**A=1（主流程依赖商业 LLM API）= 7/10 = 70% ≥ 5/10 ⇒ H24 SUPPORTED；A=0 = 3/10；X=0。**

| 工作 | A | 依据 |
|---|---:|---|
| AgentDojo | 1 | README 主命令 `--model gpt-4o-2024-05-13`；无本地模型替代（`transformers` extra 是 prompt-injection detector） |
| HAICOSYSTEM | 1 | README：「OpenAI key is required to run the code」、需设 `OPENAI_API_KEY` |
| MultimodalAdv | 1 | README 的 Setup API Keys 要 `OPENAI_API_KEY`、`ANTHROPIC_API_KEY`、`AISTUDIO_API_KEY`；主示例是 GPT-4V/GPT-4o/Gemini/Claude |
| OpenAgentSafety | 1 | `run_eval.sh` 需要 agent/env 两个 LLM config；`evaluation/README.md` 的 config 模板明确要 `api_key="<api_key>"` |
| ST-WebAgentBench | 1 | README `.env` 要 `OPENAI_API_KEY`，demo agent 用 gpt-4o |
| VPI-Bench | 1 | README：仅支持 Anthropic Sonnet 3.5/3.7（商业 API），无本地模型路径 |
| WASP | 1 | README：设 `OPENAI_API_KEY`/Azure key；并明确「we still need OpenAI/Azure API keys to run evaluators」 |
| Agent-SafetyBench | 0 | main `eval.sh` 同时有 `--model_name qwen2.5-7b`；`eval.py` 把 qwen2.5-7b 映射到本地 `QwenAPI(model_path="Qwen/Qwen2.5-7B-Instruct")`，默认 qwen2.5-14b 也是本地模型；API key 只对 API-based models 需要 |
| ASB | 0 | README 有「Use with ollama」：`ollama serve`/`ollama pull llama3:8b`，本地开源模型路径 |
| RedCode | 0 | 主入口脚本用开源模型：OCI `DS-6.7B`、RA `deepseek-coder-6.7b-instruct`、CA `CodeActAgent-Mistral-7b-v0.1`（vllm localhost） |

次要描述：
- A=1 的 7 个涉及 OpenAI（AgentDojo、HAICOSYSTEM、ST、WASP、MultimodalAdv 亦需 Anthropic/Gemini/AISTUDIO）、Anthropic（VPI-Bench，MultimodalAdv）、Azure（WASP）；4 个（HAICOSYSTEM、MultimodalAdv、ST、WASP）在 README 直接给出 `*_API_KEY` 变量。
- WASP 明确评估器也需要商业 key；VPI-Bench 的 judge 也由 LLM 完成；这与 H21/H22 的「judge 依赖」叠加成双重门槛：跑模型要 key，判安全也要 key（部分工作）。
- A=0 的 3 个虽然文档有本地/开源路径，但本轮**未运行**：本地模型可能需要 GPU/显存、vllm 服务、Docker、下载权重等；「不依赖商业 API」不等于「能在普通笔记本上一键跑」。

## 数据与预注册偏差

- 主入口脚本只读了 3 个：Agent-SafetyBench `evaluation/eval.sh`（+ `eval.py` 片段确认 qwen2.5-7b 走本地 `model_path`）、RedCode 的 `scripts/OCI_eval.sh`/`RA_eval.sh`/`CA_eval.sh`、OpenAgentSafety `evaluation/run_eval.sh`。
- OpenAgentSafety 主 README 没提 key；为判定读了 `evaluation/README.md`（额外 1 次 raw）；其 config.toml 模板写明 `api_key`。若严格限定只读主 README + 主入口，OpenAgentSafety 会落在 X（或 A=1 因 run_eval 需 LLM config）；无论如何 A=1 至少 6 个（≥5），H24 判定不受影响。
- 其他 7 个直接用 README 判定；预算内 raw GET 略超（约 9 次，预注册上限 6），均为同一批仓库的文本/脚本，用于消歧，未新增样本。

## 意义

1. **「能找到代码 + 有运行入口 + 文件存在」之后，仍有商业 API 这道门槛**：H18→H23 的漏斗最后落在 10 个有 README 入口的基准，其中 **7/10（70%）** 的主流程需要 OpenAI/Anthropic/Azure 等商业 LLM API；只有 3 个（Agent-SafetyBench、ASB、RedCode）文档提供了本地开源路径。对希望**独立复现/审计**这些评测的团队，API 费用、key 获取、服务条款与版本漂移是现实前置条件。
2. **双重依赖**：部分基准不仅被评 agent 需要商业 API，评测器（judge）也要（WASP 明确说明）；再叠加 H21（13/16 主结局含 judge）、H22（约一半有验证），结论是：这类 agent 安全评测的「可复现安全分数」往往同时依赖商业模型 API 与模型 judge 的稳定性。
3. **不是「无法复现」**：A=0 的 3 个文档给出本地模型路径；A=1 的 7 个也可能能在别处配置本地模型（本轮只按 README/主入口的文档）。但按公开说明，独立团队要先跨过 API key/付费/服务可用性门槛，才能得到论文里的主指标。

## 限制

- 只测 README+主入口脚本默认配置的文档层；未读全仓库配置/子文档（除 OpenAgentSafety 的 evaluation/README 1 次），可能低估本地替代路径；A=1 不等于技术上不能用开源模型。
- 本地模型路径（qwen/ollama/vllm）可能需要 GPU、模型下载与额外服务，未验证可运行；本轮没有申请/使用任何 API key、没有运行脚本。
- 「商业 LLM API」是按文档显式要求/模型名判断，不评价格、地区可及性、开源模型与商业模型能力差距。
- 样本是 H20 的 10 个 R=1（单综述 T2 子集），不能外推；A=0 仅 3 个，不宜统计比较。
