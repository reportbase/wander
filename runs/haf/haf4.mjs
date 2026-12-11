// HAF run 4: plans/haf-plan.md, H10: the shortfall per contact at the engine's tick and at half of it; e = 0.9, box 120 R.
// node runs/haf/haf4.mjs
import fs from 'fs'; import vm from 'vm';
const SRC = fs.readFileSync(new URL('../../pool-engine.js', import.meta.url), 'utf8');
function engine(e, sub){
  const ctx = vm.createContext({ Math, console, Number, Infinity, NaN, Object, Array, JSON, Set, Map, Float32Array });
  vm.runInContext(SRC, ctx);
  vm.runInContext(`RATIO.lx = 120; RATIO.lz = 120; RATIO.cushH = 1; RATIO.sub = ${sub}; setTop(TOP0.R, TOP0.G); setTable({ pockets: 'none' }); useEvents(false);
    MU = 0; MU_S = 0; MU_SP = 0; muB = 0; E_RAIL = 1; MU_RAIL = 0; E_BALL = ${e};`, ctx);
  return s => vm.runInContext(s, ctx);
}
const out = []; const say = (...a) => { const l = a.join(' '); out.push(l); console.log(l); };
const mean = a => a.reduce((x, y) => x + y, 0) / a.length;
const sem = a => Math.sqrt(a.reduce((x, y) => x + (y - mean(a)) ** 2, 0) / (a.length - 1) / a.length);
const fit = P => { const mx = mean(P.map(p => p[0])), my = mean(P.map(p => p[1])); return P.reduce((a, p) => a + (p[0] - mx) * (p[1] - my), 0) / P.reduce((a, p) => a + (p[0] - mx) ** 2, 0); };
const e = 0.9, S0 = 4, R0 = 0.45, N = 443, a2 = 16 * (1 - e) * (1 - 2 * e * e) / (57 - 25 * e + 30 * (1 - e) * e * e);
const want = -(1 - e * e) / 2 * (1 + 3 * a2 / 16) / (1 - a2 / 16);
const side = 118 * R0, phi = N * Math.PI * R0 * R0 / side ** 2, n = N / side ** 2, g = (1 - 7 * phi / 16) / (1 - phi) ** 2;
const tau = 4 / ((1 - e * e) * 2 * Math.sqrt(Math.PI) * 2 * R0 * n * g * S0);
function run(sub, seed){
  const E = engine(e, sub), R = E('R'), LX = E('LX'), h = E('FRAME / SUB'), rng = E('rng'), ballOf = E('ballOf'), own = E('own'), pairs = E('pairs');
  if (E('SUB') !== sub || E('E_BALL') !== e || E('MU_S') !== 0 || E('muB') !== 0 || E('CUSH_H') !== R) throw new Error('settings not taken');
  const rnd = rng(20261211 + 1000 * seed), half = LX / 2 - R, B = [];
  while (B.length < N) { const x = (2 * rnd() - 1) * half, z = (2 * rnd() - 1) * half;
    if (B.every(b => (b.x - x) ** 2 + (b.z - z) ** 2 > (2 * R) ** 2 * 1.0001)) B.push(ballOf(1, x, z)); }
  const gauss = () => { for (;;) { const u = 2 * rnd() - 1, v = 2 * rnd() - 1, q = u * u + v * v; if (q > 0 && q < 1) return u * Math.sqrt(-2 * Math.log(q) / q); } };
  for (const b of B) { b.vx = S0 * gauss(); b.vz = S0 * gauss(); }
  const mx = mean(B.map(b => b.vx)), mz = mean(B.map(b => b.vz)); for (const b of B) { b.vx -= mx; b.vz -= mz; }
  const T = () => B.reduce((a, b) => a + b.vx * b.vx + b.vz * b.vz, 0) / (2 * N);
  const T0 = T(); let C = 0; const log = () => { C++; };
  const steps = Math.round(4 * tau / h), every = sub, rec = [[0, 0]];
  for (let k = 1; k <= steps; k++) { own(B, h); pairs(B, log); if (k % every === 0 || k === steps) rec.push([2 * C / N, Math.log(T() / T0)]); }
  return { rec, C };
}
const res = {};
for (const sub of [4, 8]) {
  const sl = [], P = []; let C = 0; const t0 = Date.now();
  for (let s = 301; s <= 332; s++) { const r = run(sub, s); sl.push(fit(r.rec)); P.push(...r.rec); C += r.C; }
  const m = fit(P), d = m / want - 1, se = sem(sl) / Math.abs(mean(sl)); res[sub] = { d, se };
  say(`SUB ${sub}: contacts ${C}, pooled slope ${m.toFixed(5)} against ${want.toFixed(5)}: d = ${(100 * d).toFixed(2)}% (standard error ${(100 * se).toFixed(2)}%) (${((Date.now() - t0) / 1000).toFixed(0)} s)`);
}
const diff = res[8].d - res[4].d, ok = Math.abs(diff) <= 0.005 && res[4].d < -2 * res[4].se && res[8].d < -2 * res[8].se;
say(`H10: d(SUB 8) - d(SUB 4) = ${(100 * diff).toFixed(2)} points; both below zero by two standard errors: ${res[4].d < -2 * res[4].se && res[8].d < -2 * res[8].se}`, ok ? 'holds' : 'KILLED');
fs.writeFileSync(new URL('./run4.txt', import.meta.url), out.join('\n') + '\n');
