import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import zlib from 'node:zlib';

const rootId = process.env.DSH_SESSION_ID;
if (!rootId) throw new Error('DSH_SESSION_ID is required');
const prefix = process.argv[2] ?? 'P46 ';
const sessionsRoot = join(process.env.DSH_HOME, 'sessions', '--C-Users-benin-Documents-deepseek-harness-default-workspace--');
const rows = [];

for (const name of readdirSync(sessionsRoot)) {
  const p = join(sessionsRoot, name, 'session.v4.jsonl.zstd');
  let text;
  try { text = zlib.zstdDecompressSync(readFileSync(p)).toString('utf8'); } catch { continue; }
  let meta = null, label = null, model = null;
  let calls = 0, total = 0, billed = 0, output = 0, cache = 0, tools = 0, rounds = 0;
  let first = null, last = null;
  const texts = [];
  for (const line of text.split('\n')) {
    if (!line) continue;
    let o; try { o = JSON.parse(line); } catch { continue; }
    if (o.type === 'session') meta = o;
    else if (o.type === 'subagent/descriptor') label = o.data?.label ?? null;
    else if (o.type === 'model/selection') model = o.data?.model ?? model;
    if (typeof o.time === 'number') {
      if (first === null || o.time < first) first = o.time;
      if (last === null || o.time > last) last = o.time;
    }
    if (o.type === 'tool/call') tools++;
    if (o.type === 'assistant/message' && o.data?.usage) {
      const u = o.data.usage;
      calls++;
      total += u.totalTokens ?? 0;
      billed += (u.inputTokens ?? 0) + (u.cacheReadTokens ?? 0) + (u.cacheWriteTokens ?? 0);
      output += u.outputTokens ?? 0;
      cache += u.cacheReadTokens ?? 0;
      if (o.data?.message?.content) {
        rounds++;
        const t = o.data.message.content.filter((c) => c.type === 'text').map((c) => c.text).join('\n').trim();
        if (t) texts.push(t);
      }
    }
  }
  if (meta?.parentSession === rootId && label?.startsWith(prefix)) {
    rows.push({
      id: meta.id, label, createdAt: new Date(meta.createdAt).toISOString(),
      firstEvent: first === null ? null : new Date(first).toISOString(),
      lastEvent: last === null ? null : new Date(last).toISOString(),
      wallSec: first === null || last === null ? null : (last - first) / 1000,
      model, calls, rounds, tools, totalTokens: total, billedInputTokens: billed,
      outputTokens: output, cacheReadTokens: cache, finalText: texts.at(-1) ?? null, responses: texts
    });
  }
}
rows.sort((a, b) => a.label.localeCompare(b.label));
const sum = rows.reduce((a, r) => ({
  children: a.children + 1, calls: a.calls + r.calls, rounds: a.rounds + r.rounds,
  tools: a.tools + r.tools, totalTokens: a.totalTokens + r.totalTokens,
  billedInputTokens: a.billedInputTokens + r.billedInputTokens,
  outputTokens: a.outputTokens + r.outputTokens,
  cacheReadTokens: a.cacheReadTokens + r.cacheReadTokens
}), { children: 0, calls: 0, rounds: 0, tools: 0, totalTokens: 0, billedInputTokens: 0, outputTokens: 0, cacheReadTokens: 0 });
console.log(JSON.stringify({ rootId, prefix, rows, sum }, null, 2));
