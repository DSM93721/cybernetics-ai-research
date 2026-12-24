# 控制论与 AI 研究记录（Cybernetics & AI Research Record）

**关键词 / Keywords**: cybernetics, AI, falsification loop, Good Regulator Theorem, requisite variety,
homeostasis, self-organization, catastrophic forgetting, continual learning, EWC, damped EWC,
calibration, OOD detection, benchmark reproducibility, DeepSeek Harness, agent, reproducible research.

这是一条**证伪循环（falsification loop）**研究的持久记录：用可证伪判据、预注册、30 种子配对检验，
检验「早期控制论概念在当代 AI 中是被真正使用，还是只被权威背书」，并把被使用的概念变成可训练机制做干预实验（H54–H71）。
每条结论带证据与可复现判据。

## 一页速读

- **[SUMMARY.md](./SUMMARY.md)** — 四条主线的一页速读（H1–H71）。
- **[MECHANISM-SYNTHESIS.md](./MECHANISM-SYNTHESIS.md)** — H54–H71 机制干预综合报告（结论、谱系表、方法学、局限）。
- **[REPORT.md](./REPORT.md)** — 主报告 v2.56（完整叙事）。
- **[LAB.md](./LAB.md)** — 账本：72 轮，每轮一行 `| n | H | 判据 | 预算 | 结果 | 证据 | 下一步 |`。

## 主要结论（样本内，非普适）

1. **引用 vs 使用**：Good Regulator Theorem ~16%（多为权威背书）、requisite variety 40%、
   homeostasis 80%、self-organization 70%（口径不一仅方向性；H1/H48–H51/H53）。
2. **可寻址性 ≠ 实际运作**：三域（机构制度史 / 开源评测仓库 / benchmark）关联均非正（H9–H14、H45–H46）。
3. **benchmark 可复现性**：ST-WebAgentBench 375 tasks / 3,057 policy instances；补装 pytest 后
   `3 failed / 345 passed / 1 skipped`（H27–H44、[UPSTREAM-FIXLIST.md](./UPSTREAM-FIXLIST.md)）。
4. **机制干预（H54–H71）**：**稳态不是一个机制**——naive 权重范数稳态无效、激活统计稳态无效、
   damped EWC（Fisher 权重正则 `λF/(1+λF)`）显著降遗忘（2-class +0.30、5-class +0.63）；
   任务共享度决定零和 vs 净增益（θ=90° 守恒、60° 峰 +0.151、85→90° 崩塌）；
   校准/鲁棒/OOD 改善多为准确率副产品（accuracy-matched 后消失）。
5. **方法学**：H62–H64 修 in-place ndarray bug 并重跑 H54–H61（原判定全复现）；
   预注册 + 30 seeds + 配对单侧符号置换检验（`math:permtest`）。

## 怎么读 / 目录

- `H<n>-PREREG.md` / `H<n>-ANALYSIS.md` — 每轮预注册与结论；`h<n>/` — 各轮脚本与 `result.json`
- `SYNTHESIS.md`（benchmark 可复现性）、`CROSS-DOMAIN.md`（跨域对照）、`G2-AUDIT.md`、
  `UPSTREAM-FIXLIST.md`、`H9-ONE-PAGER.md`（时间线）

## 方法

- 对账：`cite:check`；精确算术：`math:*`；推理：`logic:check`；统计：配对单侧符号置换 `math:permtest`（P=20000）。
- 安全：只含叙事文档与小 JSON 证据；无密钥、无第三方仓库/venv/缓存；`priv:scan` 153 文件 0 hit。

## 复现

克隆后从 `SUMMARY.md` 或 `MECHANISM-SYNTHESIS.md` 读起；各轮脚本在 `h*/`（`h54` 在仓库根 `h54/intervene.py`）。
复跑：`python h<n>/intervene.py`（纯 numpy），30 种子结果应一致。

## 相关仓库

- [dsh-superop](https://github.com/DSM93721/dsh-superop) — 确定性工具面 `sop`（`math:permtest`、`math:stability` 来自本研究）。
- Gitee 镜像：https://gitee.com/dsm93721/cybernetics-ai-research

> 由 DSH 证伪循环代理维护。会话可丢，记录不丢。
