#!/usr/bin/env node
// C11b all-60 data sweep (OpenAlex): abstracts + all referenced-work titles; keyword signals only.
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
const HERE = dirname(fileURLToPath(import.meta.url));
const RAW = join(HERE, 'raw', 'all');
mkdirSync(RAW, { recursive: true });
const sample = JSON.parse(readFileSync(join(HERE, '..', 'c11a', 'sample.json'), 'utf8')).sample;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
async function getJson(url) {
  let last;
  for (let i = 1; i <= 4; i++) {
    try {
      const r = await fetch(url, { headers: { 'User-Agent': 'C11b-all/1.0' } });
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return await r.json();
    } catch (e) { last = e; await sleep(1200 * i); }
  }
  throw last;
}
const reconstruct = (inv) => {
  if (!inv) return '';
  const arr = [];
  for (const [word, ps] of Object.entries(inv)) for (const p of ps) arr[p] = word;
  return arr.filter(Boolean).join(' ');
};
const papers = [];
const refs = new Map();
for (const p of sample) {
  let work = null;
  try {
    work = await getJson(`https://api.openalex.org/works/https://arxiv.org/abs/${p.arxivId}?select=id,title,publication_year,abstract_inverted_index,referenced_works`);
    writeFileSync(join(RAW, `${p.arxivId}.json`), JSON.stringify(work, null, 2) + '\n');
  } catch { /* record missing below */ }
  if (work) for (const r of work.referenced_works || []) refs.set(r, true);
  papers.push({
    arxivId: p.arxivId, title: p.title, year: p.published.slice(0, 4),
    abstract: reconstruct(work?.abstract_inverted_index),
    referenceIds: work?.referenced_works || [],
    abstractFound: !!work?.abstract_inverted_index,
  });
  await sleep(120);
}
const ids = [...refs.keys()].sort();
const meta = new Map();
for (let i = 0; i < ids.length; i += 50) {
  const batch = ids.slice(i, i + 50);
  try {
    const j = await getJson(`https://api.openalex.org/works?filter=${encodeURIComponent('openalex:' + batch.map((x) => x.split('/').pop()).join('|'))}&select=id,title,publication_year&per-page=50`);
    for (const r of j.results || []) meta.set(r.id, { title: r.title, year: r.publication_year });
  } catch { /* missing batch */ }
  await sleep(150);
}
const termsSelf = ['cybernetic', 'cybernetics', 'control theory', 'requisite variety', 'viable system', 'good regulator', 'ashby', 'stafford beer', 'wiener', 'von foerster', 'feedback control', 'self-regulat'];
const termsStruct = ['cybernetic', 'design for a brain', 'introduction to cybernetics', 'heart of enterprise', 'brain of the firm', 'viable system', 'requisite variety', 'good regulator', 'sciences of the artificial', 'architecture of complexity', 'general system theory', 'feedback control'];
const low = (s) => String(s || '').toLowerCase();
const paperSignals = [];
let selfHits = 0, structHits = 0, selfPapers = 0, structPapers = 0;
for (const p of papers) {
  const sHits = termsSelf.filter((t) => low(p.title + ' ' + p.abstract).includes(t));
  const rHits = [];
  for (const rid of p.referenceIds) {
    const m = meta.get(rid); if (!m) continue;
    const hit = termsStruct.filter((t) => low(m.title).includes(t));
    if (hit.length) rHits.push({ title: m.title, year: m.year, term: hit[0] });
  }
  if (sHits.length) selfPapers++;
  if (rHits.length) structPapers++;
  selfHits += sHits.length; structHits += rHits.length;
  paperSignals.push({ arxivId: p.arxivId, abstractFound: p.abstractFound, selfHits: sHits, structuralHits: rHits });
}
const out = {
  schema: 'c11b.all-sweep/v1', nPapers: papers.length,
  abstractsFound: papers.filter((p) => p.abstractFound).length,
  uniqueReferencedWorks: ids.length, resolvedReferences: meta.size, missingReferences: ids.length - meta.size,
  selfNamedPapers: selfPapers, structuralHitPapers: structPapers, selfHits, structuralHits: structHits,
  paperSignals,
};
writeFileSync(join(HERE, 'expanded-all.json'), JSON.stringify({
  ...out,
  papers: papers.map((p) => ({ ...p, references: p.referenceIds.map((id) => ({ id, title: meta.get(id)?.title || null, year: meta.get(id)?.year ?? null })) })),
}, null, 2) + '\n');
writeFileSync(join(HERE, 'signals-all.json'), JSON.stringify(out, null, 2) + '\n');
console.log(JSON.stringify({ nPapers: out.nPapers, abstractsFound: out.abstractsFound, uniqueRefs: out.uniqueReferencedWorks, resolvedRefs: out.resolvedReferences, missingRefs: out.missingReferences, selfNamedPapers: out.selfNamedPapers, structuralHitPapers: out.structuralHitPapers, selfHits: out.selfHits, structuralHits: out.structuralHits, hits: paperSignals.filter((x) => x.selfHits.length || x.structuralHits.length) }, null, 2));
