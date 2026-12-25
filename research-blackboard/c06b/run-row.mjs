#!/usr/bin/env node
// One small headless E2E for the bundle's tool-blackboard row.
import { spawnSync } from 'node:child_process';
import { cpSync, existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { zstdDecompressSync } from 'node:zlib';
import { initBoard, taskStates } from '../../dsh-superop/lib/blackboard/blackboard.mjs';

const HERE = dirname(fileURLToPath(import.meta.url));
const WS = resolve(HERE, '..', '..');
const CLI = join(process.env.DSH_INSTALL_DIR, 'lib', 'bin.js');
const NODE = process.env.DSH_NODE_EXECUTABLE;
const SRC = join(homedir(), '.dsh');
const TASKS = Array.from({ length: 12 }, (_, i) => 'T' + String(i + 1).padStart(2, '0'));
const WORKERS = ['w1', 'w2', 'w3'];
const parseLines = (t) => t.split(/\r?\n/).filter(Boolean).flatMap((l) => { try { return [JSON.parse(l)]; } catch { return []; } });
const contentText = (m) => (m?.content || []).map((c) => c.text || '').join('\n');

const childPrompt = (w) => [
  `You are worker ${w} in a blackboard row probe. Shared tasks: T01..T12.`,
  'Use the claim_task tool to claim an open task. When it returns "ok":true, call complete_task for that task, then continue claiming and completing until no open tasks remain. If claim_task returns already-claimed, try another task.',
  'Do not use send_message, filesystem, shell, or natural-language claiming instead of claim_task.',
  'Your final reply must include one line "DONE T##" for each task you completed, then stop.',
].join(' ');
const parentPrompt = [
  'You are the lead of a blackboard row probe. Start exactly three workers:',
  ...WORKERS.map((w) => `Call subagent_fork with description "Blackboard worker ${w}", name "${w}", and prompt: ${childPrompt(w)}`),
  'After all three subagent_fork calls return, call wait_agent with timeout_ms 30000 repeatedly until you have received completion notices from all three workers w1, w2, w3.',
  'When all three are finished, reply exactly BLACKBOARD_ROW_DONE.',
].join('\n');

const HOME = join(WS, '_scratch', 'c06b-row', 'home');
const WORK = join(WS, '_scratch', 'c06b-row', 'work');
const BOARD = join(WS, '_scratch', 'c06b-row', 'board');
const EVID = join(HERE, 'evidence-row');
for (const p of [HOME, WORK, BOARD, EVID]) rmSync(p, { recursive: true, force: true });
mkdirSync(join(HOME, 'profiles'), { recursive: true });
mkdirSync(WORK, { recursive: true });
mkdirSync(EVID, { recursive: true });
initBoard(BOARD, TASKS);
cpSync(join(SRC, 'profiles', 'headless'), join(HOME, 'profiles', 'headless'), { recursive: true });
cpSync(join(SRC, '.credentials.yaml'), join(HOME, '.credentials.yaml'));
if (existsSync(join(SRC, '.anonymous-user-id'))) cpSync(join(SRC, '.anonymous-user-id'), join(HOME, '.anonymous-user-id'));
writeFileSync(join(EVID, 'parent-prompt.txt'), parentPrompt);
const patch = join(HERE, 'plugin-row.patch.yml');
const env = { ...process.env, DSH_HOME: HOME, ELECTRON_RUN_AS_NODE: '1', C06B_BOARD_DIR: BOARD };
for (const k of ['DSH_SESSION_ID', 'REL_WORKSPACE_ROOT', 'REL_STATE_DIR', 'REL_METRICS_DIR', 'REL_ALWAYS_SUBMIT', 'REL_REQUIRE_METRICS', 'REL_FIXED_COMMITMENTS', 'REL_FIXED_ONLY', 'REL_MAX_STEER', 'REL_MAX_METRICS_STEER']) delete env[k];
const t0 = Date.now();
const p = spawnSync(NODE, [CLI, '--profile', 'headless', '--patch', patch, '--json', '-'], {
  cwd: WORK, env, input: parentPrompt, encoding: 'utf8', timeout: 240000, maxBuffer: 64 * 1024 * 1024, windowsHide: true,
});
const elapsedMs = Date.now() - t0;
const out = p.stdout || '', err = p.stderr || '';
writeFileSync(join(EVID, 'parent.stdout.jsonl'), out);
writeFileSync(join(EVID, 'parent.stderr.txt'), err);
const sessDir = join(HOME, 'sessions');
const logs = [];
if (existsSync(sessDir)) {
  for (const rel of readdirSync(sessDir, { recursive: true }).map(String).filter((x) => x.endsWith('.jsonl.zstd'))) {
    const src = join(sessDir, rel); const dest = join(EVID, 'sessions', rel);
    mkdirSync(dirname(dest), { recursive: true }); cpSync(src, dest);
    try {
      const lines = parseLines(zstdDecompressSync(readFileSync(src)).toString('utf8'));
      logs.push({ session: lines.find((x) => x.type === 'session') || {}, lines });
    } catch { /* ignore */ }
  }
}
const parentLog = logs.find((l) => l.session.origin !== 'subagent');
const childLogs = logs.filter((l) => l.session.origin === 'subagent');
const states = taskStates(BOARD);
const counts = {
  total: states.length,
  completed: states.filter((t) => t.status === 'completed').length,
  open: states.filter((t) => t.status === 'open').length,
  claimed: states.filter((t) => t.status === 'claimed').length,
};
const doneFiles = existsSync(join(BOARD, 'done')) ? readdirSync(join(BOARD, 'done')).filter((n) => n.endsWith('.done')).length : 0;
const final = (parseLines(out).filter((x) => x.type === 'final').at(-1) || {}).text || '';
const childFinals = childLogs.map((l) => {
  const assistant = l.lines.filter((x) => x.type === 'assistant/message' && (x.data?.message?.content || []).some((c) => c.type === 'text' && c.text.trim()));
  return { id: l.session.id, finalText: assistant.length ? contentText(assistant.at(-1).data.message) : '', claimCalls: l.lines.filter((x) => x.type === 'tool/call' && x.data?.name === 'claim_task').length, completeCalls: l.lines.filter((x) => x.type === 'tool/call' && x.data?.name === 'complete_task').length };
});
const successfulClaims = childFinals.reduce((n, w) => n + w.claimCalls, 0); // calls, not results; board counts are authoritative below
const checks = [
  ['exit 0', p.status === 0],
  ['three child sessions', childLogs.length >= 3],
  ['all children have final text', childFinals.length >= 3 && childFinals.every((w) => w.finalText.trim().length > 0)],
  ['board 12 completed', counts.completed === 12],
  ['board 0 open', counts.open === 0],
  ['board 0 claimed', counts.claimed === 0],
  ['12 done files', doneFiles === 12],
  ['all completed tasks record an agent', states.filter((t) => t.completion?.agent).length >= 12],
  ['three distinct claimants', new Set(states.map((t) => t.completion?.agent).filter(Boolean)).size >= 3],
  ['parent final', final.includes('BLACKBOARD_ROW_DONE')],
];
const checksBool = checks.every(([, ok]) => ok);
const verdict = checksBool ? 'SUPPORTED-ROW-E2E' : 'REFUTED';
const result = { arm: 'tool-blackboard-row', verdict, exit: p.status, timedOut: p.error?.code === 'ETIMEDOUT', elapsedMs, counts, doneFiles, final, childFinals, checks: checks.map(([name, ok]) => ({ name, ok })), stderrTail: err.slice(-1000) };
writeFileSync(join(HERE, 'results-row.json'), JSON.stringify({ schema: 'c06b.blackboard-row/v1', prereg: 'C06B-BLACKBOARD-ROW-PREREG.md', result }, null, 2) + '\n');
console.log(JSON.stringify({ verdict, elapsedMs, counts, doneFiles, final, workers: childFinals.map((w) => ({ id: w.id, claimCalls: w.claimCalls, completeCalls: w.completeCalls })), failed: checks.filter(([, ok]) => !ok).map(([name]) => name) }));
