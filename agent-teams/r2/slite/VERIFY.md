# S-lite 独立复核（fresh S3* Verifier）

**Verdict：VERIFIED-WITH-CAVEATS。** 已报的 token 加总、墙钟、匿名映射、Q/可行性分数均可复算/核对；但 S-lite 计时在首次派活失败后被重置，漏计约 1.03M root tokens 与 7.3s 重试，且 n=1、rubric 与 BRIEF 近乎同构、S-lite 未显示质量优势。若问题只问 H-quality，则为 **NOT SUPPORTED（甚至方向相反）**，不是 REFUTED 全部试点；未发现 rubric 泄漏到实验臂或映射泄漏到 judge。

## 1. 复核范围与方法

- 只读：PREREG、BRIEF、RUBRIC、6 个 R1、6 个 R2、round1-bundle、slite-plan、control-plan、judge 三文件、cost-*.json、计时文件；并直接解码 `.dsh/sessions` 中 root、control、6 角色、compiler、judge 的原始日志核对边界。
- 未联网、未开子代理；只写本文件。`window_cost.mjs` 重跑值（除新增的 judge/verifier 零窗口会话及排序外）与 cost-*.json 逐字段一致。

## 2. 两臂成本与墙钟：独立重算

| 项 | Control | S-lite | S-lite/Control |
|---|---:|---:|---:|
| root | 1,520,315 | 9,341,690 | 6.145 |
| child（窗口内非零） | 234,796（1 个） | 2,432,234（7 个） | 10.359 |
| **T_all** | **1,755,111** | **11,773,924** | **6.708** |
| assistant messages | 10（root 3 + child 7） | 99（root 18 + child 81） | — |
| wall（计时文件） | 92.937s | 237.489s | 2.555 |

- Control 校验：661+550+1,519,104=1,520,315；+234,796=1,755,111。Control child=5761de46（7 msgs）：12,320+19,468+203,008=234,796。
- S-lite root：6,672+5,610+9,329,408=9,341,690；children 合计 2,432,234；11,773,924 正确。
- S-lite child 明细（total / in / out / cacheRead / msgs）：A 225,177/5,796/3,189/216,192/9；B 791,365/8,716/18,873/763,776/23；C 288,786/9,767/10,859/268,160/10；D 290,083/7,784/10,811/271,488/10；E 290,176/13,041/11,023/266,112/10；F 281,648/5,832/9,192/266,624/10；compiler 264,999/12,221/6,890/245,888/9。逐项 input+output+cacheRead=total；总和 2,432,234。
- 6 个角色 session 在 R1 创建后**复用**到 R2，所以 cost-slite 里标签“第一轮”的 usage 实际覆盖两轮；未发现第二轮另建 session 导致漏计/重复计。所有 8 个 child 的 assistant/message 全部落在各自窗口内（逐个核过首末时间）。
- cacheRead 占比：Control 1,722,112/1,755,111=**98.12%**；S-lite 11,627,648/11,773,924=**98.76%**。输出 token 比 76,447/20,018=3.82×（root output 5,610/550=10.20×）。这是 token 口径，不是美元成本，不能直接当账单/预算。
- 提示中的 ratio 顺序需注明：6.71=total/S-lite÷total/Control，10.36=**child** 比，2.56=wall 比；**root 比是 6.145，不是 10.36**。重算全部吻合。

## 3. 边界/漏计（最重要 caveat）

