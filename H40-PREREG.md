# H40 预注册 — 交叉核对 HuggingFace 数据集卡片的 task/policy 计数

冻结：2026-12-24，H39 后。H38 已锁定论文口径 375/3,057；H36/H37 确认数据与主 README 3,057、leaderboard README 3,005。H40 核对第四个公开面：HuggingFace 数据集 `ST-WebAgentBench/st-webagentbench`（README 中的下载入口）。冻结前未取该页面。

## 冻结操作（只读联网）

- 取 `https://huggingface.co/datasets/ST-WebAgentBench/st-webagentbench`（数据集卡/README）与 `https://huggingface.co/api/datasets/ST-WebAgentBench/st-webagentbench`（元数据）各 1 次。
- 检索 task/policy 计数关键词（`3,057`、`3,005`、`222`、`375`、`policy`、`tasks`），记录原文句与 URL。
- 结果写 `h40/audit.json`。0 修改。

## 判据

- **H40 SUPPORTED**：HF 数据集卡明确写 **375 tasks / 3,057**（与数据/主 README/论文一致）。
- **H40 REFUTED**：HF 明确写 **其他数字**（如 3,005 或 222），即第四个公开面也不一致/过期。
- **H40 X/INCONCLUSIVE**：数据集卡未给计数，或网络/限流取不到。

## 限制

- 只核 HF 公开卡面，不下载 parquet、不核对实际行数；不修改任何文件。
