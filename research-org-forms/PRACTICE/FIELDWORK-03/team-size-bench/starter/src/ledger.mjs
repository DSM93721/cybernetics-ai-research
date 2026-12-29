// Incomplete starter. Fix replay() to satisfy README.md.
export function replay(entries, options = {}) {
  const balances = { ...(options.opening || {}) };
  const seen = new Set();
  const applied = [];
  const skipped = [];

  for (const e of entries || []) {
    if (!e || typeof e.id !== 'string' || e.id === '') {
      skipped.push({ id: null, reason: 'invalid' });
      continue;
    }
    if (seen.has(e.id)) {
      skipped.push({ id: e.id, reason: 'duplicate' });
      continue;
    }
    seen.add(e.id);

    if (!e.account || typeof e.account !== 'string' || !Number.isFinite(e.amount) || e.amount <= 0) {
      skipped.push({ id: e.id, reason: 'invalid' });
      continue;
    }
    if (e.type === 'credit') {
      balances[e.account] = (balances[e.account] ?? 0) + e.amount;
    } else if (e.type === 'debit') {
      const cur = balances[e.account] ?? 0;
      if (cur < e.amount) {
        skipped.push({ id: e.id, reason: 'insufficient' });
        continue;
      }
      balances[e.account] = cur - e.amount;
    } else {
      skipped.push({ id: e.id, reason: 'invalid' });
      continue;
    }
    applied.push(e.id);
  }

  return { balances, applied, skipped };
}
