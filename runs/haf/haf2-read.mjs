// HAF run 2, read after: the slope of ln T on c over the first and last thirds of c, the seeds of run 2.
// node runs/haf/haf2-read.mjs (checked after run 2, a reading, not a verdict: the per-contact slope early against late)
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
const N = 443, S0 = 4, SEEDS = Array.from({ length: 16 }, (_, i) => 101 + i);
const R0 = 0.45, side = 118 * R0, phi = N * Math.PI * R0 * R0 / side ** 2, n = N / side ** 2, g = (1 - 7 * phi / 16) / (1 - phi) ** 2;
const w0 = 2 * Math.sqrt(Math.PI) * 2 * R0 * n * g * S0, tau = e => 4 / ((1 - e * e) * w0);
const a2th = e => 16 * (1 - e) * (1 - 2 * e * e) / (57 - 25 * e + 30 * (1 - e) * e * e);
function run(e, seed, secs, ta){
  const E = engine(e), R = E('R'), LX = E('LX'), h = E('FRAME / SUB'), rng = E('rng'), ballOf = E('ballOf'), own = E('own'), pairs = E('pairs');
  if (E('E_BALL') !== e || E('MU_S') !== 0 || E('muB') !== 0 || E('CUSH_H') !== R) throw new Error('settings not taken');
  const rnd = rng(20261211 + 1000 * seed), half = LX / 2 - R, B = [];
  while (B.length < N) { const x = (2 * rnd() - 1) * half, z = (2 * rnd() - 1) * half;
    if (B.every(b => (b.x - x) ** 2 + (b.z - z) ** 2 > (2 * R) ** 2 * 1.0001)) B.push(ballOf(1, x, z)); }
  const gauss = () => { for (;;) { const u = 2 * rnd() - 1, v = 2 * rnd() - 1, q = u * u + v * v; if (q > 0 && q < 1) return u * Math.sqrt(-2 * Math.log(q) / q); } };
  for (const b of B) { b.vx = S0 * gauss(); b.vz = S0 * gauss(); }
  const mx = mean(B.map(b => b.vx)), mz = mean(B.map(b => b.vz)); for (const b of B) { b.vx -= mx; b.vz -= mz; }
  const v2 = () => B.reduce((a, b) => a + b.vx * b.vx + b.vz * b.vz, 0) / N, v4 = () => B.reduce((a, b) => a + (b.vx * b.vx + b.vz * b.vz) ** 2, 0) / N;
  const T0 = v2() / 2; let C = 0, carried = 0; const log = (A, Bb, ia, ib, ra) => { C++; if (ra.hvC === undefined) carried++; };
  const steps = Math.round(secs / h), rec = [[0, 0, 1]], a2s = [];
  for (let k = 1; k <= steps; k++) { own(B, h); pairs(B, log);
    if (k % 4 === 0 || k === steps) { const s2 = v2(), t = k * h; rec.push([t, 2 * C / N, s2 / 2 / T0]); if (t >= 2 * ta) a2s.push(v4() / (2 * s2 * s2) - 1); } }
  return { rec, C, carried, a2: mean(a2s) };
}
for (const e of [0.9, 0.95]) {
  const ta = tau(e), a2 = a2th(e), want = -(1 - e * e) / 2 * (1 + 3 * a2 / 16) / (1 - a2 / 16), parts = [[], [], []];
  for (const s of SEEDS) { const r = run(e, s, 4 * ta, ta), cEnd = r.rec[r.rec.length - 1][1];
    for (const p of r.rec) parts[Math.min(2, Math.floor(3 * p[1] / cEnd))].push([p[1], Math.log(p[2])]); }
  say(`e=${e}: slope by thirds of c: ${parts.map(P => (100 * (fit(P) / want - 1)).toFixed(2) + '%').join(', ')} from ${want.toFixed(5)}`);
}
fs.writeFileSync(new URL('./run2-read.txt', import.meta.url), out.join('\n') + '\n');
