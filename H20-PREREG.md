# H20 预注册 — 12 个可达仓库的 README 是否给出安装与运行入口？

冻结：2026-12-24，H19 后。**披露**：冻结前尚未读取这 12 个仓库的 README 或文件树；只从 H19 看过仓库名、size、license、pushed_at、archived 与 star。H19 已说「有仓库 ≠ 可运行」；本轮只前进到 **README 文档层**，不克隆、不安装、不运行。

## 问题

H19 发现 16 个 T2 中 12 个有可达官方 GitHub 仓库。但仓库里有 README 并不等于它告诉别人怎么装、怎么跑评测。H20 问：这 12 个仓库的 README 是否同时给出**安装说明**与**运行评测的入口**？这是「工件可达」之后、「可运行/可复现」之前最便宜的一层。

## 样本与数据

- 样本固定为 H19 中 A=1 的 **12 个仓库**：`h19/github.json` 里 `http==200 && size>0 && disabled==false` 的条目（full_name 与 default_branch 已存）。
- 每个仓库抓两样（GitHub REST API，2026-12-24，尽力重试 ≤3 次）：
  1. `GET /repos/{full_name}/readme`（`Accept: application/vnd.github.raw` 或 base64 解码）→ `h20/readme/<key>.md`，保留 HTTP 状态与最终文件名；
  2. `GET /repos/{full_name}/git/trees/{default_branch}?recursive=1` → `h20/trees/<key>.json`（用于次要描述：文件数、依赖清单、测试文件）。
- 另记录 README 中 `OPENAI_API_KEY|ANTHROPIC_API_KEY|GOOGLE_API_KEY|HF_TOKEN|API_KEY` 等字样（次要描述，不设显著性）。
- 若 README 取不到（404/空）记 X；若某仓库树取不到，仅次要项缺失，不影响主结局。

## 编码（主结局 R）

由 README 文本（含代码块）判断，**两条都要满足**才 R=1：

- **I（安装说明）**：README 有安装/环境/依赖说明（标题含 Installation/Install/Setup/Environment/Requirements，或明确给出依赖安装命令：`pip install`、`conda env create`/`conda install`、`uv sync`/`uv pip install`、`npm install`、`poetry install`、`docker build`、`make install`/`make setup` 等）。仅有「本仓库需要 Python」不算 I。
- **U（运行评测入口）**：README 给出运行 benchmark/评测/实验的命令入口（如 `python run_*.py`、`python -m ...`、`bash run*.sh`、`make ...`、`pytest ...`、`npm run ...`、Docker `run` 命令，且上下文为运行评测/实验，不是仅安装依赖或仅启动交互 demo）。只写「详见项目网站/文档」而无命令 → U=0。
- **R = I AND U**。文档自带的 install-only 仍 R=0；run-only 但无安装仍 R=0。
- 判定以 README 中可见命令为准，不要求一键可运行、不检查依赖冲突、不实际执行；指向外部文档时只看 README 是否本身给出必要命令。存疑先看 README 上下文，仍存疑 R=0 并留引文；不把「即将发布」「coming soon」算入口。

## 假设与判据

**H20**：12 个可达官方仓库中，**至少一半（≥6/12）** 的 README 同时给出安装说明与运行评测入口（R=1）。

- R ≥ 6/12 ⇒ **SUPPORTED**；R ≤ 5 ⇒ **REFUTED**；X ≥ 4 ⇒ INCONCLUSIVE（否则同时报 X=0 下界与 X=1 上界，主判据用点估计并注明）。

次要（只描述，不设 p 值）：I only / U only / neither；有依赖清单的仓库数（`requirements*.txt|pyproject.toml|setup.py|environment.yml|package.json|Cargo.toml|go.mod|Dockerfile`）；README 提到 API key 的仓库数；源码文件数（.py/.js/.ts）与测试文件是否存在。

## 预算与停止

- 12 次 README API + 12 次树 API（各允许 ≤3 次重试）；不 clone、不 pip install、不运行。样本/阈值不改，不新增仓库，不用 star 作为主结局。
- 统计用 `sop math:eval` 复核；结论写 `H20-ANALYSIS.md`、`h20/*`、`REPORT.md` §二十、`research-cybernetics-next/LAB.md` 第 20 行。

## 限制

- README 层不等于可运行：可能装不上、缺数据、缺 API key、依赖外部服务；本轮不测。README 可能过期/默认分支变更；这是 2026-12-24 的一次快照。
- 关键字规则是启发式；本报告对 12 份 README 全量人工核对并保留命令引文。若一条 README 在「Installation」里只给 install 命令而「Usage」为空，记 R=0。
- 12 个仓库是 H18 T2 的子样本（单综述选择性引用），不能外推；H19 的 4 个无 GitHub 链接工作不在本轮样本，不能推断它们的 README。
- 不检查许可证语义、数据许可与再利用条件；`API key` 字样只描述文档要求，不等于可复现性。
