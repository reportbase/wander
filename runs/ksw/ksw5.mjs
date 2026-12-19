// KSW run 5: a quarter against closer neighbours (plans/ksw-plan.md, run 5; predictions committed first).
// node runs/ksw/ksw5.mjs band  → the band: eight sets of forty fresh streams (seeds 1,000 to 1,319), runs/ksw/run5-band.json
// node runs/ksw/ksw5.mjs test  → the forty test streams (seeds 5 to 44), against the band, runs/ksw/run5.json
// Each run is browse-cycle.html's closed cycle with a mark [p1 − c·H1, p1 + c·H1], c = tan(πf/2) (the writer's
// conversion, here, never in the page). Four pages run side by side. Run from the repo root.
import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/')('playwright');
import http from 'http'; import fs from 'fs'; import path from 'path';
const mode = process.argv[2]; if (!['band', 'test'].includes(mode)) throw new Error('band or test');
const root = process.cwd();
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': f.endsWith('.html') ? 'text/html' : 'text/plain' }); r.end(d); } }); }).listen(8767);
const KS = [16, 32, 64, 128], FS = [1 / 6, 1 / 5, 1 / 4, 2 / 7, 1 / 3], NB = ['1/6', '1/5', '2/7', '1/3'], N = 2000;
const fn = f => ({ [1 / 6]: '1/6', [1 / 5]: '1/5', [1 / 4]: '1/4', [2 / 7]: '2/7', [1 / 3]: '1/3' })[f];
const SEEDS = mode === 'band' ? Array.from({ length: 320 }, (_, i) => 1000 + i) : Array.from({ length: 40 }, (_, i) => 5 + i);
const jobs = []; for (const K of KS) for (const f of FS) for (const seed of SEEDS) jobs.push({ K, f, seed });
const t0 = Date.now(), b = await chromium.launch(), errs = [], P = 4;
const parts = await Promise.all(Array.from({ length: P }, async (_, w) => {
  const pg = await b.newPage(); pg.on('pageerror', e => errs.push(String(e))); await pg.route(/fonts\./, r => r.abort());
  await pg.goto('http://localhost:8767/browse-cycle.html?K=16&run=0&change=0'); await pg.waitForTimeout(300);
  return pg.evaluate(({ jobs, N }) => {
    running = false; $('change').checked = false; $('flow').checked = false; $('play').value = 'tip'; $('written').checked = false;
    const out = [];
    for (const { K, f, seed } of jobs) {
      SC.forEach((c, i) => { const m = i - 12; c.ph = (Math.abs(Math.sin(m * 12.9898 + 1.7 + 7.31 * seed) * 43758.5453) % 1) * 2 * Math.PI; });
      if (![...$('K').options].some(o => +o.value === K)) { const o = document.createElement('option'); o.value = String(K); o.textContent = String(K); $('K').add(o); }
      $('K').value = String(K); reset(); T = 0;
      const c = Math.tan(Math.PI * f / 2); let atFloor = 0, worstAfter = 0;
      for (let n = 0; n < N; n++) {
        anim = null; pending = null; read(); const j = pick(); write(j);
        const [, , mid] = slotSlopes(pending.j), p1 = p + H * mid, H1 = Math.min(H_MAX, Math.max(H_MIN, H * Math.abs(mid)));
        const a = p1 - c * H1, bb = p1 + c * H1, v = paintMean(a, bb); if (v) marks.push({ a, b: bb, v, act: acts });
        worstAfter = Math.max(worstAfter, Math.abs(paintMean(a, bb)));
        handover(pending.j); pending = null; p = anim.p1; H = Math.exp(anim.l1); anim = null;
        if (H <= 1.0000001e-6) atFloor++;
      }
      const r = __browse.routes(); out.push({ K, f, seed, atFloor, worstAfter, same: r.routeSame === r.routeActs && r.routeActs === N });
    }
    return out;
  }, { jobs: jobs.filter((_, i) => i % P === w), N });
}));
const res = parts.flat(); await b.close(); srv.close();
const secs = ((Date.now() - t0) / 1000).toFixed(0);
const cnt = (K, f, seed) => res.find(r => r.K === K && r.f === f && r.seed === seed).atFloor;
const dOf = (K, f, seeds) => seeds.reduce((a, s) => a + cnt(K, f, s) - cnt(K, 1 / 4, s), 0) / seeds.length;
const sd = xs => { const m = xs.reduce((a, x) => a + x, 0) / xs.length; return Math.sqrt(xs.reduce((a, x) => a + (x - m) ** 2, 0) / (xs.length - 1)); };
const checks = `routes the same in every write: ${res.every(r => r.same)}; worst span mean after a write: ${Math.max(...res.map(r => r.worstAfter)).toExponential(2)}; page errors: ${errs.length ? errs.join('; ') : 'none'}`;
if (mode === 'band') {
  const band = {};
  console.log('KSW run 5, the band: eight sets of forty fresh streams (seeds 1,000 to 1,319)');
  console.log('K      ' + NB.map(n => `d(${n}) by set; b`.padEnd(30)).join(''));
  for (const K of KS) { band[K] = {}; const line = [];
    for (const f of FS.filter(f => f !== 1 / 4)) {
      const ds = Array.from({ length: 8 }, (_, k) => dOf(K, f, SEEDS.slice(40 * k, 40 * k + 40)));
      band[K][fn(f)] = 2 * sd(ds); line.push(`${Math.min(...ds).toFixed(0)}..${Math.max(...ds).toFixed(0)}; ${band[K][fn(f)].toFixed(1)}`.padEnd(30)); }
    console.log(String(K).padEnd(7) + line.join('')); }
  console.log(`\n${checks}; ${secs} s`);
  fs.writeFileSync(path.join(root, 'runs/ksw/run5-band.json'), JSON.stringify({ band, res }));
} else {
  const { band } = JSON.parse(fs.readFileSync(path.join(root, 'runs/ksw/run5-band.json'), 'utf8'));
  console.log('KSW run 5: forty streams (seeds 5 to 44). Acts at the floor, mean [range], by share');
  console.log('K      ' + FS.map(f => fn(f).padEnd(20)).join('') + 'least');
  const least = {};
  for (const K of KS) { let lf = null, lm = Infinity; const line = FS.map(f => { const xs = SEEDS.map(s => cnt(K, f, s)), m = xs.reduce((a, x) => a + x, 0) / xs.length;
    if (m < lm) { lm = m; lf = f; } return `${m.toFixed(0)} [${Math.min(...xs)}–${Math.max(...xs)}]`.padEnd(20); });
    least[K] = fn(lf); console.log(String(K).padEnd(7) + line.join('') + least[K]); }
  console.log('\nd(f) = mean over the forty of (acts with f) − (acts with a quarter), paired; ± the band b');
  console.log('K      ' + NB.map(n => `d(${n})`.padEnd(20)).join(''));
  const d = {};
  for (const K of KS) { d[K] = {}; console.log(String(K).padEnd(7) + FS.filter(f => f !== 1 / 4).map(f => { d[K][fn(f)] = dOf(K, f, SEEDS);
    return `${d[K][fn(f)].toFixed(1)} ± ${band[K][fn(f)].toFixed(1)}`.padEnd(20); }).join('')); }
  const v = {};
  v.Z1 = KS.every(K => NB.every(n => d[K][n] >= -band[K][n]));
  v.Z2 = [64, 128].every(K => ['1/6', '1/3'].every(n => d[K][n] > band[K][n]));
  v.Z3 = res.every(r => r.same && r.worstAfter <= 1e-12);
  console.log(`\n${checks}`);
  console.log('\nverdict: ' + Object.entries(v).map(([k, x]) => `${k} ${x ? 'held' : 'killed'}`).join(', ') + `; ${secs} s`);
  fs.writeFileSync(path.join(root, 'runs/ksw/run5.json'), JSON.stringify({ least, d, res }));
}
