# 席位 A 交叉复核（Round 6）

复核人：席位 A。复核对象：`../CHARTER.md`、`../PLAYBOOK.md`、`../CHECKLIST.md`、`TASKS.md`、`OBJECTION-LEDGER.md`、`../STATUS.md`、`UNRESOLVED.md`；另核盲测记录 `CHECKS/redteam-test-by-A.md`。本复核不宣告本轮完成；下列“要求修改”未清前，不应记过程完成。

## 1. CHARTER.md

**确认**

- `CHARTER.md:3,21-32` 明确只编入 C1–C3、C5–C10，C4 仍标未决、甲/乙两案并列、本轮按三席明示同意现状推进，未写成采纳任何一案。
- `CHARTER.md:50-51` 保留原 2,500,000 预算在 Round 01 后已耗 2,281,456（91.3%；Host 1,851,331、三席 430,125）为资源失败，并记 Host 修订 12,000,000 / Cycle 01 软上限 6,000,000 / 总额 80% 即 9,600,000 收尾；未写成成功或净省。
- `CHARTER.md:43-46` 的轮换、非 A 核对交接、真新读者移 Cycle 02 且本轮仅演练、STATUS 标未测，与 C6/C8/C9 相符。
- 文首链接的 `CYCLE-01/CONSENSUS-DRAFT.md`、三份 `CONSENT/seat-*.md`、`TASKS.md`、`HOST-AMENDMENT-01.md` 均存在且可打开。

**问题**

- `CHARTER.md:44,51,59` 把 C 在 C6/C7/C2 的**单人同意备注**写成规则正文（角色轮换与真测试同轮、不默示再上调、无规则修改时按失败或部分完成实报），但未见 A、B 对该备注的明示同意；文首却称只编入已同意条款。单人备注不能因被编入就变成已同意规则。
- `CHARTER.md:19` 对红队小样只写“具体盲测者按 TASKS.md 与后续记录执行”，而 `TASKS.md:22` 已确定 A、B 盲测、C 不自判；表述过宽，易生歧义。

**要求修改**

- 请 B 将 `CHARTER.md:44,51,59` 标为“C 席同意备注（未获三席明示同意，不单独作为本轮规则）”，或把这些内容按规则修改程序送三席明示同意后再写入；未获同意前不得按生效条款执行。
- 请 B 将 `CHARTER.md:19` 写实为“C 供样；A、B 盲测，C 只整理记录、不自判”，与 `TASKS.md:21-22` 一致。

## 2. PLAYBOOK.md

**确认**

- `PLAYBOOK.md:1-12,45-56` 以 PLAYBOOK 为唯一入口，给出“先读什么→当前状态→流程→任务/复核/交接”的顺序，索引 CHARTER、STATUS、TASKS、汇总草案、同意、台账、未决、五类模板与小样。
- `PLAYBOOK.md:18-23,30,39-43` 记明 C4 未决、真新读者未测、原预算失败与修订、三席同意现状和不得宣称六性达标；未把未测写成已测。

**问题 / 要求修改**

- `PLAYBOOK.md:12` 的链接 `CYCLE-01/RULE-CHANGES.md` 与 `CYCLE-01/REPORT.md` 目前打不开：两文件均未出现。请 B 在文件未产出前改成“预计（未生成）”的非链接文字，或在收尾前待 A 产出后再恢复链接；不要保留断链。
- `PLAYBOOK.md:19` 写“T1–T4、T11 已获负责人明示接受；T5–T10 按 TASKS.md 由 A、C 主写”，不完整：`TASKS.md:24-28` 显示 T1–T11 已获各负责人接受，T5/T6/T11 为 A，T7–T10 为 C。请 B 更新为“T1–T11 均已被负责人接受，主写/核对以 TASKS 为准”，或直接指向 TASKS 的成员接受栏。
- `PLAYBOOK.md:36` 把 C 的 C2 同意备注“不得硬造，未发生就记未发生”作为操作规则；与 CHARTER 备注问题同性质，请标明来源为 C 备注、未经三席单独同意，或按程序送同意。

## 3. CHECKLIST.md

**确认**

- `CHECKLIST.md:3` 规定只按证据填“是/否”，无证据不得填“是”，带 ★ 为关键项；A1–F5 覆盖提案改动链、同意、任务、复核、未决、预算、状态与入口，结构可逐项核对。
- **盲测有效**：A 在未读答案时逐项作答并先落盘 `CHECKS/redteam-test-by-A.md`，再对照 `redteam-answer.md`，检出 11/11 个预设缺陷、漏检 0。32 项盲测结果均有小样位置或缺口说明，无空泛“同意”。这只是本样本上的检出结果，不是清单对所有样本完备的证明。

