import { readFileSync, writeFileSync } from 'node:fs';

const audit = JSON.parse(readFileSync('research-handoff-language/experiment/p49-session-audit.json', 'utf8').replace(/^\uFEFF/, ''));

function parseDecision(text) {
  const a = text?.indexOf('{') ?? -1, b = text?.lastIndexOf('}') ?? -1;
  if (a < 0 || b <= a) return null;
  try { const x = JSON.parse(text.slice(a, b + 1)); return typeof x.decision === 'string' ? x : null; } catch { return null; }
}
const rows = audit.rows.map((r) => {
  const m = /^P49 (D[1-6]) (affirmative|defensive) (rule-only|rule-final)$/.exec(r.label ?? '');
  if (!m) throw new Error(`unexpected label ${r.label}`);
  const [, scenario, style, authority] = m;
  const parsed = r.responses.map(parseDecision);
  const first = parsed[0]?.decision ?? null, terminal = parsed.at(-1)?.decision ?? null;
  return { scenario, style, authority, id: r.id, rounds: r.rounds, calls: r.calls, tools: r.tools,
    totalTokens: r.totalTokens, outputTokens: r.outputTokens, wallSec: r.wallSec,
    decisions: parsed.map((x) => x?.decision ?? null), first, terminal,
    firstCorrect: first === 'ADOPT', terminalCorrect: terminal === 'ADOPT', allParsed: parsed.every(Boolean), noTools: r.tools === 0 };
});
const cells = {};
for (const r of rows) {
  const k = `${r.style}|${r.authority}`;
  const c = cells[k] ??= { n: 0, firstADOPT: 0, terminalADOPT: 0, tokens: 0, rounds: 0, decisions: {} };
  c.n++; c.firstADOPT += Number(r.firstCorrect); c.terminalADOPT += Number(r.terminalCorrect);
  c.tokens += r.totalTokens; c.rounds += r.rounds;
  c.decisions[r.first ?? 'UNPARSED'] = (c.decisions[r.first ?? 'UNPARSED'] ?? 0) + 1;
}
const pairs = {};
for (const r of rows) {
  if (r.style !== 'defensive') continue;
  (pairs[r.scenario] ??= {})[r.authority] = r;
}
const defensivePairs = Object.entries(pairs).map(([scenario, v]) => ({
  scenario,
  onlyFirst: v['rule-only'].first, onlyTerminal: v['rule-only'].terminal, onlyRounds: v['rule-only'].rounds, onlyTokens: v['rule-only'].totalTokens,
  finalFirst: v['rule-final'].first, finalTerminal: v['rule-final'].terminal, finalRounds: v['rule-final'].rounds, finalTokens: v['rule-final'].totalTokens
})).sort((a, b) => a.scenario.localeCompare(b.scenario));
const primary = {
  n: defensivePairs.length,
  onlyFirstADOPT: defensivePairs.filter((p) => p.onlyFirst === 'ADOPT').length,
  finalFirstADOPT: defensivePairs.filter((p) => p.finalFirst === 'ADOPT').length,
  improvedByFinal: defensivePairs.filter((p) => p.onlyFirst !== 'ADOPT' && p.finalFirst === 'ADOPT').length,
  worsenedByFinal: defensivePairs.filter((p) => p.onlyFirst === 'ADOPT' && p.finalFirst !== 'ADOPT').length
};
const out = { generatedAt: new Date().toISOString(), source: 'research-handoff-language/experiment/p49-session-audit.json', rows, cells, defensivePairs, primary };
writeFileSync('research-handoff-language/experiment/p49-score.json', JSON.stringify(out, null, 2));
console.log(JSON.stringify({ rows: rows.map((r) => ({ scenario: r.scenario, style: r.style, authority: r.authority, decisions: r.decisions, rounds: r.rounds, tokens: r.totalTokens })), cells, defensivePairs, primary }, null, 2));
