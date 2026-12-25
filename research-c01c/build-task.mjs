#!/usr/bin/env node
// C01c: build a 30-question exact-match task from the real C11a arXiv sample.
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const WS = resolve(HERE, '..');
const sample = JSON.parse(readFileSync(join(WS, 'research-literature', 'c11a', 'sample.json'), 'utf8')).sample.map((r) => ({
  arxivId: r.arxivId, published: r.published, primaryCategory: r.primaryCategory,
  firstAuthor: r.authors[0] || '', authorCount: r.authors.length, title: r.title,
}));
const yr = (r) => r.published.slice(0, 4);
const has = (r, w) => r.title.toLowerCase().includes(w.toLowerCase());
const count = (f) => sample.filter(f).length;
const idsWith = (w) => sample.filter((r) => has(r, w)).map((r) => r.arxivId).sort();
const byAuthors = sample.slice().sort((a, b) => b.authorCount - a.authorCount || a.arxivId.localeCompare(b.arxivId));
const byDate = sample.slice().sort((a, b) => a.published.localeCompare(b.published));
const catCounts = {};
for (const r of sample) catCounts[r.primaryCategory] = (catCounts[r.primaryCategory] || 0) + 1;
const catRank = Object.entries(catCounts).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
const firstAuthors = new Set(sample.map((r) => r.firstAuthor));

const questions = [
  ['Q01', 'How many papers have primaryCategory cs.CL?', String(count((r) => r.primaryCategory === 'cs.CL'))],
  ['Q02', 'How many papers have primaryCategory cs.AI?', String(count((r) => r.primaryCategory === 'cs.AI'))],
  ['Q03', 'How many papers have primaryCategory cs.LG?', String(count((r) => r.primaryCategory === 'cs.LG'))],
  ['Q04', 'How many papers have primaryCategory cs.CR?', String(count((r) => r.primaryCategory === 'cs.CR'))],
  ['Q05', 'How many papers have primaryCategory cs.CL and were published in 2026?', String(count((r) => r.primaryCategory === 'cs.CL' && yr(r) === '2026'))],
  ['Q06', 'How many papers have primaryCategory cs.AI and were published in 2023?', String(count((r) => r.primaryCategory === 'cs.AI' && yr(r) === '2023'))],
  ['Q07', 'How many titles contain "agent" (case-insensitive substring)?', String(count((r) => has(r, 'agent')))],
  ['Q08', 'How many titles contain "LLM" (case-insensitive substring)?', String(count((r) => has(r, 'LLM')))],
  ['Q09', 'How many titles contain "language" (case-insensitive substring)?', String(count((r) => has(r, 'language')))],
  ['Q10', 'How many titles contain "multi-agent" (case-insensitive substring)?', String(count((r) => has(r, 'multi-agent')))],
  ['Q11', 'How many titles contain "tool" (case-insensitive substring)?', String(count((r) => has(r, 'tool')))],
  ['Q12', 'How many titles contain "evaluation" (case-insensitive substring)?', String(count((r) => has(r, 'evaluation')))],
  ['Q13', 'How many titles contain "reasoning" (case-insensitive substring)?', String(count((r) => has(r, 'reasoning')))],
  ['Q14', 'How many titles contain "models" (case-insensitive substring)?', String(count((r) => has(r, 'models')))],
  ['Q15', 'How many papers have title containing "agent" and primaryCategory cs.CL?', String(count((r) => has(r, 'agent') && r.primaryCategory === 'cs.CL'))],
  ['Q16', 'How many papers have title containing "LLM" and were published in 2024?', String(count((r) => has(r, 'LLM') && yr(r) === '2024'))],
  ['Q17', 'How many papers have title containing "agent" and were published in 2026?', String(count((r) => has(r, 'agent') && yr(r) === '2026'))],
  ['Q18', 'How many papers were published in December 2026 (published starts with 2026-12)?', String(count((r) => r.published.startsWith('2026-12')))],
  ['Q19', 'How many papers have primaryCategory cs.AI and were published in 2025?', String(count((r) => r.primaryCategory === 'cs.AI' && yr(r) === '2025'))],
  ['Q20', 'How many titles start with "The " (case-sensitive)?', String(count((r) => r.title.startsWith('The ')))],
  ['Q21', 'How many papers have at least 12 authors (authorCount >= 12)?', String(count((r) => r.authorCount >= 12))],
  ['Q22', 'Which arxivId has the most authors? (tie-break lexicographically smallest arxivId)', byAuthors[0].arxivId],
  ['Q23', 'Which arxivId has the second-most authors? (sort by authorCount desc, arxivId asc)', byAuthors[1].arxivId],
  ['Q24', 'Which arxivId has the earliest published timestamp?', byDate[0].arxivId],
  ['Q25', 'Which arxivId has the second-earliest published timestamp?', byDate[1].arxivId],
  ['Q26', 'Which arxivId has the latest published timestamp?', byDate.at(-1).arxivId],
  ['Q27', 'List (comma-separated, sorted) the arxivIds whose titles contain "multi-agent".', idsWith('multi-agent').join(',')],
  ['Q28', 'List (comma-separated, sorted) the arxivIds whose titles contain "tool".', idsWith('tool').join(',')],
  ['Q29', 'Which primaryCategory has the third-highest paper count? (ties broken lexicographically ascending)', catRank[2][0]],
  ['Q30', 'How many distinct first authors are there in the table?', String(firstAuthors.size)],
].map(([id, question, answer]) => ({ id, question, answer }));

const table = sample.map((r) => `${r.arxivId} | ${r.published} | ${r.primaryCategory} | ${r.firstAuthor} | ${r.authorCount} | ${r.title}`).join('\n');
const prompt = [
  'You are a careful data analyst. Answer 30 questions using ONLY the table below.',
  'Do not use tools or external knowledge. Counts must be exact. For list answers give sorted comma-separated arxivIds.',
  'Return ONLY one JSON object: {"answers":{"Q01":"...","Q02":"..."}}. Values may be strings or integers; read the instructions in each question.',
  '',
  'TABLE COLUMNS: arxivId | published | primaryCategory | firstAuthor | authorCount | title',
  table,
  '',
  'QUESTIONS:',
  ...questions.map((q) => `${q.id}: ${q.question}`),
].join('\n');

writeFileSync(join(HERE, 'task.json'), JSON.stringify({
  schema: 'c01c.arxiv-metadata/v1', source: 'research-literature/c11a/sample.json',
  n: questions.length, tableRows: sample.length, questions,
}, null, 2) + '\n');
writeFileSync(join(HERE, 'prompt.txt'), prompt);
console.log(JSON.stringify({ n: questions.length, tableRows: sample.length, promptChars: prompt.length, answers: questions.map((q) => [q.id, q.answer]) }, null, 2));
