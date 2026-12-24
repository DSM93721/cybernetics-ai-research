# H36 结果（已更正）——3,057 与两份数据副本和主 README 一致；leaderboard README 写 3,005；canonical_hashes 的 task pin 实际匹配 LF blob（初判「过期」系 CRLF 伪影），H36 REFUTED

日期：2026-12-24。预注册：`H36-PREREG.md`；源：`h27/repos/ST-WebAgentBench`，HEAD `67f56dd7df9eca1646c9e49407b087e950aa1e77`；审计脚本：`h36/audit.py`（保留原始输出 `h36/audit.json`）；更正证据：`h37/blob.bin`。

## 结果（更正后）

**H36 预注册要求四项全部成立才判 SUPPORTED；其中「canonical_hashes 的 task pin 过期」实际不成立，故 H36 REFUTED。** 前三项仍成立，第四项是 CRLF/LF 行尾伪影。

| 判据 | 结果 |
|---|---|
| canonical 与 `leaderboard_space/data/test.raw.json` 相同且 policy 数都是 3,057 | **成立**：工作树两份字节级相同（Windows CRLF，SHA256 `ca5b325e…`），375 tasks，3,057 policies |
| 两份数据都含 1 条重复 policy、194 条 generic 描述 | **成立**：duplicates=1、generic_descriptions=194（两份一致） |
| 主 README 写 3,057，而 leaderboard README 写 3,005 | **成立**：`README.md` 总表/正文写 3,057；`leaderboard_space/README.md` 写「375 tasks \| 3,005 policies」 |
| `canonical_hashes.json` 的 `task_config_sha256` 与实际数据不一致（过期） | **不成立（初判错误）**：见下 |

## 「pin 过期」的更正确认

- 初判用 Windows 工作树的 `test.raw.json`（`w/crlf`，3,463,846 字节）算 SHA256 得 `ca5b325e…`，与 pin `31817831f963425bdc4d582936f2b9c0b9714fc986be7b4df67e50f2921e9a34` 不同，遂误判 pin 过期。
- 但该 pin 应按 **git blob（LF，`i/lf`，3,364,187 字节）** 计算。用 `git cat-file blob c242bc40871294ed612892d0ef0f955bcf571c54` 导出后，其 SHA256 恰为 **`31817831F963425BDC4D582936F2B9C0B9714FC986BE7B4DF67E50F2921E9A34`**，与 pin 完全一致。
- 结论：**`canonical_hashes.json` 的 task pin 没有过期**；它匹配仓库提交的 LF blob。H36 的第四项及其 SUPPORTED 判定撤回，改为 REFUTED。

## 判读（更正后）

1. **仍然成立**：canonical 与 leaderboard 数据副本一致、均为 3,057 policy instances，且主 README 也写 3,057；因此 3,057 是当前数据唯一一致的实例口径，H35 的 3,056 仅在采纳去重后。
2. **仍然成立**：`leaderboard_space/README.md` 写 3,005，与数据/主 README 的 3,057 矛盾，属于真实过期的文档数字。
3. **仍然成立**：两份数据都含 194 generic + 1 重复；leaderboard 副本是 canonical 的镜像，修复须同时覆盖两份数据并重算相关哈希。
4. **撤回**：早先「canonical_hashes 的 task pin 过期」是 CRLF/LF 行尾伪影；pin 实际正确。方法教训：在 Windows 上算仓库文件 SHA256 时，必须先按 git blob/LF 归一化，不能直接哈希 CRLF 工作树字节。

## 限制

- 单仓库/固定 commit；未联网核对上游 main（该步在 H37 完成）。
- 只读审计；未修改任何仓库文件。

## 下一步（H37）

联网核对上游 main：leaderboard README 是否仍 3,005、数据是否仍 194+1、canonical_hashes pin 是否与 LF blob 一致。
