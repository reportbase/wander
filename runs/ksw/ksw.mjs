// KSW run 1: how many slots a closed cycle needs (plans/ksw-plan.md; predictions committed first).
// Runs browse-cycle.html's own code headless: for K = 4 … 128, five streams, the writes written or not, 2,000 acts from
// the start, the stream not changing. Counts the acts at rest at the floor (thumb 1e-6), the half-decades of thumb
// visited, the routes' agreement and the kept span's mean after each write.
// Run from the repo root: node runs/ksw/ksw.mjs > runs/ksw/run1.txt
import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/')('playwright');
import http from 'http'; import fs from 'fs'; import path from 'path';
const root = process.cwd();
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': f.endsWith('.html') ? 'text/html' : 'text/plain' }); r.end(d); } }); }).listen(8767);
const b = await chromium.launch(); const pg = await b.newPage();
const errs = []; pg.on('pageerror', e => errs.push(String(e)));
await pg.route(/fonts\./, r => r.abort());
await pg.goto('http://localhost:8767/browse-cycle.html?K=16&run=0&change=0'); await pg.waitForTimeout(300);
const t0 = Date.now();
const KS = [4, 8, 16, 32, 64, 128], SEEDS = [0, 1, 2, 3, 4], N = 2000;
const res = await pg.evaluate(({ KS, SEEDS, N }) => {
  running = false; $('change').checked = false; $('flow').checked = false; $('play').value = 'tip';
  const out = [];
  for (const K of KS) for (const seed of SEEDS) for (const written of [false, true]) {
    SC.forEach((c, i) => { const m = i - 12;                                       // the stream: the page's phases, a seed added
      c.ph = (Math.abs(Math.sin(m * 12.9898 + 1.7 + 7.31 * seed) * 43758.5453) % 1) * 2 * Math.PI; });
    if (![...$('K').options].some(o => +o.value === K)) { const o = document.createElement('option'); o.value = String(K); o.textContent = String(K); $('K').add(o); }
    $('K').value = String(K); $('written').checked = written;
    reset(); T = 0;
    let atFloor = 0, worstAfter = 0; const half = new Set();
    for (let n = 0; n < N; n++) {
      anim = null; pending = null; read();
      const j = pick(); write(j);
      if (written && isFinite(keptSpan[0]) && isFinite(keptSpan[1])) worstAfter = Math.max(worstAfter, Math.abs(paintMean(keptSpan[0], keptSpan[1])));
      handover(pending.j); pending = null; p = anim.p1; H = Math.exp(anim.l1); anim = null;
      if (H <= 1.0000001e-6) atFloor++;
      half.add(Math.round(Math.log10(H) * 2));
    }
    const r = __browse.routes();
    out.push({ K, seed, written, atFloor, halfDecades: half.size, same: r.routeSame, acts: r.routeActs, worstAfter });
  }
  return out;
}, { KS, SEEDS, N });
const secs = ((Date.now() - t0) / 1000).toFixed(0);
const row = (K, seed, w) => res.find(r => r.K === K && r.seed === seed && r.written === w);
console.log('KSW run 1: acts at rest at the floor (of 2,000), without | with the writes written; half-decades of thumb visited in ()');
console.log('K      ' + SEEDS.map(s => `stream ${s}`.padEnd(22)).join(''));
for (const K of KS) console.log(String(K).padEnd(7) + SEEDS.map(s => { const a = row(K, s, false), c = row(K, s, true);
  return `${a.atFloor} (${a.halfDecades}) | ${c.atFloor} (${c.halfDecades})`.padEnd(22); }).join(''));
const v = {};
v.S1 = res.filter(r => !r.written).every(r => r.atFloor >= 0.9 * N);
v.S2 = SEEDS.every(s => row(4, s, true).atFloor >= 0.9 * N);
v.S3 = KS.filter(K => K >= 8).every(K => SEEDS.every(s => row(K, s, true).atFloor <= 0.5 * row(K, s, false).atFloor));
v.S4 = SEEDS.every(s => row(8, s, true).atFloor <= 0.5 * N);
v.S5 = res.every(r => r.same === r.acts && r.acts === N) && res.every(r => r.worstAfter <= 1e-12);
console.log(`\nworst kept-span mean after a write: ${Math.max(...res.map(r => r.worstAfter)).toExponential(2)}; routes the same in ` +
  `${res.reduce((a, r) => a + r.same, 0)} of ${res.reduce((a, r) => a + r.acts, 0)} writes; page errors: ${errs.length ? errs.join('; ') : 'none'}`);
console.log('\nverdict: ' + Object.entries(v).map(([k, x]) => `${k} ${x ? 'held' : 'killed'}`).join(', ') + `; ${secs} s`);
fs.writeFileSync(path.join(root, 'runs/ksw/run1.json'), JSON.stringify(res));
await b.close(); srv.close();
