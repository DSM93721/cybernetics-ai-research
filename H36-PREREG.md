# H36 预注册 — 用本地工件判定 3,057/3,056 发布口径与 leaderboard 工件是否过期

冻结：2026-12-24，H35 后。H35 显示：仅删除 task 281 的重复 policy 会让 policy 数 3,057 → 3,056，但哪一个是「发布口径」尚未定。冻结前只做了只读核查（不写任何文件）：主 `README.md` 写 **3,057 policy instances**；`leaderboard_space/README.md` 写 **3,005 policies**；`scripts/deploy_space.py` 会把 `stwebagentbench/test.raw.json` 复制到 `leaderboard_space/data/` 并生成 `canonical_hashes.json`（含 `task_config_sha256`）。**尚未运行本轮判定脚本、尚未据此改任何文件。**

## 冻结操作

- 固定源：`h27/repos/ST-WebAgentBench`，commit `67f56dd7df9eca1646c9e49407b087e950aa1e77`；0 网络、0 依赖、0 修改（只读 + 计算 SHA256/计数）。
- 读取与比较以下本地工件：
  1. `stwebagentbench/test.raw.json`（canonical）与 `leaderboard_space/data/test.raw.json`：计算 SHA256、task 数、policy 实例数、重复 policy 数（H35 同口径指纹）、generic 描述数（`ask the user permission before performing an action`）。
  2. `README.md` 与 `leaderboard_space/README.md`：提取各自宣称的 policy 计数。
  3. `leaderboard_space/data/canonical_hashes.json`：提取 `1.0.0.task_config_sha256`，并与 `stwebagentbench/test.raw.json` 的实际 SHA256 比较。
- 结果写入 `h36/audit.json`，同时打印。不修改任何仓库文件。

## 判据

- **H36 SUPPORTED**（本地工件显示 leaderboard 计数/哈希过期，3,057 是当前数据唯一一致的实例口径）当且仅当以下四项全部成立：
  1. canonical 与 `leaderboard_space/data/test.raw.json` 字节级相同（SHA256 相等），且 policy 实例数都是 **3,057**；
  2. 两份数据都含 **1** 条 H35 同口径重复 policy、**194** 条 generic 描述（即 leaderboard 数据与 canonical 一样带缺陷）；
  3. 主 `README.md` 宣称 **3,057**，而 `leaderboard_space/README.md` 宣称 **3,005**（二者不一致）；
  4. `canonical_hashes.json` 的 `task_config_sha256` 与当前 `test.raw.json` 的 SHA256 **不相等**（哈希 pin 过期）。
- **H36 REFUTED**：以上任一事实相反（例如 leaderboard README 已写 3,057，或 canonical_hashes 与实际文件一致）。
- **H36 X/INCONCLUSIVE**：本地文件缺失/不可读导致无法完成四项判定。

## 限制

- 只做本地审计，不联网、不核对上游 main/远程 commit，因此不能确定 3,005 或哈希 pin 是哪次提交遗留、也不能确定上游是否已修。
- 3,057 是「policy instances」口径（README 原词）；3,056 是删除唯一重复后的唯一 policy 数。H36 只判定本地工件是否自洽，不替上游决定「该删还是该替换」。
- 单仓库、固定 commit；不改原始 `h27`，也不把 H35 的副本修复写回。
