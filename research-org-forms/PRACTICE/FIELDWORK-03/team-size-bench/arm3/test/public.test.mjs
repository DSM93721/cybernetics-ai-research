import test from 'node:test';
import assert from 'node:assert/strict';
import { replay } from '../src/ledger.mjs';

const reasons = (result, id) => result.skipped.filter((x) => x.id === id).map((x) => x.reason).sort();

test('processes valid entries by seq, not input order', () => {
  const opening = { cash: 100 };
  const entries = [
    { id: 'd1', seq: 2, type: 'debit', account: 'cash', amount: 30 },
    { id: 'c1', seq: 1, type: 'credit', account: 'bank', amount: 50 },
    { id: 'd2', seq: 3, type: 'debit', account: 'bank', amount: 80 },
  ];
  const result = replay(entries, { opening });
  assert.deepEqual(result.applied, ['c1', 'd1']);
  assert.deepEqual(result.balances, { cash: 70, bank: 50 });
  assert.deepEqual(reasons(result, 'd2'), ['insufficient']);
  assert.deepEqual(entries.map((e) => e.id), ['d1', 'c1', 'd2']);
  assert.deepEqual(opening, { cash: 100 });
});

test('keeps the first occurrence of a duplicate id', () => {
  const entries = [
    { id: 'x', seq: 1, type: 'credit', account: 'cash', amount: 10 },
    { id: 'x', seq: 2, type: 'credit', account: 'cash', amount: 5 },
  ];
  const result = replay(entries);
  assert.deepEqual(result.applied, ['x']);
  assert.deepEqual(result.balances, { cash: 10 });
  assert.deepEqual(reasons(result, 'x'), ['duplicate']);
});

test('skips insufficient debits unless allowOverdraft is true', () => {
  const entries = [{ id: 'd', seq: 1, type: 'debit', account: 'cash', amount: 50 }];
  const blocked = replay(entries, { opening: { cash: 20 } });
  assert.deepEqual(blocked.applied, []);
  assert.deepEqual(blocked.balances, { cash: 20 });
  assert.deepEqual(reasons(blocked, 'd'), ['insufficient']);
  const allowed = replay(entries, { opening: { cash: 20 }, allowOverdraft: true });
  assert.deepEqual(allowed.applied, ['d']);
  assert.deepEqual(allowed.balances, { cash: -30 });
});

test('skips invalid entries without creating balances or reserving ids', () => {
  const entries = [
    { id: '', seq: 1, type: 'credit', account: 'cash', amount: 10 },
    { id: 'bad-amt', seq: 2, type: 'credit', account: 'cash', amount: 0 },
    { id: 'bad-seq', seq: -1, type: 'credit', account: 'cash', amount: 10 },
    { id: 'good', seq: 3, type: 'credit', account: 'cash', amount: 7 },
  ];
  const result = replay(entries);
  assert.deepEqual(result.applied, ['good']);
  assert.deepEqual(result.balances, { cash: 7 });
  assert.deepEqual(reasons(result, null), ['invalid']);
  assert.deepEqual(reasons(result, 'bad-amt'), ['invalid']);
  assert.deepEqual(reasons(result, 'bad-seq'), ['invalid']);
  assert.deepEqual(reasons(result, 'good'), []);
});
