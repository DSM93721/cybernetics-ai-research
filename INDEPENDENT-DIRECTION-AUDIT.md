# 独立方向审稿：fb80、控制论叙事与 `dsh-superop` 封装建议

**审稿人：** lit-auditor（受 lead 委派，独立研究方向审稿，未参与 H94/H95 实验）  
**日期：** 2026-12-24  
**审读范围：** `LAB.md` H79–H95、`SUMMARY.md`、`REPORT.md` v2.77 末尾、H93/H94/H95 分析与预注册、[retention_feedback.py](retention_feedback.py)、[test_retention_feedback.py](test_retention_feedback.py)、H94/H95 训练脚本及共用 damped-EWC 实现。另独立重跑原型单元测试：`python -B -m unittest -v test_retention_feedback.py`，5/5 通过。  
**联网检索边界：** 2026-12-24 用 Bing 检索英文学术网页，并核对 arXiv、ACL Anthology、IEEE 与 PNAS 页面。这是叙述性定向检索，不是系统综述；未检索到完全同构工作不等于“无人做过”。本轮只新写本文件。

## 0. 结论摘要

**建议：保留原型作研究工件，不封装进 `dsh-superop`；当前证据不足以支持“控制论启发的通用保留控制器”。先做真实数据上的决定性对照，再决定继续或封存。**

