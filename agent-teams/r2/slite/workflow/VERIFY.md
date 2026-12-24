# workflow S-lite 独立复核（fresh S3*）

**Verdict：VERIFIED-WITH-CAVEATS。** 13 个 workflow 子会话、两轮与汇编、窗口内成本与墙钟、匿名映射和本轮评分，均可从原始 session 日志复算/核对。但这是事后窗口的 n=1 工程复跑，不是与手工 S-lite 同形的预注册对照；“token 更低”只在记录窗口内成立，加入紧邻窗口前的编排脚本生成开销即反转。

## 1. 执行事实：确有 13 个子会话，6→6→1 全完成

只读核对根会话 `session-b2fc370b-da97-4ef2-98fe-11bcc00dc2c4`、其 workflow 事件、13 个子会话原始日志；未联网、未开子代理，只写本文件。

- 根日志有 1 条 `tool-workflow/run-start`（runId `3a21e64d-bedd-4f39-9dae-8969b6d20925`）、13 条 `tool-workflow/agent-start`、13 条 `agent-end`，outcome 全为 `completed`；`run-end.stopReason=completed`；根 `tool/result` 首句为 `workflow "slite-workflow-pilot" completed (13 agents).`
- 13 个子会话均为根的直接子会话，descriptor 为 `slite-workflow-pilot child 1..13`；每个恰有 1 条 `assistant/message`、0 条 `tool/call`、`turn/end=completed`，末条回复非空。token 见 §2 表。
- 阶段与身份由根 agent-start 事件给出：seq 1–6 = Round 1 的 A–F；seq 7–12 = Round 2 的 A–F；seq 13 = Compile。RUN-START 后先并发 6 个 R1，全部结束后才启动 6 个 R2，再全部结束后启动 Compile；不是 13 个独立问答的简单堆叠。
- 传播确实发生：逐个子会话比对文本，**每个 R2 prompt 都包含 6/6 份 R1 输出**；Compile prompt 包含 **6/6 份 R1 + 6/6 份 R2**。最终的 `slite-workflow-plan.md` 与 workflow tool result 的 `finalPlan` 及 compiler 的末条文本逐字相同（trim 后比较；文件 963 字符，其中汉字 744，962 文本字符）。
- **关键结构差异**：workflow 的 R2 是新建的 6 个子会话，不是 R1 角色继续对话；各子会话单轮、无工具调用。手工 S-lite 则复用 6 个角色会话跑 R1/R2，有读/写文件与消息等工具调用，另加 compiler，共 7 个非零子会话。两者不是同一执行形态。

## 2. 成本与墙钟：窗口内数字正确，边界须标注

| 项（记录窗口） | workflow S-lite | 手工 control 窗口 | workflow/control |
|---|---:|---:|---:|
| root totalTokens | 1,132,555 | 1,520,315 | 0.745 |
| 子会话合计 | 351,107（13 个） | 234,796（1 个） | 1.495 |
| **T_all** | **1,483,662** | **1,755,111** | **0.845** |
| 墙钟 | **134.823 s**（134,823 ms） | **92.937 s**（92,937 ms） | **1.451** |

