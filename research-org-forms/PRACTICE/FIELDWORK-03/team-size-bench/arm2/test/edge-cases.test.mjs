import test from 'node:test';
import assert from 'node:assert/strict';
import { replay } from '../src/ledger.mjs';

const reasons = (result, id) =>
  result.skipped.filter((x) => x.id === id).map((x) => x.reason).sort();

test('rejects non-array entries and invalid opening maps', () => {
  for (const entries of [undefined, null, {}, 'x', 1]) {
    assert.throws(() => replay(entries), TypeError);
  }
  for (const opening of [
    null,
    [],
    { cash: -1 },
    { cash: 1.5 },
    { cash: NaN },
    { cash: Infinity },
    { cash: Number.MAX_SAFE_INTEGER + 1 },
    { cash: '10' },
    { cash: 10n },
  ]) {
    assert.throws(() => replay([], { opening }), TypeError);
  }
  assert.deepEqual(replay([], { opening: { zero: 0, max: Number.MAX_SAFE_INTEGER } }).balances, {
    zero: 0,
    max: Number.MAX_SAFE_INTEGER,
  });
});

test('classifies every invalid field without reserving ids or adding accounts', () => {
  const entries = [
    null,
    { id: '', seq: 0, type: 'credit', account: 'a', amount: 1 },
    { id: 7, seq: 0, type: 'credit', account: 'a', amount: 1 },
    { id: 'neg-seq', seq: -1, type: 'credit', account: 'a', amount: 1 },
    { id: 'float-seq', seq: 1.5, type: 'credit', account: 'a', amount: 1 },
    { id: 'big-seq', seq: Number.MAX_SAFE_INTEGER + 1, type: 'credit', account: 'a', amount: 1 },
    { id: 'empty-account', seq: 0, type: 'credit', account: '', amount: 1 },
    { id: 'zero-amount', seq: 0, type: 'credit', account: 'a', amount: 0 },
    { id: 'neg-amount', seq: 0, type: 'credit', account: 'a', amount: -1 },
    { id: 'float-amount', seq: 0, type: 'credit', account: 'a', amount: 1.5 },
    { id: 'big-amount', seq: 0, type: 'credit', account: 'a', amount: Number.MAX_SAFE_INTEGER + 1 },
    { id: 'bad-type', seq: 0, type: 'transfer', account: 'a', amount: 1 },
    { id: 'taken', seq: 0, type: 'credit', account: 'a', amount: 1 },
    { id: 'taken', seq: 5, type: 'credit', account: 'b', amount: 2 },
    { id: 'taken', seq: 3, type: 'credit', account: 'a', amount: -2 },
  ];
  const result = replay(entries);
  assert.deepEqual(result.applied, ['taken']);
  assert.deepEqual(result.balances, { a: 1 });
  assert.deepEqual(reasons(result, null), ['invalid', 'invalid', 'invalid']);
  for (const id of [
    'neg-seq', 'float-seq', 'big-seq', 'empty-account',
    'zero-amount', 'neg-amount', 'float-amount', 'big-amount', 'bad-type',
  ]) {
    assert.deepEqual(reasons(result, id), ['invalid']);
  }
  assert.deepEqual(reasons(result, 'taken'), ['duplicate', 'invalid']);
  assert.equal(result.skipped.some((x) => x.id === 7), false);
});

test('sorts stably by seq and ignores sequence of invalid entries', () => {
  const entries = [
    { id: 'late', seq: 2, type: 'credit', account: 'a', amount: 1 },
    { id: 'bad', seq: -5, type: 'credit', account: 'a', amount: 100 },
    { id: 'first', seq: 1, type: 'credit', account: 'a', amount: 1 },
    { id: 'second', seq: 1, type: 'credit', account: 'b', amount: 1 },
    { id: 'third', seq: 1, type: 'credit', account: 'c', amount: 1 },
  ];
  const result = replay(entries);
  assert.deepEqual(result.applied, ['first', 'second', 'third', 'late']);
  assert.deepEqual(result.balances, { a: 2, b: 1, c: 1 });
});

test('uses sorted order for first id and lets insufficient debit reserve the id', () => {
  const entries = [
    { id: 'same', seq: 9, type: 'credit', account: 'a', amount: 10 },
    { id: 'same', seq: 1, type: 'debit', account: 'a', amount: 5 },
    { id: 'same', seq: 2, type: 'credit', account: 'b', amount: 99 },
    { id: 'same', seq: 3, type: 'credit', account: 'a', amount: -1 },
  ];
  const result = replay(entries, { opening: { a: 3 } });
  assert.deepEqual(result.applied, []);
  assert.deepEqual(result.balances, { a: 3 });
  assert.deepEqual(reasons(result, 'same'), ['duplicate', 'duplicate', 'insufficient', 'invalid']);
});

