// HAF run 3: plans/haf-plan.md, H8–H9: run 2's shortfall per contact against the box's size, e = 0.9; a copy of pool-engine.js.
// node runs/haf/haf3.mjs
import fs from 'fs'; import vm from 'vm';
const SRC = fs.readFileSync(new URL('../../pool-engine.js', import.meta.url), 'utf8');
function engine(e, Lr){
  const ctx = vm.createContext({ Math, console, Number, Infinity, NaN, Object, Array, JSON, Set, Map, Float32Array });
  vm.runInContext(SRC, ctx);
  vm.runInContext(`RATIO.lx = ${Lr}; RATIO.lz = ${Lr}; RATIO.cushH = 1; setTop(TOP0.R, TOP0.G); setTable({ pockets: 'none' }); useEvents(false);
    MU = 0; MU_S = 0; MU_SP = 0; muB = 0; E_RAIL = 1; MU_RAIL = 0; E_BALL = ${e};`, ctx);
  return s => vm.runInContext(s, ctx);
}
const out = []; const say = (...a) => { const l = a.join(' '); out.push(l); console.log(l); };
const mean = a => a.reduce((x, y) => x + y, 0) / a.length;
const sem = a => Math.sqrt(a.reduce((x, y) => x + (y - mean(a)) ** 2, 0) / (a.length - 1) / a.length);
const fit = P => { const mx = mean(P.map(p => p[0])), my = mean(P.map(p => p[1])); return P.reduce((a, p) => a + (p[0] - mx) * (p[1] - my), 0) / P.reduce((a, p) => a + (p[0] - mx) ** 2, 0); };
const e = 0.9, S0 = 4, R0 = 0.45, a2 = 16 * (1 - e) * (1 - 2 * e * e) / (57 - 25 * e + 30 * (1 - e) * e * e);
const want = -(1 - e * e) / 2 * (1 + 3 * a2 / 16) / (1 - a2 / 16);
// τ as runs 1–2: the 120 R box's φ and n (every box here at the same φ, so the same τ to the rounding of N)
const tauOf = (N, Lr) => { const side = (Lr - 2) * R0, phi = N * Math.PI * R0 * R0 / side ** 2, n = N / side ** 2, g = (1 - 7 * phi / 16) / (1 - phi) ** 2;
  return { phi, tau: 4 / ((1 - e * e) * 2 * Math.sqrt(Math.PI) * 2 * R0 * n * g * S0) }; };
