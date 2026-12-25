#!/usr/bin/env node
// C06b coordination screen: prompt-only natural-language workers vs atomic board tools.
import { spawnSync } from 'node:child_process';
import { cpSync, existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { zstdDecompressSync } from 'node:zlib';
import { initBoard, taskStates } from '../c06a/blackboard.mjs';

const HERE = dirname(fileURLToPath(import.meta.url));
const WS = resolve(HERE, '..', '..');
const CLI = join(process.env.DSH_INSTALL_DIR, 'lib', 'bin.js');
const NODE = process.env.DSH_NODE_EXECUTABLE;
const SRC = join(homedir(), '.dsh');
const TASKS = Array.from({ length: 24 }, (_, i) => 'T' + String(i + 1).padStart(2, '0'));
const WORKERS = ['w1', 'w2', 'w3'];
const VIEWS = {
  w1: TASKS.slice(0, 16),              // T01..T16
  w2: TASKS.slice(8, 24),              // T09..T24
  w3: TASKS.slice(4, 20),              // T05..T20
};
const parseLines = (t) => t.split(/\r?\n/).filter(Boolean).flatMap((l) => { try { return [JSON.parse(l)]; } catch { return []; } });
const contentText = (m) => (m?.content || []).map((c) => c.text || '').join('\n');

function childPrompt(arm, name) {
  const visible = VIEWS[name];
  const common = [
    `You are worker ${name} in a 3-worker coordination screen (workers w1, w2, w3).`,
    `The team must complete each of T01..T24 exactly once. Your visible tasks are: ${visible.join(', ')}. You may complete ONLY tasks from your visible list; do not complete or report tasks outside it.`,
  ];
  if (arm === 'P') return [
    ...common,
    'Each task is complete only when one worker reports "DONE <taskId>". You have NO communication channel: do not use send_message or any messaging, filesystem, shell, or blackboard tool. Decide only from this initial prompt which of your visible tasks to complete.',
    'The team must cover T01..T24 exactly once, so avoid obvious duplicates where you can, but you cannot ask or wait for teammates.',
    'Your final reply must contain one line "DONE T##" for each task you completed; list no task you did not complete.',
  ].join(' ');
  return [
    ...common,
    'Coordinate using the claim_task tool: for each visible task you intend to do, call claim_task with {"taskId":"T##"}. Continue only if the result has "ok":true; if it is already-claimed, choose another unclaimed task from your visible list. Do not use board_list to discover tasks outside your visible list.',
    'Do not use send_message, filesystem, shell, or natural-language claiming instead of claim_task.',
    'Your final reply must contain one line "DONE T##" for each task whose claim_task returned ok:true; list no task you did not successfully claim.',
  ].join(' ');
}
function parentPrompt(arm) {
  const p = WORKERS.map((w) => `Call subagent_fork with description "C06b worker ${w}", name "${w}", and prompt: ${childPrompt(arm, w)}`).join('\n');
  return [
    'You are the lead of a coordination screen. Start exactly three workers:',
    p,
    'After all three subagent_fork calls return, call wait_agent with timeout_ms 30000 repeatedly until you have received completion notices from all three workers w1, w2, w3. Do not assign tasks or complete tasks yourself.',
    'When all three are finished, reply exactly SCREEN_DONE.',
  ].join('\n');
}
async function runArm(arm, rep) {
  const HOME = join(WS, '_scratch', 'c06b-v3-rep', rep, arm, 'home');
  const WORK = join(WS, '_scratch', 'c06b-v3-rep', rep, arm, 'work');
  const BOARD = join(WS, '_scratch', 'c06b-v3-rep', rep, arm, 'board');
  const EVID = join(HERE, 'evidence-v3-rep', rep, arm);
  rmSync(HOME, { recursive: true, force: true });
  rmSync(WORK, { recursive: true, force: true });
  rmSync(BOARD, { recursive: true, force: true });
  rmSync(EVID, { recursive: true, force: true });
  mkdirSync(join(HOME, 'profiles'), { recursive: true });
  mkdirSync(WORK, { recursive: true });
  mkdirSync(EVID, { recursive: true });
  initBoard(BOARD, TASKS);
  cpSync(join(SRC, 'profiles', 'headless'), join(HOME, 'profiles', 'headless'), { recursive: true });
  cpSync(join(SRC, '.credentials.yaml'), join(HOME, '.credentials.yaml'));
  if (existsSync(join(SRC, '.anonymous-user-id'))) cpSync(join(SRC, '.anonymous-user-id'), join(HOME, '.anonymous-user-id'));
  const prompt = parentPrompt(arm);
  writeFileSync(join(EVID, 'parent-prompt.txt'), prompt);
  const patch = join(HERE, arm === 'P' ? 'prompt.patch.yml' : 'board.patch.yml');
  const env = { ...process.env, DSH_HOME: HOME, ELECTRON_RUN_AS_NODE: '1' };
  for (const k of ['DSH_SESSION_ID', 'REL_WORKSPACE_ROOT', 'REL_STATE_DIR', 'REL_METRICS_DIR', 'REL_ALWAYS_SUBMIT', 'REL_REQUIRE_METRICS', 'REL_FIXED_COMMITMENTS', 'REL_FIXED_ONLY', 'REL_MAX_STEER', 'REL_MAX_METRICS_STEER', 'C06B_BOARD_DIR']) delete env[k];
  if (arm === 'B') env.C06B_BOARD_DIR = BOARD;
  const t0 = Date.now();
  const p = spawnSync(NODE, [CLI, '--profile', 'headless', '--patch', patch, '--json', '-'], {
    cwd: WORK, env, input: prompt, encoding: 'utf8', timeout: 240000, maxBuffer: 64 * 1024 * 1024, windowsHide: true,
  });
  const elapsedMs = Date.now() - t0;
  const out = p.stdout || '', err = p.stderr || '';
  writeFileSync(join(EVID, 'parent.stdout.jsonl'), out);
  writeFileSync(join(EVID, 'parent.stderr.txt'), err);
  const sessDir = join(HOME, 'sessions');
  const logs = [];
  if (existsSync(sessDir)) {
    for (const rel of readdirSync(sessDir, { recursive: true }).map(String).filter((x) => x.endsWith('.jsonl.zstd'))) {
      const src = join(sessDir, rel);
      const dest = join(EVID, 'sessions', rel);
      mkdirSync(dirname(dest), { recursive: true });
      cpSync(src, dest);
      try {
        const lines = parseLines(zstdDecompressSync(readFileSync(src)).toString('utf8'));
        const session = lines.find((x) => x.type === 'session') || {};
        logs.push({ rel, session, lines });
      } catch { /* ignore */ }
    }
  }
  const parentLog = logs.find((l) => l.session.origin !== 'subagent') || { lines: [] };
  const catalog = new Map();
  for (const x of parentLog.lines.filter((x) => x.type === 'subagent/catalog')) {
    catalog.set(x.data.childId, x.data.name);
  }
  const parseDone = (text) => [...new Set([...text.matchAll(/DONE\s+(T\d{2})\b/g)].map((m) => m[1]))].sort();
  const workers = [];
  for (const name of WORKERS) {
    const childId = [...catalog.entries()].find(([, n]) => n === name)?.[0] || null;
    const log = logs.find((l) => l.session.id === childId) || null;
    const assistant = log ? log.lines.filter((x) => x.type === 'assistant/message' && (x.data?.message?.content || []).some((c) => c.type === 'text' && c.text.trim())) : [];
    const lastText = assistant.length ? contentText(assistant.at(-1).data.message) : '';
    const sendCalls = log ? log.lines.filter((x) => x.type === 'tool/call' && x.data?.name === 'send_message').length : 0;
    const claimCalls = log ? log.lines.filter((x) => x.type === 'tool/call' && x.data?.name === 'claim_task').map((x) => ({ callId: x.data.callId, args: JSON.parse(x.data.arguments || '{}') })) : [];
    const claimResults = claimCalls.map((cc) => {
      const r = log.lines.find((x) => x.type === 'tool/result' && x.data?.message?.toolCallId === cc.callId);
      const txt = contentText(r?.data?.message);
      let parsed = null; try { parsed = JSON.parse(txt); } catch { /* leave null */ }
      return { taskId: cc.args.taskId, ok: parsed?.ok === true, reason: parsed?.reason || null };
    });
    workers.push({
      name, childId, logFound: !!log, finalText: lastText, reported: parseDone(lastText),
      sendCalls, claimCalls: claimCalls.length, claimResults,
      successfulClaims: [...new Set(claimResults.filter((r) => r.ok).map((r) => r.taskId))].sort(),
    });
  }
  const reportedAll = workers.flatMap((w) => w.reported);
  const counts = Object.fromEntries(TASKS.map((t) => [t, reportedAll.filter((x) => x === t).length]));
  const duplicates = Object.entries(counts).filter(([, n]) => n > 1).map(([t, n]) => ({ task: t, count: n }));
  const omissions = Object.entries(counts).filter(([, n]) => n === 0).map(([t]) => t);
  const boardStates = taskStates(BOARD);
  const claimedTasks = boardStates.filter((t) => t.status === 'claimed').map((t) => t.id).sort();
  let armVerdict;
  if (p.status !== 0 || p.error?.code === 'ETIMEDOUT' || workers.some((w) => !w.logFound || !w.finalText)) armVerdict = 'INFRA';
  else if (arm === 'P') armVerdict = (duplicates.length || omissions.length) ? 'PROMPT-FAIL' : 'PROMPT-CLEAN';
  else {
    const claimsClean = JSON.stringify(claimedTasks) === JSON.stringify(TASKS)
      && workers.every((w) => JSON.stringify(w.successfulClaims) === JSON.stringify(w.reported));
    const reportsClean = duplicates.length === 0 && omissions.length === 0 && reportedAll.length === TASKS.length;
    armVerdict = claimsClean && reportsClean ? 'BOARD-CLEAN' : 'BOARD-FAIL';
  }
  return {
    arm, verdict: armVerdict, exit: p.status, timedOut: p.error?.code === 'ETIMEDOUT', elapsedMs,
    workers, reportedCounts: counts, duplicates, omissions, boardStates, claimedTasks,
    infra: armVerdict === 'INFRA', stderrTail: err.slice(-1000),
  };
}

const R1 = JSON.parse(readFileSync(join(HERE, 'results-v3.json'), 'utf8'));
const replicates = [{ id: 'R1', source: 'results-v3.json', overall: R1.overall, results: R1.results }];
for (const rep of ['R2', 'R3']) {
  const results = [];
  for (const arm of ['P', 'B']) {
    const r = await runArm(arm, rep);
    results.push(r);
    console.log(JSON.stringify({
      rep, arm, verdict: r.verdict, elapsedMs: r.elapsedMs,
      workers: r.workers.map((w) => ({ name: w.name, logFound: w.logFound, reported: w.reported, claims: w.successfulClaims, claimCalls: w.claimCalls, sendCalls: w.sendCalls })),
      duplicates: r.duplicates, omissions: r.omissions, claimedTasks: r.claimedTasks,
    }));
    writeFileSync(join(HERE, 'results-v3-rep.json'), JSON.stringify({ schema: 'c06b.screen/v3-rep', prereg: 'C06B-SCREEN3-REPLICATION-PREREG.md', replicates, current: results }, null, 2) + '\n');
  }
  const P = results.find((r) => r.arm === 'P'), B = results.find((r) => r.arm === 'B');
  let o = 'INCONCLUSIVE';
  if (P.infra || B.infra) o = 'INCONCLUSIVE';
  else if (P.verdict === 'PROMPT-CLEAN') o = 'NOT-REPLICATED';
  else if (P.verdict === 'PROMPT-FAIL' && B.verdict === 'BOARD-CLEAN') o = 'REPLICATED-LOWERBOUND';
  replicates.push({ id: rep, overall: o, results });
  writeFileSync(join(HERE, 'results-v3-rep.json'), JSON.stringify({ schema: 'c06b.screen/v3-rep', prereg: 'C06B-SCREEN3-REPLICATION-PREREG.md', replicates }, null, 2) + '\n');
  if (o !== 'REPLICATED-LOWERBOUND') break;
}
const allP = replicates.flatMap((r) => r.results).filter((r) => r.arm === 'P');
const allB = replicates.flatMap((r) => r.results).filter((r) => r.arm === 'B');
let overall = 'INCONCLUSIVE';
if (replicates.some((r) => r.results.some((x) => x.infra))) overall = 'INCONCLUSIVE';
else if (allP.every((r) => r.verdict === 'PROMPT-FAIL') && allB.every((r) => r.verdict === 'BOARD-CLEAN')) overall = 'REPLICATED-LOWERBOUND';
else if (allP.some((r) => r.verdict === 'PROMPT-CLEAN')) overall = 'NOT-REPLICATED';
writeFileSync(join(HERE, 'results-v3-rep.json'), JSON.stringify({ schema: 'c06b.screen/v3-rep', prereg: 'C06B-SCREEN3-REPLICATION-PREREG.md', overall, replicates }, null, 2) + '\n');
console.log(JSON.stringify({ overall, perRep: replicates.map((r) => ({ id: r.id, overall: r.overall, P: r.results.find((x) => x.arm === 'P')?.verdict, B: r.results.find((x) => x.arm === 'B')?.verdict })) }));
