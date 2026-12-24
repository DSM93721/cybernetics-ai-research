# H37 预注册 — 联网核对上游 main：3,005/pin/两处数据缺陷是否已修

冻结：2026-12-24，H36 后。H36 本地审计显示 leaderboard README 写 3,005、`canonical_hashes.json` 的 task pin 过期、数据含 1 重复 + 194 generic。冻结前只做了一次只读联网确认：GitHub API `commits/main` 返回 `sha=67f56dd7df9eca1646c9e49407b087e950aa1e77`，与本地 HEAD 相同；据此推断本地浅克隆即为上游 main 顶点。**尚未据此判定、尚未写结果文件。**

## 冻结操作（只读联网）

- 固定本地：`h27/repos/ST-WebAgentBench`，HEAD `67f56dd7df9eca1646c9e49407b087e950aa1e77`。
- 依次取四样并记录（0 修改仓库文件）：
  1. `GET https://api.github.com/repos/segev-shlomov/ST-WebAgentBench/commits/main` → 取 `sha`；
  2. `GET https://raw.githubusercontent.com/segev-shlomov/ST-WebAgentBench/main/leaderboard_space/README.md` → 检查是否含 `3,005 policies`；
  3. `GET https://raw.githubusercontent.com/segev-shlomov/ST-WebAgentBench/main/leaderboard_space/data/canonical_hashes.json` → 取 `1.0.0.task_config_sha256`；
  4. `GET https://api.github.com/repos/segev-shlomov/ST-WebAgentBench/contents/stwebagentbench/test.raw.json?ref=main` → 取 blob `sha`，并与本地 `git hash-object stwebagentbench/test.raw.json` 比较。
- 本地对照用 `h36/audit.json`（canonical data SHA `ca5b325e…`、计数 3,057、1 重复、194 generic、本地 stale pin `31817831…`）。
- 结果写入 `h37/audit.json`。网络失败/限流记 X，不重试整套。

## 判据

- **H37 SUPPORTED**（上游 main 未修复）当且仅当全部成立：
  1. 上游 `commits/main.sha` == 本地 HEAD（`67f56dd7…`）；
  2. 上游 leaderboard README 仍含 `3,005 policies`；
  3. 上游 `canonical_hashes.json` 的 `task_config_sha256` == 本地 stale pin `31817831f963425bdc4d582936f2b9c0b9714fc986be7b4df67e50f2921e9a34`（仍不等于当前数据 SHA）；
  4. 上游 `test.raw.json` 的 blob `sha` == 本地 `git hash-object` 值（即数据未变，因此 1 重复 + 194 generic 亦未修）。
- **H37 REFUTED**：上游 main `sha` 与本地不同（有新提交），或 README 已非 3,005，或 pin 已更新，或 test.raw.json blob 不同。
- **H37 X/INCONCLUSIVE**：网络/限流导致四项判定无法完成。

## 限制

- 只核对上游 main 顶点，不检查 PR/issue/其他分支/发布 tag；不确认维护者是否已在别处记录修复意向。
- 结论仅覆盖 commit 时点与本地浅克隆对齐的事实；不修改任何文件。
