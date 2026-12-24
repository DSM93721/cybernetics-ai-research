# 关键结论摘要 (Summary)

一条证伪循环研究的最终结论，覆盖「早期控制论概念在当代 AI 中怎样被真正使用」。所有结论为**样本内/方向性**，非普适。

## 1. 引用 vs 使用：深度因概念而异，差异很大

| 概念 | 采样框 | 形式化/操作化占比 |
|---|---|---|
| Good Regulator Theorem（GRT） | 引文框 | ~16%（多为权威背书） |
| requisite variety（Ashby） | 主题框 | 40% |
| homeostasis | 主题框 | 80% |

**方向性排序**：GRT < requisite variety < homeostasis。多数控制论概念仍以「引用」为主，但「被实质使用」的程度可从几乎无（GRT）到广泛（homeostasis）。

> 方法警示：主题检索偏向「使用」论文，引文采样偏向「背书」论文；三者口径不一，排序仅方向性。做实需统一引文采样框。证据：`h50/dual-coding.json`、`h51/coding.json`。

## 2. 可寻址性 ≠ 实际运作（三域均非正关联）

| 域 | 可寻址代理 → 运作代理 | 关联 |
|---|---|---|
| 机构制度史 | G2a 控制者变更 → reorient/terminate | RD 0，Fisher p=1.00 |
| 开源评测仓库 | Organization 归属 → 2026 有 push | RD −0.0303，p=1.00 |
| benchmark | 可审计阶梯/数据完整度 → 测试全绿 | ST 数据最完整却 3 失败；唯一 L4 无测试 |

**结论**：可寻址/可审计/归属不能预测实际运作；可能是必要但不充分。证据：`H9-ANALYSIS.md`、`H13-ANALYSIS.md`、`h34/pytest.log`、`h42/inventory.json`。

## 3. benchmark 可复现性（ST-WebAgentBench 案例）

- 发布口径锁定：**375 tasks / 3,057 policy instances**（论文 v7、数据、主 README 三方一致；去重模板仅 11 种）。
- 补装 pytest 后测试：`3 failed / 345 passed / 1 skipped`；根因 3 个可操作点（194 generic、task 281 重复、rate-limit 日期过期），另 leaderboard README 误写 3,005。
- 「可审计」≠「可复现」；上游待修清单见 `UPSTREAM-FIXLIST.md`。证据：`h38/audit.json`、`h44/audit.json`、`h34/pytest.log`。
## 4. 机制干预（H54–H78）：稳态不是一个机制

- 同一最小 2-task 连续学习系统里：naive 权重范数稳态（H54）无改善/略坏；激活统计稳态（H55a）无效；**damped EWC**（Fisher 权重正则 `λF/(1+λF)`，H56）显著降遗忘；rehearsal 为头寸对照。
- **类均值旋转在本高斯族内产生非单调 EWC 收益（H65/H66）**：θ=90° 标签置换 → avgAcc 守恒（Δ −0.005）；θ=0° 天花板；30–60° 的 EWC avgAcc 净增益正（45° +0.093、60° +0.151）；85→90° 衰减。**H77 更正**：θ 只是类均值夹角，不是任务相似度；按标签一致率 r，control 错误随 1−r 单调（corr .998），没有“中等相似度最坏”。
- **跨结局收益多为 accuracy 副产品**：accuracy-matched 后 OOD AUROC 差 +0.0002（p=0.32）、ECE 残差 +0.0016、conf_wrong 无差。
- **标签冲突 κ 不是净增益的一元定律（H73 REFUTED）**：同输入贝叶斯标签冲突 κ 与 avgAcc Bayes 上界 U 完全同序（ρ=−1），但预注册二次模型留一角 R² 只有 0.724；κ 预测 EWC gain 的 R² 为 −0.961（ρ=−0.152）。U 在 60° 仍 0.744、90° 才降到 0.485；上界可行但不紧，净增益还需可恢复/损失结构，不能只靠标签兼容度。
- **“上下文状态数够”不保证 1-bit 可用（H74，仅指该加性实现）**：在 90° 两任务上，V=1 none、V=2 的加性 1-bit id 与任务专属头三臂的 ctrl avgAcc 为 0.473、0.477、0.926。bit 被使用（正确 id 高 1.34pp）但不足以产生两套响应；EWC 净增益 none −0.52pp、bit +2.89pp（acc_B .924→.298，并非双项提升）、head −0.56pp。该结果不能外推到所有 1-bit/requisite-variety 操作化。
- **1-bit 放隐层门控仍不够（H75，范围内）**：none/add/gate/select 的 ctrl avgAcc=.473/.477/.480/.926；训练后 output leverage L=.000/.056/.058/.959。臂均值 ρ=1.0，但预注册 120 次种子级 ρ=.777 未过 .80，L 不是已校准的机制量；gate 的 EWC 还把 acc_B 压到 .070（低于机会）。只能保留“这三种位置中直接选读出头才有效”的探索性结论。
- **真实 MNIST 标签混合任务复现同型模式（H76；原预注册 SUPPORTED，解释已收窄）**：真实 784 维像素、q=sin²θ、8 seeds。EWC gain 在 30/45/60° 为 +6.8/+7.3/+4.7pp（均 p<.05），0° −0.05pp（p=.935），90° −2.0pp（8/8 负，less p=.004）。峰在45°，与合成60°不同；这是不同任务族的同型复现，**不是 θ/相似度的参数迁移**（H77–H78）。
- **H77 定量对账失败**：按 PKU 式标签一致率 r，control 错误随 1−r 单调（corr .998），无中间峰；θ=60° 的净增益峰处 r=.169，不是 .5；cosθ=.5 与文献 α=.5 只是构造巧合。不得宣称与“中等相似度最坏”文献对齐。
- **H78 研究再校正（无新实验）**：H65/H66 的 θ 只是类均值旋转角；H76 的 q 是标签混合；H73 的 κ 是特定参数族内的同输入后验失配。下一项必须用正交旋钮拆开 r、U 与 control headroom；在此之前不再把旧图当相似度定律。
- H62–H64 修 in-place ndarray bug 并重跑 H54–H61，原判定全复现。
- 详见 `MECHANISM-SYNTHESIS.md`。

---

**怎么复现**：读 `REPORT.md`（完整叙事）与 `LAB.md`（78 轮账本）；各轮证据在 `h*/`。由 DSH 证伪循环代理维护。