test('first valid duplicate wins even if it would be insufficient; duplicates do not add accounts', () => {
  const entries = [
    { id: 'd', seq: 1, type: 'debit', account: 'new', amount: 5 },
    { id: 'd', seq: 2, type: 'credit', account: 'other', amount: 10 },
  ];
  const result = replay(entries);
  assert.deepEqual(result.applied, []);
  assert.deepEqual(result.balances, {});
  assert.deepEqual(reasons(result, 'd'), ['duplicate', 'insufficient']);
});

test('only strict true allows overdraft, including for new accounts', () => {
  const entry = { id: 'd', seq: 1, type: 'debit', account: 'new', amount: 5 };
  for (const allowOverdraft of [undefined, false, 'true', 1, {}, null]) {
    const result = replay([entry], { allowOverdraft });
    assert.deepEqual(result.applied, []);
    assert.deepEqual(result.balances, {});
    assert.deepEqual(reasons(result, 'd'), ['insufficient']);
  }
  const allowed = replay([entry, { id: 'c', seq: 2, type: 'credit', account: 'new', amount: 2 }], {
    allowOverdraft: true,
  });
  assert.deepEqual(allowed.applied, ['d', 'c']);
  assert.deepEqual(allowed.balances, { new: -3 });
});

test('does not add skipped accounts and does not mutate inputs; repeated calls agree', () => {
  const opening = Object.freeze({ cash: 10, untouched: 0 });
  const entries = Object.freeze([
    Object.freeze({ id: 'a', seq: 2, type: 'debit', account: 'ghost', amount: 1 }),
    Object.freeze({ id: 'b', seq: 1, type: 'credit', account: 'cash', amount: 5 }),
    Object.freeze({ id: 'inv', seq: 0, type: 'credit', account: 'ghost', amount: -1 }),
  ]);
  const snapshot = JSON.parse(JSON.stringify(entries));
  const options = Object.freeze({ opening });
  const r1 = replay(entries, options);
  const r2 = replay(entries, options);
  assert.deepEqual(r1, r2);
  assert.deepEqual(r1.balances, { cash: 15, untouched: 0 });
  assert.deepEqual(r1.applied, ['b']);
  assert.deepEqual(reasons(r1, 'a'), ['insufficient']);
  assert.deepEqual(entries, snapshot);
  assert.deepEqual(opening, { cash: 10, untouched: 0 });
  assert.notEqual(r1.balances, opening);
});

test('handles prototype-like account names as ordinary own keys', () => {
  const opening = JSON.parse('{"__proto__":5,"constructor":3,"toString":2}');
  const result = replay(
    [
      { id: 'c', seq: 1, type: 'credit', account: '__proto__', amount: 4 },
      { id: 'd', seq: 2, type: 'debit', account: 'constructor', amount: 1 },
      { id: 'h', seq: 3, type: 'credit', account: 'hasOwnProperty', amount: 7 },
    ],
    { opening },
  );
  assert.deepEqual(result.applied, ['c', 'd', 'h']);
  assert.equal(Object.getPrototypeOf(result.balances), Object.prototype);
  assert.equal(Object.getOwnPropertyDescriptor(result.balances, '__proto__').value, 9);
  assert.equal(Object.getOwnPropertyDescriptor(result.balances, 'constructor').value, 2);
  assert.equal(Object.getOwnPropertyDescriptor(result.balances, 'toString').value, 2);
  assert.equal(Object.getOwnPropertyDescriptor(result.balances, 'hasOwnProperty').value, 7);
  assert.equal(Object.keys(result.balances).length, 4);
});

test('accepts non-empty whitespace account and id and ignores inherited opening keys', () => {
  const opening = Object.create({ inherited: 100 });
  opening.cash = 1;
  const result = replay([{ id: ' ', seq: 0, type: 'credit', account: ' ', amount: 1 }], { opening });
  assert.deepEqual(result.applied, [' ']);
  assert.deepEqual(result.balances, { cash: 1, ' ': 1 });
  assert.equal(Object.hasOwn(result.balances, 'inherited'), false);
});
