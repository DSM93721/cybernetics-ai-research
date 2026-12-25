# C06b 黑板进入控制插件 — tool-blackboard 结果

日期：2026-12-25 · 状态：**SUPPORTED-ROW（默认关闭实验行；不是质量/思考效能结论）** · 版本：dsh-superop 0.5.0

## 实现

按 [C06B-BLACKBOARD-ROW-PREREG.md](C06B-BLACKBOARD-ROW-PREREG.md)：

- 新增默认关闭的 Host 行 `tool-blackboard`（`lib/blackboard/index.js`）；`enabled:false` 时不注册任何工具。
- `enabled:true` + `dir`（或 `C06B_BOARD_DIR`）+ 可选 `tasks` 时注册：
  - `claim_task`：独占 claim；
  - `board_list`：open/claimed/completed + owner；
  - `board_note_read` / `board_note_write`：带 revision 的 CAS 共享 note；
  - `complete_task`：仅当前 claimant 可完成，且只记录一次；完成后不可再 claim。
- 核心沿用 C06a `blackboard.mjs` 的 wx claim、文件锁、CAS note、append-only cost；新增 `done/` 完成记录和状态。见 [lib/blackboard/blackboard.mjs](../../dsh-superop/lib/blackboard/blackboard.mjs)、[index.js](../../dsh-superop/lib/blackboard/index.js)。
- **边界**：本地共享文件协调原型；无租约/崩溃回收/权限隔离；不是 OS 安全边界；C06b v4 质量臂双方 48/48，不能据此声称质量/思考提升。

## 测试与 E2E

| 检查 | 结果 |
|---|---|
| 黑板书单测（继承 C06a 并发 5 项 + 完成权/工具行 2 项） | **7/7** |
| control + REL 单测 | 28/28 |
| 合计（blackboard + control + REL） | **35/35** |
| preset-check（Electron-as-Node；6 插入行 + 两个 skill 目录） | **52/52** |
| 小规模 E2E（1 父 + 3 子，12 任务） | **SUPPORTED-ROW-E2E**：37.9s；12 completed、0 open、0 claimed、12 `.done`；3 个不同 claimant（1/10/1 次 complete）；final `BLACKBOARD_ROW_DONE` |

E2E 证据：[results-row.json](results-row.json)、`evidence-row/`；运行器 [run-row.mjs](run-row.mjs)、patch [plugin-row.patch.yml](plugin-row.patch.yml)。

## C03a 只读 skill

- 新增 [skills/c03a-review/SKILL.md](../../dsh-superop/skills/c03a-review/SKILL.md)，由 SOP Loop 的 `skill-filesystem` 挂载（preset-check 已确认 `dsh-doc` 与 `c03a-review` 两个 skill 目录可解析）。
- 内容：S/D/G/R/M/O_obs/T 七指标、1/0/UNKNOWN、每项证据/行号、score7/E/U 和 M=1∧T=1 最低门；**只读、人工或独立 rater、不自动评分**。
- 信度边界不变：κ=1.00 仅 15 份校准样本（含 10 份构造稿），不能外推真实论文；本轮没有把它变成打分工具或 gate。

## 不再硬塞的

- C11b：仍留研究/数据层（无全文 codebook/双编码/κ）；不加入插件工具。
- Mini-OGAS：仍留基准/测试夹具层（v0 单代理 3/3 Q=1.00，无区分力）；不加入插件功能。
- C04b 的其它 monitor（T2/T3）暂不静默开启；当前控制行只挂已加固的 tree monitor。
