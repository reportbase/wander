// EOS run 2: plans/eos-plan.md, E5–E7: the dense fillings at the engine's tick and at half of it; the dilute one on eight seeds.
// node runs/eos/eos2.mjs (the measure as run 1's, corrected)
import fs from 'fs'; import vm from 'vm';
const SRC = fs.readFileSync(new URL('../../pool-engine.js', import.meta.url), 'utf8');
function engine(sub){
  const ctx = vm.createContext({ Math, console, Number, Infinity, NaN, Object, Array, JSON, Set, Map, Float32Array });
  vm.runInContext(SRC, ctx);
  vm.runInContext(`RATIO.lx = 100; RATIO.lz = 100; RATIO.cushH = 1; RATIO.sub = ${sub}; setTop(TOP0.R, TOP0.G); setTable({ pockets: 'none' }); useEvents(false);
    MU = 0; MU_S = 0; MU_SP = 0; muB = 0; E_RAIL = 1; MU_RAIL = 0; E_BALL = 1;`, ctx);
  return s => vm.runInContext(s, ctx);
}
const out = []; const say = (...a) => { const l = a.join(' '); out.push(l); console.log(l); };
const mean = a => a.reduce((x, y) => x + y, 0) / a.length;
// Kolafa and Rottner 2006, Table 1 (ρ = Nσ²/A, Z); Henderson 1975 below ρ = 0.40
const KR = [[0.40, 2.1514393], [0.45, 2.4276680], [0.50, 2.7601235], [0.55, 3.1647878], [0.60, 3.663691], [0.65, 4.287926], [0.70, 5.082362],
  [0.75, 6.113391], [0.80, 7.476491], [0.83, 8.494891], [0.84, 8.866011], [0.85, 9.245785], [0.86, 9.621609], [0.87, 9.96782]];
