# H44 预注册 — ST 的「3,057 policy templates」是 unit 误用：去重 template 数应远小于 3,057

冻结：2026-12-24，H43 后。H38 注意到论文写「3,057 policy templates」、README/数据行写「policy instances」。H44 离线量化：3,057 是「行/实例」还是「去重模板」。

## 冻结操作（0 网络，只读）

- 读 `h27/repos/ST-WebAgentBench/stwebagentbench/test.raw.json`，统计去重的 `policy_template_id` 数与 `policy_category` 数、总 policy 行数。
- 结果写 `h44/audit.json`。

## 判据

- **H44 SUPPORTED**：去重 `policy_template_id` 数 **≤ 50**（3,057 是少数模板的大量实例，故论文「3,057 templates」是 unit 误用，应为「instances」）。
- **H44 REFUTED**：去重 `policy_template_id` 数 **= 3,057**（每行都是唯一模板，「templates」措辞正确）。
- **H44 X/INCONCLUSIVE**：去重数在 (50, 3057) 之间，或文件缺失。

## 限制

- 只做本地去重计数；不改文件；不评价论文其他表述。
