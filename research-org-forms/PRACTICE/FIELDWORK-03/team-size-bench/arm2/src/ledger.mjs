// Ledger replay: see README.md for the full specification.

const hasOwn = (object, key) => Object.prototype.hasOwnProperty.call(object, key);

const isNonEmptyString = (value) => typeof value === 'string' && value.length > 0;

const isNonNegativeSafeInteger = (value) => Number.isSafeInteger(value) && value >= 0;

const isPositiveSafeInteger = (value) => Number.isSafeInteger(value) && value > 0;

// Define an own enumerable data property. This keeps account names such as
// "__proto__" safe on a normal (non-null-prototype) result object.
function setOwn(object, key, value) {
  Object.defineProperty(object, key, {
    value,
    enumerable: true,
    writable: true,
    configurable: true,
  });
}

function isValidEntry(entry) {
  return (
    entry !== null &&
    typeof entry === 'object' &&
    isNonEmptyString(entry.id) &&
    isNonNegativeSafeInteger(entry.seq) &&
    isNonEmptyString(entry.account) &&
    isPositiveSafeInteger(entry.amount) &&
    (entry.type === 'credit' || entry.type === 'debit')
  );
}

export function replay(entries, options = {}) {
  if (!Array.isArray(entries)) {
    throw new TypeError('entries must be an array');
  }

  const opts = options === null || options === undefined ? {} : options;

  const opening = opts.opening === undefined ? {} : opts.opening;
  if (opening === null || typeof opening !== 'object' || Array.isArray(opening)) {
    throw new TypeError('options.opening must be a non-array object');
  }

  const openingAccounts = Object.keys(opening);
  for (const account of openingAccounts) {
    if (!isNonNegativeSafeInteger(opening[account])) {
      throw new TypeError(`options.opening[${JSON.stringify(account)}] must be a non-negative safe integer`);
    }
  }

  const allowOverdraft = opts.allowOverdraft === true;

  // The result is a fresh plain object seeded with every opening account.
  const balances = {};
  for (const account of openingAccounts) {
    // Normalize -0 to 0: both are accepted as the integer zero.
    setOwn(balances, account, opening[account] === 0 ? 0 : opening[account]);
  }

  // Validate every entry first: invalid entries never reserve ids and never
  // take part in sorting or balance computation.
  const valid = [];
  const skipped = [];
  for (let index = 0; index < entries.length; index += 1) {
    const entry = entries[index];
    if (!isValidEntry(entry)) {
      const rawId = entry === null || entry === undefined ? undefined : entry.id;
      skipped.push({ id: isNonEmptyString(rawId) ? rawId : null, reason: 'invalid' });
      continue;
    }
    valid.push({
      id: entry.id,
      seq: entry.seq,
      account: entry.account,
      amount: entry.amount,
      type: entry.type,
      index,
    });
  }

  // Sort by seq ascending; ties keep their input order (stable).
  valid.sort((a, b) => {
    if (a.seq !== b.seq) return a.seq < b.seq ? -1 : 1;
    return a.index - b.index;
  });

  const seen = new Set();
  const applied = [];

  for (const entry of valid) {
    // The first valid occurrence of an id claims it, even if that occurrence
    // is later skipped for insufficient funds.
    if (seen.has(entry.id)) {
      skipped.push({ id: entry.id, reason: 'duplicate' });
      continue;
    }
    seen.add(entry.id);

    const current = hasOwn(balances, entry.account) ? balances[entry.account] : 0;

    if (entry.type === 'credit') {
      setOwn(balances, entry.account, current + entry.amount);
      applied.push(entry.id);
      continue;
    }

    if (current < entry.amount && !allowOverdraft) {
      skipped.push({ id: entry.id, reason: 'insufficient' });
      continue;
    }

    setOwn(balances, entry.account, current - entry.amount);
    applied.push(entry.id);
  }

  return { balances, applied, skipped };
}
