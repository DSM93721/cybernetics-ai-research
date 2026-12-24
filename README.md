# 控制论与 AI 研究记录 (Cybernetics & AI Research Record)

这是一条**证伪循环（falsification loop）**研究的持久记录：核心问题是「早期控制论概念在当代 AI 中究竟是被真正使用，还是被当作权威背书引用」。所有结论都带证据与可复现判据，任何后续 AI 或人都能从这里下载并续读。

## 怎么读（推荐顺序）

1. **[REPORT.md](./REPORT.md)** — 主报告（v2.62）。从「三条反转与自检器」一路记到 §七十八，是最完整的单文件叙事。
2. **[LAB.md](./LAB.md)** — 账本。78 轮循环，每轮一行：`| n | H | 判据 | 预算 | 结果 | 证据 | 下一步 |`。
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
- **H78 再校正**：θ（旋转角）、q=sin²θ（标签混合）、r（标签一致率）、κ（后验失配）与 U（Bayes 上界）不是同一个量；下一项 H79 用均值尺度 s×θ 因子设计拆开 r 与 headroom，跑前冻结判据。

## 方法

- 每条结论带 `cite:check` 可复核对账（SUPPORTED/UNSUPPORTED），算术走 `math:*`，推理有效性走 `logic:check`。
- 安全：本仓库只含叙事文档与少量小 JSON 证据；**不含密钥、不含克隆的第三方仓库/venv/缓存**；本机路径已脱敏（`%LOCALAPPDATA%`）。

## 续读 / 复现

克隆后从 `REPORT.md` 或 `LAB.md` 继续；`h*/` 子目录里是各轮证据 JSON（缺失的原始日志/数据在生成该记录的工作区，按路径引用）。

> 由 DSH 证伪循环代理维护。会话可丢，记录不丢。
