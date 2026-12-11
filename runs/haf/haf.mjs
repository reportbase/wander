// HAF run 1: plans/haf-plan.md, H1–H5, Haff's law on a copy of pool-engine.js's text (its settings changed in the copy only).
// node runs/haf/haf.mjs
import fs from 'fs'; import vm from 'vm';
const SRC = fs.readFileSync(new URL('../../pool-engine.js', import.meta.url), 'utf8');
function engine(e){
  const ctx = vm.createContext({ Math, console, Number, Infinity, NaN, Object, Array, JSON, Set, Map, Float32Array });
  vm.runInContext(SRC, ctx);
  vm.runInContext(`RATIO.lx = 120; RATIO.lz = 120; RATIO.cushH = 1; setTop(TOP0.R, TOP0.G); setTable({ pockets: 'none' }); useEvents(false);
    MU = 0; MU_S = 0; MU_SP = 0; muB = 0; E_RAIL = 1; MU_RAIL = 0; E_BALL = ${e};`, ctx);
  return s => vm.runInContext(s, ctx);
}
const out = []; const say = (...a) => { const l = a.join(' '); out.push(l); console.log(l); };
const mean = a => a.reduce((x, y) => x + y, 0) / a.length;
const fit = P => { const mx = mean(P.map(p => p[0])), my = mean(P.map(p => p[1])); return P.reduce((a, p) => a + (p[0] - mx) * (p[1] - my), 0) / P.reduce((a, p) => a + (p[0] - mx) ** 2, 0); };

const N = 443, S0 = 4, SEEDS = [1, 2, 3, 4];
function run(e, seed, secs){
  const E = engine(e), R = E('R'), LX = E('LX'), h = E('FRAME / SUB'), rng = E('rng'), ballOf = E('ballOf'), own = E('own'), pairs = E('pairs');
  if (E('E_BALL') !== e || E('MU_S') !== 0 || E('muB') !== 0 || E('CUSH_H') !== R) throw new Error('settings not taken');
  const rnd = rng(20261211 + 1000 * seed), half = LX / 2 - R, B = [];
  while (B.length < N) { const x = (2 * rnd() - 1) * half, z = (2 * rnd() - 1) * half;
    if (B.every(b => (b.x - x) ** 2 + (b.z - z) ** 2 > (2 * R) ** 2 * 1.0001)) B.push(ballOf(1, x, z)); }
  const gauss = () => { for (;;) { const u = 2 * rnd() - 1, v = 2 * rnd() - 1, q = u * u + v * v; if (q > 0 && q < 1) return u * Math.sqrt(-2 * Math.log(q) / q); } };
  for (const b of B) { b.vx = S0 * gauss(); b.vz = S0 * gauss(); }
  const mx = mean(B.map(b => b.vx)), mz = mean(B.map(b => b.vz)); for (const b of B) { b.vx -= mx; b.vz -= mz; }
  const T = () => B.reduce((a, b) => a + b.vx * b.vx + b.vz * b.vz, 0) / (2 * N);   // m = 1: T = ⟨v²⟩/2 a disc
  const T0 = T(); let C = 0; const log = () => { C++; };
  const steps = Math.round(secs / h), rec = [[0, 0, 1]];
  for (let k = 1; k <= steps; k++) { own(B, h); pairs(B, log); if (k % 4 === 0 || k === steps) rec.push([k * h, 2 * C / N, T() / T0]); }
  if (B.some(b => b.sunk || Math.abs(b.x) > LX / 2 || Math.abs(b.z) > LX / 2)) throw new Error('a disc left the box');
  return { rec, C, T0, secs: steps * h };
}

const R0 = 0.45, side = 118 * R0, phi = N * Math.PI * R0 * R0 / side ** 2, n = N / side ** 2, g = (1 - 7 * phi / 16) / (1 - phi) ** 2;
const w0 = 2 * Math.sqrt(Math.PI) * 2 * R0 * n * g * S0;
const tau = e => 4 / ((1 - e * e) * w0);
say(`set-up: N ${N}, phi ${phi.toFixed(5)}, n ${n.toFixed(5)}, g ${g.toFixed(5)}, omega0 ${w0.toFixed(4)}/s, tau(0.9) ${tau(0.9).toFixed(3)} s, tau(0.95) ${tau(0.95).toFixed(3)} s`);

