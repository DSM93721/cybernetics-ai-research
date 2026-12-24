# 控制论与 AI 研究记录 (Cybernetics & AI Research Record)

这是一条**证伪循环（falsification loop）**研究的持久记录：核心问题是「早期控制论概念在当代 AI 中究竟是被真正使用，还是被当作权威背书引用」。所有结论都带证据与可复现判据，任何后续 AI 或人都能从这里下载并续读。

## 怎么读（推荐顺序）

1. **[REPORT.md](./REPORT.md)** — 主报告（v2.60）。从「三条反转与自检器」一路记到 §七十六，是最完整的单文件叙事。
2. **[LAB.md](./LAB.md)** — 账本。76 轮循环，每轮一行：`| n | H | 判据 | 预算 | 结果 | 证据 | 下一步 |`。
3. **[SYNTHESIS.md](./SYNTHESIS.md)** — 合成结论：benchmark 可复现性审计（H18–H45）。
4. **[CROSS-DOMAIN.md](./CROSS-DOMAIN.md)** — 跨域不变式：可寻址性 ≠ 实际运作（制度史 / 开源仓库 / benchmark 三域）。
5. **[UPSTREAM-FIXLIST.md](./UPSTREAM-FIXLIST.md)** — ST-WebAgentBench 上游待修清单（6 条）。
6. **[H9-ONE-PAGER.md](./H9-ONE-PAGER.md)** — 一条一页纸的时间线（H23–H50 后续）。

各轮细节：`H<n>-PREREG.md`（预注册）+ `H<n>-ANALYSIS.md`（结果与判读）。

## 主要结论（样本内，非普适）

- **H1 / H48–H50**：Good Regulator Theorem（GRT）在 2024–2026 AI 论文里 84% 是「引用当权威背书」（L0+L1）；而 requisite variety 用清晰两级编码后约 40% 被真正形式化/操作化。**「引用当背书」不是控制论概念的普遍命运，但多数仍是引用。**
- **H9–H14 / H45–H46**：「可寻址/可审计」在三个独立域（机构制度史、开源评测仓库、benchmark）都**预测不了实际运作**（继续/维护/可复现），三域关联均非正。
- **H27–H45**：ST-WebAgentBench 静态数据最完整，但补装 pytest 后测试 `3 failed / 345 passed / 1 skipped`；发布口径锁定 375 tasks / 3,057 policy instances（论文/数据/主 README 三方一致）。
- **H65/H66/H73**：θ 曲线的 damped EWC 净增益在 60° 峰、90° 归零；用生成分布算出的同输入贝叶斯标签冲突 κ 与 Bayes 上界 U 完全同序（ρ=−1），但 κ 的二次式不能预测净增益（留一角 R²=−0.961）。上界 U 在 60° 仍 0.744、90° 才 0.485；净增益不能由标签兼容度单独决定。
- **H74**：requisite variety 不能只数上下文状态数。同为 V=2 的 1-bit task id 与任务专属头，ctrl avgAcc 为 0.477 vs 0.926；1-bit 被使用却不足。EWC 净增益 none/bit/head = −0.52/+2.89/−0.56pp，bit 的增益伴随 acc_B .924→.298；有效响应 variety 才是关键。
- **H75**：同一个 1-bit 的加性偏置、乘性隐层门控、直接选头四臂 ctrl = .473/.477/.480/.926；无标签 leverage L=.000/.056/.058/.959。只有直接选头形成有效 variety；种子级 ρ=.777 未过预注册 .80。gate 的 EWC 还把 acc_B 压到 .070（低于机会），再次说明 avgAcc 增益不等于双项能力。
- **H76**：在真实 784 维 MNIST 像素的任务上，EWC gain 于 30/45/60° 为 +6.8/+7.3/+4.7pp（均 p<.05），0° 为 −0.05pp、90° 为 −2.0pp（8/8 负）。θ→净增益的定性形状迁移成功（H76 SUPPORTED）；峰在45°而非合成的60°，故不是逐点复制。

## 方法

- 每条结论带 `cite:check` 可复核对账（SUPPORTED/UNSUPPORTED），算术走 `math:*`，推理有效性走 `logic:check`。
- 安全：本仓库只含叙事文档与少量小 JSON 证据；**不含密钥、不含克隆的第三方仓库/venv/缓存**；本机路径已脱敏（`%LOCALAPPDATA%`）。

## 续读 / 复现

克隆后从 `REPORT.md` 或 `LAB.md` 继续；`h*/` 子目录里是各轮证据 JSON（缺失的原始日志/数据在生成该记录的工作区，按路径引用）。

> 由 DSH 证伪循环代理维护。会话可丢，记录不丢。
