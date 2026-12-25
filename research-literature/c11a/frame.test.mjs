import assert from 'node:assert/strict';
import { test } from 'node:test';
import { baseId, dedupe, inWindow, parseFeed, sampleFrame, sampleKey, toCsv } from './frame.mjs';

const feed = `<?xml version="1.0"?><feed xmlns:opensearch="http://a9.com/-/spec/opensearch/1.1/" xmlns:arxiv="http://arxiv.org/schemas/atom" xmlns="http://www.w3.org/2005/Atom">
<opensearch:totalResults>2</opensearch:totalResults>
<entry><id>http://arxiv.org/abs/2301.00001v2</id><updated>2023-02-01T00:00:00Z</updated><published>2023-01-01T00:00:00Z</published><title>A &amp; B\n test</title><summary>x &lt; y</summary><author><name>Alice</name></author><author><name>Bob</name></author><arxiv:primary_category term="cs.AI"/><category term="cs.AI"/><category term="cs.CL"/></entry>
<entry><id>http://arxiv.org/abs/2401.00002v1</id><updated>2024-01-02T00:00:00Z</updated><published>2024-01-02T00:00:00Z</published><title>Second</title><summary>z</summary><author><name>Carol</name></author><category term="cs.MA"/></entry>
</feed>`;

test('parseFeed extracts fields and decodes XML', () => {
  const p = parseFeed(feed);
  assert.equal(p.total, 2);
  assert.equal(p.entries.length, 2);
  assert.equal(p.entries[0].arxivId, '2301.00001');
  assert.equal(p.entries[0].versionedId, '2301.00001v2');
  assert.equal(p.entries[0].title, 'A & B test');
  assert.deepEqual(p.entries[0].authors, ['Alice', 'Bob']);
  assert.equal(p.entries[0].summary, 'x < y');
  assert.equal(p.entries[1].primaryCategory, 'cs.MA');
});

test('baseId strips version; dedupe keeps newest updated', () => {
  assert.equal(baseId('http://arxiv.org/abs/2501.12345v7'), '2501.12345');
  const rows = [
    { arxivId: 'x', updated: '2024-01-01T00:00:00Z', title: 'old' },
    { arxivId: 'x', updated: '2025-01-01T00:00:00Z', title: 'new' },
    { arxivId: 'y', updated: '2024-01-01T00:00:00Z', title: 'y' },
  ];
  const d = dedupe(rows);
  assert.equal(d.length, 2);
  assert.equal(d.find((r) => r.arxivId === 'x').title, 'new');
});

test('window is 2023-01-01 through 2026-12-24 inclusive UTC', () => {
  assert.equal(inWindow({ published: '2023-01-01T00:00:00Z' }), true);
  assert.equal(inWindow({ published: '2022-12-31T23:59:59Z' }), false);
  assert.equal(inWindow({ published: '2026-12-24T23:59:59Z' }), true);
  assert.equal(inWindow({ published: '2026-12-25T00:00:00Z' }), false);
});

test('sample is deterministic, stratified, and uses seed|id hash order', () => {
  const frame = [];
  for (let y = 2023; y <= 2026; y++) for (let i = 0; i < 30; i++) {
    frame.push({ arxivId: `${y}.${String(i).padStart(5, '0')}`, published: `${y}-06-01T00:00:00Z`, title: `${y}-${i}` });
  }
  const a = sampleFrame(frame, 15, 60);
  const b = sampleFrame([...frame].reverse(), 15, 60);
  assert.deepEqual(a, b);
  assert.equal(a.length, 60);
  for (let y = 2023; y <= 2026; y++) {
    const got = a.filter((r) => r.stratum === y).map((r) => r.key);
    assert.equal(got.length, 15);
    assert.deepEqual(got, [...got].sort((x, y2) => x.localeCompare(y2)));
    const expected = frame.filter((r) => r.published.startsWith(String(y))).map((r) => sampleKey(r.arxivId)).sort((x, y2) => x.localeCompare(y2)).slice(0, 15);
    assert.deepEqual(got, expected);
  }
});

test('stratum shortfall is filled deterministically from remaining frame', () => {
  const frame = [];
  for (let y = 2023; y <= 2026; y++) for (let i = 0; i < (y === 2023 ? 2 : 30); i++) {
    frame.push({ arxivId: `${y}.${String(i).padStart(5, '0')}`, published: `${y}-06-01T00:00:00Z` });
  }
  const out = sampleFrame(frame, 15, 60);
  assert.equal(out.length, 60);
  assert.equal(out.filter((r) => r.stratum === 2023).length, 2);
  assert.equal(new Set(out.map((r) => r.arxivId)).size, 60);
});

test('CSV includes header and quoted title', () => {
  const csv = toCsv([{ stratum: 2023, arxivId: '1', published: 'd', primaryCategory: 'cs.AI', title: 'A "quoted" title', absUrl: 'u', key: 'abcdef1234567890' }]);
  assert.match(csv, /^stratum,arxivId,published,primaryCategory,title,absUrl,key\n/);
  assert.match(csv, /"A ""quoted"" title"/);
  assert.match(csv, /"abcdef123456"/);
});
