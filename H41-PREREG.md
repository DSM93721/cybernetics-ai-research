# H41 预注册 — 换 datasets-server 主机重试 HF 数据集计数（改观测手段）

冻结：2026-12-24，H40 后。H40 对 `huggingface.co` 超时未判。按 H40 下一步，改走 `datasets-server.huggingface.co`（不同主机）取同一数据集的元数据/分片行数。

## 冻结操作（只读联网）

- 取 `https://datasets-server.huggingface.co/info?dataset=ST-WebAgentBench/st-webagentbench` 与 `https://datasets-server.huggingface.co/splits?dataset=ST-WebAgentBench/st-webagentbench`。
- 检索 task/policy 计数与 `description` 原文；记录 `num_examples`/`num_rows` 与 URL。
- 结果写 `h41/audit.json`。0 修改。

## 判据

- **H41 SUPPORTED**：datasets-server 返回的 description 或行数明确显示 375 tasks / 3,057（与数据/README/论文一致）。
- **H41 REFUTED**：明确显示其他数字（如 3,005 / 222）。
- **H41 X/INCONCLUSIVE**：datasets-server 不可达，或返回不含可判计数。

## 限制

- 只读元数据/分片，不下载 parquet；不改文件。
