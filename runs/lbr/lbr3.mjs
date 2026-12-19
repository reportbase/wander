// LBR run 3: the closed cycle on two more LIGO paints (plans/lbr-plan.md, run 3; predictions committed first). Run 2's
// script (runs/lbr/lbr2.mjs: the floor at one sample, the shares held to 2^-30) with two arms, marked RUN 3. Arm U: run 2's
// strain unwhitened, started at the record's middle. Arm E: GW150914's segment whitened, started at the merger ± 0.5, 4 and
// 32 s, the event's span found as a loud place is. Run runs/lbr/prep3.py first.
// Run from the repo root: node runs/lbr/lbr3.mjs > runs/lbr/run3.txt
import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/')('playwright');
import http from 'http'; import fs from 'fs'; import path from 'path';
const root = process.cwd(), CACHE = process.env.LBR3_CACHE || '/tmp/lbr3';
const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]);
  const f = u.startsWith('/lbr3/') ? path.join(CACHE, u.slice(6)) : path.join(root, u);
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': f.endsWith('.html') ? 'text/html' : 'application/octet-stream' }); r.end(d); } }); }).listen(8767);
const loud = { U: JSON.parse(fs.readFileSync(path.join(CACHE, 'U/loud.json'), 'utf8')), E: JSON.parse(fs.readFileSync(path.join(CACHE, 'E/loud.json'), 'utf8')) };
const STARTS = [-32, -4, -0.5, 0.5, 4, 32];                          // RUN 3: arm E's starts, seconds from the merger
const KS = [16, 32, 64, 128], DETS = ['H1', 'L1'], SEEDS = Array.from({ length: 20 }, (_, i) => i + 1), N = 2000;
const t0 = Date.now(), b = await chromium.launch(), errs = [];
const jobs = []; for (const [arm, starts] of [['U', [null]], ['E', STARTS]]) for (const d of starts) for (const det of DETS) for (const K of KS) {
  jobs.push({ arm, d, det, K, play: 'tip', written: false, seed: 0 }); jobs.push({ arm, d, det, K, play: 'tip', written: true, seed: 0 });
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
      reset(); p = arm === 'U' ? S.T / 2 : Ld.merger + d; H = 1;
      let atFloor = 0, worst = 0, pMin = p, pMax = p; const half = new Set(), first = L.map(() => -1), seen = new Set();
      for (let n = 0; n < N; n++) {
        anim = null; pending = null; read(); const j = pick(); write(j);
        if (written && marks.length && marks[marks.length - 1].act === acts) { const m = marks[marks.length - 1];
          worst = Math.max(worst, Math.abs(paintMean(m.a, m.b)) / Math.max(1, Math.abs(m.v))); }
        handover(pending.j); pending = null; p = anim.p1; H = Math.exp(anim.l1); anim = null;
        if (H <= F * 1.0000001) atFloor++; pMin = Math.min(pMin, p); pMax = Math.max(pMax, p);
        if (H <= 0.125 && p >= 0 && p < S.T) seen.add(Math.floor(p * 8));
        half.add(Math.round(Math.log10(H) * 2));
        if (H <= 0.125) L.forEach((w, k) => { if (first[k] < 0 && p >= w.t0 && p < w.t1) first[k] = n + 1; });
      }
      const r = __browse.routes();
      out.push({ arm, d, det, K, play, written, seed, atFloor, halfDecades: half.size, found: first.filter(x => x > 0).length, first,
        same: play !== 'tip' || (r.routeSame === r.routeActs && r.routeActs === N), worst, spans: N * K, range: pMax - pMin, windows: seen.size });
    }
    Math.random = R0; return out;
  }, { jobs: jobs.filter((_, i) => i % P === w), N, loud });
}));
const res = parts.flat(); await b.close(); srv.close();
const secs = ((Date.now() - t0) / 1000).toFixed(0);
const one = (arm, d, det, K, play, written, seed = 0) => res.find(r => r.arm === arm && r.d === d && r.det === det && r.K === K && r.play === play && r.written === written && r.seed === seed);
const rand = (arm, d, det, K) => SEEDS.map(s => one(arm, d, det, K, 'any', true, s).found).sort((a, b) => a - b);
console.log('LBR run 3: the closed cycle on two more LIGO paints, 2,000 acts, thumb 1 s at the start; floor one sample; shares held to 2^-30');
console.log('\nArm U: run 2\'s strain (GPS 1258000000, 508 s), unwhitened power, started at the record\'s middle');
for (const det of DETS) {
  console.log(`\n${det}: K   floor unwritten | written   half-decades   balance found (first act of each found)   random found: median, 19th of 20   spans read   pivot range (s)   windows visited`);
  for (const K of KS) { const u = one('U', null, det, K, 'tip', false), w = one('U', null, det, K, 'tip', true), rr = rand('U', null, det, K);
    console.log(`    ${String(K).padEnd(4)}${String(u.atFloor).padStart(5)} | ${String(w.atFloor).padEnd(9)} ${String(u.halfDecades).padStart(4)} | ${String(w.halfDecades).padEnd(7)} ` +
      `${String(w.found).padStart(3)} (${w.first.map((x, k) => x > 0 ? `#${k + 1}@${x}` : '').filter(Boolean).join(' ') || '–'})`.padEnd(48) +
      `${rr[9]}, ${rr[18]}`.padEnd(12) + `${w.spans}`.padEnd(9) + `${w.range.toFixed(2)}`.padEnd(10) + `${w.windows}`); }
}
console.log('\nArm E: GW150914\'s segment (GPS 1126259208 to 1126259716), whitened, started at the merger ± 0.5, 4 and 32 s; the event 0.2 s before the merger to 0.05 s after');
const cnt = (d2, f) => [d2, -d2].reduce((s, d) => s + DETS.reduce((s2, det) => s2 + KS.reduce((s3, K) => s3 + f(d, det, K), 0), 0), 0);
for (const d of STARTS) {
  console.log(`\nstart merger ${d > 0 ? '+' : '−'} ${Math.abs(d)} s: det K   floor unwritten | written   balance found the event (first act), unwritten | written   random found: of 20 seeds   pivot range (s)   windows visited`);
  for (const det of DETS) for (const K of KS) { const u = one('E', d, det, K, 'tip', false), w = one('E', d, det, K, 'tip', true), rr = rand('E', d, det, K);
    console.log(`    ${det} ${String(K).padEnd(4)}${String(u.atFloor).padStart(5)} | ${String(w.atFloor).padEnd(9)} ` +
      `${u.found ? 'yes@' + u.first[0] : 'no'} | ${w.found ? 'yes@' + w.first[0] : 'no'}`.padEnd(28) + `${rr.reduce((a, b) => a + b, 0)}`.padEnd(8) + `${w.range.toFixed(2)}`.padEnd(10) + `${w.windows}`); }
}
const seedCount = (d2, s) => cnt(d2, (d, det, K) => one('E', d, det, K, 'any', true, s).found);
const near = cnt(0.5, (d, det, K) => one('E', d, det, K, 'tip', true).found), far = cnt(32, (d, det, K) => one('E', d, det, K, 'tip', true).found), mid = cnt(4, (d, det, K) => one('E', d, det, K, 'tip', true).found);
const nearR = SEEDS.map(s => seedCount(0.5, s)).sort((a, b) => a - b), midR = SEEDS.map(s => seedCount(4, s)).sort((a, b) => a - b), farR = SEEDS.map(s => seedCount(32, s)).sort((a, b) => a - b);
console.log(`\nthe event found by the balance's 16 written browses: from 0.5 s ${near}, from 4 s ${mid}, from 32 s ${far}`);
console.log(`the seeds' counts over the same 16 (sorted): from 0.5 s [${nearR}], from 4 s [${midR}], from 32 s [${farR}]`);
const v = {}, U = r => r.arm === 'U';
v.D0 = res.every(r => r.same) && res.filter(r => r.written).every(r => r.worst <= 1e-9);
v.D0U = res.filter(U).every(r => r.same) && res.filter(r => U(r) && r.written).every(r => r.worst <= 1e-9);
v.D1 = DETS.every(d => KS.every(K => one('U', null, d, K, 'tip', false).atFloor >= 0.9 * N));
v.D2 = DETS.every(d => KS.every(K => one('U', null, d, K, 'tip', true).atFloor <= 0.5 * one('U', null, d, K, 'tip', false).atFloor));
v.D3 = DETS.every(d => KS.every(K => one('U', null, d, K, 'tip', true).range >= 10));
v.D4 = DETS.every(d => KS.every(K => one('U', null, d, K, 'tip', true).found > rand('U', null, d, K)[18]));
v.D5 = DETS.every(d => KS.every(K => one('U', null, d, K, 'tip', true).found >= 1));
v.D6 = near > nearR[18];
v.D7 = far === 0;
console.log(`\nworst span after a write, relative: ${Math.max(...res.filter(r => r.written).map(r => r.worst)).toExponential(2)}; routes the same in every balance write: ${res.every(r => r.same)} (arm U ${v.D0U}); ` +
  `the full scan reads ${loud.U.H1.n} samples a detector; page errors: ${errs.length ? errs.join('; ') : 'none'}`);
delete v.D0U;
console.log('\nverdict: ' + Object.entries(v).map(([k, x]) => `${k} ${x ? 'held' : 'killed'}`).join(', ') + `; ${res.length} browses, ${secs} s`);
fs.writeFileSync(path.join(root, 'runs/lbr/run3.json'), JSON.stringify(res));