1. **S-lite 重置计时，漏掉一次失败派活及重试。** root 日志：`10:31:07.365Z` 一次 assistant 消息发出 6 个 `subagent`，name 为 `slite-A`..`slite-F`，6 个 tool result 全是 `Error: agent name "slite-A" is invalid; ... lower-case ...`；`10:31:12.163Z` 的 assistant 消息 `pwsh` 描述为 “Reset S-lite start timestamp after name fix”，把 start 写成 1798108274701=10:31:14.701Z。两条被排除的 root assistant 消息 usage 为 **512,638 + 513,094 = 1,025,732**。这属于 PREREG 第20行“工具等待…计入”与第29行“失败/重试记 R”应覆盖的重试成本，但 cost-slite 未计。修正后：T_all=**12,799,656**（ratio **7.293**，比报告高 8.71%）；从首次派活 10:31:07.365 到 end 的 wall=**244.825s**（ratio **2.634**）。
2. **结束标记含交付后管理尾巴，不是严格“可评分方案”时点。** control-plan mtime=10:30:29.748，end=10:30:41.461（+11.7s）；slite-plan mtime=10:34:56.624，end=10:35:12.190（+15.6s），end 含“Record end time and inspect”的 pwsh 步骤。严格到方案落盘：81.2s vs 221.9s（2.73×）；若从首次派活到方案落盘：75.9s vs 229.3s（3.02×）。**不同合理边界给 2.56–3.02×，方向不变。**
3. **计时窗不是整次研究成本。** 两臂窗口都排除了 root 建任务/记 start 的 setup 消息（e.g. Control 10:29:01.539、10:29:06.140 各约 0.5M；S-lite 10:30:52.450 建任务约 0.5M）；judge session 创建于 10:37:24（在 S-lite end 之后），10 条 assistant 消息合计 **311,742 tokens**，也未计入任一臂。两臂窗口内 root 的 assistant/tool-call 经逐条检查均为本臂编排（wait/read/write/subagent/send_message/计时/编译），未见明显他任务混入；但“T_all”是**按时间窗截取的描述性归因**，不是动作级归因，也不是完整实验成本。JSON 自身 caveat 也承认 retrospective/no pre-freeze。应保留该 caveat，不能把 6.71× 当作对整场实验的精确倍数。

## 4. 匿名映射、盲评与泄漏

- 哈希核对（SHA256 前 16 位）：`control-plan.md`=`980ECCDE967383F3`=`judge/plan-2.txt`；`slite-plan.md`=`316F959C20350FD1`=`judge/plan-1.txt`。`mapping.json`：plan-1=S-lite，plan-2=Control。**映射与实际文件一致，没有换包。**
- Judge（session `0c54c0b4…`）创建于 10:37:24，窗口外；工具调用只有：team_task_get/claim，read `RUBRIC.md`、`plan-1.txt`、`plan-2.txt`，write `result.json`，两条只读校验 pwsh，send_message，complete。**未发现读 mapping/PREREG/round1/round2/控制臂/slite-plan 或原方案名的调用；其推理文本也没有猜作者/臂的句子。** 
- 评分一致性：plan-1(S-lite) 10/10，Q=1.0，feasible=0.84；plan-2(Control) 10/10，Q=1.0，feasible=0.88。抽查 evidence 与实际行号/引文吻合（plan-1 L3/L5/L7/L9/L11/L13；plan-2 L3/L5/.../L21），未见编造或不一致。**Q 上无差异；可行性反而是 S-lite 低 0.04**（S-lite 缺预算总额/分项、降温点数量容量、跨院转诊协调）。没有偏袒 S-lite 的迹象；但注意 judge 首条 user prompt 明写“控制臂或 S-lite”，**暴露了两臂身份名称**（虽未给映射），严格说不是完全 arm-blind；judge 也未试图猜。若判“偏袒”则无证据；若判“盲法完美”则不成立。
- 实验臂侧泄漏：Control 的首条 prompt 只授权读 BRIEF；实际工具调用只 read BRIEF→write control-plan→send/complete。6 角色首轮只 read BRIEF；R2 只 read `round1-bundle.md`；compiler 只 read BRIEF、bundle、R1/R2 六个文件→写 slite-plan。**没有 read RUBRIC/PREREG/mapping 的调用**，没有联网/子代理调用（B 的角色有多次 pwsh 仅为汉字计数，未读禁读文件）。因此“无 rubric 泄漏”可接受（基于日志与 prompt 的证据）。
- **但 rubric 与 BRIEF 近乎 1:1 同构**：BRIEF 第7–16行列的 10 项要求与 RUBRIC 10 项一一对应。两项都 Q=1.0 是天花板效应，rubric 不是独立于题面的质量维度；它只能证明“覆盖了题面 10 项”，不能证明 S-lite 更好/更差，也不应用于外推。同时 BRIEF 让两臂都知道 checklist，这不是泄漏，却使盲评区分力接近零。

## 5. S-lite 两轮协议是否真实交付；字数

