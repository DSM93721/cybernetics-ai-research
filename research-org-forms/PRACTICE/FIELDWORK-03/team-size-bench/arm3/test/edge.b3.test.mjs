import test from 'node:test';
import assert from 'node:assert/strict';
import { replay } from '../src/ledger.mjs';

const reasons = (result, id) => result.skipped.filter((x) => x.id === id).map((x) => x.reason).sort();

test('rejects non-array entries with TypeError', () => {
  for (const bad of [undefined, null, {}, '[]', 42]) {
    assert.throws(() => replay(bad), TypeError);
  }
});

test('validates opening as non-negative safe integer map', () => {
  for (const value of [-1, -0.5, 0.5, NaN, Infinity, -Infinity, '5', null, undefined, true, Number.MAX_SAFE_INTEGER + 1]) {
    assert.throws(() => replay([], { opening: { cash: value } }), TypeError);
  }
  assert.throws(() => replay([], { opening: [] }), TypeError);
  assert.throws(() => replay([], { opening: null }), TypeError);

  // Boundary values are accepted.
  const max = Number.MAX_SAFE_INTEGER;
  assert.deepEqual(replay([], { opening: { a: 0, b: max } }).balances, { a: 0, b: max });
});

test('includes untouched opening accounts and returns a fresh balances object', () => {
  const opening = { cash: 10, idle: 3 };
  const result = replay([], { opening });
  assert.deepEqual(result.balances, { cash: 10, idle: 3 });
  assert.notEqual(result.balances, opening);
  result.balances.cash = 999;
  assert.deepEqual(opening, { cash: 10, idle: 3 });
  assert.deepEqual(replay([], { opening }).balances, { cash: 10, idle: 3 });
});

test('stable sort keeps input order for equal seq and drives debit feasibility', () => {
  const entries = [
    { id: 'd', seq: 1, type: 'debit', account: 'cash', amount: 100 },
    { id: 'c1', seq: 1, type: 'credit', account: 'cash', amount: 50 },
    { id: 'c2', seq: 1, type: 'credit', account: 'cash', amount: 50 },
  ];
  const result = replay(entries);
  assert.deepEqual(result.applied, ['c1', 'c2']);
  assert.deepEqual(result.balances, { cash: 100 });
  assert.deepEqual(reasons(result, 'd'), ['insufficient']);
});

test('duplicate detection happens after validation and in sorted order', () => {
  const entries = [
    { id: 'x', seq: 2, type: 'credit', account: 'cash', amount: 5 },
    { id: 'x', seq: 1, type: 'credit', account: 'cash', amount: 10 },
    { id: 'y', seq: 1, type: 'credit', account: 'cash', amount: 7 },
    { id: 'y', seq: 2, type: 'credit', account: 'cash', amount: 0 },
  ];
  const result = replay(entries);
  assert.deepEqual(result.applied, ['x', 'y']);
  assert.deepEqual(result.balances, { cash: 17 });
  assert.deepEqual(reasons(result, 'x'), ['duplicate']);
  // The second y is invalid (amount 0), not duplicate, and does not reserve an id.
  assert.deepEqual(reasons(result, 'y'), ['invalid']);
  assert.deepEqual(result.skipped.filter((s) => s.id === 'y'), [{ id: 'y', reason: 'invalid' }]);
});

test('an insufficient valid debit still reserves its id', () => {
  const entries = [
    { id: 'd', seq: 1, type: 'debit', account: 'cash', amount: 5 },
    { id: 'd', seq: 2, type: 'credit', account: 'cash', amount: 100 },
    { id: 'c', seq: 3, type: 'credit', account: 'cash', amount: 1 },
  ];
  const result = replay(entries);
  assert.deepEqual(result.applied, ['c']);
  assert.deepEqual(result.balances, { cash: 1 });
  assert.deepEqual(reasons(result, 'd'), ['duplicate', 'insufficient']);
});

test('only strict true enables overdraft', () => {
  const entries = [{ id: 'd', seq: 1, type: 'debit', account: 'new', amount: 5 }];
  for (const allowOverdraft of [undefined, false, 'true', 1, {}, []]) {
    const opts = allowOverdraft === undefined ? {} : { allowOverdraft };
    const result = replay(entries, opts);
    assert.deepEqual(result.applied, []);
    assert.deepEqual(result.balances, {});
    assert.deepEqual(reasons(result, 'd'), ['insufficient']);
  }
  const allowed = replay(entries, { allowOverdraft: true });
  assert.deepEqual(allowed.applied, ['d']);
  assert.deepEqual(allowed.balances, { new: -5 });
});

