// KSW run 3: a write's mark that does not shrink with K (plans/ksw-plan.md, run 3; predictions committed first).
// Runs browse-cycle.html's own code headless. Arm A is the page as it is; arm N marks the next read's near field
// [p1 − H1, p1 + H1]; arm S marks the K = 16 face's slot (laid on the read that kept it) holding the kept middle. The
// mark's level is taken as the page takes it: the paint's mean over the span when written, fading by e^(−1/GROW) an act.
// Run from the repo root: node runs/ksw/ksw3.mjs > runs/ksw/run3.txt
import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/')('playwright');
import http from 'http'; import fs from 'fs'; import path from 'path';
const root = process.cwd();
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': f.endsWith('.html') ? 'text/html' : 'text/plain' }); r.end(d); } }); }).listen(8767);
const b = await chromium.launch(); const pg = await b.newPage();
const errs = []; pg.on('pageerror', e => errs.push(String(e)));
await pg.route(/fonts\./, r => r.abort());
await pg.goto('http://localhost:8767/browse-cycle.html?K=16&run=0&change=0'); await pg.waitForTimeout(300);
const t0 = Date.now();
const RUNS = [['A', [4, 8, 16, 32, 64, 128], [false, true]], ['N', [8, 16, 32, 64, 128], [true]], ['S', [16, 32, 64, 128], [true]]];
const SEEDS = [0, 1, 2, 3, 4], N = 2000;
const res = await pg.evaluate(({ RUNS, SEEDS, N }) => {
  running = false; $('change').checked = false; $('flow').checked = false; $('play').value = 'tip';
  buildStage(16); const E16 = Float64Array.from(E);                     // the K = 16 face, built by the page's own roots
  const out = [];
  for (const [arm, KS, WS] of RUNS) for (const K of KS) for (const seed of SEEDS) for (const written of WS) {
    SC.forEach((c, i) => { const m = i - 12; c.ph = (Math.abs(Math.sin(m * 12.9898 + 1.7 + 7.31 * seed) * 43758.5453) % 1) * 2 * Math.PI; });
    if (![...$('K').options].some(o => +o.value === K)) { const o = document.createElement('option'); o.value = String(K); o.textContent = String(K); $('K').add(o); }
    $('K').value = String(K); $('written').checked = arm === 'A' && written;
    reset(); T = 0;
    let atFloor = 0, clamped = 0, worstAfter = 0, sh = 0, nsh = 0; const half = new Set();
    for (let n = 0; n < N; n++) {
      anim = null; pending = null; read();
      const j = pick(); write(j);
      const [, , mid] = slotSlopes(pending.j), want = H * Math.abs(mid);
      const p1 = p + H * mid, H1 = Math.min(H_MAX, Math.max(H_MIN, want));
      let span = null;
      if (arm === 'A' && written) span = keptSpan;
      if (arm === 'N') span = [p1 - H1, p1 + H1];
      if (arm === 'S') { const side = mid > 0 ? 1 : -1, a = Math.abs(mid); let i = 0; while (i < 7 && !(a < E16[2 * i + 2])) i++;
        if (i < 7) span = side > 0 ? [p + H * E16[2 * i], p + H * E16[2 * i + 2]] : [p + H * -E16[2 * i + 2], p + H * -E16[2 * i]]; }
      if (arm !== 'A' && span && isFinite(span[0]) && isFinite(span[1])) {
        const v = paintMean(span[0], span[1]); if (v) marks.push({ a: span[0], b: span[1], v, act: acts });
      }
      if (span && isFinite(span[0]) && isFinite(span[1])) worstAfter = Math.max(worstAfter, Math.abs(paintMean(span[0], span[1])));
      const nm = marks.length, newMark = nm && marks[nm - 1].act === acts ? marks[nm - 1] : null;
      handover(pending.j); pending = null; p = anim.p1; H = Math.exp(anim.l1); anim = null;
      if (want < H_MIN || want > H_MAX) clamped++;
      if (H <= 1.0000001e-6) atFloor++;
      half.add(Math.round(Math.log10(H) * 2));
      if (newMark) { sh += (Math.atan((newMark.b - p) / H) - Math.atan((newMark.a - p) / H)) / Math.PI; nsh++; }
    }
    const r = __browse.routes();
    out.push({ arm, K, seed, written, atFloor, clamped, halfDecades: half.size, same: r.routeSame, acts: r.routeActs, worstAfter, share: nsh ? sh / nsh : null });
  }
  return out;
}, { RUNS, SEEDS, N });
const secs = ((Date.now() - t0) / 1000).toFixed(0);
const row = (arm, K, seed, w) => res.find(r => r.arm === arm && r.K === K && r.seed === seed && r.written === w);
const un = (K, s) => row('A', K, s, false).atFloor;
for (const [arm, KS] of RUNS) {
  console.log(`\nArm ${arm}, with the writes: acts at the floor (of 2,000) [unwritten]; half-decades (); the newest mark's mean share of the next read`);
  console.log('K      ' + SEEDS.map(s => `stream ${s}`.padEnd(26)).join(''));
  for (const K of KS) console.log(String(K).padEnd(7) + SEEDS.map(s => { const c = row(arm, K, s, true);
    return `${c.atFloor} [${un(K, s)}] (${c.halfDecades}) ${c.share === null ? '–' : c.share.toFixed(3)}`.padEnd(26); }).join(''));
}
const run1 = JSON.parse(fs.readFileSync(path.join(root, 'runs/ksw/run1.json'), 'utf8'));
const v = {};
v.W0 = run1.length === 60 && run1.every(r => { const a = row('A', r.K, r.seed, r.written); return a && a.atFloor === r.atFloor && a.halfDecades === r.halfDecades; });
v.X1 = [8, 16, 32, 64, 128].every(K => SEEDS.every(s => row('N', K, s, true).atFloor <= 0.5 * un(K, s)));
v.X2 = SEEDS.every(s => row('N', 128, s, true).atFloor <= row('N', 16, s, true).atFloor + 200);
v.X3 = [64, 128].every(K => SEEDS.every(s => row('S', K, s, true).atFloor <= 0.5 * un(K, s)));
v.X4 = SEEDS.every(s => { const a = row('A', 16, s, true), c = row('S', 16, s, true); return a.atFloor === c.atFloor && a.halfDecades === c.halfDecades; });
console.log(`\nworst span mean after a write: ${Math.max(...res.map(r => r.worstAfter)).toExponential(2)}; routes the same in ${res.reduce((a, r) => a + r.same, 0)} of ` +
  `${res.reduce((a, r) => a + r.acts, 0)} writes; page errors: ${errs.length ? errs.join('; ') : 'none'}`);
console.log('\nverdict: ' + Object.entries(v).map(([k, x]) => `${k} ${x ? 'held' : 'killed'}`).join(', ') + `; ${secs} s`);
fs.writeFileSync(path.join(root, 'runs/ksw/run3.json'), JSON.stringify(res));
await b.close(); srv.close();
