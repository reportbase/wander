// LBR run 5: the write's mark sized to the paint's scale (plans/lbr-plan.md, run 5; predictions committed first). Run 4's
// script (runs/lbr/lbr4.mjs) with the floor back at one sample and the page's write replaced by the same code with the mark
// at half-width max((√2 − 1)·H₁, M), M = 1/8, 1/2 and 2 s, marked RUN 5; a job's d is its M (0 for the unwritten balance,
// run once). Run runs/lbr/prep3.py first. Run from the repo root: node runs/lbr/lbr5.mjs > runs/lbr/run5.txt
import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/')('playwright');
import http from 'http'; import fs from 'fs'; import path from 'path';
const root = process.cwd(), CACHE = process.env.LBR3_CACHE || '/tmp/lbr3';
const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]);
  const f = u.startsWith('/lbr3/') ? path.join(CACHE, u.slice(6)) : path.join(root, u);
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': f.endsWith('.html') ? 'text/html' : 'application/octet-stream' }); r.end(d); } }); }).listen(8767);
const loud = { U: JSON.parse(fs.readFileSync(path.join(CACHE, 'U/loud.json'), 'utf8')), E: JSON.parse(fs.readFileSync(path.join(CACHE, 'E/loud.json'), 'utf8')) };
const MS = [1 / 8, 1 / 2, 2];                                      // RUN 5: the mark's fixed half-widths, seconds
const KS = [16, 32, 64, 128], DETS = ['H1', 'L1'], SEEDS = Array.from({ length: 20 }, (_, i) => i + 1), N = 2000;
const t0 = Date.now(), b = await chromium.launch(), errs = [];
const jobs = []; for (const det of DETS) for (const K of KS) jobs.push({ arm: 'U', d: 0, det, K, play: 'tip', written: false, seed: 0 });   // RUN 5: unwritten once
for (const [arm, starts] of [['U', MS]]) for (const d of starts) for (const det of DETS) for (const K of KS) {
  jobs.push({ arm, d, det, K, play: 'tip', written: true, seed: 0 });
  for (const seed of SEEDS) jobs.push({ arm, d, det, K, play: 'any', written: true, seed }); }
