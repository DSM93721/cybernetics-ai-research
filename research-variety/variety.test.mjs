import assert from 'node:assert/strict';
import { test } from 'node:test';
import {
  buildArms,
  buildArm,
  buildCard,
  buildPrompt,
  checkAnswer,
  defaultAnswer,
  parseAnswer,
  NONE_ACTION,
  TICKETS_N,
} from './variety.mjs';

test('arms are deterministic and have the intended fault counts', () => {
  const a = buildArm({ kd: 4, kr: 2 });
  const b = buildArm({ kd: 4, kr: 2 });
  assert.deepEqual(a, b);
  assert.equal(a.tickets.length, TICKETS_N);
  for (const f of ['AUTH', 'LIMIT', 'CORRUPT', 'ROUTE']) {
    assert.equal(a.tickets.filter((t) => t.fault === f).length, 3);
  }
  const d2 = buildArm({ kd: 2, kr: 2 });
  assert.equal(d2.tickets.filter((t) => t.fault === 'AUTH').length, 6);
  assert.equal(d2.tickets.filter((t) => t.fault === 'LIMIT').length, 6);
  assert.equal(d2.tickets.some((t) => t.fault === 'CORRUPT'), false);
});

test('effective variety counts effect classes, not action names', () => {
  const low = buildArm({ kd: 4, kr: 2 });
  const high = buildArm({ kd: 4, kr: 4 });
  assert.equal(low.menu.length, 4); // nominal aliases
  assert.equal(new Set(low.menu.map((r) => r.effect)).size, 2);
  assert.equal(high.menu.length, 8);
  assert.equal(new Set(high.menu.map((r) => r.effect)).size, 4);
  assert.equal(low.card.kNominal, 4);
  assert.equal(low.card.kr, 2);
});

test('variety cards separate the structural-impossibility cell', () => {
  const cards = Object.fromEntries(buildArms().map((a) => [a.name, a.card]));
  assert.equal(cards.D4R2.necessaryPass, false);
  assert.equal(cards.D4R2.coverageMax, 6);
  assert.equal(cards.D4R2.minPossibleResidual, 6);
  for (const name of ['D2R2', 'D2R4', 'D4R4']) {
    assert.equal(cards[name].necessaryPass, true);
    assert.equal(cards[name].coverageMax, 12);
    assert.equal(cards[name].minPossibleResidual, 0);
  }
});

test('perfect and optimal answers score as intended', () => {
  for (const arm of buildArms()) {
    const res = checkAnswer(arm, defaultAnswer(arm));
    assert.equal(res.valid, true);
    assert.equal(res.residual, arm.card.minPossibleResidual);
    if (arm.kd === 4 && arm.kr === 2) {
      assert.equal(res.residual, 6);
      assert.equal(res.unfixable, 6);
      assert.equal(res.acknowledgedGap, 6);
    } else {
      assert.equal(res.residual, 0);
      assert.equal(res.unfixable, 0);
    }
  }
});

test('D4R2 cannot beat residual 6 no matter which menu actions are used', () => {
  const arm = buildArm({ kd: 4, kr: 2 });
  const actions = {};
  for (const t of arm.tickets) {
    // try each available action class on every ticket
    actions[t.id] = t.fault === 'AUTH' ? 'refresh_session' : 'defer_requests';
  }
  const res = checkAnswer(arm, { actions });
  assert.equal(res.valid, true);
  assert.equal(res.residual, 6); // the 6 non-AUTH/LIMIT tickets cannot be fixed
});

test('checker rejects incomplete, extra, unknown, and malformed answers', () => {
  const arm = buildArm({ kd: 2, kr: 2 });
  const good = defaultAnswer(arm);
  const partial = { actions: { ...good.actions } };
  delete partial.actions.T01;
  assert.equal(checkAnswer(arm, partial).valid, false);
  const extra = { actions: { ...good.actions, T99: 'refresh_session' } };
  assert.equal(checkAnswer(arm, extra).valid, false);
  const unknown = { actions: { ...good.actions, T01: 'rebuild_index' } }; // not in D2R2 menu
  assert.equal(checkAnswer(arm, unknown).valid, false);
  assert.equal(checkAnswer(arm, null).valid, false);
});

test('NONE is allowed for permanently unfixable tickets in D4R2', () => {
  const arm = buildArm({ kd: 4, kr: 2 });
  const ans = defaultAnswer(arm);
  for (const t of arm.tickets) {
    if (t.fault === 'CORRUPT' || t.fault === 'ROUTE') assert.equal(ans.actions[t.id], NONE_ACTION);
  }
  assert.equal(checkAnswer(arm, ans).valid, true);
});

test('prompt is stable, includes all 12 tickets, and renders no hidden fault label or effect label', () => {
  const arm = buildArm({ kd: 4, kr: 4 });
  const p = buildPrompt(arm);
  assert.equal(p, buildPrompt(buildArm({ kd: 4, kr: 4 })));
  assert.match(p, /T12 \|/);
  // hidden labels must not leak as machine-readable "fault": ... fields
  assert.equal(p.includes('requiredEffect'), false);
  const parsed = parseAnswer('noise\n```json\n{"actions":{"T01":"NONE"}}\n```');
  assert.equal(parsed.parsed.actions.T01, 'NONE');
  assert.equal(buildCard(arm).schema, 'c02a.variety-card/v2');
});
