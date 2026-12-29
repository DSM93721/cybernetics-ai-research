import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync, execFile } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const CLI = fileURLToPath(new URL('../bb.mjs', import.meta.url));

function raw(args) {
  const r = spawnSync(process.execPath, [CLI, ...args], { encoding: 'utf8', timeout: 30000 });
  let out = null;
  try { out = JSON.parse(r.stdout); } catch {}
  return { code: r.status, out, stdout: r.stdout, stderr: r.stderr };
}
function cli(args) {
  const r = raw(args);
  assert.equal(r.code, 0, `expected exit 0, got ${r.code}: ${r.stdout} ${r.stderr}`);
  assert.equal(r.out?.ok, true, r.stdout);
  return r.out;
}
function asyncCli(args) {
  return new Promise((resolve) => {
    execFile(process.execPath, [CLI, ...args], { encoding: 'utf8', timeout: 30000 }, (error, stdout, stderr) => {
      let out = null;
      try { out = JSON.parse(stdout); } catch {}
      resolve({ code: error ? (error.code ?? 1) : 0, out, stdout, stderr });
    });
  });
}
function tmpBoard(t) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'mini-board-'));
  t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
  cli(['--dir', dir, 'init', '--name', 'test', '--members', 'p1,p2,p3']);
  return dir;
}

test('init, public messaging, read and ack receipts', (t) => {
  const dir = tmpBoard(t);
  assert.equal(fs.existsSync(path.join(dir, 'board.json')), true);
  const post = cli(['--dir', dir, 'post', '--as', 'p1', '--to', 'p2,p3', '--thread', 'work', '--kind', 'ask', '--body', 'please review']);
  assert.match(post.message.id, /^m-\d{4}$/);
  assert.equal(post.message.body, 'please review');
  assert.deepEqual(post.message.to, ['p2', 'p3']);
  const inbox = cli(['--dir', dir, 'inbox', '--as', 'p3', '--to-me', '--unread']);
  assert.equal(inbox.matching, 1);
  assert.equal(inbox.messages[0].id, post.message.id);
  const read = cli(['--dir', dir, 'read', '--as', 'p3', post.message.id]);
  assert.equal(read.message.changed, true);
  assert.deepEqual(read.message.readBy, ['p3']);
  const ack = cli(['--dir', dir, 'ack', '--as', 'p3', post.message.id]);
  assert.deepEqual(ack.message.ackedBy, ['p3']);
  const after = cli(['--dir', dir, 'inbox', '--as', 'p3', '--to-me', '--unread']);
  assert.equal(after.matching, 0);
  const log = cli(['--dir', dir, 'log', '--as', 'p1']);
  assert.ok(log.events.some((e) => e.type === 'message.acked'));
});

test('membership, auth-free handle validation, limits, bad input and corrupt board', (t) => {
  const dir = tmpBoard(t);
  let r = raw(['--dir', dir, 'post', '--as', 'outsider', '--body', 'x']);
  assert.equal(r.code, 1);
  assert.equal(r.out.error.code, 'NOT_MEMBER');
  r = raw(['--dir', dir, 'post', '--as', 'p1', '--kind', 'bad', '--body', 'x']);
  assert.equal(r.code, 2);
  assert.equal(r.out.error.code, 'INVALID_ARGUMENT');
  const tooLong = 'x'.repeat(1001);
  r = raw(['--dir', dir, 'post', '--as', 'p1', '--body', tooLong]);
  assert.equal(r.code, 2);
  assert.equal(r.out.error.code, 'INVALID_ARGUMENT');
  assert.equal(fs.existsSync(path.join(dir, 'board.json')), true);
  const before = fs.readFileSync(path.join(dir, 'board.json'), 'utf8');
  r = raw(['--dir', dir, 'init', '--members', 'p1,p2,p3']);
  assert.equal(r.code, 1);
  assert.equal(r.out.error.code, 'ALREADY_INITIALIZED');
  assert.equal(fs.readFileSync(path.join(dir, 'board.json'), 'utf8'), before);
  r = raw(['--dir', dir, 'post', '--as', 'p1', '--to', 'p1,*', '--body', 'x']);
  assert.equal(r.code, 2);
  fs.writeFileSync(path.join(dir, 'board.json'), '{not json');
  r = raw(['--dir', dir, 'post', '--as', 'p1', '--body', 'x']);
  assert.equal(r.code, 1);
  assert.equal(r.out.error.code, 'BOARD_CORRUPT');
  assert.equal(fs.readFileSync(path.join(dir, 'board.json'), 'utf8'), '{not json');
});

