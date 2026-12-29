import test from 'node:test';
import assert from 'node:assert/strict';
import { replay } from '../src/ledger.mjs';

const skipKeys = (skipped) => skipped
  .map(({ id, reason }) => JSON.stringify([id, reason]))
  .sort();

const valid = (overrides = {}) => ({
  id: 'e',
  seq: 1,
  account: 'cash',
  amount: 10,
  type: 'credit',
  ...overrides,
});

test('rejects non-array entries and invalid opening shapes or balances', () => {
  for (const entries of [undefined, null, {}, 'x', 1]) {
    assert.throws(() => replay(entries), TypeError);
  }
  for (const opening of [null, [], 1, 'x', { a: -1 }, { a: 1.5 }, { a: '1' },
    { a: NaN }, { a: Infinity }, { a: Number.MAX_SAFE_INTEGER + 1 }]) {
    assert.throws(() => replay([], { opening }), TypeError);
  }
  assert.deepEqual(replay([], { opening: { zero: 0, max: Number.MAX_SAFE_INTEGER } }),
    { balances: { zero: 0, max: Number.MAX_SAFE_INTEGER }, applied: [], skipped: [] });
});

test('validates every entry field and preserves only a non-empty string id', () => {
  const invalidEntries = [
    null,
    undefined,
    { ...valid(), id: '' },
    { ...valid(), id: 1 },
    { ...valid(), seq: -1 },
    { ...valid(), seq: 1.5 },
    { ...valid(), seq: '1' },
    { ...valid(), seq: Number.MAX_SAFE_INTEGER + 1 },
    { ...valid(), account: '' },
    { ...valid(), account: null },
    { ...valid(), amount: 0 },
    { ...valid(), amount: -1 },
    { ...valid(), amount: 1.5 },
    { ...valid(), amount: Number.MAX_SAFE_INTEGER + 1 },
    { ...valid(), type: 'Credit' },
    { ...valid(), type: 'transfer' },
  ];
  const result = replay(invalidEntries);
  assert.deepEqual(result.applied, []);
  assert.deepEqual(skipKeys(result.skipped), skipKeys(invalidEntries.map((entry) => ({
    id: entry && typeof entry.id === 'string' && entry.id !== '' ? entry.id : null,
    reason: 'invalid',
  }))));
  assert.deepEqual(result.balances, {});
});

test('sorts stably by seq and applies idempotency after sorting', () => {
  const result = replay([
    valid({ id: 'first', seq: 4, amount: 10 }),
    valid({ id: 'same-a', seq: 2, amount: 20 }),
    valid({ id: 'same-b', seq: 2, amount: 30 }),
    valid({ id: 'first', seq: 1, amount: 40 }),
    valid({ id: 'last', seq: Number.MAX_SAFE_INTEGER, amount: 50 }),
  ]);
  assert.deepEqual(result.applied, ['first', 'same-a', 'same-b', 'last']);
  assert.deepEqual(result.balances, { cash: 140 });
  assert.deepEqual(result.skipped, [{ id: 'first', reason: 'duplicate' }]);
});

test('invalid entries do not reserve ids while rejected debits do', () => {
  const result = replay([
    valid({ id: 'reused', seq: 1, amount: 0 }),
    valid({ id: 'debit', seq: 2, type: 'debit', amount: 5 }),
    valid({ id: 'debit', seq: 3, type: 'credit', amount: 50 }),
    valid({ id: 'reused', seq: 4, amount: 7 }),
    valid({ id: 'reused', seq: 5, amount: 8 }),
  ]);
  assert.deepEqual(result.applied, ['reused']);
  assert.deepEqual(result.balances, { cash: 7 });
  assert.deepEqual(skipKeys(result.skipped), skipKeys([
    { id: 'reused', reason: 'invalid' },
    { id: 'debit', reason: 'insufficient' },
    { id: 'debit', reason: 'duplicate' },
    { id: 'reused', reason: 'duplicate' },
  ]));
});

test('overdraft is enabled only by the boolean true', () => {
  const entry = valid({ id: 'd', type: 'debit', account: 'loan', amount: 25 });
  for (const allowOverdraft of [undefined, false, 'true', 1, {}, null]) {
    const result = replay([entry], { allowOverdraft });
    assert.deepEqual(result.applied, []);
    assert.deepEqual(result.skipped, [{ id: 'd', reason: 'insufficient' }]);
    assert.deepEqual(result.balances, {});
  }
  const result = replay([entry], { allowOverdraft: true });
  assert.deepEqual(result.applied, ['d']);
  assert.deepEqual(result.balances, { loan: -25 });
});

test('keeps untouched opening accounts and excludes only skipped new accounts', () => {
  const result = replay([
    valid({ id: 'rejected', type: 'debit', account: 'new-rejected', amount: 1 }),
    valid({ id: 'applied', type: 'debit', account: 'cash', amount: 10 }),
    valid({ id: 'new', type: 'credit', account: 'new-applied', amount: 2 }),
  ], { opening: { cash: 20, untouched: 0 } });
  assert.deepEqual(result.applied, ['applied', 'new']);
  assert.deepEqual(result.balances, { cash: 10, untouched: 0, 'new-applied': 2 });
  assert.equal(Object.hasOwn(result.balances, 'new-rejected'), false);
});

test('does not mutate inputs and produces repeatable output', () => {
  const opening = Object.freeze({ cash: 20 });
  const entries = Object.freeze([
    Object.freeze(valid({ id: 'a', type: 'debit', amount: 5 })),
    Object.freeze(valid({ id: 'a', seq: 2, type: 'credit', amount: 5 })),
  ]);
  const options = Object.freeze({ opening, allowOverdraft: false });
  const first = replay(entries, options);
  const second = replay(entries, options);
  assert.deepEqual(first, { balances: { cash: 15 }, applied: ['a'], skipped: [{ id: 'a', reason: 'duplicate' }] });
  assert.deepEqual(second, first);
  assert.deepEqual(opening, { cash: 20 });
  assert.deepEqual(entries.map((entry) => [entry.id, entry.amount]), [['a', 5], ['a', 5]]);
});

test('treats prototype property names as ordinary account names', () => {
  const opening = Object.fromEntries([['__proto__', 10], ['constructor', 1]]);
  const result = replay([
    valid({ id: 'proto', account: '__proto__', amount: 5 }),
    valid({ id: 'ctor', account: 'constructor', type: 'debit', amount: 1 }),
    valid({ id: 'fresh', account: 'toString', amount: 4 }),
  ], { opening });
  assert.deepEqual(result.applied, ['proto', 'ctor', 'fresh']);
  assert.deepEqual(result.balances, Object.fromEntries([
    ['__proto__', 15], ['constructor', 0], ['toString', 4],
  ]));
  assert.equal(Object.getPrototypeOf(result.balances), Object.prototype);
});
