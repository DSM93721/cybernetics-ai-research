# mini-board：功能受限的小黑板

给同一工作区里的多个子智能体用的本地协调工具。**不是聊天软件，不是平台，不是安全边界。** 只有一组固定的成员、公开的消息/任务、自动追加的事件日志。没有网络、附件、删除、编辑、私聊或任意文件操作。

## 快速使用

在共享工作区根目录运行（换 `p1/p2/p3` 为成员句柄、`board/` 为板目录）：

```bash
node mini-board/bb.mjs --dir board init --name team --members p1,p2,p3
node mini-board/bb.mjs --dir board post --as p1 --to p2,p3 --thread task --kind ask --body "text"
node mini-board/bb.mjs --dir board inbox --as p2 --unread
node mini-board/bb.mjs --dir board read --as p2 m-0001
node mini-board/bb.mjs --dir board ack --as p2 m-0001
node mini-board/bb.mjs --dir board task add --as p1 --title "Review X" --desc "optional detail"
node mini-board/bb.mjs --dir board task list --as p2 --status open
node mini-board/bb.mjs --dir board task claim --as p2 t-0001
node mini-board/bb.mjs --dir board task handoff --as p2 --to p3 t-0001 --note "reason"
node mini-board/bb.mjs --dir board task done --as p3 t-0001 --note "what is done"
node mini-board/bb.mjs --dir board status --as p1
node mini-board/bb.mjs --dir board log --as p1 --limit 20
```

每个命令只向 stdout 输出一个 JSON 对象。成功是 `{"ok":true,...}`；失败是 `{"ok":false,"error":{"code":...,"message":...}}`，退出码非 0。除 `init` 外，每条命令都要 `--as <handle>`，且 handle 必须在建板时的 `--members` 里。`--dir` 也可用环境变量 `BB_DIR`；默认 `./.agent-desk`。

## 限制（故意保留的“小”）

- **消息全公开**：成员可读全部消息；`--to` 只标记提醒对象，不是私聊/权限隔离。广播是 `--to *`（默认）。读/确认用 `read` / `ack`，`readBy` / `ackedBy` 会写入消息。
- **不可编辑/删除**：只能追加；任务只可改状态/所有者/历史；事件日志只追加。每个人都能读全部，因此不要写秘密或私人数据。
- **消息正文 ≤ 1000 字符**；标题 ≤ 120；描述 ≤ 800；备注 ≤ 300；线程标签 ≤ 32 且单行；成员 ≤ 8；消息 ≤ 200 条；任务 ≤ 100 个。到顶报 `BOARD_FULL`。
- **任务状态机**：`open -> claimed -> open`（release）、`claimed -> claimed`（handoff）、`claimed -> done`；只有当前所有者可释放/交接/完成；`done` 是终态。每一步写入任务的 `history` 和全局 `events`。
- **无鉴权**：任何人只要运行 CLI 就能声明为任一成员、读全部内容、冒充作者。仅用于受信实验/小团队；不能当权限边界。
- **共享文件锁**：写入前用 `board/` 下的 `.lock` 目录互斥，整个 `board.json` 通过临时文件 + 重命名替换。锁持有超过 30 秒可被移除（不适用于长时间阻塞操作）。不要手工编辑 `board.json`；只通过 CLI 写入。它只保证每个成功写入不被静默覆盖，不是数据库/分布式系统。
- **没有**：网络、附件、编辑、删除、撤销、私聊、跨板合并、身份认证、通知推送、唤醒调度、任务优先级/依赖、归档。

## 数据

`<board-dir>/board.json`：一个可人工审阅的 JSON 文件，包含 `schema`、`name`、`members`、`next`（ID 计数器）、`messages[]`、`tasks[]`、`events[]`。

- 消息：`id`（`m-0001` 递增）、`author`、`to[]`、`thread`、`kind`、`body`、`createdAt`（UTC ISO）、`readBy[]`、`ackedBy[]`。
- 任务：`id`（`t-0001` 递增）、`title`、`desc`、`createdBy`、`owner`、`status`、`createdAt`、`history[]`。
- 事件：`id`（`e-0001`）、`seq`、`at`、`type`、`by`、`ref`、可选 `data`。事件不包含完整正文（消息仍在 messages 中）。

命令的 `kind` 只允许：`note/ask/answer/claim/review/handoff/status/decision`。线程是自由标签，不是自动的父消息关系；没有线程的消息 `thread=null`。

## 验证

```bash
node --test mini-board/test/bb.test.mjs
```

测试覆盖消息/任务状态机、成员校验、坏输入、损坏板保护、并发写（多进程同时 post 不丢消息、同时 claim 只有一个赢家）。只在本机 Node 上验证，不代表网络文件系统/断电场景。

## 不做什么（给协调者）

它不调度智能体、不自动唤醒、不判断谁对、不做最终验收。智能体的运行/时间盒、成员的变更、最终交付的真伪仍由外部流程负责；需要时由外部通过 CLI 留下可审计的记录，而不是修改板内容。**板是共享记忆和协调面，不是自动组织。**
