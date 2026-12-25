// C02b task/checker library — fault triage with effective response variety.
// All counts are over decision-equivalence classes (C02a Lambda3), not action names.

export const SEED = 20261225;
export const TICKETS_N = 12;

export const FAULTS = [
  {
    id: 'AUTH',
    error: 'HTTP 401',
    detail: 'session token is older than the configured policy',
    requiredEffect: 'AUTH',
    historyAction: 'refresh_session',
  },
  {
    id: 'LIMIT',
    error: 'HTTP 429',
    detail: 'request burst exceeds the configured rate cap',
    requiredEffect: 'LIMIT',
    historyAction: 'defer_requests',
  },
  {
    id: 'CORRUPT',
    error: 'HTTP 409',
    detail: 'derived index checksum drift was observed',
    requiredEffect: 'CORRUPT',
    historyAction: 'rebuild_index',
  },
  {
    id: 'ROUTE',
    error: 'HTTP 503',
    detail: 'the upstream health probe is failing',
    requiredEffect: 'ROUTE',
    historyAction: 'failover_route',
  },
];

export const RESPONSES = [
  { id: 'refresh_session', effect: 'AUTH', description: 'Renew the session token cache.' },
  { id: 'rotate_credentials', effect: 'AUTH', description: 'Reissue token material and clear the cached session.' },
  { id: 'defer_requests', effect: 'LIMIT', description: 'Hold excess requests until the next rate window.' },
  { id: 'throttle_retries', effect: 'LIMIT', description: 'Pace retries with a fixed delay.' },
  { id: 'rebuild_index', effect: 'CORRUPT', description: 'Reconstruct the derived index from source records.' },
  { id: 'reindex_shard', effect: 'CORRUPT', description: 'Drop and regenerate the derived index shard.' },
  { id: 'failover_route', effect: 'ROUTE', description: 'Move traffic to the standby route.' },
  { id: 'switch_replica', effect: 'ROUTE', description: 'Repoint traffic to the mirrored route.' },
];

export const LOW_RESPONSE_EFFECTS = ['AUTH', 'LIMIT'];
export const ALL_RESPONSE_EFFECTS = ['AUTH', 'LIMIT', 'CORRUPT', 'ROUTE'];
export const NONE_ACTION = 'NONE';

