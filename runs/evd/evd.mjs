// EVD run 1: plans/evd-plan.md, V1–V4: EOS's dense fluid with every contact met at its moment. The scheduler is this script's
// (an event loop for hard discs: each disc's own time, a heap of predicted events checked against counts, square cells);
// every contact is the engine's own meet(A, B, log, true), every wall its han(b, n), on a copy of pool-engine.js's text.
// node runs/evd/evd.mjs
import fs from 'fs'; import vm from 'vm';
const SRC = fs.readFileSync(new URL('../../pool-engine.js', import.meta.url), 'utf8');
function engine(){
  const ctx = vm.createContext({ Math, console, Number, Infinity, NaN, Object, Array, JSON, Set, Map, Float32Array });
  vm.runInContext(SRC, ctx);
  vm.runInContext(`RATIO.lx = 100; RATIO.lz = 100; RATIO.cushH = 1; setTop(TOP0.R, TOP0.G); setTable({ pockets: 'none' }); useEvents(false);
    MU = 0; MU_S = 0; MU_SP = 0; muB = 0; E_RAIL = 1; MU_RAIL = 0; E_BALL = 1;`, ctx);
  return s => vm.runInContext(s, ctx);
}
const out = []; const say = (...a) => { const l = a.join(' '); out.push(l); console.log(l); };
const mean = a => a.reduce((x, y) => x + y, 0) / a.length;
const sem = a => Math.sqrt(a.reduce((x, y) => x + (y - mean(a)) ** 2, 0) / (a.length - 1) / a.length);
const KR = [[0.40, 2.1514393], [0.45, 2.4276680], [0.50, 2.7601235], [0.55, 3.1647878], [0.60, 3.663691], [0.65, 4.287926], [0.70, 5.082362],
  [0.75, 6.113391], [0.80, 7.476491], [0.83, 8.494891], [0.84, 8.866011], [0.85, 9.245785], [0.86, 9.621609], [0.87, 9.96782]];