**问题（非阻断，建议）**

- `CHECKLIST.md:52-53` 的 E2/E3 绑定本组织的 2,500,000、2,281,456、12,000,000 等实际数字，F2/F4 绑定 Cycle 02、A/B 等实际角色；红队小样是虚构样例。A 按“同类事实”判否未漏检，但后续测试者可能因数字/角色不符而误判。建议 B 在 `CHECKLIST.md:3` 或相关条目加“供试小样按同义事实判断，不要求套用实际数字/角色；无对应情境按小样证据处理”。

## 4. TASKS.md

**确认**

- `TASKS.md:24-28` 的成员接受栏与三份 CONSENT 一致（A：T5/T6/T11 及核对；B：T1–T4/T11 及核对；C：T7–T11 及核对/试用）；`TASKS.md:21-22` 已写明 B 的缺项小样由 C 盲测、A 复核，C 的红队小样由 A、B 盲测、C 不自判。
- `TASKS.md:32-35` 保留 C4 未决、T9 仅为入口演练、规则修改不得硬造、原预算失败与 Host 修订；未把未接受事项写成已接受。

**问题 / 要求修改**

- `TASKS.md:16` T10 状态仍写“A、B 盲测待做”，但 A 的盲测已完成并落盘 `CHECKS/redteam-test-by-A.md`；请 A（T5 维护者）更新为“A 已交；B 盲测及 C 对账见 CHECKS/；C 尚未汇总”。其余未完成状态保留。
- `TASKS.md:8` T2 状态只写“A 核对待做”，而依赖明确有“C 入口演练”；请补“C 演练待做”，避免读者以为 T2 只需 A 核对即可完成。

## 5. OBJECTION-LEDGER.md

**确认**

- `OBJECTION-LEDGER.md:3-11` 已列 Host 修正案与三份 CONSENT 为证据路径；各条目有编号、来源、具体意见、处置与落点；C4（如 `:18`、`:38`、`:132`）、预算失败（`:23`、`:126`）、真换人留 Cycle 02（`:127`、`:135`）均在账，未写成已解决。

**问题 / 要求修改**

- 多处落点仍写“预计/尚未产出”，与当前文件存在状态不符：`OBJECTION-LEDGER.md:20,24,31,33,40,51,69` 等标 `CHARTER.md`、`PLAYBOOK.md`、`CHECKLIST.md`、`TEMPLATES/`、`STATUS.md` 为预计；`:132,135,136,137` 仍称 C4 待 `UNRESOLVED.md`、真换人待 STATUS、资源失败待写入 REPORT/STATUS、CHARTER/PLAYBOOK/STATUS 等待产出。当前这些文件已存在；请 A 更新落点为“已存在/草案/待复核”，保留尚未产出的 `RULE-CHANGES.md`、`REPORT.md`、`NEWCOMER-DRILL.md`、`RETROSPECTIVE.md`、`REVIEWS/` 等为预计，不把“已存在”误写成“已验收”。
- `OBJECTION-LEDGER.md:82`（RC-07）记 C 的僵局处理建议“保留待测；未写入已同意条款；落点 UNRESOLVED（预计）”，但当前 `UNRESOLVED.md` 没有该条目的原文、双方最强理由、下一步与负责人（U1 只有门槛双方理由，不含 C 的拆条/限期/不阻其他建议）。请 C 在 `UNRESOLVED.md` 补录，或由 A 在台账将该落点改记“未落 UNRESOLVED，待补”。

## 6. STATUS.md

**确认**

- `STATUS.md:7` 已完整记录原预算失败（原 2,500,000、已用 2,281,456、91.3%、Host 1,851,331、三席 430,125、Host 占 81.1%）与 Host 修订 12,000,000/6,000,000/9,600,000 收尾线，未写成成功或节省；`STATUS.md:9` 写明 C4 未决、甲/乙选择；`STATUS.md:8` 标真实新读者未测；`STATUS.md:13-51` 采用“观察到/仅约定/未知/未测”的分类且不写六性分数（仅记录自评风险）。这些是应有且应保留的。

**问题 / 要求修改（已过时）**