test('invalid entries report id only when non-empty string and never reserve ids', () => {
  const entries = [
    { id: 5, seq: 1, type: 'credit', account: 'cash', amount: 1 },
    { id: 'bad', seq: -1, type: 'credit', account: 'cash', amount: 1 },
    { id: 'bad', seq: 2, type: 'credit', account: 'cash', amount: 2 },
    { id: '  ', seq: 3, type: 'credit', account: '', amount: 1 },
    { id: 'acct', seq: 4, type: 'credit', account: 'cash', amount: 1 },
    { id: 'type', seq: 5, type: 'transfer', account: 'cash', amount: 1 },
    { id: 'frac', seq: 6, type: 'credit', account: 'cash', amount: 1.5 },
    { id: 'unsafe', seq: 7, type: 'credit', account: 'cash', amount: Number.MAX_SAFE_INTEGER + 1 },
    { id: 'seqstr', seq: '8', type: 'credit', account: 'cash', amount: 1 },
    { id: 'seqfrac', seq: 0.5, type: 'credit', account: 'cash', amount: 1 },
    null,
    undefined,
    'nope',
  ];
  const result = replay(entries);
  assert.deepEqual(result.applied, ['bad', 'acct']);
  assert.deepEqual(result.balances, { cash: 3 });
  assert.deepEqual(reasons(result, null), Array(4).fill('invalid'));
  // The first 'bad' has an invalid seq, so the second valid 'bad' applies.
  assert.deepEqual(reasons(result, 'bad'), ['invalid']);
  for (const id of ['type', 'frac', 'unsafe', 'seqstr', 'seqfrac']) {
    assert.deepEqual(reasons(result, id), ['invalid']);
  }
});

test('valid boundary integers are accepted', () => {
  const max = Number.MAX_SAFE_INTEGER;
  const result = replay([
    { id: 'max-seq', seq: max, type: 'credit', account: 'a', amount: max },
    { id: 'zero-seq', seq: 0, type: 'credit', account: 'b', amount: 1 },
  ]);
  assert.deepEqual(result.applied, ['zero-seq', 'max-seq']);
  assert.deepEqual(result.balances, { b: 1, a: max });
});

test('skipped entries do not create new accounts and names do not collide with Object.prototype', () => {
  const entries = [
    { id: 'ins', seq: 1, type: 'debit', account: 'ghost', amount: 5 },
    { id: 'dup', seq: 2, type: 'credit', account: 'proto', amount: 1 },
    { id: 'dup', seq: 3, type: 'credit', account: 'ghost2', amount: 1 },
    { id: 'p1', seq: 4, type: 'credit', account: '__proto__', amount: 10 },
    { id: 'p2', seq: 5, type: 'debit', account: '__proto__', amount: 3 },
    { id: 'p3', seq: 6, type: 'credit', account: 'constructor', amount: 5 },
    { id: 'p4', seq: 7, type: 'debit', account: 'constructor', amount: 1 },
    { id: 'p5', seq: 8, type: 'credit', account: 'toString', amount: 2 },
    { id: 'p6', seq: 9, type: 'debit', account: 'toString', amount: 2 },
  ];
  const result = replay(entries);
  assert.deepEqual(result.applied, ['dup', 'p1', 'p2', 'p3', 'p4', 'p5', 'p6']);
  assert.deepEqual(Object.keys(result.balances).sort(), ['__proto__', 'constructor', 'proto', 'toString']);
  assert.equal(Object.getPrototypeOf(result.balances), Object.prototype);
  assert.equal(Object.hasOwn(result.balances, '__proto__'), true);
  assert.equal(result.balances.__proto__, 7);
  assert.equal(result.balances.constructor, 4);
  assert.equal(result.balances.toString, 0);
  assert.equal(result.balances.proto, 1);
  assert.equal(reasons(result, 'ins').join(), 'insufficient');
});

test('does not mutate entries/opening and is deterministic', () => {
  const opening = Object.freeze({ cash: 100 });
  const entries = Object.freeze([
    Object.freeze({ id: 'a', seq: 2, type: 'debit', account: 'cash', amount: 30 }),
    Object.freeze({ id: 'b', seq: 1, type: 'credit', account: 'bank', amount: 50 }),
    Object.freeze({ id: 'c', seq: 3, type: 'debit', account: 'bank', amount: 80 }),
  ]);
  const snapshot = JSON.stringify(entries);
  const first = replay(entries, { opening });
  const second = replay(entries, { opening });
  assert.deepEqual(first, second);
  assert.deepEqual(first.applied, ['b', 'a']);
  assert.deepEqual(first.balances, { cash: 70, bank: 50 });
  assert.deepEqual(first.skipped, [{ id: 'c', reason: 'insufficient' }]);
  assert.equal(JSON.stringify(entries), snapshot);
  assert.deepEqual(opening, { cash: 100 });
});