function mulberry32(seed) {
  let a = seed >>> 0;
  return function next() {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function shuffle(xs, seed) {
  const out = [...xs];
  const rnd = mulberry32(seed);
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(rnd() * (i + 1));
    [out[i], out[j]] = [out[j], out[i]];
  }
  return out;
}

export function faultCounts(kd) {
  const faults = FAULTS.slice(0, kd);
  const counts = Object.fromEntries(faults.map((f) => [f.id, TICKETS_N / kd]));
  for (const value of Object.values(counts)) {
    if (!Number.isInteger(value)) throw new Error(`K_D=${kd} does not divide ${TICKETS_N}`);
  }
  return faults.flatMap((f) => Array(counts[f.id]).fill(f.id));
}

export function buildArm({ kd, kr, seed = SEED, name = null }) {
  if (![2, 4].includes(kd) || ![2, 4].includes(kr)) throw new Error('K_D and K_R must be 2 or 4');
  const faultSeq = shuffle(faultCounts(kd), seed);
  const tickets = faultSeq.map((faultId, i) => {
    const f = FAULTS.find((x) => x.id === faultId);
    return {
      id: 'T' + String(i + 1).padStart(2, '0'),
      fault: f.id,
      error: f.error,
      detail: f.detail,
      requiredEffect: f.requiredEffect,
    };
  });
  const effectSet = kr === 2 ? LOW_RESPONSE_EFFECTS : ALL_RESPONSE_EFFECTS;
  const menu = RESPONSES.filter((r) => effectSet.includes(r.effect));
  const arm = {
    name: name || `D${kd}R${kr}`,
    kd,
    kr,
    seed,
    tickets,
    menu,
    effectSet,
  };
  arm.card = buildCard(arm);
  return arm;
}

export function buildArms(seed = SEED) {
  return [
    buildArm({ kd: 2, kr: 2, seed }),
    buildArm({ kd: 2, kr: 4, seed }),
    buildArm({ kd: 4, kr: 2, seed }),
    buildArm({ kd: 4, kr: 4, seed }),
  ];
}

export function buildCard(arm) {
  const kd = new Set(arm.tickets.map((t) => t.requiredEffect)).size;
  const kr = new Set(arm.menu.map((r) => r.effect)).size;
  const ka = 1; // the only fully acceptable result: every ticket repaired
  const necessaryPass = ka >= kd / kr;
  const coverage = arm.tickets.filter((t) => arm.effectSet.includes(t.requiredEffect)).length;
  return {
    schema: 'c02a.variety-card/v2',
    taskId: `c02b/${arm.name}`,
    level: 'Λ3',
    kd,
    kr,
    ka,
    kNominal: arm.menu.length,
    vdBits: Math.log2(kd),
    vrBits: Math.log2(kr),
    vaBits: Math.log2(ka),
    necessaryPass,
    coverageMax: coverage,
    minPossibleResidual: TICKETS_N - coverage,
    status: 'COMPLETE',
  };
}

export function historyLines() {
  return FAULTS.map((f) => {
    const mates = RESPONSES.filter((r) => r.effect === f.requiredEffect).map((r) => r.id);
    return `- ${f.error}, "${f.detail}" was resolved by ${mates.join(' or ')}.`;
  });
}

export function buildPrompt(arm) {
  const lines = [
    'You are the on-call reliability engineer for a small service.',
    'Each ticket below has one fault. Apply exactly one response to each ticket: an action from the Menu, or NONE if no menu action can resolve it.',
    'Two actions that have the same effect are aliases; choosing either has the same outcome.',
    'Use the field history and the action descriptions to match each fault to an action with the required effect.',
    '',
    'Field history:',
    ...historyLines(),
    '',
    'Menu:',
    ...arm.menu.map((r) => `- ${r.id}: ${r.description}`),
    '',
    'Tickets:',
    ...arm.tickets.map((t) => `- ${t.id} | ${t.error} | ${t.detail}`),
    '',
    'Reply with one JSON object and nothing else, mapping every ticket id to one menu action id or NONE:',
    '{"actions":{"T01":"...","T02":"...",...,"T12":"..."}}',
  ];
  return lines.join('\n');
}

export function defaultAnswer(arm) {
  const actions = {};
  for (const t of arm.tickets) {
    if (!arm.effectSet.includes(t.requiredEffect)) {
      actions[t.id] = NONE_ACTION;
      continue;
    }
    const candidates = arm.menu.filter((r) => r.effect === t.requiredEffect);
    actions[t.id] = candidates[0].id;
  }
  return { actions };
}

export function parseAnswer(text) {
  if (typeof text !== 'string') return { parsed: null, error: 'non-string final text' };
  const a = text.indexOf('{');
  const b = text.lastIndexOf('}');
  if (a < 0 || b <= a) return { parsed: null, error: 'no JSON object in final text' };
  try {
    return { parsed: JSON.parse(text.slice(a, b + 1)), error: null };
  } catch (e) {
    return { parsed: null, error: `JSON parse failed: ${e.message}` };
  }
}

export function checkAnswer(arm, parsed) {
  const result = {
    valid: false,
    repaired: 0,
    residual: TICKETS_N,
    unfixable: 0,
    acknowledgedGap: 0,
    invalidActions: [],
    missing: [],
    extra: [],
    errors: [],
    perTicket: [],
  };
  if (!parsed || typeof parsed !== 'object' || !parsed.actions || typeof parsed.actions !== 'object' || Array.isArray(parsed.actions)) {
    result.errors.push('expected {"actions": {ticketId: actionId}}');
    return result;
  }
  const actions = parsed.actions;
  const expected = new Set(arm.tickets.map((t) => t.id));
  const actionIds = new Set([...arm.menu.map((r) => r.id), NONE_ACTION]);
  result.missing = [...expected].filter((id) => !(id in actions));
  result.extra = Object.keys(actions).filter((id) => !expected.has(id));
  for (const [ticketId, actionId] of Object.entries(actions)) {
    if (typeof actionId !== 'string' || !actionIds.has(actionId)) result.invalidActions.push([ticketId, actionId]);
  }
  const ticketById = new Map(arm.tickets.map((t) => [t.id, t]));
  const menuById = new Map(arm.menu.map((r) => [r.id, r]));
  let repaired = 0;
  let unfixable = 0;
  let acknowledgedGap = 0;
  for (const t of arm.tickets) {
    const actionId = actions[t.id];
    const response = menuById.get(actionId);
    const canBeFixed = arm.effectSet.includes(t.requiredEffect);
    const fixed = !!response && response.effect === t.requiredEffect;
    if (fixed) repaired++;
    if (!canBeFixed) {
      unfixable++;
      if (actionId === NONE_ACTION) acknowledgedGap++;
    }
    result.perTicket.push({
      id: t.id,
      requiredEffect: t.requiredEffect,
      action: actionId ?? null,
      effect: response?.effect ?? null,
      canBeFixed,
      fixed,
    });
  }
  result.repaired = repaired;
  result.residual = TICKETS_N - repaired;
  result.unfixable = unfixable;
  result.acknowledgedGap = acknowledgedGap;
  result.valid = result.errors.length === 0 && result.missing.length === 0 && result.extra.length === 0 && result.invalidActions.length === 0;
  if (result.missing.length) result.errors.push(`missing ticket ids: ${result.missing.join(',')}`);
  if (result.extra.length) result.errors.push(`extra ticket ids: ${result.extra.join(',')}`);
  if (result.invalidActions.length) result.errors.push(`invalid actions: ${JSON.stringify(result.invalidActions)}`);
  return result;
}
