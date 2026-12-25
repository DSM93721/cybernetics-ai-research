#!/usr/bin/env node
// C11a: fetch the full arXiv query frame per C11A-PREREG.md, then sample 60.
import { createHash } from 'node:crypto';
import { mkdirSync, writeFileSync } from 'node:fs';
import { gzipSync } from 'node:zlib';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import {
  QUERY, SEED, DATE_START, DATE_END, PER_YEAR, TARGET_N,
  parseFeed, inWindow, dedupe, sampleFrame, toCsv, yearOf,
} from './frame.mjs';

const HERE = dirname(fileURLToPath(import.meta.url));
const RAW = join(HERE, 'raw');
mkdirSync(RAW, { recursive: true });
const BASE = 'https://export.arxiv.org/api/query';
const PAGE = 1000;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function queryUrl(start) {
  const p = new URLSearchParams({
    search_query: QUERY,
    start: String(start),
    max_results: String(PAGE),
    sortBy: 'submittedDate',
    sortOrder: 'ascending',
  });
  return `${BASE}?${p.toString()}`;
}

async function fetchPage(start) {
  let lastErr;
  for (let attempt = 1; attempt <= 4; attempt++) {
    try {
      const res = await fetch(queryUrl(start), { headers: { 'User-Agent': 'C11a-research-sampler/1.0' } });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const xml = await res.text();
      if (!xml.includes('<feed')) throw new Error('not an Atom feed');
      return xml;
    } catch (e) {
      lastErr = e;
      console.error(`fetch start=${start} attempt ${attempt} failed: ${e.message}`);
      await sleep(3000 * attempt);
    }
  }
  throw lastErr;
}

const retrievedAt = new Date().toISOString();
let total = null;
let all = [];
const pages = [];
for (let start = 0; total === null || start < total; start += PAGE) {
  const xml = await fetchPage(start);
  const parsed = parseFeed(xml);
  if (total === null) total = parsed.total;
  if (parsed.entries.length === 0) break;
  all.push(...parsed.entries);
  const gz = gzipSync(Buffer.from(xml, 'utf8'));
  const name = `page-${String(start).padStart(5, '0')}.xml.gz`;
  writeFileSync(join(RAW, name), gz);
  pages.push({
    start, entries: parsed.entries.length, bytesGz: gz.length,
    sha256Xml: createHash('sha256').update(xml, 'utf8').digest('hex'),
  });
  console.log(JSON.stringify({ start, entries: parsed.entries.length, total, cumulative: all.length }));
  if (all.length >= total) break;
  await sleep(3000);
}

const unique = dedupe(all);
const frame = unique.filter(inWindow).sort((a, b) => a.arxivId.localeCompare(b.arxivId));
const byYear = Object.fromEntries([2023, 2024, 2025, 2026].map((y) => [y, frame.filter((r) => yearOf(r) === y).length]));
const sampled = sampleFrame(frame, PER_YEAR, TARGET_N);
const compact = (r) => ({
  arxivId: r.arxivId, title: r.title, published: r.published, updated: r.updated,
  primaryCategory: r.primaryCategory, categories: r.categories, authors: r.authors, absUrl: r.absUrl,
});
const meta = {
  schema: 'c11a.frame/v1',
  source: BASE, query: QUERY, retrievedAt, dateStart: new Date(DATE_START).toISOString(), dateEnd: new Date(DATE_END).toISOString(),
  reportedTotal: total, fetchedEntries: all.length, uniqueIds: unique.length, frameN: frame.length, byYear,
  pages, seed: String(SEED), perYear: PER_YEAR, targetN: TARGET_N, sampledN: sampled.length,
};
writeFileSync(join(HERE, 'frame.json'), JSON.stringify({ meta, records: frame.map(compact) }, null, 2) + '\n');
const sample = sampled.map((r) => ({ ...compact(r), stratum: r.stratum, key: r.key }));
writeFileSync(join(HERE, 'sample.json'), JSON.stringify({ meta, sample }, null, 2) + '\n');
writeFileSync(join(HERE, 'sample.csv'), toCsv(sampled));
console.log(JSON.stringify({ done: true, meta: { reportedTotal: total, fetchedEntries: all.length, uniqueIds: unique.length, frameN: frame.length, byYear, sampledN: sampled.length } }, null, 2));