test('task lifecycle: claim conflict, release, handoff and done are audited', (t) => {
  const dir = tmpBoard(t);
  const task = cli(['--dir', dir, 'task', 'add', '--as', 'p1', '--title', 'Review docs']).task;
  assert.equal(task.status, 'open');
  assert.equal(cli(['--dir', dir, 'task', 'claim', '--as', 'p2', task.id]).task.owner, 'p2');
  let r = raw(['--dir', dir, 'task', 'claim', '--as', 'p3', task.id]);
  assert.equal(r.code, 1);
  assert.equal(r.out.error.code, 'CLAIM_CONFLICT');
  assert.equal(cli(['--dir', dir, 'task', 'release', '--as', 'p2', task.id, '--note', 'yield']).task.status, 'open');
  assert.equal(cli(['--dir', dir, 'task', 'claim', '--as', 'p3', task.id]).task.owner, 'p3');
  const handed = cli(['--dir', dir, 'task', 'handoff', '--as', 'p3', '--to', 'p1', task.id, '--note', 'take over']).task;
  assert.equal(handed.owner, 'p1');
  r = raw(['--dir', dir, 'task', 'done', '--as', 'p3', task.id]);
  assert.equal(r.code, 1);
  assert.equal(r.out.error.code, 'FORBIDDEN');
  assert.equal(cli(['--dir', dir, 'task', 'done', '--as', 'p1', task.id, '--note', 'done']).task.status, 'done');
  r = raw(['--dir', dir, 'task', 'claim', '--as', 'p2', task.id]);
  assert.equal(r.code, 1);
  assert.equal(r.out.error.code, 'INVALID_STATE');
  const final = cli(['--dir', dir, 'task', 'list', '--as', 'p2', '--status', 'done']).tasks[0];
  assert.deepEqual(final.history.map((h) => h.action), ['created', 'claimed', 'released', 'claimed', 'handed_off', 'completed']);
});

test('concurrent posts do not lose writes and concurrent claims have one winner', async (t) => {
  const dir = tmpBoard(t);
  const writers = Array.from({ length: 12 }, (_, i) => cli(['--dir', dir, 'post', '--as', 'p1', '--body', `body-${i}`]));
  assert.equal(new Set(writers.map((w) => w.message.id)).size, 12);
  const posts = await Promise.all(Array.from({ length: 16 }, (_, i) => asyncCli([
    '--dir', dir, 'post', '--as', i % 2 ? 'p2' : 'p3', '--body', `concurrent-${i}`,
  ])));
  assert.ok(posts.every((p) => p.code === 0 && p.out?.ok === true), JSON.stringify(posts.filter((p) => p.code !== 0)));
  const board = JSON.parse(fs.readFileSync(path.join(dir, 'board.json'), 'utf8'));
  assert.equal(board.messages.length, 28);
  assert.equal(new Set(board.messages.map((m) => m.id)).size, 28);
  for (let i = 0; i < 16; i++) assert.equal(board.messages.filter((m) => m.body === `concurrent-${i}`).length, 1);

  const task = cli(['--dir', dir, 'task', 'add', '--as', 'p1', '--title', 'race']).task;
  const claims = await Promise.all(['p1', 'p2', 'p3'].map((who) => asyncCli([
    '--dir', dir, 'task', 'claim', '--as', who, task.id,
  ])));
  const wins = claims.filter((c) => c.code === 0 && c.out?.ok === true);
  assert.equal(wins.length, 1, JSON.stringify(claims.map((c) => c.out)));
  assert.ok(claims.filter((c) => c.code !== 0).every((c) => c.out?.error?.code === 'CLAIM_CONFLICT'));
});
