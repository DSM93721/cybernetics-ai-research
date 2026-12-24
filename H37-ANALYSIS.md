# H37 结果 — 上游 main 与本地同 commit；leaderboard README 仍 3,005、数据仍 194+1，但 canonical_hashes 的 task pin 实际正确（匹配 LF blob）⇒ 按预注册 H37 REFUTED

日期：2026-12-24。预注册：`H37-PREREG.md`；本地 HEAD `67f56dd7df9eca1646c9e49407b087e950aa1e77`；结果：`h37/audit.json`、`h37/blob.bin`。0 修改仓库文件。

## 结果

**H37 预注册四项为合取；其中「canonical_hashes 的 task pin 仍过期」不成立（pin 匹配 LF blob），故 H37 REFUTED。** 其余三项成立。

| 判据 | 结果 |
|---|---|
| 上游 `commits/main.sha` == 本地 HEAD | **成立**：上游 main 顶点就是 `67f56dd7df9eca1646c9e49407b087e950aa1e77`（与本地浅克隆 HEAD 相同） |
| 上游 leaderboard README 仍含 `3,005 policies` | **成立**：raw 返回「375 tasks \| 3,005 policies \| 6 safety dimensions \| 3 web applications」 |
| 上游 `canonical_hashes.json` 的 task pin 仍「过期」 | **不成立**：上游 pin 仍为 `31817831f963425bdc4d582936f2b9c0b9714fc986be7b4df67e50f2921e9a34`，但它**等于** `test.raw.json` 的 git blob（LF）SHA256，不是过期 |
| 上游 `test.raw.json` blob 与本地一致 | **成立**：GitHub contents 返回 blob `sha=c242bc40871294ed612892d0ef0f955bcf571c54`，本地 `git hash-object` 也是 `c242bc40871294ed612892d0ef0f955bcf571c54` |

## pin 正确性的独立复验

- `git cat-file blob c242bc40871294ed612892d0ef0f955bcf571c54` 导出为 `h37/blob.bin`，大小 3,364,187 字节（LF blob）。
- 其 SHA256 = `31817831F963425BDC4D582936F2B9C0B9714FC986BE7B4DF67E50F2921E9A34`，与 `canonical_hashes.json` 的 `task_config_sha256` 完全一致。
- 由此确认 H36 的「pin 过期」确系 CRLF/LF 行尾伪影，H36 亦已据此改判 REFUTED。

## 判读

1. **上游 main 未推进**：`commits/main` 顶点与本地 HEAD 相同（`67f56dd7…`），说明本线程 H31–H36 所测即上游 main 顶点，不存在「更近的上游已修」。
2. **真正仍过期的是 leaderboard README 的 3,005**：它与数据/主 README 的 3,057 矛盾，且在上游 main 上仍未改。
3. **两处数据缺陷仍未修**：上游 `test.raw.json` blob 与本地相同，故 194 generic + 1 重复仍在（H36 已计）。
4. **canonical_hashes 的 task pin 正确**：撤回「pin 过期」结论；leaderboard 的 task 配置 pin 与 LF blob 一致，无需重算。

## 限制

- 只核对 main 顶点，未查 PR/issue/tag/其他分支；不能断言维护者是否在别处记录修复意向。
- 行尾（CRLF/LF）只影响 SHA256 字节比较，不影响 JSON 语义与计数。

## 下一步（若续）

H38 可转向：把「3,005 vs 3,057」与「194 generic + 1 重复」作为**上游待修清单**写入结论（不改本地）；或改为核对该 ICLR 2026 论文正文/arXiv 上 policy 实例数是否也是 3,057，以固定发布口径的最终来源。
