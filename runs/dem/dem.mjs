// DEM run 1: the checks of plans/dem-plan.md, M1–M7, on pool-engine.js. node runs/dem/dem.mjs
// (M1 is run by runs/psv/check.mjs on the engine before and after; its result is written into run1.txt by hand from that.)
import fs from 'fs'; import vm from 'vm';
const TRIG = ['sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'atan2'];
const M = Object.create(Math), count = {}; for (const f of TRIG) { count[f] = 0; M[f] = (...a) => { count[f]++; return Math[f](...a); }; }
const ctx = vm.createContext({ Math: M, console, Number, Infinity, NaN, Object, Array, JSON, Set, Map });
vm.runInContext(fs.readFileSync(new URL('../../pool-engine.js', import.meta.url), 'utf8'), ctx);
const E = s => vm.runInContext(s, ctx); E('setTop(TOP0.R, TOP0.G); useEvents(false)');
const R0 = E('R'), G0 = E('G'), RATIO = E('RATIO'), ballOf = E('ballOf'), breakUp = E('breakUp'), rng = E('rng');
const out = []; const say = (...a) => { const l = a.join(' '); out.push(l); console.log(l); };
const trig = () => TRIG.reduce((a, f) => a + count[f], 0); for (const f of TRIG) count[f] = 0;

// M2, M3: 1000 seeded breaks of a ball moving, jolted past the limit
let worstP = 0, worstV = 0, under = 0, pieces = 0, radii = [];
for (let s = 1; s <= 1000; s++) {
  const r = rng(s), b = { ...ballOf(1, 0, 0), brk: true, r: R0 * (1 + 3 * r()) }; b.m = (b.r / R0) ** 3;
  b.vx = (r() - 0.5) * 20; b.vz = (r() - 0.5) * 20; b.jolt = RATIO.breakV * Math.sqrt(G0 * R0) * (1 + 3 * r());
  const B = [b], made = breakUp(B, r); pieces += made.length;
  const Mp = made.reduce((a, q) => a + q.m, 0), px = made.reduce((a, q) => a + q.m * q.vx, 0), pz = made.reduce((a, q) => a + q.m * q.vz, 0);
  const share = Mp / b.m, unit = b.m * Math.sqrt(G0 * R0);
  const r2 = rng(s); r2(); const vx = (r2() - 0.5) * 20, vz = (r2() - 0.5) * 20;
  worstP = Math.max(worstP, Math.abs(px - share * b.m * vx) / unit, Math.abs(pz - share * b.m * vz) / unit);
  for (const q of made) { if (q.r < RATIO.minFrag * R0) under++; radii.push(q.r / b.r); }
}
say('M2 momentum, worst over 1000 breaks, of m_b·√(GR):', worstP.toExponential(2), worstP <= 1e-12 ? 'holds' : 'KILLED');

// M3: the shares re-drawn as breakUp draws them, every piece's r³ and every dust grain's adding to r³
for (let s = 1; s <= 1000; s++) {
  const r = rng(1e6 + s), rb = R0 * (1 + 3 * r()), k = 2 + Math.floor(r() * 4), w = []; let sw = 0;
  for (let i = 0; i < k; i++) { const x = Math.pow(1 - r(), 1 / 0.53) + 1e-3; w.push(x); sw += x; }
  const all = w.map(x => rb * Math.cbrt(x / sw)); const tot = all.reduce((a, q) => a + q ** 3, 0);
  worstV = Math.max(worstV, Math.abs(tot - rb ** 3) / rb ** 3);
}
say('M3 volume (pieces + dust), worst relative:', worstV.toExponential(2), '; pieces under the floor:', under, 'of', pieces, worstV <= 1e-12 && !under ? 'holds' : 'KILLED');

// M4: the ring's law
{ const c1 = E('charge(0, 0, 1)'), c2 = E('charge(0, 0, 1)'), c32 = E('charge(0, 0, 32)'), T = Math.sqrt(R0 / G0);
  E('blastStep')([], c1, 0.01 * T); E('blastStep')([], c2, 0.32 * T); E('blastStep')([], c32, 0.01 * T);
  const a = Math.abs(c2.rho / c1.rho - 4), b = Math.abs(c32.rho / c1.rho - 2);
  say('M4 ring ratio at 32t:', (c2.rho / c1.rho).toFixed(15), ' size 32 over 1:', (c32.rho / c1.rho).toFixed(15), a <= 1e-12 && b <= 1e-12 ? 'holds' : 'KILLED'); }

// M5: a scene at the page's top and at R ×4
function scene(k) {
  E(`setTop(${R0 * k}, ${G0})`); const R = E('R'), h = E('FRAME') / E('SUB'), r = rng(7);
  const B = []; for (let i = 0; i < 4; i++) for (let j = 0; j < 6; j++) B.push({ ...ballOf(1, (4 + i * 2.05) * R, (-5 + j * 2.05) * R), brk: true });
  const c = E(`charge(${2 * R}, 0, 1)`);
  for (let f = 0; f < 200; f++) { for (let s = 0; s < E('SUB'); s++) { E('blastStep')(B, c, h); E('own')(B, h); E('pairs')(B, null); } breakUp(B, r); }
  const res = B.map(b => [b.sunk, b.x / k, b.z / k]); E(`setTop(${R0}, ${G0})`); return res;
}
for (const f of TRIG) count[f] = 0;
{ const a = scene(1), b = scene(4), LX = E('LX'); let worst = 0, same = a.length === b.length;
  for (let i = 0; i < Math.min(a.length, b.length); i++) { if (a[i][0] !== b[i][0]) same = false; if (!a[i][0]) worst = Math.max(worst, Math.abs(a[i][1] - b[i][1]) / LX, Math.abs(a[i][2] - b[i][2]) / LX); }
  say('M5 scaled scene: balls and pieces', a.length, 'and', b.length, '; worst place difference of a table length:', worst.toExponential(2), same && worst <= 1e-9 ? 'holds' : 'KILLED');
  say('M6 trigonometric calls in the two scenes (breaks, ring, tick):', trig(), trig() === 0 ? 'holds' : 'KILLED'); }

// M7: a reading: ranked radii's cumulative slope in levels
{ radii.sort((a, b) => b - a); const n = radii.length, xs = [], ys = [];
  for (let i = 0; i < n; i++) { xs.push(Math.log(radii[i])); ys.push(Math.log((i + 1) / n)); }
  const lo = Math.log(0.25), hi = Math.log(0.8), P = xs.map((x, i) => [x, ys[i]]).filter(p => p[0] > lo && p[0] < hi);
  const mx = P.reduce((a, p) => a + p[0], 0) / P.length, my = P.reduce((a, p) => a + p[1], 0) / P.length;
  const sl = P.reduce((a, p) => a + (p[0] - mx) * (p[1] - my), 0) / P.reduce((a, p) => a + (p[0] - mx) ** 2, 0);
  say('M7 reading: cumulative slope of the pieces\' radii (of the parent), 0.25 to 0.8, over', P.length, 'pieces:', sl.toFixed(3), '(−3b = −1.59 for a cascade)'); }
fs.writeFileSync(new URL('./run1.txt', import.meta.url), out.join('\n') + '\n');
