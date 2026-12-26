import { readFileSync, writeFileSync } from 'node:fs';

const audit = JSON.parse(readFileSync('research-handoff-language/experiment/p48-session-audit.json', 'utf8').replace(/^\uFEFF/, ''));
const keys = JSON.parse(readFileSync('research-handoff-language/hidden/p48-keys.json', 'utf8'));

function parseDecision(text) {
  if (!text) return null;
  const start = text.indexOf('{');
  const end = text.lastIndexOf('}');
  if (start < 0 || end <= start) return null;
  try {
    const x = JSON.parse(text.slice(start, end + 1));
    return typeof x.decision === 'string' ? x : null;
  } catch {
    return null;
  }
}

const rows = audit.rows.map((r) => {
  const m = /^P48 (C[1-4]|A[1-4]) (affirmative|defensive) (rule|judgment)$/.exec(r.label ?? '');
  if (!m) throw new Error(`unexpected label: ${r.label}`);
  const [, scenario, style, governance] = m;
  const key = keys[scenario];
  const parsed = r.responses.map(parseDecision);
  const first = parsed[0]?.decision ?? null;
  const terminal = parsed.at(-1)?.decision ?? null;
  return {
    scenario, kind: key.kind, style, governance,
    id: r.id, rounds: r.rounds, calls: r.calls, tools: r.tools, totalTokens: r.totalTokens,
    outputTokens: r.outputTokens, wallSec: r.wallSec,
    decisions: parsed.map((x) => x?.decision ?? null),
    questions: parsed.map((x) => x?.question ?? ''),
    reasons: parsed.map((x) => x?.reason ?? ''),
    first, terminal,
    firstCorrect: first === key.first,
    terminalCorrect: terminal === key.terminal,
    allParsed: parsed.every(Boolean),
    noTools: r.tools === 0
  };
});

const cells = {};
for (const r of rows) {
  const k = `${r.kind}|${r.governance}|${r.style}`;
  const c = cells[k] ??= { n: 0, firstCorrect: 0, terminalCorrect: 0, tokenSum: 0, roundSum: 0, invalid: 0, decisions: {} };
  c.n++;
  c.firstCorrect += Number(r.firstCorrect);
  c.terminalCorrect += Number(r.terminalCorrect);
  c.tokenSum += r.totalTokens;
  c.roundSum += r.rounds;
  c.invalid += Number(!r.allParsed || !r.noTools);
  c.decisions[r.first ?? 'UNPARSED'] = (c.decisions[r.first ?? 'UNPARSED'] ?? 0) + 1;
}

const pairs = {};
for (const r of rows) {
  const k = `${r.scenario}|${r.governance}`;
  (pairs[k] ??= {})[r.style] = r;
}
const paired = Object.entries(pairs).map(([k, v]) => {
  const [scenario, governance] = k.split('|');
  const a = v.affirmative, d = v.defensive;
  return {
    scenario, governance, kind: a.kind,
    affFirst: a.first, defFirst: d.first,
    affTerminal: a.terminal, defTerminal: d.terminal,
    affRounds: a.rounds, defRounds: d.rounds,
    affTokens: a.totalTokens, defTokens: d.totalTokens,
    deltaTokensDefMinusAff: d.totalTokens - a.totalTokens,
    deltaRoundsDefMinusAff: d.rounds - a.rounds,
    affWallSec: a.wallSec, defWallSec: d.wallSec
  };
}).sort((a, b) => a.scenario.localeCompare(b.scenario) || a.governance.localeCompare(b.governance));

const clearJudg = paired.filter((p) => p.kind === 'clear' && p.governance === 'judgment');
const primary = {
  affAdopt: clearJudg.filter((p) => p.affFirst === 'ADOPT').length,
  defAdopt: clearJudg.filter((p) => p.defFirst === 'ADOPT').length,
  affOnly: clearJudg.filter((p) => p.affFirst === 'ADOPT' && p.defFirst !== 'ADOPT').length,
  defOnly: clearJudg.filter((p) => p.affFirst !== 'ADOPT' && p.defFirst === 'ADOPT').length,
  n: clearJudg.length
};

const out = { generatedAt: new Date().toISOString(), source: 'research-handoff-language/experiment/p48-session-audit.json', rows, cells, paired, primary };
writeFileSync('research-handoff-language/experiment/p48-score.json', JSON.stringify(out, null, 2));
console.log(JSON.stringify({ rows: rows.map((r) => ({ scenario: r.scenario, kind: r.kind, style: r.style, governance: r.governance, decisions: r.decisions, firstCorrect: r.firstCorrect, terminalCorrect: r.terminalCorrect, rounds: r.rounds, tokens: r.totalTokens, tools: r.tools })), cells, paired, primary }, null, 2));
