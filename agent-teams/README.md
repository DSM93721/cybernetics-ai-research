# 控制论驱动的多智能体协同（S-lite / D3 探索）

> **独立研究线。** 本目录是同一「控制论与 AI」专题下的一份**独立报告**，与仓库根目录 `REPORT.md`（早期控制论概念在当代 AI 中被引用/被使用的文献与 benchmark 审计，H1–H95）**分开**；根报告没有混入本内容。

**状态：exploratory，已停止（2026-12-24 用户决定）。** 全部为 n=1、单题/单次、同一模型的探索性观察或预注册筛查结果；不是确认性结论，不能外推。

## 推荐阅读

1. **[REPORT.md](./REPORT.md)** — 完整叙事：缘起与控制论框架 → r1 协议 → r2 手工 S-lite → r3 workflow 协调自动化 → 5 个 D3 候选筛查 → 唯一过门的 ARC-AGI-2 团队臂 → 独立复核 ISSUES → 停止决定。
2. **[LAB.md](./LAB.md)** — 账本：每轮 `| n | H | 判据 | 预算 | 结果 | 证据 | 下一步 |`，含全部修正与停止规则。
3. **[r2/slite/RESULTS.md](./r2/slite/RESULTS.md)** — 手工 S-lite vs 单代理的对等实验（D2 题，Q 均 1.0）。
4. **[r2/slite/workflow/RESULTS.md](./r2/slite/workflow/RESULTS.md)** — workflow 协调自动化复跑（6.25× 改善 vs 手工，但仍被单代理支配）。
5. **[r3/hard-src/arc-d3/VERIFY.md](./r3/hard-src/arc-d3/VERIFY.md)** — 唯一一次团队臂（ARC-AGI-2 12 题）的独立复核：VERDICT **ISSUES**。
6. 预注册与原始证据：`r3/PREREG-D3*.md`、`r3/d3-audit*/`、`r3/hard-src/arc-d3/`、`r3/hard-src/gpqa-d3/`。

## 三行结论

- **D2 易题**：手工 S-lite 与单代理 Q 均 1.0；S-lite 墙钟 2.63×、全树 token 7.29×。workflow 协调自动化把 S-lite 从 12.80M 降到 2.05M（6.25×），但仍为单代理的 1.166×、墙钟 2.61× → **单代理支配**。
- **D3 筛查**：三个合成候选（18 缺陷审计 / 8 区域 40 缺陷审计 / 多约束疫苗分配 12 检查）与 GPQA-Diamond 最高难 12 题，fresh 单代理 Q=1.0/1.0/1.0/0.833，全部在筛查门被弃题，未跑团队臂。
- **ARC-AGI-2 12 题**：单代理 Q=0.25（提交 8/12、正确 3/12）过筛查门；团队（6 个带工具 fresh 角色各 2 题×2轮 + compiler）最终 **11/12=0.9167**（Δ+0.667）。但独立复核 **ISSUES**：团队 31.73M tokens（单代理 16.40M，1.935×；未计 Lead）、超 4M 预算 7.93×、墙钟 32.28>30 min；单代理 22.09 min 被提前叫停；部分角色读 EXAM 越界（无 hidden/网络泄漏证据）。**仅记为预算外探索性实测，不是“按预注册满足 H7”。**

## 口径说明

- 本目录不含第三方数据集的题目/答案原文（GPQA 按原站要求不再分发题目/答案；ARC-AGI-2 公开题答案键已在原仓库公开，本目录保留本实验生成的题面与结果）。
- 本工作线早期（r1/r2/r3-workflow）的完整文件也在此目录：`r1/`、`r2/`、`PROTOCOL.md`、`THEORY.md`、`VERIFY.md`、`PILOT-AUDIT.md`。
