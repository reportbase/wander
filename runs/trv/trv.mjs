// TRV run 1: the closed cycle's travel against the stream's spectrum (plans/trv-plan.md; predictions committed first).
// node runs/trv/trv.mjs band → the band: eight sets of forty fresh streams (seeds 1,000 to 1,319), shapes P, RW and W,
//                              runs/trv/run1-band.json
// node runs/trv/trv.mjs test → the code checks (T0) and the forty test streams (seeds 5 to 44), five shapes, against the
//                              band, runs/trv/run1.json
// browse-cycle.html's own read, routes, write (a quarter) and handover; its paintMean replaced by the same closed form with
// an amplitude A_m per scale (the page's own kept for P). Four pages side by side. Run from the repo root.
import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/')('playwright');
import http from 'http'; import fs from 'fs'; import path from 'path';
const mode = process.argv[2]; if (!['band', 'test'].includes(mode)) throw new Error('band or test');
const root = process.cwd();
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': f.endsWith('.html') ? 'text/html' : 'text/plain' }); r.end(d); } }); }).listen(8768);
const KS = [16, 32, 64, 128], N = 2000;
// the shapes: an exponent below the start thumb (λ ≤ 1) and above it
const SHAPES = { W: [-0.5, -0.5], P: [0, 0], RW: [0.5, -0.5], PW: [0, -0.5], R: [0.5, 0.5] };
const amps = sh => { const [lo, hi] = SHAPES[sh]; const a = Array.from({ length: 25 }, (_, i) => { const m = i - 12, lam = 10 ** (m / 2); return lam ** (lam <= 1 ? lo : hi); });
  const s = Math.sqrt(25 / a.reduce((t, x) => t + x * x, 0)); return a.map(x => x * s); };
