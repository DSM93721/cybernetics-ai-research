#!/usr/bin/env node
// C11b data-feasibility: OpenAlex lookup + referenced_works coverage for 10 C11a papers.
import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const WS = resolve(HERE, '..');
const SHA = (s) => createHash('sha256').update(s, 'utf8').digest('hex');
const SEED = '20261228';
const sample = JSON.parse(readFileSync(join(WS, 'c11a', 'sample.json'), 'utf8')).sample;
const chosen = sample.map((r) => ({ ...r, key: SHA(`${SEED}|${r.arxivId}`) })).sort((a, b) => a.key.localeCompare(b.key)).slice(0, 10);
const RAW = join(HERE, 'raw');
mkdirSync(RAW, { recursive: true });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
async function getJson(url) {
  let last;
  for (let i = 1; i <= 3; i++) {
    try {
      const r = await fetch(url, { headers: { 'User-Agent': 'C11b-feasibility/1.0' } });
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return await r.json();
    } catch (e) { last = e; await sleep(1500 * i); }
  }
  throw last;
}
const rows = [];
const union = new Set();
for (const p of chosen) {
  const url = `https://api.openalex.org/works/https://arxiv.org/abs/${p.arxivId}?select=id,title,publication_year,referenced_works,referenced_works_count`;
  try {
    const j = await getJson(url);
    writeFileSync(join(RAW, `${p.arxivId}.json`), JSON.stringify(j, null, 2) + '\n');
    const refs = j.referenced_works || [];
    refs.forEach((x) => union.add(x));
    rows.push({ arxivId: p.arxivId, matched: true, openalexId: j.id, title: j.title, year: j.publication_year, refs: refs.length, refsCount: j.referenced_works_count ?? null });
  } catch (e) {
    rows.push({ arxivId: p.arxivId, matched: false, error: String(e.message || e) });
  }
  await sleep(300);
}
const refIds = [...union].sort();
const first = refIds.slice(0, 50);
let refMeta = { queried: first.length, resolved: 0, rows: [] };
if (first.length) {
  const ids = first.map((x) => x.split('/').pop());
  const filter = `openalex:${ids.join('|')}`;
  const url = `https://api.openalex.org/works?filter=${encodeURIComponent(filter)}&select=id,title,publication_year&per-page=50`;
  try {
    const j = await getJson(url);
    const results = j.results || [];
    refMeta = { queried: first.length, resolved: results.length, rows: results.map((r) => ({ id: r.id, title: r.title, year: r.publication_year })) };
    writeFileSync(join(RAW, '_reference-metadata-sample.json'), JSON.stringify(refMeta, null, 2) + '\n');
  } catch (e) {
    refMeta.error = String(e.message || e);
  }
}
const matched = rows.filter((r) => r.matched).length;
const withRefs = rows.filter((r) => r.matched && r.refs > 0).length;
const verdict = matched >= 8 && withRefs >= 8 && refMeta.resolved >= 40 ? 'FEASIBLE' : 'DATA-GAP';
const out = {
  schema: 'c11b.feasibility/v1', seed: SEED, nSample: chosen.length, verdict,
  matched, withRefs, uniqueReferencedWorks: union.size, refMeta: { queried: refMeta.queried, resolved: refMeta.resolved, error: refMeta.error || null },
  papers: rows,
};
writeFileSync(join(HERE, 'feasibility.json'), JSON.stringify(out, null, 2) + '\n');
console.log(JSON.stringify(out, null, 2));
