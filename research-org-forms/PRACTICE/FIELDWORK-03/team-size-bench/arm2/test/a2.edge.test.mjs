import test from 'node:test';
import assert from 'node:assert/strict';
import { replay } from '../src/ledger.mjs';

const reasons = (result, id) => result.skipped.filter((x) => x.id === id).map((x) => x.reason).sort();

test('entries that are not arrays throw TypeError', () => {
  for (const bad of [undefined, null, {}, 'x', 5, true]) {
    assert.throws(() => replay(bad), TypeError);
  }
});

test('opening values must be non-negative safe integers', () => {
  const badValues = [
    -1,
    1.5,
    NaN,
    Infinity,
    -Infinity,
    '10',
    10n,
    null,
    undefined,
    true,
    {},
    Number.MAX_SAFE_INTEGER + 1,
  ];
  for (const value of badValues) {
    assert.throws(() => replay([], { opening: { a: value } }), TypeError);
  }
  assert.throws(() => replay([], { opening: [] }), TypeError);
  assert.throws(() => replay([], { opening: null }), TypeError);
});

test('opening accepts boundaries and keeps untouched accounts', () => {
  const opening = { zero: 0, max: Number.MAX_SAFE_INTEGER, unused: 42 };
  const result = replay([], { opening });
  assert.deepEqual(result, {
    balances: { zero: 0, max: Number.MAX_SAFE_INTEGER, unused: 42 },
    applied: [],
    skipped: [],
  });
  assert.notEqual(result.balances, opening);
});

test('invalid entries record only a non-empty string id and are invalid for every field', () => {
  const entries = [
    null,
    42,
    'str',
    {},
    { id: 7, seq: 1, type: 'credit', account: 'a', amount: 1 },
    { id: 'no-seq', type: 'credit', account: 'a', amount: 1 },
    { id: 'neg-seq', seq: -1, type: 'credit', account: 'a', amount: 1 },
    { id: 'float-seq', seq: 0.5, type: 'credit', account: 'a', amount: 1 },
    { id: 'unsafe-seq', seq: 2 ** 53, type: 'credit', account: 'a', amount: 1 },
    { id: 'string-seq', seq: '1', type: 'credit', account: 'a', amount: 1 },
    { id: 'empty-acct', seq: 1, type: 'credit', account: '', amount: 1 },
    { id: 'num-acct', seq: 1, type: 'credit', account: 1, amount: 1 },
    { id: 'amount-0', seq: 1, type: 'credit', account: 'a', amount: 0 },
    { id: 'amount-neg', seq: 1, type: 'credit', account: 'a', amount: -1 },
    { id: 'amount-float', seq: 1, type: 'credit', account: 'a', amount: 1.5 },
    { id: 'amount-unsafe', seq: 1, type: 'credit', account: 'a', amount: 2 ** 53 },
    { id: 'bad-type', seq: 1, type: 'CREDIT', account: 'a', amount: 1 },
    { id: 'no-type', seq: 1, account: 'a', amount: 1 },
    { id: 'good-after', seq: 1, type: 'credit', account: 'a', amount: 3 },
  ];
  const result = replay(entries);
  assert.deepEqual(result.applied, ['good-after']);
  assert.deepEqual(result.balances, { a: 3 });
  assert.deepEqual(reasons(result, '7'), []);
  assert.deepEqual(result.skipped.filter((x) => x.id === null).length, 5);
  for (const id of [
    'no-seq',
    'neg-seq',
    'float-seq',
    'unsafe-seq',
    'string-seq',
    'empty-acct',
    'num-acct',
    'amount-0',
    'amount-neg',
    'amount-float',
    'amount-unsafe',
    'bad-type',
    'no-type',
  ]) {
    assert.deepEqual(reasons(result, id), ['invalid'], id);
  }
  assert.deepEqual(reasons(result, 'good-after'), []);
});

test('invalid entry does not reserve its id', () => {
  const result = replay([
    { id: 'x', seq: 1, type: 'credit', account: 'a', amount: 0 },
    { id: 'x', seq: 2, type: 'credit', account: 'a', amount: 5 },
  ]);
  assert.deepEqual(result.applied, ['x']);
  assert.deepEqual(result.balances, { a: 5 });
  assert.deepEqual(result.skipped, [{ id: 'x', reason: 'invalid' }]);
});

test('equal seq keeps input order and affects insufficient results', () => {
  const entries = [
    { id: 'a', seq: 1, type: 'debit', account: 'cash', amount: 8 },
    { id: 'b', seq: 1, type: 'debit', account: 'cash', amount: 8 },
  ];
  const result = replay(entries, { opening: { cash: 10 } });
  assert.deepEqual(result.applied, ['a']);
  assert.deepEqual(result.balances, { cash: 2 });
  assert.deepEqual(result.skipped, [{ id: 'b', reason: 'insufficient' }]);
});

test('seq order decides the first occurrence of a duplicate id', () => {
  const result = replay([
    { id: 'x', seq: 5, type: 'credit', account: 'a', amount: 100 },
    { id: 'x', seq: 1, type: 'credit', account: 'a', amount: 1 },
  ]);
  assert.deepEqual(result.applied, ['x']);
  assert.deepEqual(result.balances, { a: 1 });
  assert.deepEqual(result.skipped, [{ id: 'x', reason: 'duplicate' }]);
});

