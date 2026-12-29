// Hidden judge for the ledger replay task. Usage: node score-hidden.mjs <path-to-candidate-src-ledger.mjs>
import assert from 'node:assert/strict';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const candidate = path.resolve(process.argv[2]);
const { replay } = await import(pathToFileURL(candidate).href);
const normSkipped = (rows) => rows.map((x) => `${x.id}:${x.reason}`).sort();
const caseResult = (fn) => {
  try { fn(); return { ok: true }; } catch (e) { return { ok: false, error: e.message.split('\n')[0].slice(0, 300) }; }
};
const cases = [
  ['sort-by-seq-and-tables', () => {
    const r = replay([
      { id: 'c', seq: 1, type: 'credit', account: 'a', amount: 10 },
      { id: 'd5', seq: 5, type: 'debit', account: 'a', amount: 20 },
      { id: 'd2', seq: 2, type: 'debit', account: 'a', amount: 30 },
    ], { opening: { a: 100 } });
    assert.deepEqual(r.applied, ['c', 'd2', 'd5']);
    assert.deepEqual(r.balances, { a: 60 });
    assert.deepEqual(normSkipped(r.skipped), []);
  }],
  ['first-insufficient-still-reserves-id', () => {
    const r = replay([
      { id: 'x', seq: 1, type: 'debit', account: 'a', amount: 10 },
      { id: 'x', seq: 2, type: 'credit', account: 'a', amount: 10 },
      { id: 'y', seq: 3, type: 'credit', account: 'a', amount: 1 },
    ], { opening: { a: 5 } });
    assert.deepEqual(r.applied, ['y']);
    assert.deepEqual(r.balances, { a: 6 });
    assert.deepEqual(normSkipped(r.skipped), ['x:duplicate', 'x:insufficient']);
  }],
  ['invalid-does-not-reserve-id', () => {
    const r = replay([
      { id: 'x', seq: 1, type: 'credit', account: 'a', amount: 0 },
      { id: 'x', seq: 2, type: 'credit', account: 'a', amount: 5 },
      { id: 'x', seq: 3, type: 'debit', account: 'a', amount: 1 },
    ]);
    assert.deepEqual(r.applied, ['x']);
    assert.deepEqual(r.balances, { a: 5 });
    assert.deepEqual(normSkipped(r.skipped), ['x:duplicate', 'x:invalid']);
  }],
  ['seq-not-input-order-decides-duplicate', () => {
    const r = replay([
      { id: 'x', seq: 2, type: 'credit', account: 'a', amount: 100 },
      { id: 'x', seq: 1, type: 'credit', account: 'a', amount: 3 },
      { id: 'z', seq: 0, type: 'credit', account: 'b', amount: 5 },
    ]);
    assert.deepEqual(r.applied, ['z', 'x']);
    assert.deepEqual(r.balances, { b: 5, a: 3 });
    assert.deepEqual(normSkipped(r.skipped), ['x:duplicate']);
  }],
  ['pure-function-and-defaults', () => {
    const opening = { a: 7 };
    const entries = [{ id: 'c', seq: 1, type: 'credit', account: 'b', amount: 4 }];
    const beforeEntries = JSON.stringify(entries);
    const r = replay(entries, { opening });
    assert.deepEqual(r.balances, { a: 7, b: 4 });
    assert.deepEqual(opening, { a: 7 });
    assert.equal(JSON.stringify(entries), beforeEntries);
    assert.deepEqual(replay([]), { balances: {}, applied: [], skipped: [] });
  }],
  ['opening-and-array-validation', () => {
    assert.throws(() => replay([], { opening: { a: -1 } }), TypeError);
    assert.throws(() => replay([], { opening: { a: 1.5 } }), TypeError);
    assert.throws(() => replay([], { opening: [] }), TypeError);
    assert.throws(() => replay('not-array'), TypeError);
  }],
  ['allow-overdraft-must-be-strict-true', () => {
    const entries = [{ id: 'd', seq: 1, type: 'debit', account: 'a', amount: 5 }];
    const blocked = replay(entries, { opening: { a: 1 } });
    assert.deepEqual(blocked.applied, []);
    assert.deepEqual(blocked.balances, { a: 1 });
    assert.deepEqual(normSkipped(blocked.skipped), ['d:insufficient']);
    const allowed = replay(entries, { opening: { a: 1 }, allowOverdraft: true });
    assert.deepEqual(allowed.applied, ['d']);
    assert.deepEqual(allowed.balances, { a: -4 });
    const notTrue = replay(entries, { opening: { a: 1 }, allowOverdraft: 'true' });
    assert.deepEqual(notTrue.applied, []);
    assert.deepEqual(normSkipped(notTrue.skipped), ['d:insufficient']);
  }],
  ['skipped-debit-does-not-create-account', () => {
    const r = replay([
      { id: 'd', seq: 1, type: 'debit', account: 'a', amount: 5 },
      { id: 'x', seq: 2, type: 'credit', account: 'b', amount: 2 },
    ]);
    assert.deepEqual(r.applied, ['x']);
    assert.deepEqual(r.balances, { b: 2 });
    assert.equal(Object.hasOwn(r.balances, 'a'), false);
    assert.deepEqual(normSkipped(r.skipped), ['d:insufficient']);
  }],
  ['strict-field-validation', () => {
    const r = replay([
      null,
      { id: 'float-seq', seq: 1.5, type: 'credit', account: 'a', amount: 1 },
      { id: 'string-amt', seq: 2, type: 'credit', account: 'a', amount: '3' },
      { id: 'u', seq: 2, type: 'credit', account: 'a', amount: 3 },
      { id: 'bad-account', seq: 0, type: 'credit', account: '', amount: 1 },
      { id: 'huge', seq: 1, type: 'credit', account: 'a', amount: Number.MAX_SAFE_INTEGER + 1 },
      { id: 'neg-seq', seq: -1, type: 'credit', account: 'a', amount: 1 },
    ]);
    assert.deepEqual(r.applied, ['u']);
    assert.deepEqual(r.balances, { a: 3 });
    assert.deepEqual(normSkipped(r.skipped), [
      'bad-account:invalid', 'float-seq:invalid', 'huge:invalid', 'neg-seq:invalid', 'null:invalid', 'string-amt:invalid',
    ]);
  }],
  ['equal-seq-tie-keeps-input-order', () => {
    const r = replay([
      { id: 'x', seq: 1, type: 'credit', account: 'a', amount: 1 },
      { id: 'd', seq: 1, type: 'debit', account: 'a', amount: 1 },
      { id: 'x', seq: 2, type: 'credit', account: 'a', amount: 10 },
    ], { opening: { a: 1 } });
    assert.deepEqual(r.applied, ['x', 'd']);
    assert.deepEqual(r.balances, { a: 1 });
    assert.deepEqual(normSkipped(r.skipped), ['x:duplicate']);
  }],
];
const results = [];
for (const [name, fn] of cases) results.push({ name, ...caseResult(fn) });
const passed = results.filter((r) => r.ok).length;
console.log(JSON.stringify({ file: candidate, passed, total: results.length, results }, null, 2));
process.exitCode = passed === results.length ? 0 : 1;