const P = 4;
const parts = await Promise.all(Array.from({ length: P }, async (_, w) => {
  const pg = await b.newPage(); pg.on('pageerror', e => errs.push(String(e))); await pg.route(/fonts\./, r => r.abort());
  await pg.goto('http://localhost:8767/browse-cycle.html?K=16&run=0&change=0'); await pg.waitForTimeout(300);
  return pg.evaluate(async ({ jobs, N, loud }) => {
    running = false; $('change').checked = false; $('flow').checked = false; $('mark').value = 'quarter';
    const data = {};
    for (const arm of ['U', 'E']) for (const det of ['H1', 'L1']) { const e = new Float64Array(await (await fetch(`/lbr3/${arm}/${det}.paint`)).arrayBuffer()),
      c = new Float64Array(await (await fetch(`/lbr3/${arm}/${det}.csum`)).arrayBuffer()); data[arm + det] = { e, c, n: e.length, dt: 1 / loud[arm][det].fs, T: loud[arm][det].T }; }
    let S;                                                               // the stream in use
    const I = x => { if (x <= 0) return 0; if (x >= S.T) return S.c[S.n] * S.dt;     // the paint's integral from 0 to x
      const u = x / S.dt, i = Math.floor(u); return (S.c[i] + (u - i) * S.e[i]) * S.dt; };
    // the stream's span mean, less what the writes took: the page's paintMean, its sines replaced by the record
    paintMean = function (a, b) {
      if (a > b) [a, b] = [b, a];
      if (!isFinite(a) || !isFinite(b)) return 0;
      const w = b - a; let s = w > 0 ? (I(b) - I(a)) / w : (a > 0 && a < S.T ? S.e[Math.floor(a / S.dt)] : 0);
      let taken = 0;
      for (const m of marks) { const lo = Math.max(a, m.a), hi = Math.min(b, m.b);
        if (hi > lo) taken += m.v * Math.exp(-(acts - m.act) / GROW) * (hi - lo); }
      return s - (w > 0 ? taken / w : 0);
    };
    // RUN 2: the floor at one sample. The page's nextOf (the one place the floor is applied, by the handover and the
    // quarter alike) with that floor.
    const F = 1 / loud.U.H1.fs;
    // RUN 5: the write's mark at half-width max((√2 − 1)·H₁, M) about the next pivot: the page's write with that width
    let M = 0;
    write = function (j) {
      if (anim || pending) return;
      pending = { j, t0: performance.now() };
      const [s0, s1] = slotSlopes(j); keptSpan = [p + H * s0, p + H * s1]; lastPivot = p; kept = j;
      if ($('written').checked) {
        const { p1, H1 } = nextOf(j), w = Math.max(QUARTER * H1, M), a = p1 - w, b = p1 + w;
        if (isFinite(a) && isFinite(b)) { const v = paintMean(a, b); if (v) marks.push({ a, b, v, act: acts }); }
        read();
      }
    };
    nextOf = function (j) { const mid = slotSlopes(j)[2]; return { p1: p + H * mid, H1: Math.min(H_MAX, Math.max(F, H * Math.abs(mid))) }; };
    // RUN 2: the read holds each share to a grain of 2^-30, so every sum the routes form is exact and a tie is a tie.
    const read0 = read, Q = 2 ** -30;
    read = function () { read0(); for (let j = 0; j < K; j++) held[j] = Math.round(held[j] / Q) * Q; };
    const R0 = Math.random, rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
    const out = [];
    for (const { arm, d, det, K, play, written, seed } of jobs) {
      S = data[arm + det]; const Ld = loud[arm][det];
      const L = arm === 'U' ? Ld.loud : [{ t0: Ld.event[0], t1: Ld.event[1] }];   // RUN 3: arm E's loud place is the event's span
      if (![...$('K').options].some(o => +o.value === K)) { const o = document.createElement('option'); o.value = String(K); o.textContent = String(K); $('K').add(o); }
      $('K').value = String(K); $('play').value = play; $('written').checked = written; Math.random = play === 'any' ? rng(seed) : R0;
      M = d; reset(); p = S.T / 2; H = 1;                              // RUN 5: the mark's half-width, d
      const hs = []; let atFloor = 0, worst = 0, pMin = p, pMax = p; const half = new Set(), first = L.map(() => -1), seen = new Set();
      for (let n = 0; n < N; n++) {
        anim = null; pending = null; read(); const j = pick(); write(j);
        if (written && marks.length && marks[marks.length - 1].act === acts) { const m = marks[marks.length - 1];
          worst = Math.max(worst, Math.abs(paintMean(m.a, m.b)) / Math.max(1, Math.abs(m.v))); }
        handover(pending.j); pending = null; p = anim.p1; H = Math.exp(anim.l1); anim = null;
        if (H <= F * 1.0000001) atFloor++; pMin = Math.min(pMin, p); pMax = Math.max(pMax, p);
        const fine = H <= 0.125 * 1.0000001; hs.push(H);              // RUN 5: run 4's fix to the measure
        if (fine && p >= 0 && p < S.T) seen.add(Math.floor(p * 8));
        half.add(Math.round(Math.log10(H) * 2));
        if (fine) L.forEach((w, k) => { if (first[k] < 0 && p >= w.t0 && p < w.t1) first[k] = n + 1; });
      }
      const r = __browse.routes();
      out.push({ arm, d, det, K, play, written, seed, atFloor, halfDecades: half.size, found: first.filter(x => x > 0).length, first,
        same: play !== 'tip' || (r.routeSame === r.routeActs && r.routeActs === N), worst, spans: N * K, range: pMax - pMin, windows: seen.size,
        q: (hs.sort((a, b) => a - b), [0.1, 0.5, 0.9, 0.99].map(f => hs[Math.floor(f * hs.length)])) });
    }
    Math.random = R0; return out;
  }, { jobs: jobs.filter((_, i) => i % P === w), N, loud });
}));
const res = parts.flat(); await b.close(); srv.close();
const secs = ((Date.now() - t0) / 1000).toFixed(0);
const one = (d, det, K, play, written, seed = 0) => res.find(r => r.d === d && r.det === det && r.K === K && r.play === play && r.written === written && r.seed === seed);
const rand = (d, det, K) => SEEDS.map(s => one(d, det, K, 'any', true, s).found).sort((a, b) => a - b);
const fm = d => d >= 1 ? `${d} s` : `1/${Math.round(1 / d)} s`;
console.log('LBR run 5: the closed cycle on unwhitened LIGO power (GPS 1258000000, 508 s), 2,000 acts from the record\'s middle, thumb 1 s; floor one sample; shares held to 2^-30; the mark at half-width max((√2 − 1)·H₁, M)');
for (const d of MS) for (const det of DETS) {
  console.log(`\nM ${fm(d)}, ${det}: K   floor unwritten | written   half-decades   balance found (first act of each found)   random found: median, 19th of 20   pivot range (s)   windows visited   written thumb 10/50/90/99% (s)`);
  for (const K of KS) { const u = one(0, det, K, 'tip', false), w = one(d, det, K, 'tip', true), rr = rand(d, det, K);
    console.log(`    ${String(K).padEnd(4)}${String(u.atFloor).padStart(5)} | ${String(w.atFloor).padEnd(9)} ${String(u.halfDecades).padStart(4)} | ${String(w.halfDecades).padEnd(7)} ` +
      `${String(w.found).padStart(3)} (${w.first.map((x, k) => x > 0 ? `#${k + 1}@${x}` : '').filter(Boolean).join(' ') || '–'})`.padEnd(48) +
      `${rr[9]}, ${rr[18]}`.padEnd(12) + `${w.range.toFixed(2)}`.padEnd(10) + `${w.windows}`.padEnd(6) + w.q.map(x => x.toExponential(1)).join(' ')); }
}
const med = (d, det) => { const x = KS.map(K => one(d, det, K, 'tip', true).range).sort((a, b) => a - b); return (x[1] + x[2]) / 2; };
console.log('\nthe written balance\'s pivot range, median over K (s): ' + DETS.map(det => `${det} ` + MS.map(d => `${fm(d)} ${med(d, det).toFixed(2)}`).join(', ')).join('; '));
const v = {}, H2 = 1 / 2;
v.H0 = res.every(r => r.same) && res.filter(r => r.written).every(r => r.worst <= 1e-9);
v.H1 = DETS.every(d => KS.every(K => one(H2, d, K, 'tip', true).atFloor <= 0.5 * one(0, d, K, 'tip', false).atFloor));
v.H2 = DETS.every(d => KS.every(K => one(H2, d, K, 'tip', true).range >= 50));
v.H3 = DETS.every(det => med(H2, det) > med(1 / 8, det));
v.H4 = DETS.every(d => KS.every(K => one(H2, d, K, 'tip', true).found > rand(H2, d, K)[18]));
v.H5 = DETS.every(d => KS.every(K => one(H2, d, K, 'tip', true).found >= 1));
console.log(`\nworst span after a write, relative: ${Math.max(...res.filter(r => r.written).map(r => r.worst)).toExponential(2)}; routes the same in every balance write: ${res.every(r => r.same)}; ` +
  `the full scan reads ${loud.U.H1.n} samples a detector; page errors: ${errs.length ? errs.join('; ') : 'none'}`);
console.log('\nverdict: ' + Object.entries(v).map(([k, x]) => `${k} ${x ? 'held' : 'killed'}`).join(', ') + `; ${res.length} browses, ${secs} s`);
fs.writeFileSync(path.join(root, 'runs/lbr/run5.json'), JSON.stringify(res));