- 根原始 usage（窗口 `[1798109381558,1798109516381]` 内仅两条 assistant message）：`10:49:52.061Z` 564,454 + `10:51:53.394Z` 568,101 = **1,132,555**；分项 input 3,587、output 2,056、cacheRead 1,126,912 均与 JSON 一致。
- 13 个子会话逐个从日志取 committed assistant usage，值依次为 23,449、23,634、23,219、24,499、22,315、22,431、38,449、29,350、29,364、29,575、25,796、24,823、34,203；`math:stats{sum}` = **351,107**（n=13，mean 27,008.231，min22,315，max38,449）。它们的分项合计 input 38,456、output 56,395、cacheRead 256,256，加根后与 cost JSON 的 input 42,043、output 58,451、cacheRead 1,383,168 全吻合。
- 独立扫描所有 session 的窗口内 usage：非零者恰为根 + 13 个 workflow 子会话，无第 14 个非零后代、无旧任务漏入。故 `T_all = 1,132,555 + 351,107 = 1,483,662`，assistant messages 15（根2 + 子13）正确。root 占 76.335%，children 占 23.665%；cacheRead 占总量 93.227%。这是 token 口径，不是美元账单。
- 比较算术：对 control，root 0.745×，child 1.495×，T_all 0.845×，少 271,449 tokens（**少 15.466%**）；墙钟 **多 45.1%（1.451×）**。对旧手工 S-lite 的修正口径 12,799,656（`cost-slite-corrected.json:349`，含首次派活失败/重试），workflow T_all 为 **1/8.627**；该倍数主要是执行形态差异，不能归因于“同形协作自动化”。
- **墙钟端点不对称**：记录 end=10:51:56.381Z、start=10:49:41.558Z，差 134,823 ms，正确。但 workflow 的 `finalPlan` 早在 10:51:47.791Z 的 tool result 已可用（start→可用 126.233 s）；end 只是随后记时间的根回合结束（晚 8.590 s）；实际落盘 mtime 为 10:53:13.534Z（start→落盘 211.976 s，晚于 end 77.153 s）。手工 S-lite 的 end 则晚于其 plan 落盘 15.566 s。若双方都到“文件落盘”，workflow 211.976 s 对 control 81.225 s（2.610×）；故“134.823 对 92.937”是各自计时钟读数，不是统一交付终点。方向（workflow 比 control 慢）不变，倍数依端点而变。

### 2.1 窗口外成本：不能把记录窗口叫整次实验总成本

- `cost-slite-workflow.json:551` 自标 `retrospective descriptive window; no pre-freeze`。窗口从记录 start 起、到记录 end 止，**不含**：
  1. 紧邻 start 前的脚本生成根消息 `18:49:38.692+08`：totalTokens **562,737**（output 12,156），其工具调用才去写 start；该回合是在设计/写出 workflow 脚本，不是旧任务尾巴。仅把它加回，workflow 侧已为 **2,046,399**，是 control 记录窗口的 1.166×。这并不是说必须按此比率结算，而是证明“workflow 比 control 省 15.5%”对边界极敏感。
  2. 新 judge 会话 `cc4ec5ff-8545-4b62-b5ef-64da86cde23d` 原始 assistant usage 合计 **423,001**（12 条；input15,163/output12,318/cacheRead395,520），始于 10:53:36.940Z，晚于 end 100.559 s。它是本轮评分开销，不属两臂生成窗口。旧手工 judge 的 311,742 也类似地未计入旧臂。
  3. end 后根写方案、复制匿名文件、建评审任务/启动 judge、测量成本等回合也未计；例如根在 end 后到落盘的若干消息仍属本轮实验。
- 因而 T_all=1,483,662 的准确定义是“**workflow 运行窗口内的全树 token**”；可用作该窗口账，不可写成“这次实验只花了 1.48M”或“自动编排比人工编排净省 8.63×”。

## 3. 盲评映射、评分与盲法

