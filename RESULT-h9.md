# H9 结果：控制权变更与 AI 安全单位 reorient/terminate 的 10 案审计

日期：2026-12-23。预注册：`H9-PREREG.md`；逐案证据：`H9-EVIDENCE.md`；完整分析：`H9-ANALYSIS.md`；独立复核：`h9/independent-audit.md`；机器可读：`h9/coding.json`。

## 判定

**REFUTED（预注册宽口径，样本内无正向关联）**。G2a=1 的 5 个单位和 G2a=0 的 5 个单位，各有 2 个为 reorient/terminate；风险差 0，Fisher 双侧 p=1.00。按预注册阈值（RD≤0）判 REFUTED，不据此作普适因果结论。

## 主表

| 组 | continue | reorient | terminate | 事件率 |
|---|---:|---:|---:|---:|
| G2a=1（EU-AIO、CA-AISI、KR-AISI、US-AISIC、APOLLO） | 3 | 2 | 0 | 2/5 |
| G2a=0（JP-AISI、METR、INT-REPORT、OAI-READY、OAI-PREP） | 3 | 1 | 1（U） | 2/5 |

## 关键口径敏感性

- 严格 G2a（不计常规政治主管轮换，只算单位自身首要负责人/法定控制者实际换手）：仅 APOLLO 暴露，1/1 vs 3/9，RD +0.667，p=0.40 ⇒ **INCONCLUSIVE**，且暴露组 n=1。
- 移去同母机构的 OAI-READY：2/5 vs 1/4，RD +0.15，p=1.00 ⇒ INCONCLUSIVE。
- 将 OAI-PREP 按二手报道改记 reorient：2/5 vs 3/5，RD −0.20，p=1.00 ⇒ REFUTED。

因此最可靠的结论不是“控制权无作用”，而是：**常规主管轮换与单位真正的停止/继续权换手被混在同一 G2a 变量里；10 案远不足以判定关联，先修测量再扩样。**

## 独立复核与修订

独立复核者只读预注册+证据后：一致认为 INT-REPORT 缩窄是 reorient、OAI-READY terminate 为 U、OAI-PREP continue；其不采纳初稿 APOLLO=continue，理由是预注册把“组织归属实质改变”列为 reorient，fiscal sponsor→PBC 属之。Lead 采纳 APOLLO=reorient，并保留预注册宽 G2a 主口径、公开复核者偏好的严格口径。

具体证据与限制不在本文件重复；见 `H9-ANALYSIS.md` 与 `H9-EVIDENCE.md`。不补样、不重编码凑显著；下一轮另立 H10。
