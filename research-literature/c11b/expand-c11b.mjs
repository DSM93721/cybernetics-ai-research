#!/usr/bin/env node
// C11b data expansion: fetch all reference metadata + abstracts for the 10 feasibility papers.
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
const HERE = dirname(fileURLToPath(import.meta.url));
const RAW = join(HERE, 'raw');
mkdirSync(join(RAW, 'abstracts'), { recursive: true });
const feasibility = JSON.parse(readFileSync(join(HERE, 'feasibility.json'), 'utf8'));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
async function getJson(url) {
  let last;
  for (let i = 1; i <= 4; i++) {
    try {
      const r = await fetch(url, { headers: { 'User-Agent': 'C11b-expand/1.0' } });
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return await r.json();
    } catch (e) { last = e; await sleep(1500 * i); }
  }
  throw last;
}
const refsUnion = new Map(); // openalex URL -> true
const papers = [];
for (const p of feasibility.papers) {
  const saved = JSON.parse(readFileSync(join(RAW, `${p.arxivId}.json`), 'utf8'));
  for (const r of saved.referenced_works || []) refsUnion.set(r, true);
  const absUrl = `https://api.openalex.org/works/https://arxiv.org/abs/${p.arxivId}?select=id,title,publication_year,abstract_inverted_index`;
  let abstract = '';
  try {
    const a = await getJson(absUrl);
    writeFileSync(join(RAW, 'abstracts', `${p.arxivId}.json`), JSON.stringify(a, null, 2) + '\n');
    if (a.abstract_inverted_index) {
      const arr = [];
      for (const [word, positions] of Object.entries(a.abstract_inverted_index)) for (const pos of positions) arr[pos] = word;
      abstract = arr.filter(Boolean).join(' ');
    }
  } catch (e) { abstract = ''; }
  papers.push({ arxivId: p.arxivId, title: saved.title, year: saved.publication_year, abstract, referenceIds: saved.referenced_works || [] });
  await sleep(250);
}
const refIds = [...refsUnion.keys()].sort();
const metadata = new Map();
for (let i = 0; i < refIds.length; i += 50) {
  const batch = refIds.slice(i, i + 50);
  const ids = batch.map((x) => x.split('/').pop());
  const url = `https://api.openalex.org/works?filter=${encodeURIComponent('openalex:' + ids.join('|'))}&select=id,title,publication_year&per-page=50`;
  try {
    const j = await getJson(url);
    for (const r of j.results || []) metadata.set(r.id, { title: r.title, year: r.publication_year });
  } catch (e) { /* leave missing */ }
  await sleep(300);
}
const missing = refIds.filter((id) => !metadata.has(id));
const expanded = papers.map((p) => ({
  ...p,
  references: p.referenceIds.map((id) => ({ id, title: metadata.get(id)?.title || null, year: metadata.get(id)?.year ?? null })),
}));
const out = {
  schema: 'c11b.expanded/v1', nPapers: papers.length, nUniqueReferences: refIds.length,
  resolvedReferences: metadata.size, missingReferences: missing.length, missingIds: missing.slice(0, 20),
  papersWithAbstract: papers.filter((p) => p.abstract.length > 0).length,
  papers: expanded,
};
writeFileSync(join(HERE, 'expanded.json'), JSON.stringify(out, null, 2) + '\n');
console.log(JSON.stringify({ nPapers: out.nPapers, nUniqueReferences: out.nUniqueReferences, resolvedReferences: out.resolvedReferences, missingReferences: out.missingReferences, papersWithAbstract: out.papersWithAbstract, perPaper: expanded.map((p) => ({ arxivId: p.arxivId, refs: p.references.length, abstractChars: p.abstract.length })) }, null, 2));
