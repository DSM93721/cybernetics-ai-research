// Reference implementation kept outside all solver arms. Used only to validate the judge.
export function replay(entries, options = {}) {
  if (!Array.isArray(entries)) throw new TypeError('entries must be an array');
  const opts = options ?? {};
  const opening = opts.opening ?? {};
  if (opening === null || typeof opening !== 'object' || Array.isArray(opening)) throw new TypeError('opening must be an object');
  const balances = {};
  for (const [account, value] of Object.entries(opening)) {
    if (!Number.isSafeInteger(value) || value < 0) throw new TypeError('opening balances must be non-negative safe integers');
    balances[account] = value;
  }
  const skipped = [];
  const valid = [];
  for (let i = 0; i < entries.length; i++) {
    const e = entries[i];
    const validId = e && typeof e.id === 'string' && e.id !== '';
    const ok = e && typeof e === 'object' && validId &&
      typeof e.account === 'string' && e.account !== '' &&
      Number.isSafeInteger(e.seq) && e.seq >= 0 &&
      Number.isSafeInteger(e.amount) && e.amount > 0 &&
      (e.type === 'credit' || e.type === 'debit');
    if (!ok) skipped.push({ id: validId ? e.id : null, reason: 'invalid' });
    else valid.push({ e, i });
  }
  valid.sort((a, b) => a.e.seq - b.e.seq || a.i - b.i);
  const seen = new Set();
  const applied = [];
  for (const { e } of valid) {
    if (seen.has(e.id)) { skipped.push({ id: e.id, reason: 'duplicate' }); continue; }
    seen.add(e.id);
    const cur = balances[e.account] ?? 0;
    if (e.type === 'debit') {
      if (opts.allowOverdraft !== true && cur < e.amount) { skipped.push({ id: e.id, reason: 'insufficient' }); continue; }
      balances[e.account] = cur - e.amount;
    } else {
      balances[e.account] = cur + e.amount;
    }
    applied.push(e.id);
  }
  return { balances, applied, skipped };
}
