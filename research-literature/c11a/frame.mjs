import { createHash } from 'node:crypto';

export const SEED = '20261225';
export const QUERY = '(cat:cs.AI OR cat:cs.CL OR cat:cs.MA) AND abs:"LLM agent"';
export const DATE_START = Date.parse('2023-01-01T00:00:00Z');
export const DATE_END = Date.parse('2026-12-24T23:59:59Z');
export const PER_YEAR = 15;
export const TARGET_N = 60;

export function decodeXml(s) {
  return String(s)
    .replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, '$1')
    .replace(/&#x([0-9a-f]+);/gi, (_, h) => String.fromCodePoint(parseInt(h, 16)))
    .replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(Number(n)))
    .replace(/&lt;/g, '<').replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"').replace(/&apos;/g, "'").replace(/&amp;/g, '&');
}

export function tag(block, name) {
  const m = block.match(new RegExp(`<${name}(?:\\s[^>]*)?>([\\s\\S]*?)</${name}>`));
  return m ? decodeXml(m[1]).replace(/\s+/g, ' ').trim() : '';
}

export function baseId(absUrl) {
  const m = String(absUrl).match(/abs\/([^/?#]+?)(?:v\d+)?$/);
  return m ? m[1] : String(absUrl);
}

export function parseFeed(xml) {
  const total = Number((xml.match(/<opensearch:totalResults[^>]*>(\d+)<\/opensearch:totalResults>/) || [])[1] || 0);
  const entries = [...xml.matchAll(/<entry>([\s\S]*?)<\/entry>/g)].map((m) => {
    const block = m[1];
    const absUrl = tag(block, 'id');
    const authors = [...block.matchAll(/<author>([\s\S]*?)<\/author>/g)].map((a) => tag(a[1], 'name')).filter(Boolean);
    const categories = [...block.matchAll(/<category\s+term="([^"]+)"/g)].map((c) => c[1]);
    const primary = (block.match(/<arxiv:primary_category\s+term="([^"]+)"/) || [])[1] || categories[0] || '';
    return {
      arxivId: baseId(absUrl),
      versionedId: String(absUrl).split('/').pop() || '',
      title: tag(block, 'title'),
      published: tag(block, 'published'),
      updated: tag(block, 'updated'),
      primaryCategory: primary,
      categories: [...new Set(categories)].sort(),
      authors,
      absUrl,
      summary: tag(block, 'summary'),
    };
  });
  return { total, entries };
}

export function inWindow(record) {
  const t = Date.parse(record.published);
  return Number.isFinite(t) && t >= DATE_START && t <= DATE_END;
}

export function dedupe(entries) {
  const by = new Map();
  for (const e of entries) {
    const prev = by.get(e.arxivId);
    if (!prev || Date.parse(e.updated) > Date.parse(prev.updated)) by.set(e.arxivId, e);
  }
  return [...by.values()];
}

export function yearOf(record) {
  return new Date(record.published).getUTCFullYear();
}

export function sampleKey(id) {
  return createHash('sha256').update(`${SEED}|${id}`).digest('hex');
}

export function sampleFrame(frame, perYear = PER_YEAR, targetN = TARGET_N) {
  const strata = new Map();
  for (const r of frame) {
    const y = yearOf(r);
    if (!strata.has(y)) strata.set(y, []);
    strata.get(y).push(r);
  }
  const picked = [];
  const chosenIds = new Set();
  for (const y of [...strata.keys()].sort((a, b) => a - b)) {
    const rows = strata.get(y).map((r) => ({ ...r, stratum: y, key: sampleKey(r.arxivId) }))
      .sort((a, b) => a.key.localeCompare(b.key));
    for (const r of rows.slice(0, perYear)) { picked.push(r); chosenIds.add(r.arxivId); }
  }
  if (picked.length < targetN) {
    const rest = frame.filter((r) => !chosenIds.has(r.arxivId))
      .map((r) => ({ ...r, stratum: yearOf(r), key: sampleKey(r.arxivId) }))
      .sort((a, b) => a.key.localeCompare(b.key));
    for (const r of rest.slice(0, targetN - picked.length)) picked.push(r);
  }
  return picked.sort((a, b) => a.stratum - b.stratum || a.key.localeCompare(b.key));
}

export function toCsv(rows) {
  const cols = ['stratum', 'arxivId', 'published', 'primaryCategory', 'title', 'absUrl', 'key'];
  const q = (v) => '"' + String(v ?? '').replace(/"/g, '""') + '"';
  return [cols.join(','), ...rows.map((r) => cols.map((c) => q(c === 'key' ? r.key.slice(0, 12) : r[c])).join(','))].join('\n') + '\n';
}
