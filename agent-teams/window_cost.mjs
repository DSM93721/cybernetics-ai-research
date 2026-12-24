#!/usr/bin/env node
// Read-only retrospective window cost for one root + all descendant sessions.
// Usage counts only committed assistant/message events whose event.time is in [start,end].
import fs from 'node:fs';
import path from 'node:path';
import { decodeSessionFile } from '../research-code-efficiency/r3/runner/decode-session.mjs';

const args = process.argv.slice(2);
const arg = (name) => { const i = args.indexOf(name); return i >= 0 ? args[i + 1] : null; };
const ROOT = process.env.R3_SESSION_ROOT || path.join(process.env.USERPROFILE, '.dsh', 'sessions', '--C-Users-benin-Documents-deepseek-harness-default-workspace--');
const ROOT_ID = arg('--root-id');
const START = Number(arg('--start-ms'));
const END = Number(arg('--end-ms'));
const OUT = arg('--out');
if (!ROOT_ID || !Number.isFinite(START) || !Number.isFinite(END)) {
  console.error('usage: node window_cost.mjs --root-id <session-id> --start-ms <ms> --end-ms <ms> [--out file]');
  process.exit(2);
}
const sessions = new Map();
for (const ent of fs.readdirSync(ROOT, { withFileTypes: true })) {
  if (!ent.isDirectory()) continue;
  const file = path.join(ROOT, ent.name, 'session.v4.jsonl.zstd');
  if (!fs.existsSync(file)) continue;
  try {
    const lines = decodeSessionFile(file).split(/\r?\n/).filter(Boolean).map((l) => JSON.parse(l));
    const h = lines.find((e) => e.type === 'session') ?? {};
    const id = h.id ?? ent.name;
    const usage = { inputTokens: 0, outputTokens: 0, cacheReadTokens: 0, cacheWriteTokens: 0, totalTokens: 0 };
    const before = { ...usage };
    let steps = 0;
    let included = 0;
    for (const e of lines) {
      if (e.type !== 'assistant/message') continue;
      const u = e.data?.usage;
      if (!u) continue;
      for (const k of Object.keys(usage)) {
        const v = Number(u[k] ?? 0);
        if (typeof e.time === 'number' && e.time < START) before[k] += v;
        if (typeof e.time === 'number' && e.time >= START && e.time <= END) {
          usage[k] += v;
        }
      }
      if (typeof e.time === 'number' && e.time >= START && e.time <= END) { included++; steps++; }
    }
    sessions.set(id, { id, parentSession: h.parentSession ?? null, origin: h.origin ?? 'root', label: lines.find((e) => e.type === 'subagent/descriptor')?.data?.label ?? null, createdAt: h.createdAt ?? null, usage, before, includedAssistantMessages: included, steps });
  } catch (e) {
    sessions.set(ent.name, { id: ent.name, error: String(e.message).slice(0, 120) });
  }
}
const root = sessions.get(ROOT_ID);
if (!root) throw new Error(`root session not found: ${ROOT_ID}`);
const descendants = [];
function walk(id, depth) {
  for (const s of sessions.values()) {
    if (s.parentSession !== id) continue;
    descendants.push({ ...s, depth });
    walk(s.id, depth + 1);
  }
}
walk(ROOT_ID, 1);
const sum = (items, pick) => items.reduce((a, x) => a + pick(x), 0);
const all = [root, ...descendants];
const total = sum(all, (s) => s.usage?.totalTokens ?? 0);
const out = {
  window: { startMs: START, startIso: new Date(START).toISOString(), endMs: END, endIso: new Date(END).toISOString() },
  rootId: ROOT_ID,
  root: root.usage,
  descendants: descendants.map((s) => ({ id: s.id, parentSession: s.parentSession, label: s.label, origin: s.origin, createdAt: s.createdAt, usage: s.usage, assistantMessages: s.includedAssistantMessages })),
  totals: {
    totalTokens: total,
    inputTokens: sum(all, (s) => s.usage?.inputTokens ?? 0),
    outputTokens: sum(all, (s) => s.usage?.outputTokens ?? 0),
    cacheReadTokens: sum(all, (s) => s.usage?.cacheReadTokens ?? 0),
    cacheWriteTokens: sum(all, (s) => s.usage?.cacheWriteTokens ?? 0),
    assistantMessages: sum(all, (s) => s.includedAssistantMessages ?? 0),
  },
  caveat: 'retrospective descriptive window; no pre-freeze. Root usage includes all assistant messages in the time window, including messages unrelated to a particular subagent if any.',
};
if (OUT) fs.writeFileSync(OUT, JSON.stringify(out, null, 2) + '\n');
console.log(JSON.stringify(out, null, 2));