- `mapping.json:1`：`plan-1=S-lite-workflow`，`plan-2=Control-single-agent`。字节级核对：`judge/plan-1.txt` 与 `slite-workflow-plan.md` 完全相同（SHA-256 `4f4e520a6175a052…`）；`judge/plan-2.txt` 与旧 `control-plan.md`、旧 judge 的 `plan-2.txt` 完全相同（SHA-256 `980eccde967383f3…`）。没有换包，control 是复用的旧产物。
- fresh judge（session `cc4ec5ff…`，descriptor “盲评 workflow S-lite 与对照”）的 13 个 tool call：task get/claim、read RUBRIC/plan-1/plan-2、两次失败后再成功的 cite:check（仍是这两份 plan）、write result、两次校验、send/complete；**无 read mapping/PREREG/原日志/角色文件**。其 reasoning 20,828 字中 workflow/S-lite/control/单代理出现 0 次，只有 plan-1 两次，未见猜臂或偏袒语句。
- 限制：judge 调 `team_task_get(task-21)` 会看到 subject“盲评 workflow S-lite 与单代理方案”，所以并非**臂名盲**；但未暴露 plan 映射，且没有行为证据表明利用臂名。应称“匿名文本+隐藏映射”，不要称“完全对臂名盲”。
- judge 自己写出的 `result.json` 与最终文件相同；plan-1 **10/10、Q=1.0、feasible=0.90、gaps=3**；plan-2 **10/10、Q=1.0、feasible=0.93、gaps=3**。逐项 evidence 与匿名文本对应：例如 plan-1 的阈值见其 L3、医疗阈值/动作见 L7、指标与 24/48/72h 见 L9；plan-2 的阈值 L5、医疗 L9、离线渠道 L15、预算 L21。Q/可行性数值与报告一致，workflow 相对 control **无 Q 优势，可行性反而低 0.03**。
- 同一份 control 文本先前 judge 给 feasible=0.88，本轮 fresh judge 给 0.93；手工 S-lite 为 0.84、workflow S-lite 为 0.90。说明 0–1 可行性印象是单评审主观值，跨 judge 不稳定；只能同轮相对描述。两轮 Q 均顶格，且 rubric 十项与 BRIEF 十项几乎一一对应，Q 已天花板，不能区分质量。

## 4. 可比性、外推与判定

1. **非同形比较。** workflow 把 6 个角色每轮都做成全新单轮、文本-only 子会话（13 个各 1 条 assistant、0 tool），由根把 R1/R2 拼接进 prompt；手工 S-lite 的 6 个角色复用会话两轮、可用文件/消息工具，子会话有 9–23 条 assistant、225,177–791,365 tokens，再另起 compiler。两者角色数、记忆、工具面、上下文装载和轮次调用方式都不同。workflow 比手工 S-lite 的差额混合了执行形态变化与工具/续聊开销的削减，不能写成“同样的 S-lite，仅把协调自动化就可省 8.63×”，也不能把 workflow 的 13 个会话与手工的 7 个非零子会话当作同质样本比“多 6 个 agent 仍然更省”。
2. **control 是历史复用而非同期随机对照。** 新 workflow run 与旧单代理间可能混入模型/温度/时间波动；本轮只换了新 judge 重判同一 control 文本，不是重新跑一次 control，也不是盲分配顺序。故 0.845× token 是这一次运行窗口的描述，不是干预效应估计。
3. **成本结论的稳健性不足。** 窗口内 token 0.845×，但墙钟 1.451×，且未计前置脚本生成 562,737（加回即 1.166× control 窗口）和新 judge 423,001。最多可报告：“**在该冻结/事后窗口内，workflow 生成阶段少用 15.5% token、慢 45.1%；全实验/全流程是否更省未定，不能外推。**”不能宣称“workflow 相比单代理稳定降本”或“自动协调已证实降本”。
4. **n=1 与同题复用。** 目录无 workflow 预注册；cost JSON 自标无 pre-freeze。只有一次 workflow run、一个容易 D2 题面（与手工相同题面/同模型体系）、一个 judge；Q=1/1 的天花板效应和无重复使任何 p/CI 都不可算。有效结论只能是工程可行性：“一次运行中，workflow 编排确实自动完成 6→6→1 并返还可用方案；本轮盲评没有质量收益，窗口内 token 略低但墙钟更慢。”不能外推到其他任务难度、模型、并发、预算或组织。

**总判定：VERIFIED-WITH-CAVEATS。** 已记录的 13 个子会话、两轮传播、窗口账、盲评映射与分数均成立；但“workflow 更省成本/与手工 S-lite 同形”若作一般命题则为 **NOT SUPPORTED（作为普遍因果表述应拒绝）**，不是对本次工程事实的否定。