1. **H94b/H95 在其 toy 口径内过关，这点应保留。** 预注册、独立测试集、独立种子、长时等效界均有据；未发现测试集泄漏或把 `eval` 当训练信号的硬错误。H94 的 `fb80−all` 在 T100 为 +1.76pp，T1600 为 +0.005pp；H95 两设置在 T100 为 +1.010/+1.015pp，T1600 为 −0.0025/+0.03pp。这些数字本身成立。
2. **但“反馈的收益”尚未被识别。** T100 时控制器**尚使用 hidden 路径，T100 的 fb80 逐点等于 hidden-only**：H94 两臂 `G` 都是 −0.00598；H95 两设置 T100 的 fb 与 hidden `G` 也逐位相同。[H94 分析:9–18](H94-ANALYSIS.md#L9-L18)、[H94 训练循环:67–76](h94/intervene.py#L67-L76)。因此“相对 all 的早期收益”是**延迟加入输出层保护**的收益，不是测到了验证反馈带来的额外收益。
3. **最关键的缺失对照是固定时程切换。** 目前只比 ctrl / 全程 all / 全程 hidden / 反馈臂，没有人为设定的“第 k 步无条件切 all”。H94 的 fb75/fb85 长时也≈all，切换均值只从 89 变到 172.5 步（[H94 分析:19](H94-ANALYSIS.md#L19)）。这更像“晚一点全保护也能收敛”，尚不能证明闭环信号比钟表更值钱。
4. **另一缺失是对等数据预算的 rehearsal。** 控制器保留每类 500 个旧任务验证样本（共 2500 个，是 A 训练集 500 个的 5 倍、S2 的 B 训练集 25 个的 100 倍），每 10 步前向评估。它是强数据与计算特权，不是免费的“无记忆正则”。同缓冲 ER 是必要对照，不能用早期某次“头寸对照”替代。
5. **文献上不是新领域，增量很窄。** “稳态启发的正则强度控制”[Kim 等, IEEE Access 2021](https://ieeexplore.ieee.org/document/9317775/)、“逐层熵反馈调节”[Wu 等, arXiv 2025](https://arxiv.org/abs/2512.21743)、自适应 EWC/层选择均有先例。可辩护的增量只是：**在特定两任务 toy 中，用旧任务 A 的验证准确率一次性锁存，从 hidden-only damped EWC 切到全参数 damped EWC。** 不是首个反馈式正则，也不是新控制理论。
6. **概念关联目前是事后类比，不是已被实验检验的因果桥。** 单向锁存后不再观测、不再纠错，称“闭环/反馈/稳态”偏强；GRT、requisite variety、homeostasis 都未被操作化为可区分的预测。更准确的名称是“验证触发的单次锁存/延迟全保护策略”。
7. **外推边界：** 仍是 20 维、5 类、2 任务、单隐层 20→32→5、全批量梯度、同一个高斯生成族、自定义饱和 damped-EWC；只换了 θ 和 N_B 两个标量。“H95 迁移”应改成“同族两设置保持”。H76 的真实 MNIST 是另一协议，不能借来证明 fb80 的真实数据有效性。

---

## 1. 对 H94/H95 的独立证据核对

### 1.1 哪些结论可以签字

我逐项对照了预注册与结果。H94 的主判定并非“反馈优于 all”：H94a（≥+1pp）失败，H94b（90%CI 在 ±1pp 内）通过。H95 两设置均满足长时等效界和 T100 相对 all ≥1pp 的早期门。报告把“长时等效”和“早期收益”分开写，没有把 H94 说成显著优于 all；这是正确的。H95 的“SUPPORTED”也应限定为预注册的两项门槛通过，而不是“控制器具有普遍迁移性”。

- 测试/验证隔离：H95 的验证池用独立种子 `400000+seed` 生成，测试池来自另一 `make_pool`；触发只读 `xa_val/y_val`，最终报 `xa_test/xb_test`。[H95 设置:38–64](h95/intervene.py#L38-L64)、[H94 训练:67–76](h94/intervene.py#L67-L76)。**我没有发现用测试集选阈值或提前终止。**
- 种子隔离：H93 用 560–579，H94 用 600–619，H95 用 620–659；主比较是同 seed 配对。阈值 .80 由 H93 选、H95 冻结，H95 用新种子，故不能简单说“同数据调参再检验”。但它不是嵌套交叉验证，阈值只有一个主值通过，H94 的 75/85 只是探索，稳健性证据有限。
- 效应量：H95 的 T100 提升为 .01010 和 .01015，只比预注册的 .01 实践门槛高 .0001/.00015；p<.00005 只说明相对 0 的置换显著性，不能把“刚过门槛”写成宽裕的实用收益。
- 原型质量：纯状态机逻辑与文档一致，边界检查充分，5/5 测试可复现；`observe` 严格小于、只在检查步触发、锁存后不变（[retention_feedback.py:69–97](retention_feedback.py#L69-L97)）。**代码本身不是问题；用代码测试通过来支持科学外推才是问题。**

### 1.2 “早期收益”不是反馈造成的：决定性的内部效度问题

H94 的 T100 三臂：`G_all=−0.02360`、`G_hidden=−0.00598`、`G_fb80=−0.00598`；T1600：`G_all=.14173`、`G_fb80=.14178`，差 +.00005。[H94 分析:9–18](H94-ANALYSIS.md#L9-L18)。H95 同样如此：T100 的 `G_fb` 与 `G_hidden` 相等，且全部为负——相对无正则 control 仍更差，只是比 all 少差一点。

原始结果 JSON 的独立读取（不修改文件）还显示：S1 在 T200 前 **0/20** 个 seed 触发；S2 到 T200 为 13/20，T100 为 1/20。触发检查发生在该步参数更新之后，切换只影响下一步的梯度（[h94/intervene.py:60–76](h94/intervene.py#L60-L76)）。故 T100 即使那 1 个 seed 刚锁存，也还没有用过一次全参数梯度。**证据链只能推出“延后全保护保留了 hidden 的早期轨迹”，尚不能推出“看到验证下降再切换”优于“预先排程晚一点切”。**

H95 在 T400 还出现值得追查的中间态：S1 的 `G_fb≈.0276`，高于 all 的 `.0169` 和 hidden 的 `.0199`；但这是预注册端点之外、未做推断检验的观察。它提示应看整条时间曲线/AUC，而不是用 T100 和 T1600 两点把“延迟”当“反馈”。

### 1.3 `avgAcc` 掩盖了 A/B 再分配，不是双任务双赢

H95 T100 的分项最能说明问题：

| 设置 @T100 | A: all → fb | B: all → fb | 平均差 | 说明 |
|---|---:|---:|---:|---|
| S1 θ45/N_B100 | .9030 → .8904（−1.26pp） | .6206 → .6534（+3.28pp） | +1.01pp | 用旧任务 A 掉分买新任务 B 可塑性 |
| S2 θ60/N_B5 | .8702 → .8435（−2.67pp） | .3784 → .4255（+4.71pp） | +1.01pp | 同样不是两任务同时更好 |

到 T1600，S1 的 all/fb 为 A .8937/.8936、B .6482/.6483；S2 为 A .8591/.8591、B .3990/.3995，几乎完全重合。这说明长时 eq 是两臂收敛到同一 damped-EWC 平台，不是 fb 带来了新的长期保留能力。报告称“同时拿到短时可塑性与长时稳定”容易误读：早期 fb 的 A 明确低于 all，且相对 control 的 `G` 两者都为负；它只是选择了一个不同的 A/B 交换点。主指标应同时报 A、B、最差任务与遗忘，不应只报均值。

### 1.4 自定义“damped EWC”不能直接叫 EWC

H94/H95 的惩罚系数是 `LAM*f/(1+LAM*f)`，且每个张量的 Fisher 先归一化到均值为 1（[calibrate_capacity.py:57–75](h79/calibrate_capacity.py#L57-L75)）。所以“all EWC”实际上是**逐参数饱和、系数上限为 1 的梯度阻尼项**，不是标准 EWC 的 λF 二次惩罚，也不是 Online EWC/EWC++。H95 分析有写 “damped EWC”，但摘要、图注和“全参数 EWC”仍易被读者当成 Kirkpatrick EWC。结果只能在“damped-EWC toy”内命名；外部比较必须加入标准 EWC、Online EWC/EWC++、SI、L2-SP 等，不能把这个 all 臂的成绩归给标准 EWC。

---

## 2. 文献定位：什么已存在，增量是什么

| 主题 | 已发表工作（ links） | 与 H94/H95 的关系 |
|---|---|---|
| 原始 EWC | [Kirkpatrick 等, PNAS 2017](https://www.pnas.org/doi/10.1073/pnas.1611835114) | 权重重要性正则的标准参照；H94/H95 的 damping 并非其原始形式 |
| 在线/累积 EWC、EWC++ | [Schwarz 等, ICML 2018](https://arxiv.org/abs/1805.06370) 的 Online EWC；[Chaudhry 等, ECCV 2018](https://arxiv.org/abs/1801.10112) 的 EWC++/RWalk | 说明多任务下“累积/近似后验”的 EWC 改进已有成熟对照，必须比较而非只比 all/hidden |
| SI 与 L2-SP | [Zenke 等, ICML 2017](https://arxiv.org/abs/1703.04200)；[Li 等, ICML 2018](https://arxiv.org/abs/1802.01483) | 路径重要性/起点约束的强正则基线；可检验 fb 的增益是否只是“相对于一种 λ=100 配置” |
| Rehearsal | [Rolnick 等, NeurIPS 2019](https://arxiv.org/abs/1811.11682) | 控制器依赖旧验证样本；同缓冲 ER 是必须的公平对照，不是可选的加分项 |
| 稳态启发的正则强度控制 | [Kim 等, IEEE Access 2021](https://ieeexplore.ieee.org/document/9317775/) | **最接近的概念前例**：homeostatic meta-model 自动控制 regularization intensity，输入为 Fisher 与当前学习方向、前任务最优距离；论文甚至把生成强度的行为类比为负反馈。它用的是连续 IoR，不是验证准确率阈值，但已证明“稳态/反馈控制 EWC 强度”不是 H94 首创。 |
| 动态反馈、逐层控制 | [Wu 等, arXiv:2512.21743 (2025)](https://arxiv.org/abs/2512.21743) | 用逐层熵作为反馈调节正则，可接 replay/regularization。反馈用于 CL 正则已有直接前例；其信号是熵而非旧任务验证准确率。 |
| EWC 在大模型上失效/衰减 | [Kruengkrai & Yamagishi, COLING 2022](https://aclanthology.org/2022.coling-1.403/) | 在大型预训练语言模型顺序微调上，EWC 效果会减弱，需要重缩放分量。直接反驳“toy λ=100 的阻尼机制会自动跑到真实预训练模型”的默示外推 |
| 组件级遗忘差异 | [Baek & Lee, Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.1583/) | Transformer 中 V/O、MLP、Q/K 的干预 profile 迥异；“层/组件不可互换”已是实证主题。H93 的“收益随时间翻转”是补充，不应宣称层选择性本身新 |

**可辩护的增量：** 在上述工作里，我没有检索到“旧任务验证准确率首次低于阈值 → hidden-only 到 full damped-EWC 的单向锁存”的完全相同组合。因此可以说这是一个**特定、狭窄的组合式新规则**；不能说“首次把反馈/homeostasis 带入持续学习正则”，也不能说“验证了控制论方法优于静态 EWC”。最稳妥的定位是：**一个小型机制观察——延迟全保护可以在长时追平全程全保护，同时保留早期 hidden-only 的 A/B 折中点；验证触发是否能优于固定时程尚未知。**

**概念关联的判断：** 控制论可以是很合法的灵感来源，但 H94/H95 的桥目前是修辞。Conant–Ashby 的 GRT 要求调节器包含被调节系统的模型（[DOI](https://doi.org/10.1080/00207727008920220)）；这里一个验证分数阈值不构成学习动力学模型。homeostasis 的“负反馈”通常在偏离设定点后持续纠偏；这里越过一次阈值就不可逆锁存，之后没有反馈，更像一次性安全阀/刹车，而不是稳态调节。requisite variety 没有测扰动种类、控制器有效动作集或 variety 的量。**所以不成立的是“实验证明了这些控制论命题”；成立的是“用控制论词汇给一个 EWC 调度做动机说明”。**

---

## 3. 过度概括、概念漂移与缺失控制

### 3.1 表述问题清单

| 原表述/倾向 | 问题 | 建议改写 |
|---|---|---|
| H95 “保留反馈可迁移/算子可迁移” | 只在同一生成族中改 θ 和 N_B，架构、数据类型、任务数、优化器全未变；“迁移”会让人以为跨任务族/真实数据 | “同生成族两个参数设置下保持” |
| “闭环反馈控制器”“稳态控制” | 训练中只做阈值比较一次；锁存后不再观测或修正；没有误差幅度、持续纠偏、稳定性分析 | “验证触发的单向锁存/延迟全保护调度”；若要叫控制器，明确是事件触发开关 |
| “H94 反馈解了稳定—可塑性矛盾” | T100 的 fb 不是同时提升 A/B；它牺牲 A 换取 B，长时只是回到 all；相对 control 仍为负 | “在早期把约束点从 all 的 A 优先移到 B 可塑；长时回到 all 平台，未改善长期平台” |
| “无需知道 T/N_B，自动调整时机” | 自动是真的，但其代价是固定绝对阈值 .80、旧 A 验证数据、每 10 步评估；尚未证明自适应时机优于任一事先排程 | “无需在训练中手填切换步，但仍需选择阈值、监控数据和检查周期；相对固定时程的增益待检验” |
| H93 的“先稳后放” | 与 H94 实际机制方向相反：H94 是 hidden→all，即先放松输出头、后收紧，应为“先放后稳” | 统一改为“先放后稳/延迟全保护”；若原意是先稳后放，则该调度根本没测 |
| “EWC all” | 实际是自定义饱和阻尼；容易与标准 EWC 混淆 | 全部写成 “damped EWC (λ=100, saturating per-coordinate coefficient)”；不要简称成 EWC 的通用结果 |
| 摘要首段把 GRT/requisite variety/homeostasis 与 H94/H95 串成一条“最终结论” | 文献计量线、toy 线、控制论解释彼此无因果桥；放在一起会制造“从概念到可训练 AI 已闭环”的印象 | 摘要分成“历史/引文发现”“toy 机制发现”“未验证的工程猜想”三段，禁止用总结句把它们合成一个结论 |

原研究反复声明“未验证真实大模型、未改 dsh-superop”，这是值得保留的诚实边界；问题不在隐瞒，而在**词汇和摘要层的外推**。尤其 H95 的 “SUPPORTED（可迁移）”、报告末和摘要的“保留反馈算子可迁移”，超出了预注册实际证明的范围。

### 3.2 未控制的混淆与泄漏/资源问题

1. **无开卷时程对照。** 固定第 150/250/375 步切 all、或与每个 seed 的 switch 分布匹配的随机固定时程，是最便宜、最直接的“反馈必要性”检验。若固定时程同样早期接近 hidden、长时回到 all，则 H94/H95 的全部预测可由“延迟正则化”解释，控制器没有增量。
2. **旧任务验证集不是免费午餐。** 每设置每类 500 个旧 A 验证样本，共 2500 个；S2 只有每类 5 个 B 训练样本（25 个），旧验证集是其 100 倍。每 10 步评估直到触发（H94 约到 130 步、S1 到 374.5 步），还要存 Fisher 的 ind200 样本和快照。至少应报内存、评估前向次数、墙钟时间，并用同缓冲 ER/监测但不用它训练的对照拆分“数据记忆”与“反馈信号”的贡献。若规则要求“无旧数据”，这个控制器本身就不符合。
3. **固定绝对阈值 .80 不可跨任务。** A 训练后准确率在 H94/H95 约 .92；阈值 .80 允许约 12pp 下降。若某任务初始上限只有 .70，第一步就永久锁 all；若初始上限 .99，等于允许更大遗忘。应改用相对基准（如初始/最佳 A 验证准确率的 90%）或至少预先报告跨上限敏感性。H95 的 A_before 0.9196–0.9214 恰好落在窄区间，没测这个迁移风险。
4. **只有一个旧任务、一个信号、一个方向。** 只监控 A，不监控 B 的学习进展；若后续 A 恰高于阈值但 B 学不动，控制器不会松；若 A 的验证分数因噪声瞬时跌破，无法回头。H85–H89 自己记录过非单调 A 轨迹和“停太早”的失败；这里却用首次低于即锁存、无连续 k 次确认/回滞。多任务（≥3）时监控哪个任务、如何聚合、任务数增长时阈值怎么定，全未定义。
5. **平均准确率不保护少数/旧任务。** A/B 交换可能让均值好看却损伤真正关心的旧能力。至少同时报告 A、B、平均、最差任务、遗忘、前向迁移和每步曲线；对高风险应用不能用均值单指标。
6. **规模与优化器外推空白。** 单隐层小网络、全批量、m=100 等；真实模型有 mini-batch、Adam、LayerNorm、多个线性头、预训练先验、非 IID 批次。尤其 COLING 2022 显示 EWC 在预训练 LM 会衰减；H94/H95 的饱和 damped-EWC 是在这个 toy 的特定梯度尺度下调出来的，不能假定迁移。
7. **只报最终平台和 T100，未系统报曲线。** H95 T400 的中间态已提示 AUC/切换附近行为可能才是实际价值；应预先定义全轨迹主指标，而不是只挑两个有利时点。

### 3.3 与研究方向的关系：概念漂移已发生

项目早期是 GRT/requisite variety/homeostasis 的引文—操作化文献学研究；H94/H95 则变成“tiny MLP 上 damped-EWC 参数组调度”的工程问题。两者不是不能放在同一项目，但当前没有桥：H51 自己的结果是 homeostasis 在 2024–2026 AI 主题检索中 USE=80%（[SUMMARY.md:12–15](SUMMARY.md#L12-L15)），这与“我们现在把稳态用于 AI，所以是新颖控制论路线”相冲突；H74/H75 关于 requisite variety 的 toy 负结果也不能支持 fb80 的“控制论解释”。**建议把历史结论、方法 toy 结论、未来工程猜想拆成三条明示标签，不要把后验叙事写成理论推导。**

---

## 4. 是否封装进 `dsh-superop`：明确不建议

**决策：不封装，保持 `dsh-superop` 不改，保留原型作为附录/归档。**

理由按重要性排序：

1. **科学证据不过封装门槛。** 没有真实数据集、没有标准 EWC/SI/Online EWC/rehearsal 对照、没有开卷时程对照；可辩护的效应仅是特定 toy 的延迟正则化。
2. **控制器本身没有可复用工程复杂度。** 它只是 97 行、两个模式、一个阈值和一个锁存步的状态机；真正难的部分（何时有旧任务验证集、如何多任务聚合、如何和优化器/参数组交互、日志与恢复、阈值校准）都未解决。现在包成插件只会把一个未定的调度假设固化进 API。
3. **封装会放大错误声量。** 一旦 `dsh-superop` 出现 `retention_feedback`，下游容易读成“已可部署、通用、控制论验证”。这比留在研究目录里的风险大。
4. **尚未证明有真实消费者。** 若没有具体 agent/训练循环需要“验证监控→参数保护模式”的接口，封装是无需求驱动的基础设施。即便未来通过真实数据实验，也只应在有清楚调用方和回滚机制时再封装。

**建议的研究线决策：** 把本线降级为“有边界的 toy 观察”，不要在 H94/H95 上继续加阈值、种子、网络宽度或 PID。下一步只批准下面 E1/E2；两者任一失败就封存本线并写清楚负结果。若 E1/E2 通过，才值得考虑靠近真实模型；如果在真实数据上只是追平固定时程/ER，则应把它记为“延迟正则化的小 trick”，而非控制论贡献。若一定要转向，优先转 **参数高效持续微调中的验证监控保护调度**（真实数据、真实预训练表示），而不是继续 EWC toy。

---

## 5. 最值得做且可证伪的后续实验（按优先顺序）

### E1（首要 go/no-go）：真实图像上的“反馈 vs 开卷时程”

**假设 H96：** 在固定计算/数据预算下，验证触发的 hidden→all 切换比最佳固定时程切换更能保留早期可塑性且长时不劣。

**设计建议：**

- **数据至少一个真实图像任务族**：优先 Split CIFAR-10 的 5 个任务（每任务 2 类；用任务专用头，避免把 class-IL 的复杂度混进来），或 Permuted MNIST 的 3 个任务（同标签空间，保持 Domain-IL 结构）。先在 Permuted MNIST 跑通，再在 Split CIFAR-10 复现；两者都做才能谈跨任务族。
- **模型/训练**：小 CNN（或与 H76 一致的 MLP 作桥梁），Adam/SGD 若用神经网络需说明与 H94 全批量 SGD 的差异；至少 20 个新 seed；调阈值/时程的验证 seed 与报告 seed 分离。若扩展到 ≥3 任务，预告“已完成任务平均验证准确率”这一聚合规则；不要事后从 A 挑一个最会触发的。
- **臂**：无正则 control、全程 all-damped-EWC、全程 hidden-only、`fb80`、**最佳固定延迟 all**（在独立验证 seed 上从网格第 50–800 步选一个全局 k，不能用测试结果选）、同缓冲 ER（用控制器所保留的旧 A 验证池，样本数完全相同）。若要声称相对 EWC 的改进，再加标准 EWC、Online EWC/EWC++、SI、L2-SP（见 E2）。
- **主指标**：预先定义共同更新步网格上的**平均准确率时间曲线 AUC**（早期可塑性的价值），以及最终平均准确率与遗忘。不要只用 T100 和 T1600 两点；T400 的中间态必须纳入曲线。
- **判定门槛**：`fb` 的 AUC 比“最佳固定延迟”高至少 **1pp**，配对 95% bootstrap CI 不含 0；同时最终平均准确率对 all 非劣界 **−1pp**。若只追平固定延迟，反馈必要性的假设 **REFUTED**（最多保留“延迟正则化”这一较弱结论）。若在一个数据集通过、另一个失败，结论只能是数据集特异，不得封装或写“可迁移”。
- **预期代价**：小 CNN + 20 seeds 在 Permuted MNIST/Split CIFAR-10 可行；若做不到 20 seeds，至少报配对效应区间并把结论降级为探索性，不要用 p 值包装小样本。

**为什么最优先：** 它用最便宜的改动排除最大的混淆——收益究竟来自“看到 A 验证下降”还是仅仅“晚点保护输出层”。这一关不过，后面的真实 LLM 只会浪费算力。

### E2（若 E1 过）：同预算强基线与“数据记忆”归因

**假设 H97：** 在完全匹配旧数据内存、评估计算和调参预算后，fb80 相对 rehearsal/Online EWC/SI/L2-SP 的优势仍在；若优势来自保留旧验证集，则同缓冲 ER 应追平或超过它。

**设计：**

- 在 E1 的主要真实任务族上，所有臂给**相同旧数据额度**（例如各 2500 个旧 A 样本或更小统一缓冲），同样计算预算与同样调参 seed 预算。ER 用该缓冲做训练；fb 只用它做监测；另加 ER+EWC 作为强组合。
- 正则基线：标准 EWC、Online EWC、EWC++/RWalk、SI、L2-SP；λ/强度在验证 seed 上网格选择。不要只固定 H94 的 `λ=100` 让基线吃亏。注意这些方法在 class-IL 上可能弱于 task-IL/Domain-IL，需同一协议比较。
- 报告：最终平均准确率、最差任务、A/B 分项、遗忘、AUC、内存字节、前向 FLOPs/评估次数、总墙钟。控制器若比正则少记忆，必须把这笔内存单列。
- **判定**：若同缓冲 ER 在最终平均准确率或 AUC 上超出 fb ≥1pp，或 fb 对 Online EWC/SI/L2-SP 无至少一项可重复的 ≥1pp AUC 优势，则“独立有价值的保留反馈”不成立，不建议继续封装。若 fb 只在 AUC +1pp 边缘、最终只是等效，最多是小的调度技巧，不是通用算子。

### E3（仅当 E1/E2 过，且确有小预训练模型算力）：小型预训练 Transformer 的 LoRA 顺序微调

**假设 H98：** 真实预训练表示的持续微调中，旧任务验证触发能减少“学新域忘旧域”的代价；否则这条线在真实 AI 上终止。

**设计：**

- 用本地可运行的小型开源预训练 Transformer（≤1B；如可支撑，报告完整模型名、参数量、精度/显存）做 3 个真实文本域/分类任务的顺序 LoRA 微调；每任务留独立验证与测试，≥5 次配对运行（不同种子/任务顺序；若算力只够 3 次，则只做探索性并明确功率不足）。控制器操作于 LoRA 参数组或选定投影矩阵：先只保护共享投影，旧任务验证 macro-F1 下降后锁存保护全部 LoRA 参数；阈值改为**相对初始验证分数的比例**（例如 ≥90% 初始值），避免固定 .80 在低上限任务立即触发。
- 对照：静态全保护、无保护、最佳固定延迟、Online EWC/L2-SP 的同预算版本、同缓冲 ER、以及若可用则 LoRA 重放。测试集只用于最终一次报告。
- **主指标/门槛**：最终各任务 macro-F1 平均值与**最差任务**、遗忘、AUC；`fb` 需比最佳固定延迟 AUC 高 ≥1pp（95%CI>0）且最终平均/最差任务对 all 非劣 −1pp；若任一关键真实任务失败或相对 ER 无优势，就停止“控制论通用路线”，最多记为小模型上的负结果。
- **不可做时：** 若没有 GPU/足够样本，明确不运行 E3；不要用 toy 结果代替“真实 AI 已验证”。在此情况下，完成 E1/E2 后封存本线，转向“真实数据集上的参数高效持续微调可靠调度”的独立项目，或回到有真实 Agent/运行时语境的控制论审计问题，而不是继续 EWC 玩具。

---

## 6. 给 lead 的一段式决策建议

**不要封装 `dsh-superop`，也不要把 H95 写成“反馈控制器迁移成功”。** H94/H95 的技术产物可保留：它是一个预注册清楚、代码可复现的 toy 观察，证明“延迟全参数保护能保留早期 B 可塑性，并在 1600 步追平 all”。但当前 T100 收益逐点等于 hidden-only，A/B 分项显示是交换，长时只是收敛，且没有固定时程/同等数据预算 rehearsal 对照；把它上升为控制论或通用持续学习算子都过早。先做 E1 的固定时程对照（最便宜、最能杀假设），再做 E2 的同预算强基线；两者通过才谈 E3。否则封存本线，保留为负结果/小 trick 记录。

## 7. 参考链接（本报告涉及的外部工作）

1. Kirkpatrick et al., *Overcoming catastrophic forgetting in neural networks*, PNAS 2017. https://www.pnas.org/doi/10.1073/pnas.1611835114
2. Zenke et al., *Continual Learning Through Synaptic Intelligence*, ICML 2017. https://arxiv.org/abs/1703.04200
3. Schwarz et al., *Progress & Compress: A scalable framework for continual learning*, ICML 2018. https://arxiv.org/abs/1805.06370
4. Chaudhry et al., *Riemannian Walk for Incremental Learning: Understanding Forgetting and Intransigence*, ECCV 2018. https://arxiv.org/abs/1801.10112
5. Li, Grandvalet & Davoine, *Explicit Inductive Bias for Transfer Learning with Convolutional Networks*, ICML 2018. https://arxiv.org/abs/1802.01483
6. Rolnick et al., *Experience Replay for Continual Learning*, NeurIPS 2019. https://arxiv.org/abs/1811.11682
7. Kim et al., *Homeostasis-Inspired Continual Learning: Learning to Control Structural Regularization*, IEEE Access 9 (2021), 9690–9698. https://ieeexplore.ieee.org/document/9317775/ ; DOI: 10.1109/ACCESS.2021.3050176
8. Wu et al., *Dynamic Feedback Engines: Layer-Wise Control for Self-Regulating Continual Learning*, arXiv:2512.21743 (2025 preprint). https://arxiv.org/abs/2512.21743
9. Kruengkrai & Yamagishi, *Mitigating the Diminishing Effect of Elastic Weight Consolidation*, COLING 2022. https://aclanthology.org/2022.coling-1.403/
10. Baek & Lee, *Not All Components Forget Alike: Component-Level Intervention Profiles in Continual Pretraining*, Findings of EMNLP 2026. https://aclanthology.org/2026.findings-emnlp.1583/
11. Conant & Ashby, *Every good regulator of a system must be a model of that system*, International Journal of Systems Science 1(2), 1970. https://doi.org/10.1080/00207727008920220

---

## 附：内部证据索引

- H94 结果表与切换分布：[H94-ANALYSIS.md](H94-ANALYSIS.md) §1–2；实现：[h94/intervene.py](h94/intervene.py#L46-L77)
- H95 两设置表：[H95-ANALYSIS.md](H95-ANALYSIS.md) §1；预注册判据：[H95-PREREG.md](H95-PREREG.md#L12-L17)
- 自定义饱和阻尼：[calibrate_capacity.py](h79/calibrate_capacity.py#L57-L75)
- 状态机与锁存：[retention_feedback.py](retention_feedback.py#L69-L97)；测试：[test_retention_feedback.py](test_retention_feedback.py#L6-L56)
- 报告末尾 H94/H95 叙述：[REPORT.md](../REPORT.md#L853-L859)；摘要：[SUMMARY.md](SUMMARY.md#L53-L54)