test('first valid occurrence claims id even when insufficient', () => {
  const result = replay(
    [
      { id: 'x', seq: 1, type: 'debit', account: 'ghost', amount: 5 },
      { id: 'x', seq: 2, type: 'credit', account: 'ghost2', amount: 5 },
    ],
    { opening: { a: 1 } },
  );
  assert.deepEqual(result.applied, []);
  assert.deepEqual(result.balances, { a: 1 });
  assert.deepEqual(reasons(result, 'x'), ['duplicate', 'insufficient']);
});

test('invalid duplicate is reported invalid, not duplicate', () => {
  const result = replay([
    { id: 'x', seq: 1, type: 'credit', account: 'a', amount: 4 },
    { id: 'x', seq: 2, type: 'credit', account: 'a', amount: 0 },
  ]);
  assert.deepEqual(result.applied, ['x']);
  assert.deepEqual(result.balances, { a: 4 });
  assert.deepEqual(result.skipped, [{ id: 'x', reason: 'invalid' }]);
});

test('only allowOverdraft === true permits negative balances', () => {
  const entries = [{ id: 'd', seq: 1, type: 'debit', account: 'fresh', amount: 5 }];
  for (const allowOverdraft of [undefined, false, 'true', 1, {}, []]) {
    const result = replay(entries, {
      ...(allowOverdraft === undefined ? {} : { allowOverdraft }),
    });
    assert.deepEqual(result.applied, []);
    assert.deepEqual(result.balances, {});
    assert.deepEqual(result.skipped, [{ id: 'd', reason: 'insufficient' }]);
  }
  const allowed = replay(entries, { allowOverdraft: true });
  assert.deepEqual(allowed.applied, ['d']);
  assert.deepEqual(allowed.balances, { fresh: -5 });
  assert.deepEqual(allowed.skipped, []);
});

test('debit equal to balance is applied and reaches zero', () => {
  const result = replay(
    [{ id: 'd', seq: 1, type: 'debit', account: 'cash', amount: 20 }],
    { opening: { cash: 20 } },
  );
  assert.deepEqual(result.applied, ['d']);
  assert.deepEqual(result.balances, { cash: 0 });
});

test('accounts of skipped transfers are not added to balances', () => {
  const result = replay([
    { id: 'ins', seq: 1, type: 'debit', account: 'nope', amount: 1 },
    { id: 'inv', seq: 2, type: 'credit', account: 'ghost', amount: 0 },
  ]);
  assert.deepEqual(result.balances, {});
  assert.deepEqual(result.applied, []);
  assert.deepEqual(reasons(result, 'ins'), ['insufficient']);
  assert.deepEqual(reasons(result, 'inv'), ['invalid']);
});

test('does not mutate inputs and is deterministic across calls', () => {
  const opening = { cash: 10 };
  const entries = [
    Object.freeze({ id: 'c', seq: 2, type: 'credit', account: 'bank', amount: 4 }),
    Object.freeze({ id: 'd', seq: 1, type: 'debit', account: 'cash', amount: 3 }),
    Object.freeze({ id: 'd', seq: 3, type: 'credit', account: 'bank', amount: 1 }),
  ];
  Object.freeze(entries);
  Object.freeze(opening);

  const first = replay(entries, { opening });
  const second = replay(entries, { opening });
  assert.deepEqual(first, second);
  assert.deepEqual(first.applied, ['d', 'c']);
  assert.deepEqual(first.balances, { cash: 7, bank: 4 });
  assert.deepEqual(first.skipped, [{ id: 'd', reason: 'duplicate' }]);
  assert.deepEqual(opening, { cash: 10 });
  assert.deepEqual(Object.keys(entries).length, 3);
  assert.deepEqual(first.balances, { cash: 7, bank: 4 });
});

test('inherited object properties are not treated as balances', () => {
  const entries = [
    { id: 'd', seq: 1, type: 'debit', account: 'toString', amount: 1 },
    { id: 'c', seq: 2, type: 'credit', account: 'constructor', amount: 2 },
    { id: 'h', seq: 3, type: 'debit', account: 'hasOwnProperty', amount: 1 },
  ];
  const result = replay(entries);
  assert.deepEqual(result.applied, ['c']);
  assert.deepEqual(result.balances, { constructor: 2 });
  assert.deepEqual(reasons(result, 'd'), ['insufficient']);
  assert.deepEqual(reasons(result, 'h'), ['insufficient']);
});

test('handles __proto__ as an ordinary account name', () => {
  const opening = {};
  Object.defineProperty(opening, '__proto__', {
    value: 10,
    enumerable: true,
    writable: true,
    configurable: true,
  });
  const result = replay(
    [
      { id: 'c', seq: 2, type: 'credit', account: '__proto__', amount: 5 },
      { id: 'd', seq: 1, type: 'debit', account: '__proto__', amount: 3 },
    ],
    { opening },
  );
  assert.deepEqual(result.applied, ['d', 'c']);
  assert.equal(Object.getPrototypeOf(result.balances), Object.prototype);
  assert.equal(Object.getOwnPropertyDescriptor(result.balances, '__proto__').value, 12);
  assert.deepEqual(Object.keys(result.balances), ['__proto__']);
});
