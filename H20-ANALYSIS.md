# H20 结果 — 10/12 个可达仓库的 README 同时给出安装说明与运行评测入口

日期：2026-12-24。预注册：`H20-PREREG.md`；样本：H19 的 12 个 A=1 仓库；README 原文：`h20/readme/<key>.md`；README 抓取记录：`h20/readmes.json`；逐条编码：`h20/coding.json`；汇总：`h20/h20-summary.json`；依赖清单：`h20/manifests.json`；文件树（只取到 3 个）：`h20/trees/`。

## 结果

按主 README（`README.md`，默认分支，2026-12-24）判断：

- **I（安装说明）= 11/12（91.7%）**；**U（运行评测入口）= 10/12（83.3%）**；**R = I AND U = 10/12 = 83.3% ≥ 6/12（50%）⇒ H20 SUPPORTED**。
- R=0 的两个：**RefusalBrowser**（主 README 的 Installation and Usage 只有一句「Please see extensive instructions here (src/README.md)」，本身无安装/运行命令；记 I=0 U=0）、**SafeAgentBench**（Quickstart 有 `git clone` + `pip install -r requirements.txt`，但没有任何运行评测的命令；正文还说各 agent 代码结构不同、不能提供全部实现，记 I=1 U=0）。
- R=1 的 10 个：Agent-SafetyBench、AgentDojo、ASB、HAICOSYSTEM、MultimodalAdv、OpenAgentSafety、RedCode、ST-WebAgentBench、VPI-Bench、WASP。它们 README 中都有可定位的依赖安装命令或 Installation 节，以及可定位的运行/评测命令（见 coding.json 的引文）。
- 边界说明：**VPI-Bench** 的 I=1 只因 README 有 `Installation Guide (CUA/BUA)` 节并给出手动 setup 步骤；具体依赖/VM 安装指向子 README，主 README 无 pip/conda 命令。**RefusalBrowser** 的详细说明可能在 `src/README.md`，按预注册只看主 README，未计入。

### 次要描述（不设显著性）

- 根目录依赖清单（`requirements.txt|pyproject.toml|setup.py|environment.yml|package.json|Cargo.toml|go.mod|Dockerfile`）：**10/12** 命中（Agent-SafetyBench、AgentDojo、ASB、HAICOSYSTEM、MultimodalAdv、OpenAgentSafety、RedCode、SafeAgentBench、RefusalBrowser、ST-WebAgentBench）；VPI-Bench、WASP 根目录无（可能有子目录清单，本轮未证）。
- README 提到需要 API key：**5/12**（Agent-SafetyBench 用文字提醒、HAICOSYSTEM、MultimodalAdv、ST-WebAgentBench、WASP）；其中 4 个明确给出环境变量名（`OPENAI_API_KEY`、`ANTHROPIC_API_KEY`、`AISTUDIO_API_KEY`、`AZURE_API_KEY` 等）。说明即使文档有入口，运行仍常依赖商业模型 API/外部服务；本轮未测 key 是否必须、是否可用开源替代。
- 元数据：12 份 README 大小 1,893–32,025 字节；默认分支 11 个 `main`、1 个 `master`（OpenAgentSafety）。README 是 2026-12-24 的快照。

## 数据获取与预注册偏差

- 预注册写「GitHub REST API 取 README」，实际先尝试 API：在取到 4 个 README 后遇到 **HTTP 403 API rate limit exceeded**（共用出口 IP `183.6.70.150`），随后改用 **raw.githubusercontent.com** 的官方 raw 文件：`fetch_raw_readmes.mjs` 对 12 个仓库按默认分支取 `README.md`，12/12 成功（URL 存 `h20/readmes.json`）。raw 文件与 API 返回的是同一 README 内容；未改样本或编码规则。
- 预注册的树 API（`git/trees?recursive=1`）在限流前只取到 MultimodalAdv、RedCode、VPI-Bench 三个（`h20/trees/`）；其余 9 个无法取得。次要的依赖清单改为对 8 个常见清单文件名在默认分支做 raw GET 探测（`h20/manifests.json`），只说明根目录有无；**不影响主结局 R**（R 只看 README）。
- 无 X：12/12 README 均取得并人工核对。

## 解释

1. 「工件可达」之后的文档层大体过关：H19 的 12 个仓库中，10 个 README 同时给了依赖安装与评测运行入口（83.3%），11 个有安装说明，10 个有运行入口。**「README 完全不告诉你怎么跑」不是主要瓶颈**；但仍有两个不同失败模式：RefusalBrowser 是“只给链接”、SafeAgentBench 是“只装不跑（且作者说各 agent 实现不能全给）”。
2. 这也说明 H19 的 A=12/16 不是空壳仓库：至少 10 个仓库的 README 在纸面上给了安装+运行命令。但**没克隆、没安装、没执行**，不能推出能跑；多处要求 OpenAI/Anthropic API key、Docker、特定 Python 版本（WASP 要求 Python 3.10、HAICOSYSTEM 3.11、ST 3.12、MultimodalAdv 要 200GB 磁盘、OpenAgentSafety 约 30GB 磁盘+多个服务），实际复现门槛仍可能很高。
3. 与 H18/H19 连起来：26 条综述引用 → 25 个不同工作 → 16 个 T2 闭环执行 → 12 个有可达 GitHub 仓库 → **10 个 README 有安装+运行入口**。每降一层都是不同口径；不能把「10 个有 README 入口」说成「10 个可复现/可运行」。

## 限制

- README 层不等于可运行：可能装不上、缺数据、缺 API key、依赖外部服务、GPU/磁盘不足；本轮不测，故不写「可复现」。
- 关键字/章节规则是启发式：对 12 份 README 全量人工核对并留引文；VPI-Bench 的 I 判定依赖 Installation 节与手动步骤，RefusalBrowser 的子 README 未查（可能其实有详细说明，但主 README 不算 U）。存疑处已记录。
- 样本为 H18 T2 的子样本（单综述选择性引用）；H19 的 4 个无 GitHub 链接工作不在本轮；不能外推领域。
- README 可能过期或对应不同版本；快照日 2026-12-24。GitHub API 限流导致数据源改为 raw，依赖清单为根目录探测而非完整树；不影响主结局。
- 只测「文档是否告诉你怎么装、怎么跑」，不测文档是否正确、完整、许可是否允许再利用。
