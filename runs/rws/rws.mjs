// RWS run 1: the read–write cycle on synthetic streams (plans/rws-plan.md, written and merged before this script).
// The machinery is read-write.html's, unchanged; the streams, seeds and routes are the plan's.
// Run: node runs/rws/rws.mjs > runs/rws/run1.json
const N = 1_000_000, BURN = 10_000, W = 256, GAMMA_ROOTS = 5, GEAR_MAX = 6, GEAR_M = 3;

// ── the stage, from K alone (roots only) ──
function buildStage(K) {
  const M = 2 * K, E = new Float64Array(M + 1), R = new Float64Array(M + 1);
  E[0] = 0; R[0] = 1; E[M] = Infinity; R[M] = Infinity;
  for (let st = M; st > 1; st >>= 1) for (let a = 0; a < M; a += st) {
    const b = a + st, c = a + st / 2;
    const m = c === M / 2 ? 1 : (E[b] === Infinity ? E[a] + R[a] : (E[a] * R[b] + E[b] * R[a]) / (R[a] + R[b]));
    E[c] = m; R[c] = Math.sqrt(1 + m * m);
  }
  const F = new Float64Array(K);
  for (let j = 0; j < K; j++) { let f = E[2 * j + 1]; for (let i = 0; i < GAMMA_ROOTS; i++) f = Math.sqrt(f); F[j] = f; }
  return { K, k: Math.round(Math.log2(K)), E, F };
}
// ── the reader, per value: arithmetic only (checked below: no Math call in its text) ──
function readSlot(r, k) {
  let j = 0;
  for (let i = 0; i < k; i++) {
    const b = r >= 1 ? 1 : 0; j = (j << 1) | b;
    r = b ? 0.5 * (r - 1 / r) : (r * r === 1 ? Infinity : 2 * r / (1 - r * r));
    if (!(r >= 0)) r = r < 0 ? 0 : Infinity;
  }
  return j;
}
function write(st, j, S) {                 // S = { p, gear, run, side }: the reader's three numbers (and the side bit)
  const b = j >= S.K2 ? 1 : 0;
  if (b === S.side) { if (++S.run === GEAR_M) { S.gear = S.gear < GEAR_MAX ? S.gear + 1 : GEAR_MAX; S.run = 0; } }
  else { S.gear = S.gear > 0 ? S.gear - 1 : 0; S.run = 1; S.side = b; }
  let f = st.F[j]; for (let i = 0; i < S.gear; i++) f *= f;
  S.p *= f;
}
const readerText = readSlot.toString() + write.toString();
// the same slot by the stage's edges, to compare
function edgeSlot(st, r) { let lo = 0, hi = st.K; while (hi - lo > 1) { const mid = (lo + hi) >> 1; if (r >= st.E[2 * mid]) lo = mid; else hi = mid; } return lo; }

