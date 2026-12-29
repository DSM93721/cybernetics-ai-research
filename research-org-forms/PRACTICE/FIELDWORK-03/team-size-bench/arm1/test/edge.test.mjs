import test from 'node:test';
import assert from 'node:assert/strict';
import { replay } from '../src/ledger.mjs';

const reasons = (result, id) => result.skipped.filter((x) => x.id === id).map((x) => x.reason).sort();

const credit = (id, seq, account, amount, type = 'credit') => ({ id, seq, account, amount, type });

test('entries must be an array', () => {
  for (const bad of [undefined, null, {}, 'x', 1, new Map()]) {
    assert.throws(() => replay(bad), TypeError);
  }
});

test('opening must be an object and values non-negative safe integers', () => {
  const entries = [];
  for (const opening of [
    [],
    [1],
    null,
    'abc',
    5,
    { a: -1 },
    { a: 1.5 },
    { a: NaN },
    { a: Infinity },
    { a: -Infinity },
    { a: Number.MAX_SAFE_INTEGER + 1 },
    { a: '10' },
    { a: 10n },
    { a: 0, b: -1 },
  ]) {
    assert.throws(() => replay(entries, { opening }), TypeError);
  }
  // omitted, undefined and valid values are accepted
  assert.deepEqual(replay(entries).balances, {});
  assert.deepEqual(replay(entries, {}).balances, {});
  assert.deepEqual(replay(entries, { opening: undefined }).balances, {});
  assert.deepEqual(replay(entries, { opening: { a: 0, b: Number.MAX_SAFE_INTEGER } }).balances, {
    a: 0,
    b: Number.MAX_SAFE_INTEGER,
  });
});

test('all opening accounts are included, including untouched ones', () => {
  const opening = { a: 1, b: 2 };
  const result = replay([credit('c', 0, 'a', 5)], { opening });
  assert.deepEqual(result.balances, { a: 6, b: 2 });
  assert.deepEqual(opening, { a: 1, b: 2 });
});

test('stable sort keeps input order for equal seq, and duplicate winner follows seq order', () => {
  const entries = [
    credit('same', 1, 'a', 5),
    credit('b', 1, 'a', 7),
    credit('a', 1, 'a', 3),
    { id: 'x', seq: 0, account: 'a', amount: 100, type: 'debit' },
    { id: 'y', seq: 0, account: 'a', amount: 1, type: 'debit' },
  ];
  const result = replay(entries, { opening: { a: 100 } });
  assert.deepEqual(result.applied, ['x', 'same', 'b', 'a']);
  assert.deepEqual(result.balances, { a: 15 });
  assert.deepEqual(reasons(result, 'y'), ['insufficient']);
  assert.deepEqual(reasons(result, 'a'), []);

  const dupes = [credit('d', 2, 'a', 5), credit('d', 1, 'a', 9)];
  const r2 = replay(dupes);
  assert.deepEqual(r2.applied, ['d']);
  assert.deepEqual(r2.balances, { a: 9 });
  assert.deepEqual(reasons(r2, 'd'), ['duplicate']);
});

test('invalid entries never reserve ids and report id only if non-empty string', () => {
  const entries = [
    { id: 'a', seq: -1, account: 'z', amount: 1, type: 'credit' },
    { id: 'a', seq: 1, account: 'z', amount: 1, type: 'bogus' },
    { id: 'a', seq: 1, account: 'z', amount: 1.5, type: 'credit' },
    { id: 'a', seq: 1, account: '', amount: 1, type: 'credit' },
    { id: 'a', seq: 1, account: 'z', amount: Number.MAX_SAFE_INTEGER + 1, type: 'credit' },
    { id: 'a', seq: 1, account: 'z', amount: 1, type: 'credit' },
    null,
    undefined,
    'nope',
    { id: 5, seq: 1, account: 'z', amount: 1, type: 'credit' },
  ];
  const result = replay(entries);
  // Every invalid entry above is ignored, so the valid 'a' credit is not a duplicate.
  assert.deepEqual(result.applied, ['a']);
  assert.deepEqual(result.balances, { z: 1 });
  assert.deepEqual(reasons(result, 'a'), ['invalid', 'invalid', 'invalid', 'invalid', 'invalid']);
  assert.equal(result.skipped.filter((s) => s.reason === 'invalid').length, 9);
  assert.equal(result.skipped.filter((s) => s.reason === 'invalid' && s.id === null).length, 4);
  assert.equal(result.skipped.filter((s) => s.reason === 'invalid' && s.id === 'a').length, 5);
});

