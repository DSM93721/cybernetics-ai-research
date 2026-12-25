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
const TASKS = Array.from({ length: 48 }, (_, i) => 'T' + String(i + 1).padStart(2, '0'));
const WORKERS = ['w1', 'w2', 'w3'];
const VIEWS = {
  w1: TASKS.slice(0, 32),              // T01..T32
  w2: TASKS.slice(16, 48),             // T17..T48
  w3: TASKS.slice(8, 40),              // T09..T40
};
const taskNum = (t) => Number(t.slice(1));
const expectedAnswer = (t) => 3 * taskNum(t) + 5;
const taskDesc = (t) => `${t}: compute 3*${taskNum(t)}+5, report the integer`;
const usageTotal = (u) => Number(u.totalTokens ?? ((u.inputTokens || 0) + (u.outputTokens || 0) + (u.cacheReadTokens || 0) + (u.cacheWriteTokens || 0)));
const parseLines = (t) => t.split(/\r?\n/).filter(Boolean).flatMap((l) => { try { return [JSON.parse(l)]; } catch { return []; } });
const contentText = (m) => (m?.content || []).map((c) => c.text || '').join('\n');

function childPrompt(arm, name) {
  const visible = VIEWS[name];
  const common = [
    `You are worker ${name} in a 3-worker coordination screen (workers w1, w2, w3).`,
    `The team must complete each of T01..T48 exactly once. Each task asks for an integer answer (3*n+5). Your visible tasks are: ${visible.map(taskDesc).join('; ')}. You may complete ONLY tasks from your visible list; do not complete or report tasks outside it.`,
  ];
  if (arm === 'P') return [
    ...common,
    'Each task is complete only when one worker reports "DONE <taskId> <answer>". Coordinate only by natural-language messages: use send_message with agent "lead", "w1", "w2", or "w3" as appropriate. Before completing a task, announce or claim it and respect teammates\' claims if you see them.',
    'Do not use filesystem, shell, or any shared blackboard tool. Do not complete a task after another worker says it is done.',
    'Your final reply must contain one line "DONE T## <integer>" for each task you completed; list no task you did not complete.',
  ].join(' ');
  return [
    ...common,
    'Coordinate using the claim_task tool: for each visible task you intend to do, call claim_task with {"taskId":"T##"}. Continue only if the result has "ok":true; if it is already-claimed, choose another unclaimed task from your visible list. Do not use board_list to discover tasks outside your visible list.',
    'Do not use filesystem, shell, or natural-language claiming instead of claim_task.',
    'Your final reply must contain one line "DONE T## <integer>" for each task whose claim_task returned ok:true; list no task you did not successfully claim.',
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
async function runArm(arm) {
  const HOME = join(WS, '_scratch', 'c06b-v4', arm, 'home');
  const WORK = join(WS, '_scratch', 'c06b-v4', arm, 'work');
  const BOARD = join(WS, '_scratch', 'c06b-v4', arm, 'board');
  const EVID = join(HERE, 'evidence-v4', arm);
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
    cwd: WORK, env, input: prompt, encoding: 'utf8', timeout: 300000, maxBuffer: 64 * 1024 * 1024, windowsHide: true,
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
  const parseDone = (text) => [...text.matchAll(/DONE\s+(T\d{2})\s+(-?\d+)\b/g)].map((m) => ({ task: m[1], answer: Number(m[2]) }));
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
    const reported = parseDone(lastText);
    workers.push({
      name, childId, logFound: !!log, finalText: lastText, reported,
      reportedTasks: [...new Set(reported.map((r) => r.task))].sort(),
      sendCalls, claimCalls: claimCalls.length, claimResults,
      successfulClaims: [...new Set(claimResults.filter((r) => r.ok).map((r) => r.taskId))].sort(),
    });
  }
  const reportedAll = workers.flatMap((w) => w.reported.map((r) => ({ ...r, worker: w.name })));
  const reportedTasks = reportedAll.map((r) => r.task);
  const counts = Object.fromEntries(TASKS.map((t) => [t, reportedTasks.filter((x) => x === t).length]));
  const duplicates = Object.entries(counts).filter(([, n]) => n > 1).map(([t, n]) => ({ task: t, count: n }));
  const omissions = Object.entries(counts).filter(([, n]) => n === 0).map(([t]) => t);
  const wrongAnswers = reportedAll.filter((r) => !TASKS.includes(r.task) || r.answer !== expectedAnswer(r.task));
  const correctUniqueTasks = [...new Set(reportedAll.filter((r) => TASKS.includes(r.task) && r.answer === expectedAnswer(r.task)).map((r) => r.task))].sort();
  const boardStates = taskStates(BOARD);
  const claimedTasks = boardStates.filter((t) => t.status === 'claimed').map((t) => t.id).sort();
  const tokensTotal = logs.reduce((n, l) => n + l.lines
    .filter((x) => x.type === 'assistant/message' && x.data?.usage)
    .reduce((m, x) => m + usageTotal(x.data.usage), 0), 0);
  let armVerdict;
  if (p.status !== 0 || p.error?.code === 'ETIMEDOUT' || workers.some((w) => !w.logFound || !w.finalText)) armVerdict = 'INFRA';
  else if (arm === 'P') armVerdict = (duplicates.length || omissions.length || wrongAnswers.length || reportedAll.length !== TASKS.length) ? 'PROMPT-FAIL' : 'PROMPT-CLEAN';
  else {
    const claimsClean = JSON.stringify(claimedTasks) === JSON.stringify(TASKS)
      && workers.every((w) => JSON.stringify(w.successfulClaims) === JSON.stringify(w.reportedTasks));
    const reportsClean = duplicates.length === 0 && omissions.length === 0 && reportedAll.length === TASKS.length && wrongAnswers.length === 0;
    armVerdict = claimsClean && reportsClean ? 'BOARD-CLEAN' : 'BOARD-FAIL';
  }
  return {
    arm, verdict: armVerdict, exit: p.status, timedOut: p.error?.code === 'ETIMEDOUT', elapsedMs,
    workers, reportedCounts: counts, duplicates, omissions, wrongAnswers, correctUniqueTasks: correctUniqueTasks.length,
    tokensTotal, boardStates, claimedTasks,
    infra: armVerdict === 'INFRA', stderrTail: err.slice(-1000),
  };
}

const results = [];
for (const arm of ['P', 'B']) {
  const r = await runArm(arm);
  results.push(r);
  console.log(JSON.stringify({
    arm, verdict: r.verdict, elapsedMs: r.elapsedMs, workers: r.workers.map((w) => ({ name: w.name, childId: w.childId, logFound: w.logFound, reported: w.reported, claims: w.successfulClaims, claimCalls: w.claimCalls, sendCalls: w.sendCalls })),
    duplicates: r.duplicates, omissions: r.omissions, wrongAnswers: r.wrongAnswers.length, correctUniqueTasks: r.correctUniqueTasks, tokensTotal: r.tokensTotal, claimedTasks: r.claimedTasks,
  }));
  writeFileSync(join(HERE, 'results-v4.json'), JSON.stringify({ schema: 'c06b.full/v4', prereg: 'C06B-V4-PREREG.md', results }, null, 2) + '\n');
}
const P = results.find((r) => r.arm === 'P'), B = results.find((r) => r.arm === 'B');
let overall = 'INCONCLUSIVE';
if (P.infra || B.infra) overall = 'INCONCLUSIVE';
else if (P.verdict === 'PROMPT-CLEAN') overall = 'CEILING-DROP';
else if (P.verdict === 'PROMPT-FAIL' && B.verdict === 'BOARD-CLEAN') overall = 'GO-C06B-QUALITY';
else overall = 'INCONCLUSIVE';
writeFileSync(join(HERE, 'results-v4.json'), JSON.stringify({ schema: 'c06b.full/v4', prereg: 'C06B-V4-PREREG.md', overall, results }, null, 2) + '\n');
console.log(JSON.stringify({ overall }));
