#!/usr/bin/env node
// C01c: run 3 fresh clone sessions on the frozen 30-question real-metadata task.
import { spawnSync } from 'node:child_process';
import { mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const WS = resolve(HERE, '..');
const CLI = join(process.env.DSH_INSTALL_DIR, 'lib', 'bin.js');
const NODE = process.env.DSH_NODE_EXECUTABLE;
const PATCH = join(WS, 'research-self-governance', 'r3', 'e2e', 'headless-creds.patch.yml');
const PROMPT = readFileSync(join(HERE, 'prompt.txt'), 'utf8');
const EVID = join(HERE, 'evidence');
mkdirSync(EVID, { recursive: true });
const IDS = Array.from({ length: 30 }, (_, i) => 'Q' + String(i + 1).padStart(2, '0'));

function parseFinal(text) {
  const a = text.indexOf('{'); const b = text.lastIndexOf('}');
  if (a < 0 || b <= a) return { parsed: null, error: 'no JSON object' };
  try { return { parsed: JSON.parse(text.slice(a, b + 1)), error: null }; }
  catch (e) { return { parsed: null, error: 'JSON parse: ' + e.message }; }
}
function validate(parsed) {
  if (!parsed || typeof parsed !== 'object' || !parsed.answers || typeof parsed.answers !== 'object') return 'missing answers object';
  const keys = Object.keys(parsed.answers).sort();
  if (JSON.stringify(keys) !== JSON.stringify(IDS)) return 'answer keys mismatch';
  return null;
}
const runs = [];
for (const clone of ['clone1', 'clone2', 'clone3']) {
  for (let attempt = 1; attempt <= 2; attempt++) {
    const work = join(WS, '_scratch', 'c01c', clone + '-' + attempt);
    rmSync(work, { recursive: true, force: true });
    mkdirSync(work, { recursive: true });
    const env = { ...process.env, ELECTRON_RUN_AS_NODE: '1' };
    for (const k of ['DSH_SESSION_ID', 'REL_WORKSPACE_ROOT', 'REL_STATE_DIR', 'REL_METRICS_DIR', 'REL_ALWAYS_SUBMIT', 'REL_REQUIRE_METRICS', 'REL_FIXED_COMMITMENTS', 'REL_FIXED_ONLY', 'REL_MAX_STEER', 'REL_MAX_METRICS_STEER']) delete env[k];
    const t0 = Date.now();
    const p = spawnSync(NODE, [CLI, '--profile', 'headless', '--patch', PATCH, '--json', '-'], {
      cwd: work, env, input: PROMPT, encoding: 'utf8', timeout: 120000, maxBuffer: 64 * 1024 * 1024, windowsHide: true,
    });
    const elapsedMs = Date.now() - t0;
    const out = p.stdout || '', err = p.stderr || '';
    const id = `${clone}-attempt${attempt}`;
    writeFileSync(join(EVID, id + '.jsonl'), out);
    writeFileSync(join(EVID, id + '.stderr.txt'), err);
    const lines = out.split(/\r?\n/).filter(Boolean).flatMap((l) => { try { return [JSON.parse(l)]; } catch { return []; } });
    const usage = lines.filter((x) => x.type === 'status' && x.phase === 'step_end' && x.usage);
    const totalTokens = usage.reduce((n, x) => n + Number(x.usage.totalTokens || 0), 0);
    const final = (lines.filter((x) => x.type === 'final').at(-1) || {}).text || '';
    const { parsed, error } = parseFinal(final);
    const validationError = parsed ? validate(parsed) : error;
    const rec = {
      clone, attempt, id, sessionId: (lines.find((x) => x.type === 'session') || {}).sessionId || null,
      exit: p.status, timedOut: p.error?.code === 'ETIMEDOUT', elapsedMs, steps: usage.length, totalTokens,
      valid: validationError === null, error: validationError, finalChars: final.length,
    };
    runs.push(rec);
    console.log(JSON.stringify(rec));
    if (rec.valid && rec.exit === 0 && !rec.timedOut) {
      writeFileSync(join(HERE, `raw-${clone}.json`), JSON.stringify({ ...rec, answers: parsed.answers }, null, 2) + '\n');
      break;
    }
    if (attempt === 2) writeFileSync(join(HERE, `raw-${clone}.json`), JSON.stringify({ ...rec, rawFinal: final }, null, 2) + '\n');
  }
}
writeFileSync(join(HERE, 'runs.json'), JSON.stringify(runs, null, 2) + '\n');
