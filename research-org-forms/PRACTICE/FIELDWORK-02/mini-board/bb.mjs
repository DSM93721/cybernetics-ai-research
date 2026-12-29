#!/usr/bin/env node
// Mini blackboard: deliberately small, local, public-to-members task/message board.
// No network, no arbitrary file access, no edit/delete, no auth. See README.md.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const SCHEMA = 1;
const LIMITS = { members: 8, messages: 200, tasks: 100, body: 1000, title: 120, desc: 800, note: 300, thread: 32, textField: 80 };
const KINDS = new Set(['note', 'ask', 'answer', 'claim', 'review', 'handoff', 'status', 'decision']);
const HANDLE_RE = /^[a-z][a-z0-9_-]{0,15}$/;
const BOOL_FLAGS = new Set(['unread', 'to-me', 'json']);
const VALUE_FLAGS = new Set(['dir', 'name', 'members', 'as', 'to', 'thread', 'kind', 'body', 'title', 'desc', 'status', 'note', 'limit', 'from']);
const README = new URL('./README.md', import.meta.url);

class BoardError extends Error {
  constructor(code, message) { super(message); this.code = code; }
}
const bad = (message) => { throw new BoardError('INVALID_ARGUMENT', message); };
const usage = (message) => { throw new BoardError('USAGE', message); };
const now = () => new Date().toISOString();
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function parseArgv(argv) {
  const pos = [];
  const flags = {};
  for (let i = 0; i < argv.length; i++) {
    const raw = argv[i];
    if (raw === '--') { pos.push(...argv.slice(i + 1)); break; }
    if (!raw.startsWith('--')) { pos.push(raw); continue; }
    const eq = raw.indexOf('=');
    const key = eq >= 0 ? raw.slice(2, eq) : raw.slice(2);
    let val = eq >= 0 ? raw.slice(eq + 1) : undefined;
    if (BOOL_FLAGS.has(key)) {
      if (val !== undefined) usage(`--${key} does not take a value`);
      flags[key] = true;
    } else if (VALUE_FLAGS.has(key)) {
      if (val === undefined) {
        i++;
        if (i >= argv.length) usage(`--${key} needs a value`);
        val = argv[i];
      }
      flags[key] = val;
    } else usage(`unknown option --${key}`);
  }
  return { pos, flags };
}

function text(value, field, max) {
  if (typeof value !== 'string') bad(`${field} is required`);
  if (!value.trim()) bad(`${field} must not be empty`);
  if (value.length > max) bad(`${field} exceeds ${max} characters`);
  if (value.includes('\0')) bad(`${field} contains NUL`);
  return value;
}
function checkHandle(handle, members, label = 'handle') {
  if (typeof handle !== 'string' || !HANDLE_RE.test(handle)) bad(`${label} must match ^[a-z][a-z0-9_-]{0,15}$`);
  if (members && !members.includes(handle)) throw new BoardError('NOT_MEMBER', `${label} is not a member of this board`);
  return handle;
}
function parseMembers(raw) {
  if (!raw) bad('--members is required');
  const list = [...new Set(String(raw).split(',').map((s) => s.trim()).filter(Boolean))];
  if (list.length < 1 || list.length > LIMITS.members) bad(`members must be 1..${LIMITS.members}`);
  for (const m of list) checkHandle(m, null, 'member');
  return list;
}
function actor(flags, board) {
  if (!flags.as) bad('--as <handle> is required');
  return checkHandle(flags.as, board.members, '--as');
}
function parseTo(raw, members) {
  if (raw === undefined || raw === '' || raw === '*') return ['*'];
  const list = [...new Set(String(raw).split(',').map((s) => s.trim()).filter(Boolean))];
  if (!list.length) bad('--to must be * or a comma list of members');
  if (list.includes('*') && list.length > 1) bad('--to cannot mix * with named members');
  for (const m of list) checkHandle(m, members, 'recipient');
  return list;
}
function threadName(raw) {
  if (raw === undefined || raw === '') return null;
  const value = String(raw);
  if (value.length > LIMITS.thread || /[\r\n\t\0]/.test(value)) bad(`--thread must be one line, max ${LIMITS.thread} characters`);
  return value;
}
function limitValue(raw, dflt) {
  if (raw === undefined) return dflt;
  const n = Number(raw);
  if (!Number.isInteger(n) || n < 1 || n > 100) bad('--limit must be an integer 1..100');
  return n;
}
function lockPath(dir) { return path.join(dir, '.lock'); }

