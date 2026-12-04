// RWC run 4 (plans/rwc-plan.md, "Run 4 predictions"): three bodies on the figure-eight, each pair on its own clock.
// AB every h, BC every √2·h, CA every √3·h, started at 0, h/π, h/e: no two clocks tick together. At a pair's tick all
// three bodies are drifted to that moment (the time is common; the schedule is the pairs'), and the pair alone takes an
// equal and opposite impulse, its pull now times the time since its own last tick. Run: node runs/rwc/rwc4.mjs
import { writeFileSync } from 'node:fs';

const T8 = 6.32591398;
const X0 = [0.97000436, -0.24308753, -0.97000436, 0.24308753, 0, 0];
const V0 = [0.466203685, 0.43236573, 0.466203685, 0.43236573, -0.93240737, -0.86473146];
const PAIRS = [[0, 1], [1, 2], [2, 0]];

function energy(x, u) {
  let K = 0, U = 0;
  for (let i = 0; i < 3; i++) K += 0.5 * (u[2 * i] ** 2 + u[2 * i + 1] ** 2);
  for (const [i, j] of PAIRS) U -= 1 / Math.hypot(x[2 * i] - x[2 * j], x[2 * i + 1] - x[2 * j + 1]);
  return K + U;
}
const scaleOf = (x, u) => { let s = 0; for (let i = 0; i < 3; i++) s += Math.hypot(x[2 * i], x[2 * i + 1]) * Math.hypot(u[2 * i], u[2 * i + 1]); return s; };
const pSum = (u) => { let s = 0; for (let i = 0; i < 3; i++) s += Math.hypot(u[2 * i], u[2 * i + 1]); return s; };

function pairClocks(h, periods) {
  const steps = [h, Math.SQRT2 * h, Math.sqrt(3) * h], offs = [0, h / Math.PI, h / Math.E];
  const n = [1, 1, 1], last = [0, 0, 0];
  const x = X0.slice(), u = V0.slice(), E0 = energy(x, u), T = periods * T8;
  let tp = 0, band = 0, dP = 0, dL = 0, maxR = 0, k = 1, events = 0, ties = 0, x1 = null;
  const Ek = [];
  for (;;) {
    const ts = [0, 1, 2].map((p) => offs[p] + n[p] * steps[p]);
    const t = Math.min(...ts);
    if (t > T) break;
    const p = ts.indexOf(t);
    if (ts.filter((v) => v === t).length > 1) ties++;
    const dt = t - tp; tp = t; events++;
    for (let q = 0; q < 6; q++) x[q] += u[q] * dt;
    const [i, j] = PAIRS[p];
    const dx = x[2 * j] - x[2 * i], dy = x[2 * j + 1] - x[2 * i + 1], r = Math.hypot(dx, dy), f = (t - last[p]) / (r * r * r);
    u[2 * i] += f * dx; u[2 * i + 1] += f * dy; u[2 * j] -= f * dx; u[2 * j + 1] -= f * dy;
    last[p] = t; n[p]++;
    const E = energy(x, u);
    band = Math.max(band, Math.abs((E - E0) / E0));
    let Px = 0, Py = 0, L = 0;
    for (let b = 0; b < 3; b++) { Px += u[2 * b]; Py += u[2 * b + 1]; L += x[2 * b] * u[2 * b + 1] - x[2 * b + 1] * u[2 * b]; }
    dP = Math.max(dP, Math.hypot(Px, Py) / pSum(u)); dL = Math.max(dL, Math.abs(L) / scaleOf(x, u));
    for (let b = 0; b < 3; b++) maxR = Math.max(maxR, Math.hypot(x[2 * b], x[2 * b + 1]));
    if (t >= k * T8) { Ek.push((E - E0) / Math.abs(E0)); if (k === 1) x1 = { t, x: x.slice() }; k++; }
  }
  return { h, band, dP, dL, maxR, Ek, events, ties, x1 };
}