// H1, H2: e = 1
{ let worst = 0; const rates = [];
  for (const s of SEEDS) { const t0 = Date.now(), r = run(1, s, tau(0.9)), last = r.rec[r.rec.length - 1], d = Math.abs(last[2] - 1);
    worst = Math.max(worst, d); const rate = 2 * r.C / N / r.secs; rates.push(rate);
    say(`e=1 seed ${s}: T(end)/T0 - 1 = ${(last[2] - 1).toExponential(3)}, contacts ${r.C}, per disc per s ${rate.toFixed(4)} (${((Date.now() - t0) / 1000).toFixed(1)} s)`); }
  say('H1 worst |T(end)/T0 - 1|:', worst.toExponential(3), worst < 1e-9 ? 'holds' : 'KILLED');
  const w = mean(rates), dev = w / w0 - 1;
  say(`H2 contacts per disc per s ${w.toFixed(4)} against omega0 ${w0.toFixed(4)}: ${(100 * dev).toFixed(2)}%`, Math.abs(dev) < 0.05 ? 'holds' : 'KILLED');
}

// H3–H5: e = 0.9, 0.95
for (const e of [0.9, 0.95]) {
  const ta = tau(e), runs = [];
  for (const s of SEEDS) { const t0 = Date.now(), r = run(e, s, 4 * ta); runs.push(r);
    const last = r.rec[r.rec.length - 1]; say(`e=${e} seed ${s}: contacts ${r.C}, c per disc ${last[1].toFixed(1)}, T(4tau)/T0 ${last[2].toExponential(4)} (${((Date.now() - t0) / 1000).toFixed(1)} s)`); }
  const want = -(1 - e * e) / 2, P = [];
  for (const r of runs) for (const p of r.rec) P.push([p[1], Math.log(p[2])]);
  const sl = fit(P), d3 = sl / want - 1;
  say(`H3 e=${e}: d ln T / dc ${sl.toFixed(5)} against ${want.toFixed(5)}: ${(100 * d3).toFixed(2)}%`, Math.abs(d3) < 0.01 ? 'holds' : 'KILLED');
  for (const r of runs) { const Ps = r.rec.map(p => [p[1], Math.log(p[2])]); say(`   seed slope ${fit(Ps).toFixed(5)}`); }
  // pooled T/T0 at each recorded time (the seeds share the clock)
  const L = Math.min(...runs.map(r => r.rec.length)), Tm = [];
  for (let i = 0; i < L; i++) Tm.push([runs[0].rec[i][0], mean(runs.map(r => r.rec[i][2]))]);
  const at = t => Tm.reduce((a, p) => Math.abs(p[0] - t) < Math.abs(a[0] - t) ? p : a);
  let ok4 = true;
  for (const k of [1, 2, 4]) { const p = at(k * ta), v = Math.sqrt(1 / p[1]), d = v / (1 + k) - 1; if (Math.abs(d) >= 0.05) ok4 = false;
    say(`H4 e=${e}: t = ${k} tau (${p[0].toFixed(3)} s): sqrt(T0/T) ${v.toFixed(4)} against ${1 + k}: ${(100 * d).toFixed(2)}%`); }
  say(`H4 e=${e}:`, ok4 ? 'holds' : 'KILLED');
  const Q = Tm.filter(p => p[0] >= ta && p[0] <= 4 * ta).map(p => [Math.log(1 + p[0] / ta), Math.log(p[1])]), x5 = fit(Q);
  say(`H5 e=${e}: slope of ln T on ln(1 + t/tau) over [tau, 4 tau] ${x5.toFixed(4)}`, Math.abs(x5 + 2) < 0.1 ? 'holds' : 'KILLED');
  // a reading, not a verdict: tau fitted to sqrt(T0/T) - 1 = t/tau through the origin over the whole run
  const F = Tm.map(p => [p[0], Math.sqrt(1 / p[1]) - 1]), inv = F.reduce((a, p) => a + p[0] * p[1], 0) / F.reduce((a, p) => a + p[0] * p[0], 0);
  say(`   (reading) tau fitted ${(1 / inv).toFixed(3)} s against ${ta.toFixed(3)}: ${(100 * (1 / inv / ta - 1)).toFixed(2)}%`);
}
fs.writeFileSync(new URL('./run1.txt', import.meta.url), out.join('\n') + '\n');
