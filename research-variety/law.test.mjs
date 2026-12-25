import assert from 'node:assert/strict';
import { test } from 'node:test';
import {
  ashbyNecessary,
  c02aCriterion,
  columnDistinct,
  regulatorExists,
} from './law.mjs';

test('counterexample: 4 disturbances, 1 response, only one acceptable outcome', () => {
  const table = [['ok'], ['e1'], ['e2'], ['e3']];
  const acceptable = new Set(['ok']);
  assert.equal(columnDistinct(table), true);
  assert.equal(regulatorExists(table, acceptable), false);
  assert.equal(c02aCriterion(table).pass, true); // vacuous: 4 >= 4/1
  assert.equal(ashbyNecessary(table, acceptable).pass, false); // 1 >= 4 false
});

test('counterexample: 4x2, distinct columns, only one acceptable outcome', () => {
  const table = [
    ['ok', 'a'],
    ['b', 'ok'],
    ['c', 'd'],
    ['e', 'f'],
  ];
  const acceptable = new Set(['ok']);
  assert.equal(columnDistinct(table), true);
  assert.equal(regulatorExists(table, acceptable), false);
  assert.equal(c02aCriterion(table).pass, true); // 4 >= 2
  assert.equal(ashbyNecessary(table, acceptable).pass, false); // 1 >= 2 false
});

test('possible: 4x4 diagonal, single acceptable outcome', () => {
  const table = [
    ['ok', 'a', 'b', 'c'],
    ['d', 'ok', 'e', 'f'],
    ['g', 'h', 'ok', 'i'],
    ['j', 'k', 'l', 'ok'],
  ];
  const acceptable = new Set(['ok']);
  assert.equal(columnDistinct(table), true);
  assert.equal(regulatorExists(table, acceptable), true);
  assert.equal(ashbyNecessary(table, acceptable).pass, true); // 1 >= 1
});

test('allowed outcome variety 2: 4x2 can regulate when A has size 2', () => {
  const table = [
    ['ok1', 'x1'],
    ['x2', 'ok2'],
    ['ok1', 'x3'],
    ['x4', 'ok2'],
  ];
  // This table repeats ok1/ok2 within columns, so just exercise existence;
  // the distinct-column version is checked below.
  assert.equal(columnDistinct(table), false);
  assert.equal(regulatorExists(table, new Set(['ok1', 'ok2'])), true);
  const distinct = [
    ['ok1', 'a'],
    ['b', 'ok2'],
    ['ok1c', 'c'],
    ['d', 'ok2c'],
  ];
  assert.equal(columnDistinct(distinct), true);
  assert.equal(regulatorExists(distinct, new Set(['ok1', 'ok2', 'ok1c', 'ok2c'])), true);
  assert.equal(ashbyNecessary(distinct, new Set(['ok1', 'ok2', 'ok1c', 'ok2c'])).pass, true);
});

test('C02a criterion is vacuous for every nonempty response set', () => {
  for (let KD = 1; KD <= 16; KD++) {
    for (let KR = 1; KR <= 16; KR++) {
      const table = Array.from({ length: KD }, () => Array(KR).fill('.'));
      assert.equal(c02aCriterion(table).pass, true);
    }
  }
});
