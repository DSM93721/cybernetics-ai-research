// Ledger replay. See README.md for the specification.

const hasOwn = (obj, key) => Object.prototype.hasOwnProperty.call(obj, key);

// Define an own enumerable data property even for keys such as "__proto__".
function setOwn(obj, key, value) {
  Object.defineProperty(obj, key, {
    value,
    writable: true,
    enumerable: true,
    configurable: true,
  });
}

const isNonEmptyString = (value) => typeof value === 'string' && value.length > 0;
const isNonNegativeSafeInteger = (value) =>
  typeof value === 'number' && Number.isSafeInteger(value) && value >= 0;
const isPositiveSafeInteger = (value) =>
  typeof value === 'number' && Number.isSafeInteger(value) && value > 0;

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

  const opts = options ?? {};
  const opening = opts.opening === undefined ? {} : opts.opening;

  if (opening === null || typeof opening !== 'object' || Array.isArray(opening)) {
    throw new TypeError('options.opening must be a plain object mapping accounts to balances');
  }

  const balances = {};
  for (const [account, value] of Object.entries(opening)) {
    if (!isNonNegativeSafeInteger(value)) {
      throw new TypeError(`opening balance for "${account}" must be a non-negative safe integer`);
    }
    setOwn(balances, account, value === 0 ? 0 : value);
  }

  const allowOverdraft = opts.allowOverdraft === true;
  const seen = new Set();
  const applied = [];
  const skipped = [];

  // 1. Filter out invalid entries first; they neither reserve ids nor get sorted.
  const valid = [];
  for (let index = 0; index < entries.length; index += 1) {
    const entry = entries[index];
    if (isValidEntry(entry)) {
      valid.push({ entry, index });
    } else {
      const rawId = entry === null || entry === undefined ? undefined : entry.id;
      skipped.push({
        id: isNonEmptyString(rawId) ? rawId : null,
        reason: 'invalid',
      });
    }
  }

  // 2. Stable sort by seq ascending; ties keep input order.
  valid.sort((a, b) => {
    if (a.entry.seq < b.entry.seq) return -1;
    if (a.entry.seq > b.entry.seq) return 1;
    return a.index - b.index;
  });

  // 3. Process in sorted order.
  for (const { entry } of valid) {
    const { id, account, amount, type } = entry;

    if (seen.has(id)) {
      skipped.push({ id, reason: 'duplicate' });
      continue;
    }
    seen.add(id);

    if (type === 'credit') {
      const current = hasOwn(balances, account) ? balances[account] : 0;
      setOwn(balances, account, current + amount);
      applied.push(id);
      continue;
    }

    // debit
    const current = hasOwn(balances, account) ? balances[account] : 0;
    if (current < amount && !allowOverdraft) {
      skipped.push({ id, reason: 'insufficient' });
      continue;
    }
    setOwn(balances, account, current - amount);
    applied.push(id);
  }

  return { balances, applied, skipped };
}
