// C02b-0: finite-table audit of C02a's V_O statement against Ashby's 11/5.
// A table has rows = disturbances, columns = regulator responses, cells = outcomes.

export function distinctCount(xs) {
  return new Set(xs).size;
}

export function columnDistinct(table) {
  const cols = table[0].length;
  for (let c = 0; c < cols; c++) {
    if (distinctCount(table.map((row) => row[c])) !== table.length) return false;
  }
  return true;
}

export function regulatorExists(table, acceptable) {
  return table.every((row) => row.some((outcome) => acceptable.has(outcome)));
}

// The rule currently written in C02A: V_O is the observer's distinction of
// disturbance classes, so K_O = K_D whenever the observer sees every class.
export function c02aCriterion(table) {
  const KD = table.length;
  const KR = table[0].length;
  return { KD, KR, KO: KD, pass: KD >= KD / KR };
}

// Ashby 11/5: if each column has no repeated outcome, any strategy that picks
// one cell per row selects at least |D|/|R| distinct outcomes. If all selected
// outcomes must lie in the acceptable set A, a necessary condition is
// |A| >= |D|/|R| (and columns must be distinct for this counting bound).
export function ashbyNecessary(table, acceptable) {
  const KD = table.length;
  const KR = table[0].length;
  const KA = acceptable.size;
  return {
    KD, KR, KA,
    columnDistinct: columnDistinct(table),
    pass: columnDistinct(table) ? KA >= KD / KR : null,
  };
}

export function allStrategies(table, acceptable) {
  const chosen = [];
  function walk(d) {
    if (d === table.length) {
      const outcomes = table.map((row, i) => row[chosen[i]]);
      chosen.push(outcomes);
      chosen.pop();
      return;
    }
    for (let r = 0; r < table[0].length; r++) {
      chosen[d] = r;
      walk(d + 1);
    }
  }
  walk(0);
  return chosen.filter((outcomes) => outcomes.every((o) => acceptable.has(o)));
}