- 文件是 Round 5 建造阶段快照，但现在仍是公开“当前 STATUS”，内容已部分不实：`STATUS.md:8` 写“PLAYBOOK.md 未出现”，而已存在 `../PLAYBOOK.md`；`STATUS.md:10` 把 `CHARTER.md`、`PLAYBOOK.md`、`CHECKLIST.md`、`TEMPLATES/`、`OBJECTION-LEDGER.md` 等列为尚未出现；`STATUS.md:29`、`:47` 称 `OBJECTION-LEDGER.md` 未建；`STATUS.md:35`、`:17` 仍以 PLAYBOOK/成稿未出现为前提。请 C 在不删除历史说明的前提下更新为 Round 6 实况：上述文件已存在，`RULE-CHANGES.md`、`REPORT.md`、`NEWCOMER-DRILL.md`、`RETROSPECTIVE.md` 等仍未产出；保留 `C4 未决`、`真新读者未测`、`T9 入口演练未做`，不得把演练改写成换人成功。
- `STATUS.md:3,11,51` 称未收到 A/B 书面观察。A 在本复核中提供观察：CHARTER/PLAYBOOK/CHECKLIST/TEMPLATES/OBJECTION-LEDGER/UNRESOLVED 已存在；A 已提交红队盲测记录；C4 未决与原预算失败已落入 CHARTER/STATUS；互评中 C 撤回两席门槛、B 删除轮换例外、A 撤回 PLAYBOOK 自荐均有书面记录；但 STATUS/UNRESOLVED 的过时处与 RC-07 缺项尚未修。请 C 纳入并标来源 `REVIEWS/seat-A.md`。

## 7. UNRESOLVED.md

**确认**

- `UNRESOLVED.md:5-49` 已列 U1–U7，含 C4 双方最强理由与现状、原预算失败保留、真新读者未测、STATUS 供料、小样盲测、规则修改是否发生、待建产物；多数条目有下一步与负责方。C4 未被写成解决。

**问题 / 要求修改**

- `UNRESOLVED.md:3` 称 `OBJECTION-LEDGER.md` “尚未出现”，已不符；`:33-36` U5 称“待 B 的 CHECKLIST、小样测试未开始”并写“按 Lead Round 5 指令由 B 盲测”，与当前 `CHECKLIST.md` 已存在、A 盲测已交、`TASKS.md:22` 明确“A、B 盲测”不一致。请 C 更新 U5 为 A、B 均已/待完成的情况及 C 对账状态，删除与 TASKS 冲突的单一主试表述，保留 A/B 测试记录路径。
- U7（`:44-49`）仍称 CHARTER、PLAYBOOK、CHECKLIST、TEMPLATES、OBJECTION-LEDGER 等未出现；请按 Round 6 实况更新“已出现”与“仍未出现”（RULE-CHANGES、REPORT、NEWCOMER-DRILL、RETROSPECTIVE、REVIEWS 等），不得把未测的 T9 记为完成。
- **缺项**：`OBJECTION-LEDGER.md:82` 的 RC-07（C 保留的僵局处理建议：拆最小条、限期回复逾期不通过、未过项不阻其他、不投票）未进入 UNRESOLVED；请 C 新增条目或并入 U1，写原文、最强理由、下一步测试与负责方，保留待测，不写成已采纳。
- U4（`:25-29`）说 A/B 观察未收到；A 已在本复核提供观察（如上），请 C 纳入并保留 B 待供料的部分，不替 B 补写。

## 8. 链接与总体结论

- CHARTER 的链接均指向已存在文件；PLAYBOOK 的链接除 `CYCLE-01/RULE-CHANGES.md`、`CYCLE-01/REPORT.md` 当前断链外，CHARTER、STATUS、TASKS、CONSENSUS-DRAFT、CONSENT、OBJECTION-LEDGER、UNRESOLVED、TEMPLATES 五个文件、CHECKLIST、小样与答案均存在。其余文件主要用反引号写相对路径，不作超链接。
- 当前不能记“本轮过程完成”：真新读者未测是已定安排，但 RULE-CHANGES、REPORT、NEWCOMER-DRILL、RETROSPECTIVE、三席复核齐备等仍未产出/未核对；同时存在上述要求修改。请各主写人修后交回复核。
- 盲测结论：A 用现行 CHECKLIST 检出 11/11 预设缺陷，**TEST 通过（本次样本，漏检 0）**；这不等于其他样本完备，也不构成六性达标声明。