function flowShare(B, Lr, R, rnd){
  const cs = 20 * R, k = Math.ceil(Lr / 20), share = V => { const cell = new Map();
    B.forEach((b, i) => { const key = Math.min(k - 1, Math.floor((b.x + Lr * R / 2) / cs)) * 1000 + Math.min(k - 1, Math.floor((b.z + Lr * R / 2) / cs));
      const c = cell.get(key) || [0, 0, 0]; c[0]++; c[1] += V[i][0]; c[2] += V[i][1]; cell.set(key, c); });
    let f = 0; for (const c of cell.values()) f += (c[1] * c[1] + c[2] * c[2]) / c[0];
    return f / V.reduce((a, v) => a + v[0] * v[0] + v[1] * v[1], 0); };
  const V = B.map(b => [b.vx, b.vz]), own = share(V), sh = [];
  for (let s = 0; s < 20; s++) { const W = V.slice(); for (let i = W.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [W[i], W[j]] = [W[j], W[i]]; } sh.push(share(W)); }
  return [own, mean(sh)];
}
function run(Lr, N, seed, secs){
  const E = engine(e, Lr), R = E('R'), LX = E('LX'), h = E('FRAME / SUB'), rng = E('rng'), ballOf = E('ballOf'), own = E('own'), pairs = E('pairs');
  if (E('E_BALL') !== e || E('MU_S') !== 0 || E('muB') !== 0 || E('CUSH_H') !== R) throw new Error('settings not taken');
  const rnd = rng(20261211 + 1000 * seed + Lr), half = LX / 2 - R, B = [];
  while (B.length < N) { const x = (2 * rnd() - 1) * half, z = (2 * rnd() - 1) * half;
    if (B.every(b => (b.x - x) ** 2 + (b.z - z) ** 2 > (2 * R) ** 2 * 1.0001)) B.push(ballOf(1, x, z)); }
  const gauss = () => { for (;;) { const u = 2 * rnd() - 1, v = 2 * rnd() - 1, q = u * u + v * v; if (q > 0 && q < 1) return u * Math.sqrt(-2 * Math.log(q) / q); } };
  for (const b of B) { b.vx = S0 * gauss(); b.vz = S0 * gauss(); }
  const mx = mean(B.map(b => b.vx)), mz = mean(B.map(b => b.vz)); for (const b of B) { b.vx -= mx; b.vz -= mz; }
  const T = () => B.reduce((a, b) => a + b.vx * b.vx + b.vz * b.vz, 0) / (2 * N);
  const T0 = T(); let C = 0, Tn = T0, gsum = 0;
  const log = (A, Bb, ia, ib, ra) => { C++; const gn = (A.vx - Bb.vx) * ra.n[0] + (A.vz - Bb.vz) * ra.n[1]; gsum += gn * gn / (4 * Tn); };
  const steps = Math.round(secs / h), rec = [[0, 0]];
  for (let k = 1; k <= steps; k++) { own(B, h); Tn = T(); pairs(B, log); if (k % 4 === 0 || k === steps) rec.push([2 * C / N, Math.log(T() / T0)]); }
  return { rec, C, g: gsum / C, flow: flowShare(B, Lr, R, rnd) };
}
const boxes = [[60, 64], [120, 16], [240, 4]], res = {};
for (const [Lr, ns] of boxes) {
  const N = Math.round(0.1 * ((Lr - 2) * R0) ** 2 / (Math.PI * R0 * R0)), { phi, tau } = tauOf(N, Lr), sl = [], G = [], F = [], P = []; let C = 0;
  const t0 = Date.now();
  for (let s = 0; s < ns; s++) { const r = run(Lr, N, 201 + s, 4 * tau); sl.push(fit(r.rec)); P.push(...r.rec); C += r.C; G.push(r.g); F.push(r.flow); }
  const m = fit(P), d = m / want - 1, fr = mean(F.map(f => f[0])) / mean(F.map(f => f[1]));
  res[Lr] = { d, se: sem(sl) / Math.abs(mean(sl)), fr };
  say(`${Lr} R: N ${N}, phi ${phi.toFixed(5)}, tau ${tau.toFixed(3)} s, ${ns} seeds, contacts ${C} (${((Date.now() - t0) / 1000).toFixed(0)} s)`);
  say(`   pooled slope ${m.toFixed(5)} against ${want.toFixed(5)}: d = ${(100 * d).toFixed(2)}% (standard error of the seeds' mean ${(100 * res[Lr].se).toFixed(2)}%)`);
  say(`   (reading) <g_n^2>/4T at contacts ${mean(G).toFixed(5)}; the slope over (1 - e^2)/2: ${(m / (-(1 - e * e) / 2)).toFixed(5)}`);
  say(`   flow share at 4 tau ${mean(F.map(f => f[0])).toFixed(4)}, shuffled ${mean(F.map(f => f[1])).toFixed(4)}, ratio ${fr.toFixed(3)}`);
}
const gap = res[60].d - res[240].d;
say(`H8: d(60 R) - d(240 R) = ${(100 * gap).toFixed(2)} points`, gap > 0.006 ? 'holds' : 'KILLED');
say(`H9: flow ratio 240 R ${res[240].fr.toFixed(3)} (>= 1.5), 60 R ${res[60].fr.toFixed(3)} (< 1.2)`, res[240].fr >= 1.5 && res[60].fr < 1.2 ? 'holds' : 'KILLED');
fs.writeFileSync(new URL('./run3.txt', import.meta.url), out.join('\n') + '\n');
