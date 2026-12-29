// Replay ledger entries according to README.md.
const hasOwn = (object, key) => Object.prototype.hasOwnProperty.call(object, key);

function defineOwn(object, key, value) {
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
    typeof entry.id === 'string' &&
    entry.id.length > 0 &&
    Number.isSafeInteger(entry.seq) &&
    entry.seq >= 0 &&
    typeof entry.account === 'string' &&
    entry.account.length > 0 &&
    Number.isSafeInteger(entry.amount) &&
    entry.amount > 0 &&
    (entry.type === 'credit' || entry.type === 'debit')
  );
}

function invalidEntryId(entry) {
  if (
    entry !== null &&
    typeof entry === 'object' &&
    typeof entry.id === 'string' &&
    entry.id.length > 0
  ) {
    return entry.id;
  }
  return null;
}

export function replay(entries, options = {}) {
  if (!Array.isArray(entries)) {
    throw new TypeError('entries must be an array');
  }
  if (options === null || typeof options !== 'object' || Array.isArray(options)) {
    throw new TypeError('options must be an object');
  }

  const opening = options.opening === undefined ? {} : options.opening;
  if (opening === null || typeof opening !== 'object' || Array.isArray(opening)) {
    throw new TypeError('options.opening must be a non-array object');
  }

  const openingEntries = [];
  for (const key of Object.keys(opening)) {
    const value = opening[key];
    if (!Number.isSafeInteger(value) || value < 0) {
      throw new TypeError('opening balances must be non-negative safe integers');
    }
    openingEntries.push([key, value]);
  }

  const allowOverdraft = options.allowOverdraft === true;
  const skipped = [];
  const valid = [];

  for (let index = 0; index < entries.length; index += 1) {
    const entry = entries[index];
    if (!isValidEntry(entry)) {
      skipped.push({ id: invalidEntryId(entry), reason: 'invalid' });
      continue;
    }
    valid.push({ entry, index });
  }

  // Sorting is stable: equal seq values keep their original input order.
  valid.sort((a, b) => {
    if (a.entry.seq !== b.entry.seq) return a.entry.seq < b.entry.seq ? -1 : 1;
    return a.index - b.index;
  });

  const balances = {};
  for (const [key, value] of openingEntries) {
    defineOwn(balances, key, value);
  }

  const seen = new Set();
  const applied = [];

  for (const { entry } of valid) {
    const { id, account, amount, type } = entry;

    if (seen.has(id)) {
      skipped.push({ id, reason: 'duplicate' });
      continue;
    }
    seen.add(id);

    const current = hasOwn(balances, account) ? balances[account] : 0;
    if (type === 'debit') {
      if (current < amount && !allowOverdraft) {
        skipped.push({ id, reason: 'insufficient' });
        continue;
      }
      defineOwn(balances, account, current - amount);
    } else {
      defineOwn(balances, account, current + amount);
    }
    applied.push(id);
  }

  return { balances, applied, skipped };
}
