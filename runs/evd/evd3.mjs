// EVD run 3: plans/evd-plan.md, X1–X4: the 200 R box settled 5 s and 40 s, its density across it, at η = 0.60. The events are The scheduler is this script's
// the engine's own flyEvents (FLY): every contact its meet(A, B, log, true), every wall its han(b, n), on a copy of pool-engine.js.
// node runs/evd/evd3.mjs
import fs from 'fs'; import vm from 'vm';
const SRC = fs.readFileSync(new URL('../../pool-engine.js', import.meta.url), 'utf8');
function engine(Lr){
  const ctx = vm.createContext({ Math, console, Number, Infinity, NaN, Object, Array, JSON, Set, Map, Float32Array });
  vm.runInContext(SRC, ctx);
  vm.runInContext(`RATIO.lx = ${Lr}; RATIO.lz = ${Lr}; RATIO.cushH = 1; setTop(TOP0.R, TOP0.G); setTable({ pockets: 'none' }); useEvents(false);
    MU = 0; MU_S = 0; MU_SP = 0; muB = 0; E_RAIL = 1; MU_RAIL = 0; E_BALL = 1;`, ctx);
  return s => vm.runInContext(s, ctx);
}
const out = []; const say = (...a) => { const l = a.join(' '); out.push(l); console.log(l); };
const mean = a => a.reduce((x, y) => x + y, 0) / a.length;
const sem = a => Math.sqrt(a.reduce((x, y) => x + (y - mean(a)) ** 2, 0) / (a.length - 1) / a.length);
const KR = [[0.40, 2.1514393], [0.45, 2.4276680], [0.50, 2.7601235], [0.55, 3.1647878], [0.60, 3.663691], [0.65, 4.287926], [0.70, 5.082362],
  [0.75, 6.113391], [0.80, 7.476491], [0.83, 8.494891], [0.84, 8.866011], [0.85, 9.245785], [0.86, 9.621609], [0.87, 9.96782]];
// cubic interpolation of ln Z on the four nearest rows (within 0.001% on Henderson's curve; run 1's linear one ran 0.1% high)
function Zref(rho){ let i = KR.findIndex(r => r[0] > rho) - 2; i = Math.max(0, Math.min(KR.length - 4, i)); const P = KR.slice(i, i + 4);
  return Math.exp(P.reduce((s, [xi, yi], k) => s + Math.log(yi) * P.reduce((p, [xj], m) => m === k ? p : p * (rho - xj) / (xi - xj), 1), 0)); }
