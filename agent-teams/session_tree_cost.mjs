#!/usr/bin/env node
// Read-only: compute per-child and subtree committed token usage for a DSH session tree.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { decodeSessionFile } from '../research-code-efficiency/r3/runner/decode-session.mjs';

const args = process.argv.slice(2);
const arg = (name, fallback) => {
  const i = args.indexOf(name);
  return i >= 0 && args[i + 1] ? args[i + 1] : fallback;
};
const ROOT = arg('--root', path.join(process.env.USERPROFILE, '.dsh', 'sessions', '--C-Users-benin-Documents-deepseek-harness-default-workspace--'));
const PARENT = arg('--parent', null);
const OUT = arg('--out', null);
const SINCE = arg('--since', null);
const sinceMs = SINCE ? Date.parse(SINCE) : null;
const sessions = new Map();
for (const ent of fs.readdirSync(ROOT, { withFileTypes: true })) {
  if (!ent.isDirectory()) continue;
  const file = path.join(ROOT, ent.name, 'session.v4.jsonl.zstd');
  if (!fs.existsSync(file)) continue;
  try {
    const lines = decodeSessionFile(file).split(/\r?\n/).filter(Boolean).map((l) => JSON.parse(l));
    const h = lines.find((e) => e.type === 'session') ?? {};
    const desc = lines.find((e) => e.type === 'subagent/descriptor');
    const usage = { inputTokens: 0, outputTokens: 0, cacheReadTokens: 0, cacheWriteTokens: 0, totalTokens: 0 };
    const steps = new Set();
    const calls = new Set();
    let endReason = null;
    let finalAssistant = null;
    for (const e of lines) {
      if (e.type === 'assistant/message') {
        const u = e.data?.usage;
        if (u) for (const k of Object.keys(usage)) usage[k] += Number(u[k] ?? 0);
        if (typeof e.data?.turn === 'number' && typeof e.data?.step === 'number') steps.add(`${e.data.turn}:${e.data.step}`);
        finalAssistant = e;
      }
      if (e.type === 'step/start' && typeof e.data?.turn === 'number' && typeof e.data?.step === 'number') steps.add(`${e.data.turn}:${e.data.step}`);
      if (e.type === 'tool/call') calls.add(e.data?.callId);
      if (e.type === 'turn/end') endReason = e.data?.reason?.kind ?? 'unknown';
    }
    const id = h.id ?? ent.name;
    sessions.set(id, {
      id, parentSession: h.parentSession ?? null, origin: h.origin ?? 'root',
      label: desc?.data?.label ?? null, createdAt: h.createdAt ?? null,
      model: lines.find((e) => e.type === 'assistant/message')?.data?.message?.source?.model ?? null,
      steps: steps.size, toolCalls: calls.size, usage, endReason,
      finalText: finalAssistant ? JSON.stringify(finalAssistant.data?.message?.content ?? []).length : 0,
    });
  } catch (e) {
    sessions.set(ent.name, { id: ent.name, error: String(e.message).slice(0, 120) });
  }
}
const childrenOf = new Map();
for (const s of sessions.values()) {
  if (!s.parentSession) continue;
  if (!childrenOf.has(s.parentSession)) childrenOf.set(s.parentSession, []);
  childrenOf.get(s.parentSession).push(s.id);
}
function subtree(id) {
  const s = sessions.get(id);
  const own = s?.usage?.totalTokens ?? 0;
  return own + (childrenOf.get(id) ?? []).reduce((a, c) => a + subtree(c), 0);
}
const direct = (childrenOf.get(PARENT) ?? []).map((id) => sessions.get(id)).filter(Boolean)
  .filter((s) => sinceMs === null || (s.createdAt ?? 0) >= sinceMs)
  .map((s) => ({ ...s, subtreeTotalTokens: subtree(s.id) }));
const total = direct.reduce((a, s) => a + s.usage.totalTokens, 0);
const totalSubtree = direct.reduce((a, s) => a + s.subtreeTotalTokens, 0);
const out = { root: ROOT, parent: PARENT, since: SINCE, children: direct.sort((a, b) => (a.createdAt ?? 0) - (b.createdAt ?? 0)), directChildTotalTokens: total, directSubtreeTotalTokens: totalSubtree };
if (OUT) {
  fs.mkdirSync(path.dirname(OUT), { recursive: true });
  fs.writeFileSync(OUT, JSON.stringify(out, null, 2) + '\n');
}
console.log(JSON.stringify({ parent: PARENT, n: direct.length, directChildTotalTokens: total, directSubtreeTotalTokens: totalSubtree, children: direct.map((s) => ({ id: s.id, label: s.label, createdAt: s.createdAt, totalTokens: s.usage.totalTokens, inputTokens: s.usage.inputTokens, outputTokens: s.usage.outputTokens, cacheReadTokens: s.usage.cacheReadTokens, steps: s.steps, toolCalls: s.toolCalls, endReason: s.endReason })) }, null, 2));