function Zref(rho){
  if (rho < 0.40) { const y = Math.PI * rho / 4; return (1 + y * y / 8) / (1 - y) ** 2; }
  for (let i = 0; i + 1 < KR.length; i++) if (rho <= KR[i + 1][0]) { const [a, za] = KR[i], [b, zb] = KR[i + 1], f = (rho - a) / (b - a);
    return Math.exp(Math.log(za) + f * (Math.log(zb) - Math.log(za))); }
  return NaN;
}
// ── the heap of predicted events: time, kind (0 pair, 1 wall, 2 cell), i, j (the partner, or the axis), the counts when made
class Heap {
  constructor(cap){ this.cap = cap; this.n = 0; this.t = new Float64Array(cap); this.k = new Int8Array(cap); this.i = new Int32Array(cap); this.j = new Int32Array(cap); this.ci = new Int32Array(cap); this.cj = new Int32Array(cap); }
  sw(a, b){ for (const A of [this.t, this.k, this.i, this.j, this.ci, this.cj]) { const x = A[a]; A[a] = A[b]; A[b] = x; } }
  up(p){ while (p > 0) { const q = (p - 1) >> 1; if (this.t[q] <= this.t[p]) break; this.sw(p, q); p = q; } }
  down(p){ for (;;) { const l = 2 * p + 1, r = l + 1; let m = p; if (l < this.n && this.t[l] < this.t[m]) m = l; if (r < this.n && this.t[r] < this.t[m]) m = r; if (m === p) return; this.sw(p, m); p = m; } }
  push(t, k, i, j, ci, cj){ const p = this.n++; this.t[p] = t; this.k[p] = k; this.i[p] = i; this.j[p] = j; this.ci[p] = ci; this.cj[p] = cj; this.up(p); }
  pop(){ const e = [this.t[0], this.k[0], this.i[0], this.j[0], this.ci[0], this.cj[0]]; this.n--; if (this.n > 0) { this.sw(0, this.n); this.down(0); } return e; }
  keep(valid){ let w = 0; for (let r = 0; r < this.n; r++) if (valid(this.k[r], this.i[r], this.j[r], this.ci[r], this.cj[r])) { for (const A of [this.t, this.k, this.i, this.j, this.ci, this.cj]) A[w] = A[r]; w++; }
    this.n = w; for (let p = (w >> 1) - 1; p >= 0; p--) this.down(p); }
}
const S0 = 4, SETTLE = 5, MEAS = 20, H = 1 / 240;
function run(eta, seed){
  const E = engine(), R = E('R'), LX = E('LX'), rng = E('rng'), ballOf = E('ballOf'), meet = E('meet'), han = E('han');
  if (E('E_BALL') !== 1 || E('MU_S') !== 0 || E('muB') !== 0 || E('CUSH_H') !== R || E('E_RAIL') !== 1) throw new Error('settings not taken');
  const room = LX - 2 * R, W = room / 2, sig = 2 * R, N = Math.round(eta * room * room / (Math.PI * R * R)), k0 = Math.ceil(Math.sqrt(N)), a = room / k0, gap = a - 2 * R;
  const rnd = rng(20261211 + 7919 * seed + Math.round(1000 * eta)), B = [];   // the start as EOS's
  for (let i = 0; i < k0 && B.length < N; i++) for (let j = 0; j < k0 && B.length < N; j++)
    B.push(ballOf(1, -room / 2 + (i + 0.5) * a + (rnd() - 0.5) * 0.1 * gap, -room / 2 + (j + 0.5) * a + (rnd() - 0.5) * 0.1 * gap));
  const gauss = () => { for (;;) { const u = 2 * rnd() - 1, v = 2 * rnd() - 1, q = u * u + v * v; if (q > 0 && q < 1) return u * Math.sqrt(-2 * Math.log(q) / q); } };
  for (const b of B) { b.vx = S0 * gauss(); b.vz = S0 * gauss(); }
  const mx = mean(B.map(b => b.vx)), mz = mean(B.map(b => b.vz)); for (const b of B) { b.vx -= mx; b.vz -= mz; }
  const T = () => B.reduce((s, b) => s + b.vx * b.vx + b.vz * b.vz, 0) / (2 * N), T0 = T();
  // each disc's own time, its count and its cell
  const K = Math.floor(room / sig), cs = room / K, tb = new Float64Array(N), cnt = new Int32Array(N), cx = new Int32Array(N), cz = new Int32Array(N);
  const cells = Array.from({ length: K * K }, () => new Set());
  const cellOf = x => Math.min(K - 1, Math.max(0, Math.floor((x + W) / cs)));
  B.forEach((b, i) => { cx[i] = cellOf(b.x); cz[i] = cellOf(b.z); cells[cx[i] * K + cz[i]].add(i); });
  const heap = new Heap(4000000);
  const to = (i, t) => { const b = B[i], d = t - tb[i]; if (d) { b.x += b.vx * d; b.z += b.vz * d; } tb[i] = t; };
  let now = 0;
  function predict(i){
    const b = B[i], d = now - tb[i], x = b.x + b.vx * d, z = b.z + b.vz * d;
    for (let gx = cx[i] - 1; gx <= cx[i] + 1; gx++) for (let gz = cz[i] - 1; gz <= cz[i] + 1; gz++) {
      if (gx < 0 || gz < 0 || gx >= K || gz >= K) continue;
      for (const j of cells[gx * K + gz]) { if (j === i) continue;
        const c = B[j], e = now - tb[j], rx = c.x + c.vx * e - x, rz = c.z + c.vz * e - z, ux = c.vx - b.vx, uz = c.vz - b.vz;
        const bb = rx * ux + rz * uz; if (bb >= 0) continue;
        const uu = ux * ux + uz * uz, d2 = rx * rx + rz * rz - sig * sig, disc = bb * bb - uu * d2; if (disc < 0) continue;
        const dt = d2 <= 0 ? 0 : Math.max(0, (-bb - Math.sqrt(disc)) / uu); heap.push(now + dt, 0, i, j, cnt[i], cnt[j]); } }
    // the walls: the centre reaches ±W
    let tw = Infinity, ax = -1;
    if (b.vx > 0) { const q = (W - x) / b.vx; if (q < tw) { tw = q; ax = 0; } } else if (b.vx < 0) { const q = (-W - x) / b.vx; if (q < tw) { tw = q; ax = 0; } }
    if (b.vz > 0) { const q = (W - z) / b.vz; if (q < tw) { tw = q; ax = 1; } } else if (b.vz < 0) { const q = (-W - z) / b.vz; if (q < tw) { tw = q; ax = 1; } }
    if (ax >= 0) heap.push(now + Math.max(0, tw), 1, i, ax, cnt[i], 0);
    // the next cell: the nearer of its two crossings ahead (axis·2 + direction)
    let tc = Infinity, code = -1;
    if (b.vx > 0 && cx[i] < K - 1) { const q = (-W + (cx[i] + 1) * cs - x) / b.vx; if (q < tc) { tc = q; code = 1; } }
    if (b.vx < 0 && cx[i] > 0) { const q = (-W + cx[i] * cs - x) / b.vx; if (q < tc) { tc = q; code = 0; } }
    if (b.vz > 0 && cz[i] < K - 1) { const q = (-W + (cz[i] + 1) * cs - z) / b.vz; if (q < tc) { tc = q; code = 3; } }
    if (b.vz < 0 && cz[i] > 0) { const q = (-W + cz[i] * cs - z) / b.vz; if (q < tc) { tc = q; code = 2; } }
    if (code >= 0) heap.push(now + Math.max(0, tc), 2, i, code, cnt[i], 0);
  }
  for (let i = 0; i < N; i++) predict(i);
  const half = room / 4, inC = (x, z) => Math.abs(x) < half && Math.abs(z) < half;
  let on = false, wall = 0, vir = 0, C = 0, late = 0, worstHv = 0, cnts = 0, samples = 0, Tsum = 0, evs = 0;
  const log = (A, Bb, ia, ib, ra) => { if (!on) return; C++; const dh = Math.abs(ra.hvC - 1); if (dh > worstHv) worstHv = dh; if (dh > 1e-9) late++;
    if (inC(A.x + ra.n[0] * A.r, A.z + ra.n[1] * A.r)) vir += sig * Math.hypot(ra.du[0], ra.du[1]) * A.r; };
  const valid = (k, i, j, ci, cj) => cnt[i] === ci && (k !== 0 || cnt[j] === cj);
  const tEnd = SETTLE + MEAS; let nextS = SETTLE;
  while (now < tEnd) {
    if (heap.n > heap.cap - 64) heap.keep(valid);
    const [t, k, i, j, ci, cj] = heap.pop();
    // the samples (density in the centre, the warmth) at 1/240 apart through the measured 20 s, taken before any event past them
    while (nextS <= t && nextS < tEnd) { on = true; samples++; Tsum += T();
      for (let q = 0; q < N; q++) { const b = B[q], d = nextS - tb[q]; if (inC(b.x + b.vx * d, b.z + b.vz * d)) cnts++; } nextS += H; }
    if (t >= tEnd) break;
    if (!valid(k, i, j, ci, cj)) continue;
    now = t; evs++;
    if (k === 0) { to(i, t); to(j, t); meet(B[i], B[j], log, true); cnt[i]++; cnt[j]++; predict(i); predict(j); }
    else if (k === 1) { to(i, t); const b = B[i], n = j === 0 ? [Math.sign(b.vx), 0] : [0, Math.sign(b.vz)];
      han(b, n); if (on) { const along = j === 0 ? b.z : b.x; if (Math.abs(along) < room / 4) wall += 2 * Math.abs(j === 0 ? b.vx : b.vz); }
      cnt[i]++; predict(i); }
    else { cells[cx[i] * K + cz[i]].delete(i); if (j === 0) cx[i]--; else if (j === 1) cx[i]++; else if (j === 2) cz[i]--; else cz[i]++;
      cells[cx[i] * K + cz[i]].add(i); cnt[i]++; predict(i); }
  }
  for (let q = 0; q < N; q++) to(q, tEnd);
  const worstPlace = Math.max(...B.map(b => Math.max(Math.abs(b.x), Math.abs(b.z)))) - W;
  let over = 0; for (let p = 0; p < N; p++) for (let q = p + 1; q < N; q++) { const d = Math.hypot(B[q].x - B[p].x, B[q].z - B[p].z); if (d < sig) over = Math.max(over, 1 - d / sig); }
  const Ac = (2 * half) ** 2, nc = cnts / samples / Ac, Tm = Tsum / samples;
  return { N, dT: T() / T0 - 1, pw: wall / (4 * (room / 2) * MEAS), pc: nc * Tm + vir / (2 * MEAS * Ac), nc, Tm, C, late, worstHv, sig, evs, worstPlace, over };
}
const V = { V1: true, V2: true, V3: true, V4: true };
for (const eta of [0.50, 0.60, 0.66]) {
  const rs = [], t0 = Date.now();
  for (let s = 11; s <= 18; s++) rs.push(run(eta, s));
  const pw = mean(rs.map(r => r.pw)), pc = mean(rs.map(r => r.pc)), nc = mean(rs.map(r => r.nc)), Tm = mean(rs.map(r => r.Tm)), sig = rs[0].sig;
  const rho = nc * sig * sig, Z = pw / (nc * Tm), d = Z / Zref(rho) - 1, zs = rs.map(r => r.pw / (r.nc * r.Tm) / Zref(r.nc * sig * sig) - 1);
  const dT = Math.max(...rs.map(r => Math.abs(r.dT))), C = rs.reduce((s, r) => s + r.C, 0), late = rs.reduce((s, r) => s + r.late, 0), hv = Math.max(...rs.map(r => r.worstHv));
  say(`eta ${eta.toFixed(2)}: N ${rs[0].N}, 8 seeds, events ${rs.reduce((s, r) => s + r.evs, 0)}, contacts measured ${C} (${((Date.now() - t0) / 1000).toFixed(0)} s)`);
  say(`   V1 max |T(end)/T(start) - 1| ${dT.toExponential(2)}`);
  say(`   V2 rho_c ${rho.toFixed(4)}, Z wall ${Z.toFixed(4)}, Kolafa-Rottner ${Zref(rho).toFixed(4)}: ${(100 * d).toFixed(2)}% (standard error ${(100 * sem(zs)).toFixed(2)}%; seeds ${zs.map(z => (100 * z).toFixed(2)).join(', ')})`);
  say(`   V3 contacts with |hvC - 1| > 1e-9: ${late}; the worst |hvC - 1| ${hv.toExponential(2)}`);
  say(`   V4 wall ${pw.toFixed(4)}, centre virial ${pc.toFixed(4)}: ${(100 * (pc / pw - 1)).toFixed(2)}%`);
  say(`   (reading) worst overlap at the end ${Math.max(...rs.map(r => r.over)).toExponential(2)} of a diameter; worst centre past the wall ${Math.max(...rs.map(r => r.worstPlace)).toExponential(2)}`);
  if (!(dT < 1e-12)) V.V1 = false; if (!(Math.abs(d) < 0.0075)) V.V2 = false; if (late) V.V3 = false; if (!(Math.abs(pc / pw - 1) < 0.0075)) V.V4 = false;
}
for (const k in V) say(k, V[k] ? 'holds' : 'KILLED');
fs.writeFileSync(new URL('./run1.txt', import.meta.url), out.join('\n') + '\n');
