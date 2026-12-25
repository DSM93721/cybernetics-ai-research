#!/usr/bin/env node
// Deterministic scoring for C01c: exact answers, Q, pairwise error correlation, unique-correct.
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
const HERE = dirname(fileURLToPath(import.meta.url));
const task = JSON.parse(readFileSync(join(HERE, 'task.json'), 'utf8'));
const truth = Object.fromEntries(task.questions.map((q) => [q.id, q.answer]));
const raw = ['clone1', 'clone2', 'clone3'].map((c) => JSON.parse(readFileSync(join(HERE, `raw-${c}.json`), 'utf8')));
if (raw.some((r) => !r.answers)) throw new Error('missing valid clone output');
const normId = (s) => String(s).trim().toLowerCase().replace(/^arxiv:/, '').replace(/v\d+$/, '');
function norm(kind, v) {
  if (kind === 'num') return String(Number(String(v).trim()));
  if (kind === 'id') return normId(v);
  if (kind === 'list') {
    const arr = Array.isArray(v) ? v : String(v).split(/[,;\s]+/).filter(Boolean);
    return arr.map(normId).sort().join(',');
  }
  return String(v).trim().toLowerCase();
}
const kinds = {};
for (const [id, t] of Object.entries(truth)) {
  if (/^\d+$/.test(t)) kinds[id] = 'num';
  else if (t.includes(',')) kinds[id] = 'list';
  else if (/^\d{4}\.\d{4,5}$/.test(t)) kinds[id] = 'id';
  else kinds[id] = 'cat';
}
const graded = raw.map((r, idx) => {
  const per = {};
  for (const id of Object.keys(truth)) {
    const got = norm(kinds[id], r.answers[id]);
    const exp = norm(kinds[id], truth[id]);
    per[id] = { correct: got === exp, got: r.answers[id], expected: truth[id] };
  }
  const correct = Object.values(per).filter((x) => x.correct).length;
  return { clone: r.clone, correct, n: Object.keys(truth).length, q: correct / Object.keys(truth).length, per };
});
function corr(xs, ys) {
  const n = xs.length; const mx = xs.reduce((a, b) => a + b, 0) / n; const my = ys.reduce((a, b) => a + b, 0) / n;
  let num = 0, dx = 0, dy = 0;
  for (let i = 0; i < n; i++) { num += (xs[i] - mx) * (ys[i] - my); dx += (xs[i] - mx) ** 2; dy += (ys[i] - my) ** 2; }
  if (dx === 0 || dy === 0) return null;
  return num / Math.sqrt(dx * dy);
}
const pairs = [];
for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
  const xs = Object.keys(truth).map((id) => graded[i].per[id].correct ? 0 : 1);
  const ys = Object.keys(truth).map((id) => graded[j].per[id].correct ? 0 : 1);
  const agree = xs.filter((x, k) => x === ys[k]).length;
  pairs.push({ pair: `${graded[i].clone}-${graded[j].clone}`, agreement: agree / xs.length, errorsX: xs.reduce((a, b) => a + b, 0), errorsY: ys.reduce((a, b) => a + b, 0), errorCorrelation: corr(xs, ys) });
}
const questionStats = Object.keys(truth).map((id) => {
  const cs = graded.map((g) => g.per[id].correct);
  return { id, correctCount: cs.filter(Boolean).length, allCorrect: cs.every(Boolean), allWrong: cs.every((x) => !x), anyCorrect: cs.some(Boolean) };
});
const uniqueCorrect = graded.map((g, i) => ({
  clone: g.clone,
  count: Object.keys(truth).filter((id) => g.per[id].correct && graded.every((g2, j) => j === i || !g2.per[id].correct)).length,
}));
const meanQ = graded.reduce((n, g) => n + g.q, 0) / graded.length;
const allPerfect = graded.every((g) => g.correct === g.n);
const verdict = allPerfect ? 'CEILING' : 'INFO';
const out = {
  schema: 'c01c.results/v1', verdict, nQuestions: Object.keys(truth).length, nClones: graded.length,
  meanQ, clones: graded.map((g) => ({ clone: g.clone, correct: g.correct, q: g.q })),
  pairs, uniqueCorrect, questionStats,
  perQuestion: graded.map((g) => ({ clone: g.clone, correct: Object.fromEntries(Object.entries(g.per).map(([k, v]) => [k, v.correct])) })),
};
writeFileSync(join(HERE, 'results.json'), JSON.stringify(out, null, 2) + '\n');
console.log(JSON.stringify({ verdict, meanQ, clones: out.clones, pairs, uniqueCorrect, questionStats: questionStats.map((q) => ({ id: q.id, c: q.correctCount })) }, null, 2));
