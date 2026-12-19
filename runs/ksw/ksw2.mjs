// KSW run 2: the floor's clamp against the paint's finest scale (plans/ksw-plan.md, run 2; predictions committed first).
// Runs browse-cycle.html's own code headless in three arms: A the page as it is (run 1 again), B the floor moved to
// 1e-10 with the paint unchanged, C the floor kept at 1e-6 with the paint carried down to 1e-10 (scales m = −20 … 12).
// Counts the acts at the bottom (thumb ≤ 1e-6), the clamped acts, the half-decades visited, the float-thin acts (arm B)
// and the newest mark's share of the next read's heat (the writer's measure, taken here, never by the page).
// Run from the repo root: node runs/ksw/ksw2.mjs > runs/ksw/run2.txt
import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/')('playwright');
import http from 'http'; import fs from 'fs'; import path from 'path';
const root = process.cwd();
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': f.endsWith('.html') ? 'text/html' : 'text/plain' }); r.end(d); } }); }).listen(8767);
const b = await chromium.launch(); const pg = await b.newPage();
const errs = []; pg.on('pageerror', e => errs.push(String(e)));
await pg.route(/fonts\./, r => r.abort());
await pg.goto('http://localhost:8767/browse-cycle.html?K=16&run=0&change=0'); await pg.waitForTimeout(300);
const t0 = Date.now();
const ARMS = { A: [4, 8, 16, 32, 64, 128], B: [8, 16, 32, 64, 128], C: [8, 16, 32, 64, 128] }, SEEDS = [0, 1, 2, 3, 4], N = 2000;
const res = await pg.evaluate(({ ARMS, SEEDS, N }) => {
  running = false; $('change').checked = false; $('flow').checked = false; $('play').value = 'tip';
  const out = [];
  for (const [arm, KS] of Object.entries(ARMS)) for (const K of KS) for (const seed of SEEDS) for (const written of [false, true]) {
    const F = arm === 'B' ? 1e-10 : 1e-6, mLo = arm === 'C' ? -20 : -12;
    SC.length = 0;                                                                 // the stream: run 1's phases, a seed added
    for (let m = mLo; m <= 12; m++) SC.push({ lam: Math.pow(10, m / 2), ph: (Math.abs(Math.sin(m * 12.9898 + 1.7 + 7.31 * seed) * 43758.5453) % 1) * 2 * Math.PI });
    if (![...$('K').options].some(o => +o.value === K)) { const o = document.createElement('option'); o.value = String(K); o.textContent = String(K); $('K').add(o); }
    $('K').value = String(K); $('written').checked = written;
    reset(); T = 0;
    let bottom = 0, clamped = 0, thin = 0, worstAfter = 0, shC = 0, nC = 0, shU = 0, nU = 0; const half = new Set();
    for (let n = 0; n < N; n++) {
      anim = null; pending = null;
      if (arm === 'B' && H * E[2] < 1e-9 * Math.abs(p)) thin++;
      read();
      const j = pick(); write(j);
      const nm = marks.length, newMark = written && nm && marks[nm - 1].act === acts ? marks[nm - 1] : null;
      if (written && isFinite(keptSpan[0]) && isFinite(keptSpan[1])) worstAfter = Math.max(worstAfter, Math.abs(paintMean(keptSpan[0], keptSpan[1])));
      const mid = slotSlopes(pending.j)[2], want = H * Math.abs(mid), wasClamped = want < F || want > H_MAX;
      if (arm === 'A') handover(pending.j);
      else {                                                   // the page's handover, its floor F
        const p1 = p + H * mid; let H1 = Math.min(H_MAX, Math.max(F, want));
        acts++; growBack(); record.push({ act: acts, j: pending.j, p: p1, H: H1 }); moveTo(p1, H1);
      }
      pending = null; p = anim.p1; H = Math.exp(anim.l1); anim = null;
      if (wasClamped) clamped++;
      if (H <= 1.0000001e-6) bottom++;
      half.add(Math.round(Math.log10(H) * 2));
      if (newMark) { const sh = (Math.atan((newMark.b - p) / H) - Math.atan((newMark.a - p) / H)) / Math.PI;
        if (wasClamped) { shC += sh; nC++; } else { shU += sh; nU++; } }
    }
    const r = __browse.routes();
    out.push({ arm, K, seed, written, bottom, clamped, thin, halfDecades: half.size, same: r.routeSame, acts: r.routeActs, worstAfter,
      shareClamped: nC ? shC / nC : null, nClamped: nC, shareFree: nU ? shU / nU : null, nFree: nU });
  }
  return out;
}, { ARMS, SEEDS, N });
const secs = ((Date.now() - t0) / 1000).toFixed(0);
const row = (arm, K, seed, w) => res.find(r => r.arm === arm && r.K === K && r.seed === seed && r.written === w);
const f3 = x => x === null ? '–' : x.toFixed(3);
for (const [arm, KS] of Object.entries(ARMS)) {
  console.log(`\nArm ${arm}: acts at the bottom (of 2,000), without | with the writes; half-decades visited in ()`);
  console.log('K      ' + SEEDS.map(s => `stream ${s}`.padEnd(22)).join(''));
  for (const K of KS) console.log(String(K).padEnd(7) + SEEDS.map(s => { const a = row(arm, K, s, false), c = row(arm, K, s, true);
    return `${a.bottom} (${a.halfDecades}) | ${c.bottom} (${c.halfDecades})`.padEnd(22); }).join(''));
  console.log(`Arm ${arm}, with the writes: acts clamped; the newest mark's mean share of the next read, clamped acts | free acts`);
  for (const K of KS) console.log(String(K).padEnd(7) + SEEDS.map(s => { const c = row(arm, K, s, true);
    return `${c.clamped}; ${f3(c.shareClamped)} | ${f3(c.shareFree)}`.padEnd(22); }).join(''));
}
const run1 = JSON.parse(fs.readFileSync(path.join(root, 'runs/ksw/run1.json'), 'utf8'));
const v = {};
v.W0 = run1.length === 60 && run1.every(r => { const a = row('A', r.K, r.seed, r.written); return a && a.bottom === r.atFloor && a.halfDecades === r.halfDecades; });
v.W1 = ARMS.B.every(K => SEEDS.every(s => row('B', K, s, false).bottom >= 0.9 * N));
v.W2 = ARMS.B.filter(K => K >= 16).every(K => SEEDS.every(s => row('B', K, s, true).bottom <= 0.5 * row('B', K, s, false).bottom));
v.W3 = SEEDS.filter(s => row('C', 128, s, true).bottom > 0.5 * row('C', 128, s, false).bottom).length >= 4;
v.W4 = res.filter(r => r.arm === 'B').every(r => r.thin <= 0.01 * N);
console.log(`\nfloat-thin acts in arm B, worst run: ${Math.max(...res.filter(r => r.arm === 'B').map(r => r.thin))}; worst kept-span mean after a write: ` +
  `${Math.max(...res.map(r => r.worstAfter)).toExponential(2)}; routes the same in ${res.reduce((a, r) => a + r.same, 0)} of ` +
  `${res.reduce((a, r) => a + r.acts, 0)} writes; page errors: ${errs.length ? errs.join('; ') : 'none'}`);
console.log('\nverdict: ' + Object.entries(v).map(([k, x]) => `${k} ${x ? 'held' : 'killed'}`).join(', ') + `; ${secs} s`);
fs.writeFileSync(path.join(root, 'runs/ksw/run2.json'), JSON.stringify(res));
await b.close(); srv.close();