async function withLock(dir, fn) {
  const lock = lockPath(dir);
  const started = Date.now();
  for (;;) {
    try { fs.mkdirSync(lock); break; } catch (e) {
      if (e.code !== 'EEXIST') throw new BoardError('IO_ERROR', `cannot create board lock: ${e.message}`);
      try {
        const st = fs.statSync(lock);
        if (Date.now() - st.mtimeMs > 30000) {
          try { fs.rmdirSync(lock); continue; } catch { /* another waiter reclaimed it */ }
        }
      } catch { /* lock disappeared */ }
      if (Date.now() - started > 15000) throw new BoardError('LOCK_TIMEOUT', 'board lock is busy');
      await sleep(15 + Math.floor(Math.random() * 25));
    }
  }
  try { return fn(); } finally { try { fs.rmdirSync(lock); } catch { /* best effort */ } }
}

function boardFile(dir) { return path.join(dir, 'board.json'); }
function loadBoard(dir) {
  let raw;
  try { raw = fs.readFileSync(boardFile(dir), 'utf8'); } catch (e) {
    if (e.code === 'ENOENT') throw new BoardError('NOT_INITIALIZED', 'board.json is missing; run init first');
    throw new BoardError('IO_ERROR', `cannot read board.json: ${e.message}`);
  }
  let b;
  try { b = JSON.parse(raw); } catch { throw new BoardError('BOARD_CORRUPT', 'board.json is not valid JSON'); }
  if (!b || b.schema !== SCHEMA || !Array.isArray(b.members) || !Array.isArray(b.messages) || !Array.isArray(b.tasks) || !Array.isArray(b.events) || !b.next) {
    throw new BoardError('BOARD_CORRUPT', 'board.json has an unknown structure');
  }
  return b;
}
function saveBoard(dir, board) {
  const tmp = path.join(dir, `board.json.tmp.${process.pid}.${Date.now()}`);
  try {
    fs.writeFileSync(tmp, JSON.stringify(board, null, 2) + '\n', 'utf8');
    fs.renameSync(tmp, boardFile(dir));
  } catch (e) {
    try { fs.unlinkSync(tmp); } catch { /* ignore */ }
    throw new BoardError('IO_ERROR', `cannot save board: ${e.message}`);
  }
}
function event(board, type, by, ref, data) {
  const id = `e-${String(board.next.event++).padStart(4, '0')}`;
  board.events.push({ id, seq: board.next.event - 1, at: now(), type, by, ref, ...(data ? { data } : {}) });
}
function mutate(dir, fn) {
  return withLock(dir, () => {
    const board = loadBoard(dir);
    const result = fn(board);
    saveBoard(dir, board);
    return result;
  });
}
function cmdInit(pos, flags) {
  if (pos.length !== 1) usage('init takes no positional arguments');
  if (!flags.dir) bad('--dir <board-directory> is required');
  const members = parseMembers(flags.members);
  const name = flags.name === undefined ? 'mini-board' : text(flags.name, '--name', 80);
  const dir = path.resolve(flags.dir);
  fs.mkdirSync(dir, { recursive: true });
  return withLock(dir, () => {
    if (fs.existsSync(boardFile(dir))) throw new BoardError('ALREADY_INITIALIZED', 'board.json already exists');
    const board = { schema: SCHEMA, name, members, next: { message: 1, task: 1, event: 1 }, messages: [], tasks: [], events: [] };
    event(board, 'board.created', members[0], null, { members });
    saveBoard(dir, board);
    return { board: dir, name, members };
  });
}
function cmdPost(pos, flags, dir) {
  if (pos.length !== 1) usage('post takes no positional arguments');
  return mutate(dir, (b) => {
    const by = actor(flags, b);
    if (b.messages.length >= LIMITS.messages) throw new BoardError('BOARD_FULL', 'message limit reached');
    const to = parseTo(flags.to, b.members);
    const kind = flags.kind === undefined ? 'note' : flags.kind;
    if (!KINDS.has(kind)) bad(`--kind must be one of ${[...KINDS].join('|')}`);
    const thread = threadName(flags.thread);
    const body = text(flags.body, '--body', LIMITS.body);
    const id = `m-${String(b.next.message++).padStart(4, '0')}`;
    const message = { id, author: by, to, thread, kind, body, createdAt: now(), readBy: [], ackedBy: [] };
    b.messages.push(message);
    event(b, 'message.posted', by, id, { to, kind, thread });
    return message;
  });
}
function cmdInbox(pos, flags, dir) {
  if (pos.length !== 1) usage('inbox takes no positional arguments');
  const limit = limitValue(flags.limit, 50);
  const board = loadBoard(dir);
  const as = actor(flags, board);
  let list = board.messages.slice();
  if (flags.unread) list = list.filter((m) => !m.readBy.includes(as));
  if (flags['to-me']) list = list.filter((m) => m.to.includes('*') || m.to.includes(as));
  if (flags.from !== undefined) { checkHandle(flags.from, board.members, '--from'); list = list.filter((m) => m.author === flags.from); }
  if (flags.thread !== undefined) list = list.filter((m) => m.thread === threadName(flags.thread));
  if (flags.kind !== undefined) list = list.filter((m) => m.kind === flags.kind);
  return { as, matching: list.length, messages: list.slice(-limit) };
}
function findMessage(b, id) {
  const m = b.messages.find((x) => x.id === id);
  if (!m) throw new BoardError('NOT_FOUND', `message not found: ${id}`);
  return m;
}
function cmdRead(pos, flags, dir, ack) {
  const label = ack ? 'ack' : 'read';
  if (pos.length !== 2) usage(`${label} requires a message id`);
  return mutate(dir, (b) => {
    const by = actor(flags, b);
    const m = findMessage(b, pos[1]);
    let changed = false;
    if (!m.readBy.includes(by)) { m.readBy.push(by); changed = true; }
    if (ack) {
      if (!m.ackedBy.includes(by)) { m.ackedBy.push(by); changed = true; event(b, 'message.acked', by, m.id); }
      else if (changed) event(b, 'message.read', by, m.id);
    } else if (changed) event(b, 'message.read', by, m.id);
    return { ...m, changed };
  });
}
function taskAge(b, id, action, by, note) {
  return { at: now(), action, by, ...(note ? { note } : {}) };
}
function parseStatus(raw) {
  if (raw === undefined) return null;
  if (!['open', 'claimed', 'done'].includes(raw)) bad('--status must be open|claimed|done');
  return raw;
}
function taskIdPos(pos, label) {
  if (pos.length !== 3) usage(`${label} requires a task id`);
  if (!/^t-\d{4,}$/.test(pos[2])) bad(`invalid task id: ${pos[2]}`);
  return pos[2];
}
function cmdTask(pos, flags, dir) {
  const action = pos[1];
  if (action === 'add') {
    if (pos.length !== 2) usage('task add takes no positional arguments');
    return mutate(dir, (b) => {
      const by = actor(flags, b);
      if (b.tasks.length >= LIMITS.tasks) throw new BoardError('BOARD_FULL', 'task limit reached');
      const title = text(flags.title, '--title', LIMITS.title);
      const desc = flags.desc === undefined ? '' : text(flags.desc, '--desc', LIMITS.desc);
      const id = `t-${String(b.next.task++).padStart(4, '0')}`;
      const task = { id, title, desc, createdBy: by, owner: null, status: 'open', createdAt: now(), history: [taskAge(b, id, 'created', by)] };
      b.tasks.push(task);
      event(b, 'task.created', by, id, { title });
      return task;
    });
  }
  if (action === 'list') {
    if (pos.length !== 2) usage('task list takes no positional arguments');
    const board = loadBoard(dir);
    actor(flags, board);
    const status = parseStatus(flags.status);
    let list = board.tasks.slice();
    if (status) list = list.filter((t) => t.status === status);
    return { tasks: list };
  }
  if (!['claim', 'release', 'handoff', 'done'].includes(action)) usage(`unknown task action: ${action}`);
  const id = taskIdPos(pos, `task ${action}`);
  return mutate(dir, (b) => {
    const by = actor(flags, b);
    const t = b.tasks.find((x) => x.id === id);
    if (!t) throw new BoardError('NOT_FOUND', `task not found: ${id}`);
    if (action === 'claim') {
      if (t.status === 'open') { t.status = 'claimed'; t.owner = by; t.history.push(taskAge(b, id, 'claimed', by)); event(b, 'task.claimed', by, id); return t; }
      if (t.status === 'claimed' && t.owner === by) return { ...t, changed: false };
      if (t.status === 'claimed') throw new BoardError('CLAIM_CONFLICT', `task is already claimed by ${t.owner}`);
      throw new BoardError('INVALID_STATE', `task is ${t.status}`);
    }
    if (t.status !== 'claimed') throw new BoardError('INVALID_STATE', `task is ${t.status}, not claimed`);
    if (action === 'release') {
      if (t.owner !== by) throw new BoardError('FORBIDDEN', 'only the current owner may release');
      t.history.push(taskAge(b, id, 'released', by, flags.note ? text(flags.note, '--note', LIMITS.note) : null));
      t.status = 'open'; t.owner = null; event(b, 'task.released', by, id); return t;
    }
    if (t.owner !== by) throw new BoardError('FORBIDDEN', `only the current owner (${t.owner}) may ${action}`);
    if (action === 'handoff') {
      if (!flags.to) bad('--to <member> is required for handoff');
      const to = checkHandle(flags.to, b.members, '--to');
      if (to === by) bad('cannot hand off to self');
      t.history.push(taskAge(b, id, 'handed_off', by, flags.note ? text(flags.note, '--note', LIMITS.note) : null));
      t.history[t.history.length - 1].to = to;
      t.owner = to; event(b, 'task.handed_off', by, id, { to }); return t;
    }
    t.history.push(taskAge(b, id, 'completed', by, flags.note ? text(flags.note, '--note', LIMITS.note) : null));
    t.status = 'done'; event(b, 'task.completed', by, id); return t;
  });
}
function cmdStatus(pos, flags, dir) {
  if (pos.length !== 1) usage('status takes no positional arguments');
  const b = loadBoard(dir);
  const as = actor(flags, b);
  const counts = { messages: b.messages.length, tasks: b.tasks.length, open: 0, claimed: 0, done: 0, events: b.events.length };
  for (const t of b.tasks) counts[t.status]++;
  return { name: b.name, schema: b.schema, members: b.members, counts, unreadForCaller: b.messages.filter((m) => !m.readBy.includes(as)).length, you: as };
}
function cmdLog(pos, flags, dir) {
  if (pos.length !== 1) usage('log takes no positional arguments');
  const b = loadBoard(dir);
  actor(flags, b);
  const limit = limitValue(flags.limit, 30);
  return { events: b.events.slice(-limit) };
}
function help() {
  return {
    usage: 'node bb.mjs --dir <board-dir> <command> ...',
    commands: ['init --members a,b,c [--name N]', 'post --as A [--to B,C|*] [--thread T] [--kind KIND] --body TEXT', 'inbox --as A [--unread] [--to-me] [--from B] [--thread T] [--kind K] [--limit N]', 'read --as A <m-id>', 'ack --as A <m-id>', 'task add --as A --title T [--desc D]', 'task list --as A [--status open|claimed|done]', 'task claim --as A <t-id>', 'task release --as A <t-id> [--note N]', 'task handoff --as A --to B <t-id> [--note N]', 'task done --as A <t-id> [--note N]', 'status --as A', 'log --as A [--limit N]'],
    kinds: [...KINDS], limits: LIMITS,
  };
}
async function main() {
  let parsed;
  try { parsed = parseArgv(process.argv.slice(2)); } catch (e) { return fail(e); }
  const { pos, flags } = parsed;
  if (!pos.length) usage('no command');
  const cmd = pos[0];
  if (cmd === 'help') return { ok: true, ...help() };
  const dir = path.resolve(flags.dir || process.env.BB_DIR || '.agent-desk');
  if (cmd === 'init') return { ok: true, ...(await cmdInit(pos, flags)) };
  if (cmd === 'post') return { ok: true, message: await cmdPost(pos, flags, dir) };
  if (cmd === 'inbox') return { ok: true, ...cmdInbox(pos, flags, dir) };
  if (cmd === 'read') return { ok: true, message: await cmdRead(pos, flags, dir, false) };
  if (cmd === 'ack') return { ok: true, message: await cmdRead(pos, flags, dir, true) };
  if (cmd === 'task') {
    const r = await cmdTask(pos, flags, dir);
    return r && Array.isArray(r.tasks) ? { ok: true, ...r } : { ok: true, task: r };
  }
  if (cmd === 'status') return { ok: true, ...cmdStatus(pos, flags, dir) };
  if (cmd === 'log') return { ok: true, ...cmdLog(pos, flags, dir) };
  usage(`unknown command: ${cmd}`);
}
function fail(e) {
  const code = e instanceof BoardError ? e.code : 'ERROR';
  console.log(JSON.stringify({ ok: false, error: { code, message: e.message || String(e) } }));
  process.exitCode = code === 'USAGE' || code === 'INVALID_ARGUMENT' ? 2 : 1;
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  main().then((result) => console.log(JSON.stringify(result))).catch(fail);
}