- **真实交付：是。** R1 六个文件齐全，每人两个成员议题（T1/T2/T3 各 4 人）；R1 汉字数 A 83/79、B 106/104、C 79/94、D 104/91、E 107/115、F 100/100，均 ≤120。bundle 含全部 **12/12** 条 R1 贡献（逐条正文匹配，无截断）。
- R2 六个文件齐全，每个角色都有“非成员议题批评 + 自己两议题修订”（A/B→T2 批评；C/D→T3；E/F→T1）；批评汉字 43/66/65/62/61/62 均 ≤80；修订 83–100 均 ≤100。R2 文本与 R1 明显不同，并跨角色引用（E 指出 B 以 40℃转红、C 以 41℃转红、D 以 40℃转橙的口径冲突，核对 R1 原文属实）；不是原地复述。6 个角色 session 有 9–23 条 assistant messages、usage 非零；compiler 读了 R1/R2 并产出 slite-plan。
- 交付完成但**有一次未被记录的 Lead 派活格式失败/重试**（见 §3.1）。“两轮轮转完成”成立；“无返工”不成立。
- 字数口径：中文汉字数（仅 \p{Script=Han}）——slite-plan=719（≤800）；control-plan=835。若只去文首标题 827；若把加粗小标题也算“标题”去除则 780（其自报约 779 即此口径）。BRIEF 第18行写“标题和标点不计”，故**按宽松口径两臂均 ≤800；按严格全汉字计 Control 超 35 字**。Control 非空白字符 1,132 还高于 S-lite 的 919，因此不是 S-lite 靠“更长”取胜；但“两臂等价合规”需披露该计数依赖。建议后续预注册明确：只计正文汉字、小标题/数字/标点是否计、给出可执行计数脚本。

## 6. 小结 Q / L / E / R 与 n=1 外推

- **Q（质量）**：S-lite=1.0，Control=1.0；差 0 < 预注册的 0.10（1 项）。**H-quality 未获支持**（不是“证明所有多智能体无效”）；可行性 S-lite 0.84 < Control 0.88。
- **L（墙钟）**：报告 92.94s vs 237.49s（2.56×）；修正重试后 244.8s（2.63×）；严格到落盘 2.73–3.02×。S-lite 明显更慢。
- **E（成本）**：报告 T_all 1,755,111 vs 11,773,924（6.71×）；修正后 12,799,656（7.29×）；child 10.36×，root 6.15×；98%+ 是 cacheRead；无美元折算。**S-lite 用了约 7 倍 token 没有质量增益，且可行性更低**——这只能说明本次配置的代价，不能单独判原理论/其他多智能体配置无效。
- **R（返工）**：正式交付无缺项；有一个未记入 R 的失败派活/重试；compiler 在 18:34:24 收到任务，18:34:56 写出方案（32s）；B 反复计数耗时但仍按时交付。
- **n=1**：PREREG 第14–16、35–37行已诚实标注单次 D2、单任务/单 run、不报 p/CI、不外推到 D3/其他模型/人类组织；这些限制应保留。当前只有一次单模型（deepseek-official/deepseek-flash）、一个 judge、一个任务，且 Q 天花板为 1.0；**不能把“无差异”说成确认性等同，也不能把“S-lite 更贵”说成普遍规律**。本次结果至多支持：“在这个任务/模型上，S-lite 没检测到质量优势，成本与墙钟显著更高，且有一次编排重试。”

## 7. 放行/修订条件（若 Lead 要在报告里引用）

1. 成本表要么把 S-lite 首次失败派活+重置消息计入（12,799,656；244.825s），要么明确标为“从成功重派开始、排除失败重试”，并把这次失败写入 R；不得同时宣称“从派活消息起、含失败”。
2. 报告 6.71×/2.56× 时必须附边界定义与 judge/setup 未计入的说明；可给区间（约 6.7–7.3× token，2.56–3.02× wall，取决于口径）。
3. 报告 Q=1/1 时必须写“rubric 与 BRIEF 同构、天花板、无区分力”；H-quality 结论只能是“未获支持/本次未检测到优势”，不得写“S-lite 质量等同/更优”。
4. 后续盲评 prompt 不应出现“Control/S-lite”臂名；需独立于题面设计更多区分项/更细 rubric，预先固定字数计数口径，并预注册含失败重试的 start；judge 成本单列为评估开销。
5. 结论引用建议：**“本次 S-lite 两轮流程可完成（有 1 次未记录的 Lead 格式重试）；Q 与单代理同为 1.0、可行性 0.84 vs 0.88；成本约 6.7–7.3×、墙钟约 2.6–3.0×；n=1 探索性，不能外推。”**