function Zref(rho){
  if (rho < 0.40) { const y = Math.PI * rho / 4; return { Z: (1 + y * y / 8) / (1 - y) ** 2, src: 'Henderson' }; }
  for (let i = 0; i + 1 < KR.length; i++) if (rho <= KR[i + 1][0]) { const [a, za] = KR[i], [b, zb] = KR[i + 1], f = (rho - a) / (b - a);
    return { Z: Math.exp(Math.log(za) + f * (Math.log(zb) - Math.log(za))), src: 'Kolafa-Rottner' }; }
  return { Z: NaN, src: 'past the table' };
}
const S0 = 4, SETTLE = 5;
function run(eta, seed, sub, MEAS){
  const E = engine(sub), R = E('R'), LX = E('LX'), h = E('FRAME / SUB'), rng = E('rng'), ballOf = E('ballOf'), own = E('own'), pairs = E('pairs');
  if (E('E_BALL') !== 1 || E('MU_S') !== 0 || E('muB') !== 0 || E('CUSH_H') !== R || E('E_RAIL') !== 1 || E('SUB') !== sub) throw new Error('settings not taken');
  const room = LX - 2 * R, N = Math.round(eta * room * room / (Math.PI * R * R)), k = Math.ceil(Math.sqrt(N)), a = room / k, gap = a - 2 * R;
  if (gap <= 0) throw new Error('lattice too tight');
  const rnd = rng(20261211 + 7919 * seed + Math.round(1000 * eta)), B = [];
  for (let i = 0; i < k && B.length < N; i++) for (let j = 0; j < k && B.length < N; j++)
    B.push(ballOf(1, -room / 2 + (i + 0.5) * a + (rnd() - 0.5) * 0.1 * gap, -room / 2 + (j + 0.5) * a + (rnd() - 0.5) * 0.1 * gap));
  const gauss = () => { for (;;) { const u = 2 * rnd() - 1, v = 2 * rnd() - 1, q = u * u + v * v; if (q > 0 && q < 1) return u * Math.sqrt(-2 * Math.log(q) / q); } };
  for (const b of B) { b.vx = S0 * gauss(); b.vz = S0 * gauss(); }
  const mx = mean(B.map(b => b.vx)), mz = mean(B.map(b => b.vz)); for (const b of B) { b.vx -= mx; b.vz -= mz; }
  const T = () => B.reduce((s, b) => s + b.vx * b.vx + b.vz * b.vz, 0) / (2 * N);
  const T0 = T(), half = room / 4, inC = (x, z) => Math.abs(x) < half && Math.abs(z) < half, sig = 2 * R;
  let on = false, wall = 0, vir = 0, C = 0, carried = 0, cnt = 0, frames = 0, Tsum = 0;
  // the walls' push read on the middle half of each wall only (corrected after run1_first.txt: the contact theorem is a flat wall's,
  // and the corners, where two walls meet, hold more centres at contact; a fault of the check, not of the engine)
  const onRail = b => { if (!on) return; const xw = Math.abs(b.x) >= Math.abs(b.z), along = xw ? b.z : b.x;
    if (Math.abs(along) < room / 4) wall += 2 * (xw ? Math.abs(b.vx) : Math.abs(b.vz)); };
  // carried over: a contact met with no moment of touching inside the tick (respond's overlap path, which reports h + v, not 1).
  // (corrected after run1_second.txt, which tested hvC === undefined: respond sets hvC on that path too, so it counted nothing)
  const log = (A, Bb, ia, ib, ra) => { if (!on) return; C++; if (ra.hit && Math.abs(ra.hvC - 1) > 1e-9) carried++;
    const px = A.x - A.vx * ra.tau + ra.n[0] * A.r, pz = A.z - A.vz * ra.tau + ra.n[1] * A.r;
    if (inC(px, pz)) vir += sig * Math.hypot(ra.du[0], ra.du[1]) * A.r; };
  const s1 = Math.round(SETTLE / h), s2 = Math.round(MEAS / h);
  for (let t = 0; t < s1 + s2; t++) { on = t >= s1; own(B, h, null, onRail); pairs(B, log);
    if (on) { frames++; Tsum += T(); cnt += B.reduce((s, b) => s + (inC(b.x, b.z) ? 1 : 0), 0); } }
  if (B.some(b => b.sunk || Math.abs(b.x) > LX / 2 || Math.abs(b.z) > LX / 2)) throw new Error('a disc left the box');
  const t = s2 * h, Tm = Tsum / frames, Ac = (2 * half) ** 2, nc = cnt / frames / Ac;
  return { N, gap: gap / R, dT: T() / T0 - 1, pw: wall / (4 * (room / 2) * t), pc: nc * Tm + vir / (2 * t * Ac), nc, Tm, C, carried, sig };
}
const sem = a => Math.sqrt(a.reduce((x, y) => x + (y - mean(a)) ** 2, 0) / (a.length - 1) / a.length);
function fill(eta, seeds, sub, meas){
  const rs = seeds.map(s => run(eta, s, sub, meas)), pw = mean(rs.map(r => r.pw)), nc = mean(rs.map(r => r.nc)), Tm = mean(rs.map(r => r.Tm));
  const sig = rs[0].sig, rho = nc * sig * sig, Z = pw / (nc * Tm), ref = Zref(rho), d = Z / ref.Z - 1;
  const C = rs.reduce((s, r) => s + r.C, 0), car = rs.reduce((s, r) => s + r.carried, 0);
  const zs = rs.map(r => r.pw / (r.nc * r.Tm) / Zref(r.nc * sig * sig).Z - 1), dT = Math.max(...rs.map(r => Math.abs(r.dT)));
  say(`eta ${eta.toFixed(2)} SUB ${sub}: rho_c ${rho.toFixed(4)}, Z wall ${Z.toFixed(4)}, ${ref.src} ${ref.Z.toFixed(4)}: ${(100 * d).toFixed(2)}% (seeds ${zs.map(z => (100 * z).toFixed(2)).join(', ')}; standard error ${(100 * sem(zs)).toFixed(2)}%), carried ${(100 * car / C).toFixed(3)}% of ${C}, max |dT| ${dT.toExponential(1)}`);
  return { d, car: car / C };
}
let E5 = true, E6 = true;
for (const eta of [0.50, 0.60, 0.66]) {
  const a = fill(eta, [11, 12, 13, 14], 4, 20), b = fill(eta, [11, 12, 13, 14], 8, 20);
  const r5 = b.car / a.car, r6 = Math.abs(b.d) / Math.abs(a.d); if (!(r5 < 0.6)) E5 = false; if (!(r6 < 0.6)) E6 = false;
  say(`   carried 8/4 ${r5.toFixed(3)}; |d| 8/4 ${r6.toFixed(3)}`);
}
const c = fill(0.10, [21, 22, 23, 24, 25, 26, 27, 28], 4, 40);
say('E5', E5 ? 'holds' : 'KILLED'); say('E6', E6 ? 'holds' : 'KILLED'); say('E7', Math.abs(c.d) < 0.01 ? 'holds' : 'KILLED');
fs.writeFileSync(new URL('./run2.txt', import.meta.url), out.join('\n') + '\n');