// ── the streams (the paint's functions are the stream's, not the reader's) ──
function mulberry(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const PAINTS = [
  ['steady', () => 3, (g, rng) => Math.exp(0.5 * g())],
  ['skewed', () => 2, (g, rng) => { let u; do u = rng(); while (u === 0); return -Math.log(u) / Math.LN2; }],
  ['heavy', () => 5, (g, rng) => { const u = rng(), z = Math.exp(0.3 * g()); return u < 0.005 ? z * 1e4 : u < 0.01 ? z * 1e-4 : z; }],
  ['stage', () => 1, (g, rng) => { let x, y; do { x = 2 * rng() - 1; y = 2 * rng() - 1; } while (x * x + y * y > 1 || y === 0); return Math.abs(x / y); }],
  ['drift', n => Math.exp(2 * Math.sin(2 * Math.PI * n / 5000) + 0.6 * Math.sin(2 * Math.PI * n / 900)), (g, rng) => Math.exp(0.5 * g())],
  ['jump', n => (Math.floor(n / 1500) % 2 ? 100 : 1), (g, rng) => Math.exp(0.5 * g())],
];

const out = { readerCallsMath: /Math\./.test(readerText), N, BURN, W, paints: {} };
for (let i = 0; i < PAINTS.length; i++) {
  const [name, centre, noise] = PAINTS[i];
  const rng = mulberry(20261219 + 100 * i);
  const g = () => { let u; do u = rng(); while (u === 0); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * rng()); };
  const X = new Float64Array(N), C = new Float64Array(N);
  for (let n = 0; n < N; n++) { C[n] = centre(n); X[n] = C[n] * noise(g, rng); }
  // the double vantage's routes (the same for every K)
  const routes = { mean: new Float64Array(N), filt: new Float64Array(N), all: new Float64Array(N), win: new Float64Array(N) };
  { let sum = 0, L = 0; const lo = [], hi = []; const win = [];
    const hpush = (h, v, less) => { h.push(v); let a = h.length - 1; while (a) { const q = (a - 1) >> 1; if (!less(h[a], h[q])) break; [h[a], h[q]] = [h[q], h[a]]; a = q; } };
    const hpop = (h, less) => { const top = h[0], last = h.pop(); if (h.length) { h[0] = last; let a = 0;
      for (;;) { const l = 2 * a + 1, r = l + 1; let m = a; if (l < h.length && less(h[l], h[m])) m = l; if (r < h.length && less(h[r], h[m])) m = r;
        if (m === a) break; [h[a], h[m]] = [h[m], h[a]]; a = m; } } return top; };
    const gt = (a, b) => a > b, lt = (a, b) => a < b;
    const bisect = (v) => { let a = 0, b = win.length; while (a < b) { const m = (a + b) >> 1; if (win[m] < v) a = m + 1; else b = m; } return a; };
    for (let n = 0; n < N; n++) {
      const x = X[n];
      sum += x; routes.mean[n] = sum / (n + 1);
      L += (Math.log(x) - L) / 32; routes.filt[n] = Math.exp(L);
      if (!lo.length || x <= lo[0]) hpush(lo, x, gt); else hpush(hi, x, lt);
      if (lo.length > hi.length + 1) hpush(hi, hpop(lo, gt), lt); else if (hi.length > lo.length) hpush(lo, hpop(hi, lt), gt);
      routes.all[n] = lo.length > hi.length ? lo[0] : (lo[0] + hi[0]) / 2;
      win.splice(bisect(x), 0, x); if (n >= W) win.splice(bisect(X[n - W]), 1);
      const w = win.length; routes.win[n] = w % 2 ? win[(w - 1) / 2] : (win[w / 2 - 1] + win[w / 2]) / 2;
    }
  }
  const rmsOf = arr => { let s = 0; for (let n = BURN; n < N; n++) { const e = Math.log(arr[n] / C[n]); s += e * e; } return Math.sqrt(s / (N - BURN)); };
  const res = { routes: { mean: rmsOf(routes.mean), filt: rmsOf(routes.filt), all: rmsOf(routes.all), win: rmsOf(routes.win) }, K: {} };
  // jump recovery for a route's track (first hit within 0.5 in ln; first n after which it stays within 0.5 for 50)
  const recovery = track => { const first = [], settle = [];
    for (let J = 1500; J < N; J += 1500) { if (J < BURN) continue; const end = Math.min(N, J + 1500);
      let f = end - J, s = end - J, runIn = 0;
      for (let n = J; n < end; n++) { const ok = Math.abs(Math.log(track[n] / C[n])) < 0.5;
        if (ok && f === end - J) f = n - J; runIn = ok ? runIn + 1 : 0; if (runIn === 50) { s = n - 49 - J; break; } }
      first.push(f); settle.push(s); }
    const med = a => { const b = [...a].sort((x, y) => x - y); return b[b.length >> 1]; };
    return { jumps: first.length, firstMedian: med(first), settleMedian: med(settle) }; };
  if (name === 'jump') res.recovery = { filt: recovery(routes.filt), win: recovery(routes.win), mean: recovery(routes.mean), all: recovery(routes.all) };
  for (const K of [2, 16, 256]) {
    const st = buildStage(K), S = { p: 1, gear: 0, run: 0, side: -1, K2: K / 2 };
    const P = new Float64Array(N), count = new Float64Array(K), gearHist = new Float64Array(GEAR_MAX + 1);
    let mismatch = 0, below = 0; const tenth = (N - BURN) / 10; let workFirst = 0, workLast = 0;
    for (let n = 0; n < N; n++) {
      const r = X[n] / S.p, j = readSlot(r, st.k);
      if (j !== edgeSlot(st, r)) mismatch++;
      write(st, j, S); P[n] = S.p;
      if (n >= BURN) { count[j]++; if (j < K / 2) below++; gearHist[S.gear]++;
        const work = st.k + S.gear; if (n < BURN + tenth) workFirst += work; if (n >= N - tenth) workLast += work; }
    }
    const lnp = []; for (let n = BURN; n < N; n++) lnp.push(Math.log(P[n] / C[n])); lnp.sort((a, b) => a - b);
    const medLn = lnp[lnp.length >> 1]; let m1 = 0, m2 = 0; for (const v of lnp) { m1 += v; m2 += v * v; } m1 /= lnp.length;
    const jitter = Math.sqrt(m2 / lnp.length - m1 * m1);
    const r1 = { mismatch, shareBelow: below / (N - BURN), medianLnPm: medLn, jitter, rms: rmsOf(P),
      workFirst: workFirst / tenth, workLast: workLast / tenth, gearShare: [...gearHist].map(v => v / (N - BURN)), counts: [...count] };
    if (name === 'jump') r1.recovery = recovery(P);
    res.K[K] = r1;
    console.error(name, K, 'mismatch', mismatch, 'below', r1.shareBelow.toFixed(5), 'medLn', medLn.toFixed(4), 'jitter', jitter.toFixed(4), 'rms', r1.rms.toFixed(4));
  }
  out.paints[name] = res;
  console.error(name, 'routes', JSON.stringify(res.routes));
}
console.log(JSON.stringify(out));
