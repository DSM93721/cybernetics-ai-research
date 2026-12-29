# 六性实践组（ORG-PRACTICE-01）

这里不是新的研究方案。用户 2026-12-29 已指出：六性组织形态此前只有假设，没有推进。这个目录记录一次实际运行的三席 AI 组织：三席各自提案、互相修改、明示同意、分工建造、盲测、交叉复核，并在预算失控时停止。**六性尚未实现，也没有达标证据。**

## 当前状态

**Cycle 01 = HALTED / 未完成（预算硬停止）。**

- 实际发生：独立提案 → 互评 → 汇总与逐项同意 → 建造 → 盲测/入口演练/复核 → Host 实测超限并停止。
- 真正出现过的分歧：A、C 主张终稿三席明示同意，B 主张日常事项两席；B 的方案被保留在未决，没有用投票压过。
- 互评确实改变了文本/承诺：C 撤回两席门槛，A 撤回 PLAYBOOK 自荐，B 删除轮换例外；后续又通过盲测暴露了 CHECKLIST 的两处真实漏检。
- 但最终三席验收、CHARTER 复议条款、PLAYBOOK 与 CHECKLIST 的修订、真实新读者测试、Cycle 02 成员换血都没有完成。停止后没有补造。
- 成本失败：原 2.5M 在 Round 01 后已用 2,281,456（91.3%）；Host 修订为 12M 后，Round 06 后实测 **18,073,400** 仍超限，Host 于 2026-12-29T13:45:56Z 停止新成员/新周期。收尾后的最终读数见 [HOST-COST-FINAL.md](HOST-COST-FINAL.md)。
- **不加一句“六性已实现”。** 逐项观察、约定、未知见 [STATUS.md](STATUS.md)（Round 06 快照，其后到停止的实况以 [REPORT.md](CYCLE-01/REPORT.md) 为准）。

## 后续实践观察（Fieldwork 01–03）

Cycle 01 之后照用户指示继续做真实运行和对照，记录见以下目录；它们都是小样本观察，不是六性达标证明：

- [FIELDWORK-01](FIELDWORK-01/README.md)：三个不知情子代理协作做 agent-desk 的首次观察；因提示泄露 Lead 权力与不介入姿态而首次尝试作废，干净重开后记录成员让渡/验证分工、真实回归与“完成声明早于最新验证”的时差。
- [FIELDWORK-02](FIELDWORK-02/README.md)：受限小黑板 + 20 分钟时间盒的三人评审；6.21 分钟收口（25 条消息、2 个任务）、p1 单主写、p2/p3 ack，最终报告“不可发布”并给出两个独立复现的并发阻塞和 TOCTOU 轨迹。黑板原始状态、最终报告与小黑板 CLI 随记录同步。
- [FIELDWORK-03](FIELDWORK-03/README.md)：同一道 `ledger.replay` 题，1/2/3 子代理各一臂；三组隐藏测试均 **10/10**，公共测试 15/15、28/28、23/23。子代理成本为 **340,303 / 1,139,371 / 1,330,211 tokens**，墙钟 **65.7 / 113.2 / 167.4 s**；两人黑板用了 4 条消息，三人组未用黑板。**这个低歧义单文件题上，多代理没有质量增益，却更贵更慢。**

这些结果被写成 dsh-superop 0.24.0 的 `team:plan`（默认 solo，只为具名缺口加 1–2 名）与 `tool-blackboard` 的公开消息/回执/使用边界；工具更新在 GitHub `DSM93721/dsh-superop`，不改变这里的“六性尚未实现”结论。

## 先读哪些

1. [CYCLE-01/REPORT.md](CYCLE-01/REPORT.md)：停止时的完整事实、已形成/未完成/未做清单、预算失败。
2. [CYCLE-01/RETROSPECTIVE.md](CYCLE-01/RETROSPECTIVE.md)：哪些环节有效、哪些只是形式、为什么预算治理失败。
3. [CYCLE-01/RULE-CHANGES.md](CYCLE-01/RULE-CHANGES.md)：没有已生效的规则修改；只有待验证候选。
4. [CHARTER.md](CHARTER.md) / [PLAYBOOK.md](PLAYBOOK.md)：本组试图采用的规则与入口；两者都未获最终验收，且保留复核要求的未修项。
5. [CYCLE-01/PROPOSALS/](CYCLE-01/PROPOSALS/) → [RESPONSES](CYCLE-01/RESPONSES/) → [CONSENT](CYCLE-01/CONSENT/) → [REVIEWS](CYCLE-01/REVIEWS/)：原始改动链与未决。

## 目录

- 入口：本文件、[INVITATION.md](INVITATION.md)、[PLAYBOOK.md](PLAYBOOK.md)、[CYCLE-01/BRIEF.md](CYCLE-01/BRIEF.md)
- 组内公共文本：[CHARTER.md](CHARTER.md)、[CHECKLIST.md](CHECKLIST.md)、[STATUS.md](STATUS.md)、[TEMPLATES/](TEMPLATES/)
- 本轮记录：[CYCLE-01/](CYCLE-01/)（提案、互评、同意、任务、台账、未决、盲测、复核、演练、报告、复盘）
- Host 记录：[HOST-AMENDMENT-01.md](CYCLE-01/HOST-AMENDMENT-01.md)、[HOST-HALT-NOTICE.md](CYCLE-01/HOST-HALT-NOTICE.md)、[HOST-COST-FINAL.md](HOST-COST-FINAL.md)

## 这个目录证明了什么

它证明：三个独立子代理确实在本仓按一套公共规则做过一轮可追溯的协作，出现过分歧、让步、写作、盲测和失败。它不证明：六性已经实现、协同一定合算、换人后仍能运行、任何规则已被验证有效。

若未来恢复，先处理 [UNRESOLVED.md](CYCLE-01/UNRESOLVED.md) 与 REPORT 的未完成项，先建立可实测的预算/轮次硬闸，再恢复新周期。本目录不是可运行的“六性成果”，只是第一份诚实实践档案。
