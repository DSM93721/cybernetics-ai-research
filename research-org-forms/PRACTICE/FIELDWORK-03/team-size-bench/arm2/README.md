# 任务：修复账本回放函数 replay

这是同一个独立任务：在一个小型 JavaScript 库中实现/修复 `src/ledger.mjs` 的 `replay(entries, options)`。完成后只需交付这个源文件（可在 `test/` 添加你写的测试；不要改 `README.md` 的规格，不要改隐藏检查）。

## API

```js
import { replay } from './src/ledger.mjs';
const result = replay(entries, options);
// result = { balances, applied, skipped }
```

`entries` 是账本条目数组；`options` 可省略，或为 `{ opening, allowOverdraft }`。

### 输入

- `entries` 必须是数组，否则抛 `TypeError`。
- `options.opening` 可省略；默认 `{}`。它把账户名映射到初始余额。每个值必须是 **非负安全整数**，否则抛 `TypeError`。`opening` 不能是数组。
- 每个有效条目的字段：
  - `id`：非空字符串；
  - `seq`：非负安全整数；
  - `account`：非空字符串；
  - `amount`：正安全整数；
  - `type`：`'credit'` 或 `'debit'`。
- 不满足以上的条目是 **invalid**，记入 `skipped`，`reason: 'invalid'`。它的 `id` 若为非空字符串就原样记入，否则记 `null`。无效条目不会占用同名 `id`，也不进入排序或余额计算。
- `options.allowOverdraft` 只有严格等于 `true` 才允许借记后余额为负；其他值（包括省略、`false`、`'true'`）均不允许。

### 处理规则

1. 先筛出所有有效条目；按 `seq` 升序处理；`seq` 相同的条目保持它们在输入数组中的先后顺序（稳定排序）。不要按输入数组顺序直接处理。
2. `id` 是幂等键：第一次遇到某有效 `id` 时把它记入“已见”；以后任何有效条目若带同一 `id`，都跳过，`reason: 'duplicate'`。即使第一次出现的条目因余额不足被跳过，它仍占用该 `id`。
3. 借记：若账户当前余额（`opening` 中没有的账户从 0 起）小于 `amount`，且 `allowOverdraft !== true`，跳过，`reason: 'insufficient'`；否则把余额减去 `amount` 并记入 `applied`。允许透支时，余额可为负。
4. 贷记：余额加上 `amount`，记入 `applied`。
5. 返回：
   - `applied`：实际生效条目的 `id` 数组，按生效顺序；
   - `skipped`：`{ id, reason }` 数组，`reason` 为 `'invalid' | 'duplicate' | 'insufficient'`；数组顺序不作保证；
   - `balances`：新对象；包含所有 `opening` 里的账户（包括未交易的账户）以及每个生效交易涉及的账户；被跳过条目的新账户不加入（透支生效除外）。
6. 纯函数：不得修改 `entries`、`entries` 中的条目或 `options.opening`。
7. 对相同输入重复调用，输出应相同。

## 当前状态

`src/ledger.mjs` 是一份能运行但不完整的初稿，部分公共测试会失败。请修到满足规格，并通过 `node --test`。评阅还会用未公开的、由本规格直接推出的边界用例检查你的 `replay`。不要依赖外网、第三方包、文件系统或时钟。

## 运行

在本目录下：

```bash
node --test
```