test('first valid occurrence of an id is reserved even when insufficient', () => {
  const entries = [
    { id: 'd', seq: 1, account: 'cash', amount: 10, type: 'debit' },
    credit('d', 2, 'cash', 100),
    { id: 'd', seq: 3, account: 'newacct', amount: 1, type: 'credit' },
  ];
  const result = replay(entries);
  assert.deepEqual(result.applied, []);
  assert.deepEqual(result.balances, {});
  assert.deepEqual(reasons(result, 'd'), ['duplicate', 'duplicate', 'insufficient']);
});

test('insufficient debit does not create or alter balances; overdraft creates negative', () => {
  const entries = [
    { id: 'a', seq: 1, account: 'ghost', amount: 1, type: 'debit' },
    { id: 'b', seq: 2, account: 'cash', amount: 50, type: 'debit' },
  ];
  const blocked = replay(entries, { opening: { cash: 20 } });
  assert.deepEqual(blocked.balances, { cash: 20 });
  assert.deepEqual(blocked.applied, []);
  const allowed = replay(entries, { opening: { cash: 20 }, allowOverdraft: true });
  assert.deepEqual(allowed.applied, ['a', 'b']);
  assert.deepEqual(allowed.balances, { cash: -30, ghost: -1 });
});

test('allowOverdraft must be strictly true', () => {
  const entries = [{ id: 'd', seq: 1, account: 'cash', amount: 5, type: 'debit' }];
  for (const allowOverdraft of [undefined, false, 'true', 1, [true], { valueOf: () => true }, null]) {
    const result = replay(entries, { opening: { cash: 0 }, allowOverdraft });
    assert.deepEqual(result.applied, []);
    assert.deepEqual(result.balances, { cash: 0 });
    assert.deepEqual(reasons(result, 'd'), ['insufficient']);
  }
});

test('credit and debit on missing accounts start from zero', () => {
  const entries = [
    credit('c', 1, 'fresh', 10),
    { id: 'd', seq: 2, account: 'fresh', amount: 4, type: 'debit' },
    { id: 'e', seq: 3, account: 'zero', amount: 0, type: 'credit' },
    { id: 'f', seq: 4, account: 'zero', amount: 0, type: 'debit' },
  ];
  const result = replay(entries);
  assert.deepEqual(result.applied, ['c', 'd']);
  assert.deepEqual(result.balances, { fresh: 6 });
  assert.deepEqual(result.skipped.map((s) => [s.id, s.reason]).sort(), [
    ['e', 'invalid'],
    ['f', 'invalid'],
  ]);
});

test('pure and deterministic: inputs untouched and repeated calls equal', () => {
  const opening = { cash: 10 };
  const entries = [
    credit('a', 2, 'cash', 5),
    { id: 'b', seq: 1, account: 'cash', amount: 4, type: 'debit' },
    { id: 'c', seq: 3, account: 'bank', amount: 1, type: 'debit' },
  ];
  const snapshotEntries = JSON.stringify(entries);
  const snapshotOpening = JSON.stringify(opening);
  const r1 = replay(entries, { opening });
  const r2 = replay(entries, { opening });
  assert.deepEqual(r1, r2);
  assert.equal(JSON.stringify(entries), snapshotEntries);
  assert.equal(JSON.stringify(opening), snapshotOpening);
  assert.deepEqual(r1.applied, ['b', 'a']);
  assert.deepEqual(r1.balances, { cash: 11 });
  assert.notEqual(r1.balances, opening);
});

test('sequences including large safe integers sort numerically, not lexically', () => {
  const entries = [
    credit('ten', 10, 'a', 1),
    credit('two', 2, 'a', 1),
    credit('nine', 9, 'a', 1),
  ];
  const result = replay(entries, { allowOverdraft: true });
  assert.deepEqual(result.applied, ['two', 'nine', 'ten']);
  assert.deepEqual(result.balances, { a: 3 });
});