// shared-tick leapfrog (KDK), the reference for T4 and the h² comparison
function acc(x) {
  const a = [0, 0, 0, 0, 0, 0];
  for (const [i, j] of PAIRS) {
    const dx = x[2 * j] - x[2 * i], dy = x[2 * j + 1] - x[2 * i + 1], r3 = Math.hypot(dx, dy) ** 3;
    a[2 * i] += dx / r3; a[2 * i + 1] += dy / r3; a[2 * j] -= dx / r3; a[2 * j + 1] -= dy / r3;
  }
  return a;
}
function leapfrogTo(h, t1, x = X0.slice(), u = V0.slice(), wantBand = false) {
  const N = Math.round(t1 / h), E0 = energy(x, u); let a = acc(x), band = 0;
  for (let s = 0; s < N; s++) {
    for (let q = 0; q < 6; q++) u[q] += a[q] * h / 2;
    for (let q = 0; q < 6; q++) x[q] += u[q] * h;
    a = acc(x);
    for (let q = 0; q < 6; q++) u[q] += a[q] * h / 2;
    if (wantBand) band = Math.max(band, Math.abs((energy(x, u) - E0) / E0));
  }
  return { x, u, band, tEnd: N * h };
}
// reference position at an arbitrary time t: fine leapfrog to the nearest step below, then one partial step
function refAt(t) {
  const hf = T8 / 64000, N = Math.floor(t / hf);
  const r = leapfrogTo(hf, N * hf), rem = t - N * hf;
  if (rem > 0) { const s = leapfrogTo(rem, rem, r.x, r.u); return s.x; }
  return r.x;
}

function fit(ys) {
  const n = ys.length, ks = ys.map((_, i) => i + 1), km = ks.reduce((a, b) => a + b) / n, ym = ys.reduce((a, b) => a + b) / n;
  let sxx = 0, sxy = 0; for (let i = 0; i < n; i++) { sxx += (ks[i] - km) ** 2; sxy += (ks[i] - km) * (ys[i] - ym); }
  const b = sxy / sxx; let rss = 0; for (let i = 0; i < n; i++) rss += (ys[i] - ym - b * (ks[i] - km)) ** 2;
  return { slope: b, se: Math.sqrt(rss / (n - 2) / sxx) };
}

const out = { runs: [], leapfrog: [] };
for (const div of [500, 1000, 2000]) {
  const R = pairClocks(T8 / div, 100), F = fit(R.Ek);
  const ref = refAt(R.x1.t);
  let e1 = 0; for (let b = 0; b < 3; b++) e1 = Math.max(e1, Math.hypot(R.x1.x[2 * b] - ref[2 * b], R.x1.x[2 * b + 1] - ref[2 * b + 1]));
  const rec = { div, band: R.band, dP: R.dP, dL: R.dL, maxR: R.maxR, events: R.events, ties: R.ties, slope: F.slope, se: F.se,
    drift100: Math.abs(F.slope) * 100, e1 };
  out.runs.push(rec);
  const LF = leapfrogTo(T8 / div, 100 * T8, X0.slice(), V0.slice(), true);
  out.leapfrog.push({ div, band: LF.band });
  console.log(JSON.stringify(rec));
  console.log('  shared leapfrog band', LF.band.toExponential(3));
}
const r = out.runs;
const verdict = {
  T1: r.every((q) => q.dP < 1e-12 && q.dL < 1e-12),
  T2: r.every((q) => Math.abs(q.slope) <= 3 * q.se && q.drift100 < q.band / 10),
  T3: [r[0].band / r[1].band, r[1].band / r[2].band],
  T4: { ratios: [r[0].e1 / r[1].e1, r[1].e1 / r[2].e1], maxR2000: r[2].maxR },
};
verdict.T3ok = verdict.T3.every((v) => v >= 1.6 && v <= 2.4);
verdict.T4ok = verdict.T4.ratios.every((v) => v >= 1.6 && v <= 2.4) && verdict.T4.maxR2000 < 1.5;
out.verdict = verdict;
console.log(JSON.stringify(verdict));
writeFileSync(new URL('./rwc4-out.json', import.meta.url), JSON.stringify(out, null, 1));