const S0 = 4, MEAS = 20, H = 1 / 240, LR = 200;
function run(seed, SETTLE){
  const eta = 0.60, E = engine(LR), R = E('R'), LX = E('LX'), rng = E('rng'), ballOf = E('ballOf');
  if (E('E_BALL') !== 1 || E('MU_S') !== 0 || E('muB') !== 0 || E('CUSH_H') !== R || E('E_RAIL') !== 1) throw new Error('settings not taken');
  const room = LX - 2 * R, W = room / 2, sig = 2 * R, N = Math.round(eta * room * room / (Math.PI * R * R)), k0 = Math.ceil(Math.sqrt(N)), a = room / k0, gap = a - 2 * R;
  const rnd = rng(20261211 + 7919 * seed + Math.round(1000 * eta)), B = [];   // the start as EOS's and run 2's
  for (let i = 0; i < k0 && B.length < N; i++) for (let j = 0; j < k0 && B.length < N; j++)
    B.push(ballOf(1, -room / 2 + (i + 0.5) * a + (rnd() - 0.5) * 0.1 * gap, -room / 2 + (j + 0.5) * a + (rnd() - 0.5) * 0.1 * gap));
  const gauss = () => { for (;;) { const u = 2 * rnd() - 1, v = 2 * rnd() - 1, q = u * u + v * v; if (q > 0 && q < 1) return u * Math.sqrt(-2 * Math.log(q) / q); } };
  for (const b of B) { b.vx = S0 * gauss(); b.vz = S0 * gauss(); }
  const mx = mean(B.map(b => b.vx)), mz = mean(B.map(b => b.vz)); for (const b of B) { b.vx -= mx; b.vz -= mz; }
  const T = () => B.reduce((s, b) => s + b.vx * b.vx + b.vz * b.vz, 0) / (2 * N), T0 = T();
  // the bands, by a centre's distance from the nearest wall line in diameters; the centre square from 24.75 (a quarter of the room either side)
  const EDGES = [3, 10, 17, 24.75, Infinity], nb = EDGES.length - 1, cntB = new Float64Array(nb), areaB = new Float64Array(nb);
  const sideAt = d => Math.max(0, room - 2 * d * sig);   // the square of centres at least d diameters in
  for (let q = 0; q < nb; q++) areaB[q] = sideAt(EDGES[q]) ** 2 - sideAt(Math.min(EDGES[q + 1], W / sig)) ** 2;
  const half = room / 4, inC = (x, z) => Math.abs(x) < half && Math.abs(z) < half, Ac = (2 * half) ** 2, mid = SETTLE + MEAS / 2;
  let wall = 0, vir = 0, C = 0, late = 0, cnts = 0, samples = 0, Tsum = 0, cH = [0, 0], sH = [0, 0];
  E('flyEvents')(B, SETTLE + MEAS, { from: SETTLE, every: H,
    sample: (t, at) => { samples++; Tsum += T(); const h = t < mid ? 0 : 1; sH[h]++;
      for (let q = 0; q < N; q++) { const [x, z] = at(q); if (inC(x, z)) { cnts++; cH[h]++; }
        const d = (W - Math.max(Math.abs(x), Math.abs(z))) / sig; for (let k = 0; k < nb; k++) if (d >= EDGES[k] && d < EDGES[k + 1]) { cntB[k]++; break; } } },
    log: (A, Bb, ia, ib, ra, t) => { if (t < SETTLE) return; C++; if (Math.abs(ra.hvC - 1) > 1e-9) late++;
      if (inC(A.x + ra.n[0] * A.r, A.z + ra.n[1] * A.r)) vir += sig * Math.hypot(ra.du[0], ra.du[1]) * A.r; },
    wall: (b, j, t) => { if (t < SETTLE) return; const along = j === 0 ? b.z : b.x; if (Math.abs(along) < room / 4) wall += 2 * Math.abs(j === 0 ? b.vx : b.vz); } });
  const nc = cnts / samples / Ac, Tm = Tsum / samples;
  return { N, sig, dT: T() / T0 - 1, pw: wall / (4 * (room / 2) * MEAS), pc: nc * Tm + vir / (2 * MEAS * Ac), nc, Tm, C, late,
           band: Array.from(cntB, (c, k) => c / samples / areaB[k]), halves: [cH[0] / sH[0] / Ac, cH[1] / sH[1] / Ac] };
}
const res = {};
for (const settle of [5, 40]) {
  const rs = [], t0 = Date.now();
  for (let s = 41; s <= 48; s++) rs.push(run(s, settle));
  const sig = rs[0].sig, pw = mean(rs.map(r => r.pw)), nc = mean(rs.map(r => r.nc)), Tm = mean(rs.map(r => r.Tm)), rho = nc * sig * sig;
  const Z = pw / (nc * Tm), d = Z / Zref(rho) - 1, zs = rs.map(r => r.pw / (r.nc * r.Tm) / Zref(r.nc * sig * sig) - 1), zc = rs.map(r => r.pc / (r.nc * r.Tm) / Zref(r.nc * sig * sig) - 1);
  const band = [0, 1, 2, 3].map(k => mean(rs.map(r => r.band[k])) * sig * sig), flat = rs.map(r => r.band[1] / r.band[3] - 1), drift = rs.map(r => r.halves[1] / r.halves[0] - 1);
  res[settle] = { d, flat: mean(flat), drift: mean(drift) };
  say(`settle ${settle} s: N ${rs[0].N}, rho_c ${rho.toFixed(4)}, Z wall ${Z.toFixed(4)} against ${Zref(rho).toFixed(4)}: ${(100 * d).toFixed(2)}% (standard error ${(100 * sem(zs)).toFixed(2)}%); centre virial ${(100 * mean(zc)).toFixed(2)}% (${(100 * sem(zc)).toFixed(2)}%); max |dT| ${Math.max(...rs.map(r => Math.abs(r.dT))).toExponential(1)}, late ${rs.reduce((s, r) => s + r.late, 0)} (${((Date.now() - t0) / 1000).toFixed(0)} s)`);
  say(`  density in bands [3,10) [10,17) [17,24.75) centre: ${band.map(x => x.toFixed(4)).join(' ')}; [10,17) against the centre ${(100 * mean(flat)).toFixed(2)}% (${(100 * sem(flat)).toFixed(2)}%); centre, second half against first ${(100 * mean(drift)).toFixed(2)}% (${(100 * sem(drift)).toFixed(2)}%)`);
}
say('X1', Math.abs(res[40].d) < 0.006 ? 'holds' : 'KILLED');
say('X2', Math.abs(res[40].flat) < 0.005 ? 'holds' : 'KILLED');
say('X3', Math.abs(res[5].flat) > 0.01 ? 'holds' : 'KILLED');
say('X4', Math.abs(res[5].drift) > 0.003 ? 'holds' : 'KILLED');
fs.writeFileSync(new URL('./run3.txt', import.meta.url), out.join('\n') + '\n');
