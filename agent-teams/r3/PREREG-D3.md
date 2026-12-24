# r3 / D3 单代理失败高地：预注册草案（2026-12-24）

状态：**候选 v1 筛查未过门，题已作废（单代理找到 18/18，Q=1.0；见 `d3-audit/RESULTS-screening.md`）；H4 尚未进入检验；团队臂未运行**。已冻结题面/隐藏键/评分脚本（见 `d3-audit/FREEZE.txt`）。承接 `r2/slite/workflow/RESULTS.md` 第 31 行与 `r2/EVALUATION.md`：在双方都满分的 D2 题上继续加代理没有信息量。本轮只回答一个可证伪问题，并把“选题”本身做成预注册的筛查门，禁止事后挑题。

## Amendments

- **A1（2026-12-24，先于筛查 run）**：fresh-root CLI 缺凭证（见 §6）。筛查门第 2 步暂以**一个 fresh `subagent` 会话**（零继承上下文、不 fork；只计其自身草稿会话 usage）执行；它不读 `hidden/`，工作目录是 `d3-audit/runs/single1/work/` 的冻结副本（哈希同 `FREEZE.txt`）。这不等同于 new root，报告里必须写明“筛查用 fresh subagent，非 root”；团队臂（若过门）仍需真 fresh root 或再次补正。
- **A2（2026-12-24，看到筛查结果后、判定前）**：原评分只允许单一 `clause` 归属，导致 3 条**真发现**被计 FP：M08（spec L4 也写 economy+remote 拒绝）、M09（spec L5 也写 remote 折扣率为 0）、M11（spec L11 总公式也可指认）。修正为多条款别名：M08→{L4,L5}，M09→{L5,L6}，M11→{L6,L11}；重算后 Q=1.0（raw 0.75）。两口径均触发“弃题”门（≥0.80 或灰区均弃），不改变判定；A2 只放宽归属，不动题面/键的缺陷清单。详见 `d3-audit/RESULTS-screening.md`。

## 1. H4（唯一主假设）

在一道预注册的 D3 任务上，workflow S-lite（6 角色 × 2 轮 + neutral compiler，13 个 fresh 子会话）相对 fresh 单代理：
- **Q 提高 ≥ 0.25 且 ≥ 0.80**，同时单代理 Q ≤ 0.60（“确实失败”）；
- 否则判定“该 D3 上未检测到团队优势 / 团队被支配”。

Q/L/E/R 照报；**E 必为全树口径**（root + 全部后代 + 生成/修改 workflow 脚本的 root 回合；judge/verifier 另列为评估开销，不混入臂，但必须写明）。任何“更省”只说窗口内；不把 n=1 外推。

## 2. 筛查门（先单代理，后团队；防止事后选题）

1. 冻结候选任务文本、输入语料、隐藏评分键、评分脚本（sha256 写入 `FREEZE.txt`）。
2. **fresh root**（零历史，同模型同工具）跑单代理一次，prompt 只含任务文本与交付格式；不得给隐藏键。
3. 判 single Q。若 **Q ≥ 0.80** → 题不够难，弃题；不得跑团队臂，不得换 rubric 救场。若 **Q ≤ 0.60** → 进入团队臂。若 0.60 < Q < 0.80 → 记灰区，按预注册弃题（不进确认比较）。
4. 仅在通过第 3 步后，才在**另一个 fresh root** 跑 workflow S-lite，同题同 rubric。
5. 无论结果如何全部写入 RESULTS；失败不另起新题重试（改题须记 Amendment 并重置筛查门）。

## 3. 首选 D3 题面（候选：隐藏契约审计）

**任务**：给定一份中文规则规格（N≥12 条编号条款，含交叉引用）与一个约 300 行实现 `rules.py`（只读），审计出**全部**“规格—实现”不一致。每条必须给：条款编号、实现位置 `file:line`、最小触发输入、规格要求的期望行为、程序实际输出（可复现命令）。只读，不许改实现。

**为什么是 D3 而不是换皮 D2**：需要穷尽遍历、跨条款推理、对每条自己构造触发输入并核对；单上下文一次通过容易漏检。该题用隐藏键与可执行复现判分，**不用 LLM judge**、无 Q 天花板。

**构造约束**：
- 先写一份与规格一致的无偏 reference 实现，再由 18 处变异得到待审计的 buggy 版；隐藏键 = 变异清单（条款、行号、触发输入、期望/实际）。
- 规格本身不得有歧义；任一“发现”只要在无偏 reference 上可按规格复现即成立，未列入键但可复现者也计分（由独立 adjudicator 按预注册规则判定，无法判定为假阳性）。
- 触发输入由评分脚本实跑 buggy 与 reference；不可复现 → 假阳性。

**评分（确定性）**：`Q = recall − 0.5 × FP/(TP+FP+1e−9)`，clamp 到 [0,1]；TP = 键内且复现通过；另报 precision 与原始 recall。匹配按（条款号，触发输入等价类）判定，行号允许 ±2 行。

**隐藏键**：不进任何 arm 的 prompt/workspace 可见区；只由 Lead 与独立 verifier 持有。

## 4. 预算（planning target，非硬帽；可执行性另验）

单代理筛查：≤ 400k tokens / ≤ 10 min；团队臂：≤ 3M tokens / ≤ 20 min；若超时先收部分输出、记 R。先报实际，不报“合规”。

## 5. 测点与口径

- Q：筛查门里的确定性评分；另记单代理原始召回/精确率。
- L：从派活消息到交付落盘的墙钟（epoch 从 session 日志取）；额外记“首可评分交付”。
- E：T_all = 根 + 全部后代 committed usage；必须含 workflow 脚本生成的前置 root 回合；分列 root/child、cacheRead 占比。
- R：失败、空答、越权改文件、不可复现发现数。
- 独立复核：新 `subagent`/fresh verifier 只读原始 session、隐藏键、评分脚本复算，并查“题是否被泄漏、单代理失败是否因题意歧义”。

## 6. fresh-root 通道现状（本轮已实测）

- DSH CLI 可用：`resources/runtime/cli/bin/dsh.cmd --profile headless --json -`，能起零历史 root 并写独立 session（smoke test 得到 `session-72560911-ff96-41d0-96e7-03e707409383`）。
- **障碍**：该 headless profile 缺桌面端凭证：`llm-deepseek: no API key for provider route "deepseek-official" ... MISSING_CREDENTIAL`（18.7s 内失败）。`desktop` profile 被 Electron 独占，不能 CLI dump/boot。
- 下一步须先打通 fresh-root 通道（headless 的 provider 凭证/overlay，或由用户新开 root），才能执行第 2 步；否则该阶段只能准备语料与键，不得宣称“已在新 root 测试”。

## 7. 明确的否定性边界

- n=1、单题、同模型：只能回答“这道 D3 上该配置是否翻盘”，不能外推“多智能体整体有效/无效”。
- 若单代理 Q≥0.80：本题作废，不能改 rubric、换种子或加预算重试来制造失败。
- 若团队臂 Q 未达门：写“该配置在最有希望的高难台账上仍未赢”，并停止为该配置追加同形实验，先改假设（如角色数/上下文装载/任务拆分）。