const SEEDS = mode === 'band' ? Array.from({ length: 320 }, (_, i) => 1000 + i) : Array.from({ length: 40 }, (_, i) => 5 + i);
const SH = mode === 'band' ? ['P', 'RW', 'W'] : ['W', 'P', 'RW', 'PW', 'R'];
const jobs = []; for (const sh of SH) for (const K of KS) for (const seed of SEEDS) jobs.push({ sh, K, seed, A: sh === 'P' ? null : amps(sh) });
if (mode === 'test') for (const K of KS) for (const seed of SEEDS) jobs.push({ sh: 'KSW', K, seed, A: null });   // T0: KSW run 5's own loop
const t0 = Date.now(), b = await chromium.launch(), errs = [], P = 4;
const parts = await Promise.all(Array.from({ length: P }, async (_, w) => {
  const pg = await b.newPage(); pg.on('pageerror', e => errs.push(String(e))); await pg.route(/fonts\./, r => r.abort());
  await pg.goto('http://localhost:8768/browse-cycle.html?K=16&run=0&change=0'); await pg.waitForTimeout(300);
  return pg.evaluate(({ jobs, N, check }) => {
    running = false; $('change').checked = false; $('flow').checked = false; $('play').value = 'tip'; $('mark').value = 'quarter';
    const page = paintMean; let A = null;
    // the page's paintMean with an amplitude per scale: A_m times each sine's own term, the marks taken off as the page takes them
    const shaped = function (a, b) {
      if (a > b) [a, b] = [b, a];
      if (!isFinite(a) || !isFinite(b)) return 0;
      const w = b - a; let s = 0;
      for (let i = 0; i < SC.length; i++) { const { lam, ph } = SC[i];
        const k = 2 * Math.PI / lam, q = ph + OMEGA * T;
        s += A[i] * (w * k < 1e-6 ? Math.cos(k * (a + b) / 2 + q) : (Math.sin(k * b + q) - Math.sin(k * a + q)) / (k * w)); }
      let taken = 0;
      for (const m of marks) { const lo = Math.max(a, m.a), hi = Math.min(b, m.b);
        if (hi > lo) taken += m.v * Math.exp(-(acts - m.act) / GROW) * (hi - lo); }
      return AMP * s - (w > 0 ? taken / w : 0);
    };
    const setPhases = seed => SC.forEach((c, i) => { const m = i - 12; c.ph = (Math.abs(Math.sin(m * 12.9898 + 1.7 + 7.31 * seed) * 43758.5453) % 1) * 2 * Math.PI; });
    let same1 = null;
    if (check) {                                    // T0: the shaped closed form, all A_m = 1, against the page's, bit for bit
      A = Array(25).fill(1); let s = 12345, bad = 0; const rnd = () => { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; };
      for (let n = 0; n < 10000; n++) { setPhases(1 + (n % 40)); marks = []; acts = 0;
        const c = (rnd() - 0.5) * 10 ** (rnd() * 12 - 6), wdt = 10 ** (rnd() * 14 - 7), a = c - wdt * rnd(), bb = a + wdt;
        if (!Object.is(shaped(a, bb), page(a, bb))) bad++; }
      same1 = bad;
    }
    const out = [];
    for (const { sh, K, seed, A: AA } of jobs) {
      setPhases(seed); A = AA; paintMean = AA ? shaped : page;
      if (![...$('K').options].some(o => +o.value === K)) { const o = document.createElement('option'); o.value = String(K); o.textContent = String(K); $('K').add(o); }
      $('K').value = String(K); $('written').checked = sh !== 'KSW'; reset(); T = 0;
      const c = Math.tan(Math.PI / 8); let atFloor = 0, worst = 0, pMin = p, pMax = p; const lh = [];
      for (let n = 0; n < N; n++) {
        anim = null; pending = null; read(); const j = pick(); write(j);
        if (sh === 'KSW') {                          // KSW run 5's loop, its mark written by hand (c = tan(π/8))
          const [, , mid] = slotSlopes(pending.j), p1 = p + H * mid, H1 = Math.min(H_MAX, Math.max(H_MIN, H * Math.abs(mid)));
          const a = p1 - c * H1, bb = p1 + c * H1, v = paintMean(a, bb); if (v) marks.push({ a, b: bb, v, act: acts });
        } else if (marks.length && marks[marks.length - 1].act === acts) { const m = marks[marks.length - 1];
          worst = Math.max(worst, Math.abs(paintMean(m.a, m.b)) / Math.max(1, Math.abs(m.v))); }
        handover(pending.j); pending = null; p = anim.p1; H = Math.exp(anim.l1); anim = null;
        if (H <= 1.0000001e-6) atFloor++; pMin = Math.min(pMin, p); pMax = Math.max(pMax, p); lh.push(Math.log10(H));
      }
      lh.sort((x, y) => x - y);
      const r = __browse.routes();
      out.push({ sh, K, seed, atFloor, worst, travel: Math.log10(Math.max(pMax - pMin, 1e-300)), range: pMax - pMin, medLogH: lh[N >> 1],
        same: r.routeSame === r.routeActs && r.routeActs === N });
    }
    paintMean = page; return { out, same1 };
  }, { jobs: jobs.filter((_, i) => i % P === w), N, check: mode === 'test' && w === 0 });
}));
const res = parts.flatMap(x => x.out), bitBad = parts[0].same1; await b.close(); srv.close();
const secs = ((Date.now() - t0) / 1000).toFixed(0);
const med = xs => { const s = [...xs].sort((a, b) => a - b), n = s.length; return n % 2 ? s[n >> 1] : (s[n / 2 - 1] + s[n / 2]) / 2; };
const sd = xs => { const m = xs.reduce((a, x) => a + x, 0) / xs.length; return Math.sqrt(xs.reduce((a, x) => a + (x - m) ** 2, 0) / (xs.length - 1)); };
const rows = (sh, K, seeds) => res.filter(r => r.sh === sh && r.K === K && seeds.includes(r.seed));
const mTravel = (sh, K, seeds) => med(rows(sh, K, seeds).map(r => r.travel));
if (mode === 'band') {
  const band = {};
  console.log('TRV run 1, the band: eight sets of forty fresh streams (seeds 1,000 to 1,319); median travel (log10 pivot range, start thumbs) by set');
  for (const K of KS) { band[K] = {}; const sets = Array.from({ length: 8 }, (_, k) => SEEDS.slice(40 * k, 40 * k + 40));
    const m = sh => sets.map(s => mTravel(sh, K, s));
    const dRW = m('P').map((x, i) => x - m('RW')[i]), dW = m('P').map((x, i) => x - m('W')[i]);
    band[K] = { PRW: 2 * sd(dRW), PW: 2 * sd(dW), sets: { P: m('P'), RW: m('RW'), W: m('W') } };
    console.log(`K = ${K}: P ${m('P').map(x => x.toFixed(2)).join(' ')}; RW ${m('RW').map(x => x.toFixed(2)).join(' ')}; W ${m('W').map(x => x.toFixed(2)).join(' ')}`);
    console.log(`         d_PRW by set ${dRW.map(x => x.toFixed(2)).join(' ')}, b = ${band[K].PRW.toFixed(3)}; d_PW by set ${dW.map(x => x.toFixed(2)).join(' ')}, b = ${band[K].PW.toFixed(3)}`); }
  console.log(`\nroutes the same in every balance write: ${res.every(r => r.same)}; worst span after a write, relative: ${Math.max(...res.map(r => r.worst)).toExponential(2)}; page errors: ${errs.length ? errs.join('; ') : 'none'}; ${res.length} browses, ${secs} s`);
  fs.writeFileSync(path.join(root, 'runs/trv/run1-band.json'), JSON.stringify({ band, res }));
} else {
  const { band } = JSON.parse(fs.readFileSync(path.join(root, 'runs/trv/run1-band.json'), 'utf8'));
  const ksw = JSON.parse(fs.readFileSync(path.join(root, 'runs/ksw/run5.json'), 'utf8'));
  const kswRows = (Array.isArray(ksw) ? ksw : ksw.res).filter(r => Math.abs(r.f - 0.25) < 1e-12);
  let kswBad = 0, kswN = 0; for (const r of res.filter(r => r.sh === 'KSW')) { const k = kswRows.find(x => x.K === r.K && x.seed === r.seed); kswN++; if (!k || k.atFloor !== r.atFloor) kswBad++; }
  console.log('TRV run 1: forty test streams (seeds 5 to 44), 2,000 acts from p = 0, thumb 1, floor 1e-6, the page\'s write (a quarter)');
  console.log('\nshape  K     acts at the floor: median [range]    travel, log10 range: median [range]    median log10 thumb: median');
  for (const sh of SH) for (const K of KS) { const rr = rows(sh, K, SEEDS), f = rr.map(r => r.atFloor), t = rr.map(r => r.travel), h = rr.map(r => r.medLogH);
    console.log(`${sh.padEnd(6)} ${String(K).padEnd(5)} ${String(med(f)).padStart(6)} [${Math.min(...f)}–${Math.max(...f)}]`.padEnd(48) +
      `${med(t).toFixed(2).padStart(7)} [${Math.min(...t).toFixed(2)} to ${Math.max(...t).toFixed(2)}]`.padEnd(40) + med(h).toFixed(2)); }
  console.log('\nd = median travel (P) − median travel (other), on the test streams, ± the band b');
  const v = {}; v.T3 = true; v.T4 = true;
  for (const K of KS) { const dRW = mTravel('P', K, SEEDS) - mTravel('RW', K, SEEDS), dW = mTravel('P', K, SEEDS) - mTravel('W', K, SEEDS);
    console.log(`K = ${K}: d_PRW ${dRW.toFixed(2)} ± ${band[K].PRW.toFixed(2)}; d_PW ${dW.toFixed(2)} ± ${band[K].PW.toFixed(2)}`);
    if (!(dRW > band[K].PRW)) v.T3 = false; if (!(dW > band[K].PW)) v.T4 = false; }
  const fl = (sh, K) => med(rows(sh, K, SEEDS).map(r => r.atFloor));
  const shaped = res.filter(r => r.sh !== 'KSW');
  v.T0 = shaped.every(r => r.same) && shaped.every(r => r.worst <= 1e-9) && kswBad === 0 && bitBad === 0;
  v.T1 = KS.every(K => fl('W', K) >= 1800);
  v.T2 = KS.every(K => fl('RW', K) <= 0.5 * fl('W', K));
  console.log(`\nT0: routes the same in every balance write: ${shaped.every(r => r.same)}; worst span after a write, relative: ${Math.max(...shaped.map(r => r.worst)).toExponential(2)}; ` +
    `KSW run 5's quarter reproduced: ${kswN - kswBad} of ${kswN}; shaped closed form against the page's: ${10000 - bitBad} of 10,000 spans equal to the bit; page errors: ${errs.length ? errs.join('; ') : 'none'}`);
  console.log('\nverdict: ' + ['T0', 'T1', 'T2', 'T3', 'T4'].map(k => `${k} ${v[k] ? 'held' : 'killed'}`).join(', ') + `; ${res.length} browses, ${secs} s`);
  fs.writeFileSync(path.join(root, 'runs/trv/run1.json'), JSON.stringify(res));
}
