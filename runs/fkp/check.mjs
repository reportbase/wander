// FKP: the found K panel in the levels demo (plans/fkp-plan.md; predictions committed first, e43305d).
// Drives nested-levels.html's hook in headless Chromium: for each setting, the demo's searched K values (its own
// throttle, both modes) and its searched panel's miss rate, then the found panel's settled K, q_h and whole's miss rate
// (window.__nest.found, 40,000 acts, five seeds, means over the seeds; K and q_h geometric), and the composition law's
// handed criterion. Run: node runs/fkp/check.mjs | diff - runs/fkp/run1.txt
import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright');   // the installed copy, found by require
import { fileURLToPath, pathToFileURL } from 'url';
import path from 'path';
const here = path.dirname(fileURLToPath(import.meta.url));
const page = pathToFileURL(path.join(here, '..', '..', 'nested-levels.html')).href;
const b = await chromium.launch(); const p = await b.newPage();
await p.goto(page); await p.waitForFunction(() => window.__nest && window.__nest.ready && window.__nest.ready(), null, { timeout: 120000 });
const out = await p.evaluate(() => {
  const N = window.__nest, KT = 8, ACTS = 40000, SEEDS = [1, 2, 3, 4, 5];
  const law = (D, q) => { const t = (q / 0.230) ** 2; let lo = 0, hi = 10;
    for (let i = 0; i < 200; i++) { const x = (lo + hi) / 2, s = Array.from({ length: D }, (_, n) => x ** (n + 1)).reduce((a, c) => a + c, 0); if (s > t) hi = x; else lo = x; }
    return 0.230 * Math.sqrt(lo); };
  const S = { 0.2: [[16], [64], [256], [4, 4], [8, 8], [16, 16], [4, 4, 4], [2, 2, 2, 2], [4, 4, 4, 4], [2, 2, 2, 2, 2, 2], [2, 2, 2, 2, 2, 2, 2, 2]],
              0.1: [[16], [64], [256], [4, 4], [8, 8], [16, 16], [4, 4, 4], [2, 2, 2, 2], [4, 4, 4, 4]] };
  const rows = [];
  for (const q of [0.2, 0.1]) for (const s of S[q]) {
    const sl = N.throttle(s, KT, q, 'level'), sw = s.length > 1 ? N.throttle(s, KT, q, 'whole') : null, smiss = N.missRate(s, sl, KT);
    const avg = (mode) => { const rs = SEEDS.map(seed => N.found(s, KT, q, mode, ACTS, 1000 * seed + s.length));
      return { Ks: s.map((_, L) => Math.pow(2, rs.reduce((a, r) => a + Math.log2(r.Ks[L]), 0) / rs.length)),
        qh: Math.pow(2, rs.reduce((a, r) => a + Math.log2(r.qh), 0) / rs.length), miss: rs.reduce((a, r) => a + r.miss, 0) / rs.length }; };
    rows.push({ q, s, sl, sw, smiss, fl: avg('level'), fw: s.length > 1 ? avg('whole') : null, law: law(s.length, q) });
  }
  return rows;
});
await b.close();
const f = (a, d = 1) => '[' + a.map(x => x.toFixed(d)).join(', ') + ']';
const name = s => s.length > 2 && s.every(m => m === s[0]) ? `${s[0]}^${s.length}` : s.join('x');
console.log("FKP run 1: the found K panel against the demo's search; the whole's K 8; 40,000 acts, five seeds");
for (const r of out) {
  const D = r.s.length, nm = name(r.s);
  console.log(`q ${r.q} ${nm} (depth ${D})`);
  console.log(`   own limit: searched ${f(r.sl, 0)}  found ${f(r.fl.Ks)}  ratio ${f(r.fl.Ks.map((k, L) => k / r.sl[L]), 3)}  whole missed: searched ${r.smiss.toFixed(3)} found ${r.fl.miss.toFixed(3)}`);
  if (r.fw) console.log(`   whole held: searched one factor ${f(r.sw, 0)}  found handed ${f(r.fw.Ks)}  q_h ${r.fw.qh.toFixed(4)} law ${r.law.toFixed(4)} ratio ${(r.fw.qh / r.law).toFixed(3)}  whole missed ${r.fw.miss.toFixed(3)}  parts: handed over one factor ${(r.fw.Ks[0] / r.sw[0]).toFixed(2)}`);
}
const nest = out.filter(r => r.s.length > 1), get = (q, s) => out.find(r => r.q === q && name(r.s) === s);
const within = (a, b, x) => Math.abs(a / b - 1) <= x;
const v = {
  O1: out.every(r => r.fl.Ks.every((k, L) => within(k, r.sl[L], 0.10))),
  O2: nest.every(r => Math.abs(r.fl.miss - r.smiss) <= 0.03),
  H1: nest.every(r => Math.abs(r.fw.miss - r.q) <= 0.02),
  H2: nest.every(r => within(r.fw.qh, r.law, 0.25)),
  H3: [0.2, 0.1].every(q => { const two = ['4x4', '8x8', '16x16'].map(s => get(q, s).fw.qh), four = ['2^4', '4^4'].map(s => get(q, s).fw.qh);
    return Math.max(...two) / Math.min(...two) <= 1.15 && Math.max(...four) / Math.min(...four) <= 1.15; }),
  H4: ['4x4', '8x8', '16x16'].every(s => get(0.2, s).fw.Ks[0] / get(0.2, s).sw[0] < 1.5) && ['2^6', '2^8'].every(s => get(0.2, s).fw.Ks[0] / get(0.2, s).sw[0] > 2),
};
console.log('\nverdict: ' + Object.entries(v).map(([k, x]) => `${k} ${x ? 'held' : 'killed'}`).join(', '));
