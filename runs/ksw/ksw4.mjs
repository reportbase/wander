// KSW run 4: the best mark share at each K (plans/ksw-plan.md, run 4; predictions committed first).
// Runs browse-cycle.html's closed cycle headless with a mark [p1 − c·H1, p1 + c·H1] about the next pivot, c = tan(πf/2),
// so it covers a share f of the next read's heat (the writer's conversion, here once a run, never in the page).
// Run from the repo root: node runs/ksw/ksw4.mjs > runs/ksw/run4.txt
import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/')('playwright');
import http from 'http'; import fs from 'fs'; import path from 'path';
const root = process.cwd();
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': f.endsWith('.html') ? 'text/html' : 'text/plain' }); r.end(d); } }); }).listen(8767);
const b = await chromium.launch(); const pg = await b.newPage();
const errs = []; pg.on('pageerror', e => errs.push(String(e)));
await pg.route(/fonts\./, r => r.abort());
await pg.goto('http://localhost:8767/browse-cycle.html?K=16&run=0&change=0'); await pg.waitForTimeout(300);
const t0 = Date.now();
const KS = [8, 16, 32, 64, 128], FS = [1 / 64, 1 / 32, 1 / 16, 1 / 8, 1 / 4, 1 / 2], SEEDS = [0, 1, 2, 3, 4], N = 2000;
const res = await pg.evaluate(({ KS, FS, SEEDS, N }) => {
  running = false; $('change').checked = false; $('flow').checked = false; $('play').value = 'tip'; $('written').checked = false;
  const out = [];
  for (const K of KS) for (const f of FS) for (const seed of SEEDS) {
    SC.forEach((c, i) => { const m = i - 12; c.ph = (Math.abs(Math.sin(m * 12.9898 + 1.7 + 7.31 * seed) * 43758.5453) % 1) * 2 * Math.PI; });
    if (![...$('K').options].some(o => +o.value === K)) { const o = document.createElement('option'); o.value = String(K); o.textContent = String(K); $('K').add(o); }
    $('K').value = String(K); reset(); T = 0;
    const c = Math.tan(Math.PI * f / 2);
    let atFloor = 0, worstAfter = 0, sh = 0, nsh = 0;
    for (let n = 0; n < N; n++) {
      anim = null; pending = null; read();
      const j = pick(); write(j);
      const [, , mid] = slotSlopes(pending.j), p1 = p + H * mid, H1 = Math.min(H_MAX, Math.max(H_MIN, H * Math.abs(mid)));
      const a = p1 - c * H1, bb = p1 + c * H1, v = paintMean(a, bb);
      if (v) marks.push({ a, b: bb, v, act: acts });
      worstAfter = Math.max(worstAfter, Math.abs(paintMean(a, bb)));
      handover(pending.j); pending = null; p = anim.p1; H = Math.exp(anim.l1); anim = null;
      if (H <= 1.0000001e-6) atFloor++;
      const m = marks[marks.length - 1]; if (m && m.act === acts - 1) { sh += (Math.atan((m.b - p) / H) - Math.atan((m.a - p) / H)) / Math.PI; nsh++; }
    }
    const r = __browse.routes();
    out.push({ K, f, seed, atFloor, worstAfter, same: r.routeSame, acts: r.routeActs, share: nsh ? sh / nsh : null });
  }
  return out;
}, { KS, FS, SEEDS, N });
const secs = ((Date.now() - t0) / 1000).toFixed(0);
const run1 = JSON.parse(fs.readFileSync(path.join(root, 'runs/ksw/run1.json'), 'utf8'));
const med = xs => [...xs].sort((a, b) => a - b)[2];
const unMed = K => med(run1.filter(r => r.K === K && !r.written).map(r => r.atFloor));
const cell = (K, f) => res.filter(r => r.K === K && r.f === f).map(r => r.atFloor);
const fname = f => `1/${Math.round(1 / f)}`;
console.log('KSW run 4: acts at the floor (of 2,000) with a mark of share f of the next read; median over five streams [range]');
console.log('K      ' + FS.map(f => `f = ${fname(f)}`.padEnd(18)).join('') + 'unwritten median   best');
const best = {};
for (const K of KS) {
  let bf = null, bs = Infinity;
  for (const f of FS) { const s = med(cell(K, f)); if (s < bs) { bs = s; bf = f; } }
  best[K] = { f: bf, score: bs };
  console.log(String(K).padEnd(7) + FS.map(f => { const x = cell(K, f); return `${med(x)} [${Math.min(...x)}–${Math.max(...x)}]`.padEnd(18); }).join('') +
    String(unMed(K)).padEnd(19) + `${fname(bf)} (${bs})`);
}
console.log('\nthe mark\'s measured mean share of the next read (stream 0):');
for (const K of KS) console.log(String(K).padEnd(7) + FS.map(f => res.find(r => r.K === K && r.f === f && r.seed === 0).share.toFixed(4).padEnd(18)).join(''));
const v = {};
v.Y1 = best[128].f > best[8].f;
v.Y2 = KS.slice(1).every((K, i) => best[K].f >= best[KS[i]].f);
v.Y3 = KS.every(K => best[K].score <= 0.5 * unMed(K));
v.Y4 = [16, 32, 64, 128].every(K => best[K].score <= best[16].score + 200);
v.Y5 = res.every(r => r.same === r.acts && r.acts === N && r.worstAfter <= 1e-12);
console.log(`\nworst span mean after a write: ${Math.max(...res.map(r => r.worstAfter)).toExponential(2)}; routes the same in ${res.reduce((a, r) => a + r.same, 0)} of ` +
  `${res.reduce((a, r) => a + r.acts, 0)} writes; page errors: ${errs.length ? errs.join('; ') : 'none'}`);
console.log('\nverdict: ' + Object.entries(v).map(([k, x]) => `${k} ${x ? 'held' : 'killed'}`).join(', ') + `; ${secs} s`);
fs.writeFileSync(path.join(root, 'runs/ksw/run4.json'), JSON.stringify(res));
await b.close(); srv.close();
