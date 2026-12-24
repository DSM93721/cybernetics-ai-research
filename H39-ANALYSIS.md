# H39 结果 — 上游待修清单 6 条全部逐条 `cite:check SUPPORTED`，H39 SUPPORTED

日期：2026-12-24。预注册：`H39-PREREG.md`；交付：`UPSTREAM-FIXLIST.md`。0 网络、0 修改。

## 结果

**H39 预注册「6 条待修项主断言全部 cite:check SUPPORTED」成立。** 逐条对账结果：

| # | 待修项 | 对账源 | 结果 |
|---|---|---|---|
| 1 | leaderboard README 3,005 → 3,057 | `h36/audit.json`（数据 3,057 + README 3,005） | 2/2 SUPPORTED |
| 2 | 194 条通用描述需落实替换 | `h35/metrics-d.json`（step4=194、generic=194） | 2/2 SUPPORTED |
| 3 | task 281 一条重复 sensitive_information | `h35/metrics-d.json`（task 281、policies 3056、模板名） | 3/3 SUPPORTED |
| 4 | test_rate_limiting 写死 2026-02-20 | `test_submission.py`（含该字面时间戳） | 1/1 SUPPORTED |
| 5 | 发布口径锁定 3,057 | `h38/audit.json`（论文 3,057/375/SUPPORTED） | 3/3 SUPPORTED |
| 6 | canonical_hashes task pin 不是缺陷 | `h37/audit.json`（pin_stale=false、31817831…） | 2/2 SUPPORTED |

## 判读

1. **可操作待修项为 4 个**：leaderboard README 3,005→3,057；落实 194 generic 替换；task 281 去重（删或改 distinct）；`test_rate_limiting` 日期改相对时间。每项都有文件:行 / commit / 先轮号可溯源。
2. **一个口径锁**：3,057 已由论文 v7 + 数据 + 主 README 三方锁定；若采纳「删除」修复会使计数变 3,056，须同步 README/论文，且「删 or 替换」是上游决策。
3. **一个非缺陷澄清**：canonical_hashes 的 task pin 正确（LF blob），不应被误改——这是 H36 误报后的必要澄清，写进清单防止后人按错误方向修。

## 限制

- 只整理已得证据，不改 ST-WebAgentBench 仓库、不代上游做「删 or 替换」决策；不联网补新证据。

## 下一步（若续）

可把 `UPSTREAM-FIXLIST.md` 作为给 ST-WebAgentBench 上游的 issue/PR 说明的底稿（本环境无该上游写权限）；或在此收束该可复现性审计线。
