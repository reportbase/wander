// RWC run 3 (plans/rwc-plan.md, "Run 3, planned"): the read–write cycle without the DHV's shared tick.
// Two bodies, G = 1, total mass 1, separation 1 on a circle, relative speed 1 (so the period is 2π).
// L1–L3: a late take, the partner's pull taken from its written history at the retarded time (shared leapfrog).
// A1–A4: instantaneous pulls, a clock per body, kicks unpaired or paired.
// Run: node runs/rwc/rwc3.mjs   (writes runs/rwc/rwc3-out.json and prints a report)
import { writeFileSync } from 'node:fs';

const TAU = 2 * Math.PI;
const cross = (ax, ay, bx, by) => ax * by - ay * bx;

// ---------- the start: a circle about the centre of mass, plus an optional drift u along x
function start(m1, m2, u = 0) {
  const M = m1 + m2;
  const at = (t) => {          // exact circular motion, used for the history before t = 0
    const c = Math.cos(t), s = Math.sin(t);
    return [ (m2 / M) * c + u * t, (m2 / M) * s, -(m1 / M) * c + u * t, -(m1 / M) * s ];
  };
  const vel = (t) => {
    const c = Math.cos(t), s = Math.sin(t);
    return [ -(m2 / M) * s + u, (m2 / M) * c, (m1 / M) * s + u, -(m1 / M) * c ];
  };
  return { at, vel };
}

// ---------- L: shared leapfrog, each body taking the partner's pull from the retarded place (or carried, or now)
function lateRun({ m1, m2, vc, mode, orbits, stepsPerP = 2000, u = 0, maxSteps = 4e7 }) {
  const M = m1 + m2, mu = m1 * m2 / M, m = [m1, m2];
  const c = mode === 'now' ? Infinity : 1 / vc;          // v_rel = 1 at the start
  const h = TAU / stepsPerP;
  const S = start(m1, m2, u);
  const PRE = 512;
  // history: positions at steps k = -PRE .. n, stored at index k + PRE
  const X = [[], []], Y = [[], []];
  for (let k = -PRE; k <= 0; k++) { const p = S.at(k * h); X[0].push(p[0]); Y[0].push(p[1]); X[1].push(p[2]); Y[1].push(p[3]); }
  let n = 0;
  // the partner's place (and velocity) at time tr from its history: a cubic through four written steps
  function hist(j, tr) {
    let k = Math.floor(tr / h + 1e-12);
    let k0 = k - 1;
    if (k0 + 3 > n) k0 = n - 3;
    if (k0 < -PRE) throw new Error('history too short');
    const s = tr / h - k0;   // in [0,3]
    const i = k0 + PRE;
    // Lagrange on nodes 0,1,2,3
    const w0 = -(s - 1) * (s - 2) * (s - 3) / 6, w1 = s * (s - 2) * (s - 3) / 2, w2 = -s * (s - 1) * (s - 3) / 2, w3 = s * (s - 1) * (s - 2) / 6;
    const d0 = -((s - 2) * (s - 3) + (s - 1) * (s - 3) + (s - 1) * (s - 2)) / 6;
    const d1 = ((s - 2) * (s - 3) + s * (s - 3) + s * (s - 2)) / 2;
    const d2 = -((s - 1) * (s - 3) + s * (s - 3) + s * (s - 1)) / 2;
    const d3 = ((s - 1) * (s - 2) + s * (s - 2) + s * (s - 1)) / 6;
    const xs = X[j], ys = Y[j];
    return [
      w0 * xs[i] + w1 * xs[i + 1] + w2 * xs[i + 2] + w3 * xs[i + 3],
      w0 * ys[i] + w1 * ys[i + 1] + w2 * ys[i + 2] + w3 * ys[i + 3],
      (d0 * xs[i] + d1 * xs[i + 1] + d2 * xs[i + 2] + d3 * xs[i + 3]) / h,
      (d0 * ys[i] + d1 * ys[i + 1] + d2 * ys[i + 2] + d3 * ys[i + 3]) / h,
    ];
  }
  function target(i, t, xi, yi) {
    const j = 1 - i;
    const xj = X[j][n + PRE], yj = Y[j][n + PRE];
    if (c === Infinity) return [xj, yj];
    let tr = t - Math.hypot(xi - xj, yi - yj) / c;
    let p;
    for (let it = 0; it < 80; it++) {
      p = hist(j, tr);
      const t2 = t - Math.hypot(xi - p[0], yi - p[1]) / c;
      if (Math.abs(t2 - tr) < 1e-15) { tr = t2; break; }
      tr = t2;
    }
    p = hist(j, tr);
    if (mode === 'carried') return [p[0] + p[2] * (t - tr), p[1] + p[3] * (t - tr)];
    return [p[0], p[1]];
  }
  function acc(t) {
    const a = [];
    for (let i = 0; i < 2; i++) {
      const xi = X[i][n + PRE], yi = Y[i][n + PRE];
      const [tx, ty] = target(i, t, xi, yi);
      const dx = tx - xi, dy = ty - yi, r = Math.hypot(dx, dy), f = m[1 - i] / (r * r * r);
      a.push(f * dx, f * dy);
    }
    return a;
  }
  const v0 = S.vel(0);
  let a = acc(0);
  let vh = [v0[0] + a[0] * (h / 2), v0[1] + a[1] * (h / 2), v0[2] + a[2] * (h / 2), v0[3] + a[3] * (h / 2)];
  const meas = (vfull) => {
    const x1 = X[0][n + PRE], y1 = Y[0][n + PRE], x2 = X[1][n + PRE], y2 = Y[1][n + PRE];
    const L = m1 * cross(x1, y1, vfull[0], vfull[1]) + m2 * cross(x2, y2, vfull[2], vfull[3]);
    const Px = m1 * vfull[0] + m2 * vfull[2], Py = m1 * vfull[1] + m2 * vfull[3];
    const KE = 0.5 * (m1 * (vfull[0] ** 2 + vfull[1] ** 2) + m2 * (vfull[2] ** 2 + vfull[3] ** 2));
    const r = Math.hypot(x1 - x2, y1 - y2);
    return { L, Px, Py, E: KE - m1 * m2 / r, ang: Math.atan2(y1 - y2, x1 - x2), r };
  };
  let m0 = meas(v0);
  const L0 = m0.L, P0x = m0.Px, P0y = m0.Py;
  const Lb = [L0];                 // L at each orbit boundary
  const Pmax = [];                 // largest |P − P0| in each orbit
  let curPmax = 0, unw = 0, prevAng = m0.ang, prevL = L0, orbit = 0;
  while (orbit < orbits) {
    if (n > maxSteps) throw new Error('too many steps');
    // drift
    for (let i = 0; i < 2; i++) { X[i].push(X[i][n + PRE] + vh[2 * i] * h); Y[i].push(Y[i][n + PRE] + vh[2 * i + 1] * h); }
    n++;
    const t = n * h;
    a = acc(t);
    const vf = [vh[0] + a[0] * (h / 2), vh[1] + a[1] * (h / 2), vh[2] + a[2] * (h / 2), vh[3] + a[3] * (h / 2)];
    for (let q = 0; q < 4; q++) vh[q] += a[q] * h;
    const me = meas(vf);
    let d = me.ang - prevAng; if (d < -Math.PI) d += TAU; if (d > Math.PI) d -= TAU;
    const newU = unw + d;
    curPmax = Math.max(curPmax, Math.hypot(me.Px - P0x, me.Py - P0y));
    if (newU >= TAU * (orbit + 1)) {
      const f = (TAU * (orbit + 1) - unw) / d;           // linear interpolation to the crossing
      Lb.push(prevL + f * (me.L - prevL));
      Pmax.push(curPmax); curPmax = 0; orbit++;
    }
    unw = newU; prevAng = me.ang; prevL = me.L;
  }
  return { L0, Lb, Pmax, norm: 2 * mu, steps: n, mu, M };
}

// ---------- A: instantaneous pulls, a clock per body
function forceOn1(m1, m2, x1, y1, x2, y2) {          // the pull on body 1 (body 2's is its negative)
  const dx = x2 - x1, dy = y2 - y1, r = Math.hypot(dx, dy), f = m1 * m2 / (r * r * r);
  return [f * dx, f * dy];
}
function sharedLeapfrog(m1, m2, h, T) {
  const S = start(m1, m2), p = S.at(0), v = S.vel(0);
  let x = [p[0], p[1], p[2], p[3]];
  const accOf = () => {
    const out = [];
    for (let i = 0; i < 2; i++) {
      const j = 1 - i, dx = x[2 * j] - x[2 * i], dy = x[2 * j + 1] - x[2 * i + 1], r = Math.hypot(dx, dy), f = [m1, m2][j] / (r * r * r);
      out.push(f * dx, f * dy);
    }
    return out;
  };
  let a = accOf();
  let vh = [v[0] + a[0] * (h / 2), v[1] + a[1] * (h / 2), v[2] + a[2] * (h / 2), v[3] + a[3] * (h / 2)];
  const N = Math.round(T / h);
  for (let k = 0; k < N; k++) {
    for (let q = 0; q < 4; q++) x[q] = x[q] + vh[q] * h;
    a = accOf();
    for (let q = 0; q < 4; q++) vh[q] = vh[q] + a[q] * h;
  }
  return { x, vh };
}
// unpaired: each body kicks itself at its own ticks from the partner's latest written place
function unpaired(m1, m2, h1, h2, T, t0 = 0) {
  const S = start(m1, m2), p = S.at(0), v = S.vel(0), m = [m1, m2], hs = [h1, h2];
  const x = [p[0], p[1], p[2], p[3]], tl = [0, 0];
  const accOf = (i) => {
    const j = 1 - i, dx = x[2 * j] - x[2 * i], dy = x[2 * j + 1] - x[2 * i + 1], r = Math.hypot(dx, dy), f = m[j] / (r * r * r);
    return [f * dx, f * dy];
  };
  const vh = [0, 0, 0, 0];
  for (let i = 0; i < 2; i++) { const a = accOf(i); vh[2 * i] = v[2 * i] + a[0] * (hs[i] / 2); vh[2 * i + 1] = v[2 * i + 1] + a[1] * (hs[i] / 2); }
  const L0 = m1 * cross(p[0], p[1], v[0], v[1]) + m2 * cross(p[2], p[3], v[2], v[3]);
  let nt = [1, t0 > 0 ? 0 : 1];
  const next = (i) => (i === 0 ? nt[0] * h1 : t0 + nt[1] * h2);
  let maxP = 0, maxL = 0;
  for (;;) {
    const t = Math.min(next(0), next(1));
    if (t > T) break;
    const tick = [next(0) === t, next(1) === t];
    for (let i = 0; i < 2; i++) if (tick[i]) {
      const dt = (i === 1 && tl[1] === 0 && t0 > 0 && nt[1] === 0) ? t0 : hs[i];
      x[2 * i] = x[2 * i] + vh[2 * i] * dt; x[2 * i + 1] = x[2 * i + 1] + vh[2 * i + 1] * dt; tl[i] = t;
    }
    const aa = [tick[0] ? accOf(0) : null, tick[1] ? accOf(1) : null];
    for (let i = 0; i < 2; i++) if (tick[i]) { vh[2 * i] = vh[2 * i] + aa[i][0] * hs[i]; vh[2 * i + 1] = vh[2 * i + 1] + aa[i][1] * hs[i]; nt[i]++; }
    const Px = m1 * vh[0] + m2 * vh[2], Py = m1 * vh[1] + m2 * vh[3];
    let L = 0;
    for (let i = 0; i < 2; i++) { const xi = x[2 * i] + vh[2 * i] * (t - tl[i]), yi = x[2 * i + 1] + vh[2 * i + 1] * (t - tl[i]); L += m[i] * cross(xi, yi, vh[2 * i], vh[2 * i + 1]); }
    maxP = Math.max(maxP, Math.hypot(Px, Py)); maxL = Math.max(maxL, Math.abs(L - L0));
  }
  const mu = m1 * m2 / (m1 + m2);
  return { x, vh, dP: maxP / (2 * mu), dL: maxL / Math.abs(L0) };
}
// paired: at each tick of either clock one impulse, the pull now times the time since the last impulse, to both
function paired(m1, m2, h1, h2, T, t0 = 0) {
  const S = start(m1, m2), p = S.at(0), v = S.vel(0);
  const x = [p[0], p[1], p[2], p[3]], u = [v[0], v[1], v[2], v[3]];
  const L0 = m1 * cross(x[0], x[1], u[0], u[1]) + m2 * cross(x[2], x[3], u[2], u[3]);
  const P0x = m1 * u[0] + m2 * u[2], P0y = m1 * u[1] + m2 * u[3];
  const Eof = () => 0.5 * (m1 * (u[0] ** 2 + u[1] ** 2) + m2 * (u[2] ** 2 + u[3] ** 2)) - m1 * m2 / Math.hypot(x[0] - x[2], x[1] - x[3]);
  const E0 = Eof();
  let n1 = 1, n2 = t0 > 0 ? 0 : 1, tp = 0, maxP = 0, maxL = 0, events = 0;
  let unw = 0, prevAng = Math.atan2(x[1] - x[3], x[0] - x[2]), orbit = 0, prevE = E0;
  const Eorb = [], Ewin = [];       // energy at each orbit's crossing; every event's energy, by orbit
  let curE = [];
  for (;;) {
    const a1 = n1 * h1, a2 = t0 + n2 * h2, t = Math.min(a1, a2);
    if (t > T) break;
    if (a1 === t) n1++; if (a2 === t) n2++;
    const dt = t - tp; tp = t; events++;
    for (let q = 0; q < 4; q++) x[q] = x[q] + u[q] * dt;
    const F = forceOn1(m1, m2, x[0], x[1], x[2], x[3]);
    const Jx = F[0] * dt, Jy = F[1] * dt;
    u[0] += Jx / m1; u[1] += Jy / m1; u[2] -= Jx / m2; u[3] -= Jy / m2;
    const Px = m1 * u[0] + m2 * u[2], Py = m1 * u[1] + m2 * u[3];
    const L = m1 * cross(x[0], x[1], u[0], u[1]) + m2 * cross(x[2], x[3], u[2], u[3]);
    maxP = Math.max(maxP, Math.hypot(Px - P0x, Py - P0y)); maxL = Math.max(maxL, Math.abs(L - L0));
    const E = Eof(); curE.push(E);
    const ang = Math.atan2(x[1] - x[3], x[0] - x[2]);
    let d = ang - prevAng; if (d < -Math.PI) d += TAU; if (d > Math.PI) d -= TAU;
    if (unw + d >= TAU * (orbit + 1)) {
      const f = (TAU * (orbit + 1) - unw) / d;
      Eorb.push(prevE + f * (E - prevE)); Ewin.push(curE); curE = []; orbit++;
    }
    unw += d; prevAng = ang; prevE = E;
  }
  const mu = m1 * m2 / (m1 + m2);
  return { dP: maxP / (2 * mu), dL: maxL / Math.abs(L0), E0, Eorb, Ewin, events };
}
function fitLine(ys) {     // OLS of y on k = 1..n: slope, its standard error
  const n = ys.length, ks = ys.map((_, i) => i + 1);
  const km = ks.reduce((a, b) => a + b) / n, ym = ys.reduce((a, b) => a + b) / n;
  let sxx = 0, sxy = 0;
  for (let i = 0; i < n; i++) { sxx += (ks[i] - km) ** 2; sxy += (ks[i] - km) * (ys[i] - ym); }
  const b = sxy / sxx; let rss = 0;
  for (let i = 0; i < n; i++) rss += (ys[i] - ym - b * (ks[i] - km)) ** 2;
  return { slope: b, se: Math.sqrt(rss / (n - 2) / sxx) };
}
const spread = (arrs) => { let lo = Infinity, hi = -Infinity; for (const a of arrs) for (const e of a) { lo = Math.min(lo, e); hi = Math.max(hi, e); } return hi - lo; };

// ================= runs =================
const out = {}, verdict = {};
const log = (...a) => console.log(...a);
const VCS = [0.005, 0.01, 0.02, 0.04];

// L1: first orbit's gain against 4π(μ/M)(v_rel/c), both mass ratios
log('L1: first-orbit ΔL/L against 4π(μ/M)(v_rel/c)');
out.L1 = {};
let L1ok = true;
for (const [m1, m2, tag] of [[0.5, 0.5, '1:1'], [0.25, 0.75, '1:3']]) {
  const rows = [];
  for (const vc of VCS) {
    const r = lateRun({ m1, m2, vc, mode: 'late', orbits: 1 });
    const g = (r.Lb[1] - r.L0) / r.L0, pred = 4 * Math.PI * (r.mu / r.M) * vc;
    rows.push({ vc, gain: g, pred, ratio: g / pred, Pmax1: r.Pmax[0] / r.norm });
    log(`  ${tag} v/c=${vc}: gain ${g.toExponential(5)}  pred ${pred.toExponential(5)}  ratio ${(g / pred).toFixed(4)}`);
    if (vc <= 0.02 && !(g > 0 && Math.abs(g / pred - 1) <= 0.10)) L1ok = false;
  }
  for (let i = 1; i < rows.length; i++) {
    const q = rows[i].gain / rows[i - 1].gain; rows[i].perDoubling = q;
    log(`    per doubling ${VCS[i - 1]}→${VCS[i]}: ${q.toFixed(4)}`);
    if (Math.abs(q / 2 - 1) > 0.20) L1ok = false;
  }
  out.L1[tag] = rows;
}
// L1 secular, and L2 for equal masses, 100 orbits at 0.005
log('L1 secular, 1:1 at v_rel/c = 0.005, 100 orbits');
const sec = lateRun({ m1: 0.5, m2: 0.5, vc: 0.005, mode: 'late', orbits: 100 });
const dLs = sec.Lb.slice(1).map((L, i) => L - sec.Lb[i]);
const early = dLs.slice(0, 10).reduce((a, b) => a + b) / 10, late = dLs.slice(90).reduce((a, b) => a + b) / 10;
log(`  ΔL per orbit: orbits 1–10 ${early.toExponential(5)}, 91–100 ${late.toExponential(5)}, ratio ${(late / early).toFixed(4)}; L grew ×${(sec.Lb[100] / sec.L0).toFixed(3)}; steps ${sec.steps}`);
const secOk = early > 0 && Math.abs(late / early - 1) <= 0.30;
out.L1secular = { early, late, ratio: late / early, Lgrowth: sec.Lb[100] / sec.L0, steps: sec.steps };
verdict.L1 = L1ok && secOk ? 'not killed' : 'KILLED';

// L2
log('L2: momentum');
const eqPmax = Math.max(...sec.Pmax) / sec.norm;
log(`  1:1 CM frame, 100 orbits: largest |ΔP|/Σm|v| ${eqPmax.toExponential(3)}`);
const q13 = lateRun({ m1: 0.25, m2: 0.75, vc: 0.005, mode: 'late', orbits: 100 });
const q13e = Math.max(...q13.Pmax.slice(0, 10)) / q13.norm, q13l = Math.max(...q13.Pmax.slice(90)) / q13.norm;
log(`  1:3, 100 orbits: largest |ΔP|/Σm|v| orbits 1–10 ${q13e.toExponential(4)}, 91–100 ${q13l.toExponential(4)}`);
const amps = out.L1['1:3'].map(r => r.Pmax1);
const ampD = amps.slice(1).map((a, i) => a / amps[i]);
log(`  1:3 first-orbit amplitude by v/c: ${amps.map(a => a.toExponential(3)).join(', ')}; per doubling ${ampD.map(q => q.toFixed(3)).join(', ')}`);
const dr = lateRun({ m1: 0.5, m2: 0.5, vc: 0.005, mode: 'late', orbits: 3, u: 0.1 });
const drP = Math.max(...dr.Pmax) / dr.norm;
log(`  1:1 with a drift 0.1·v_rel along x, 3 orbits: largest |ΔP|/Σm|v| ${drP.toExponential(3)}`);
const L2ok = eqPmax <= 1e-12 && q13l > 1e-12 && q13l <= q13e && ampD.every(q => Math.abs(q / 2 - 1) <= 0.20) && drP > 1e-12;
out.L2 = { eqPmax, q13e, q13l, amps, ampD, drift: drP };
verdict.L2 = L2ok ? 'not killed' : 'KILLED';

// L3: carried aim
log('L3: carried aim, 1:1, first orbit');
out.L3 = [];
for (const vc of VCS) {
  const r = lateRun({ m1: 0.5, m2: 0.5, vc, mode: 'carried', orbits: 1 });
  const g = (r.Lb[1] - r.L0) / r.L0;
  out.L3.push({ vc, gain: g });
  log(`  v/c=${vc}: gain ${g.toExponential(5)}`);
}
const now = lateRun({ m1: 0.5, m2: 0.5, vc: 0.01, mode: 'now', orbits: 1 });
const nowG = (now.Lb[1] - now.L0) / now.L0;
const fine = lateRun({ m1: 0.5, m2: 0.5, vc: 0.005, mode: 'carried', orbits: 1, stepsPerP: 4000 });
const fineG = (fine.Lb[1] - fine.L0) / fine.L0;
log(`  controls: instantaneous pull gain ${nowG.toExponential(3)}; carried at 0.005 with h halved ${fineG.toExponential(5)}`);
const l1at01 = out.L1['1:1'][1].gain, l3at01 = out.L3[1].gain;
const l3D = out.L3.slice(1).map((r, i) => r.gain / out.L3[i].gain);
log(`  L3/L1 at 0.01: ${(l3at01 / l1at01).toExponential(3)}; per doubling ${l3D.map(q => q.toFixed(3)).join(', ')}`);
out.L3controls = { now: nowG, fine: fineG, ratioAt01: l3at01 / l1at01, perDoubling: l3D };
verdict.L3 = Math.abs(l3at01 / l1at01) <= 0.01 && l3D.every(q => Math.abs(q / 8 - 1) <= 0.25) ? 'not killed' : 'KILLED';

// A1
log('A1: equal clocks against the shared leapfrog');
const hA = TAU / 2000, TA = 10 * TAU;
const sh = sharedLeapfrog(0.5, 0.5, hA, TA), up = unpaired(0.5, 0.5, hA, hA, TA);
const same = sh.x.every((v, i) => Object.is(v, up.x[i])) && sh.vh.every((v, i) => Object.is(v, up.vh[i]));
log(`  bitwise the same: ${same}; momentum ${up.dP.toExponential(3)}, angular momentum ${up.dL.toExponential(3)}`);
verdict.A1 = same && up.dP <= 1e-12 && up.dL <= 1e-12 ? 'not killed' : 'KILLED';
out.A1 = { same, dP: up.dP, dL: up.dL };

// A2
log('A2: unpaired clocks, errors over 10 orbits, h₁ and h₁/2');
out.A2 = {};
let A2ok = true;
for (const [k, tag] of [[2, '2'], [Math.SQRT2, '√2']]) {
  const a = unpaired(0.5, 0.5, hA, k * hA, TA), b = unpaired(0.5, 0.5, hA / 2, k * hA / 2, TA);
  const rP = a.dP / b.dP, rL = a.dL / b.dL;
  log(`  h₂ = ${tag}h₁: momentum ${a.dP.toExponential(3)} → ${b.dP.toExponential(3)} (×${rP.toFixed(3)}), angular momentum ${a.dL.toExponential(3)} → ${b.dL.toExponential(3)} (×${rL.toFixed(3)})`);
  if (!(a.dP > 1e-10 && a.dL > 1e-10 && Math.abs(rP / 2 - 1) <= 0.2 && Math.abs(rL / 2 - 1) <= 0.2)) A2ok = false;
  out.A2[tag] = { dP: [a.dP, b.dP], dL: [a.dL, b.dL], rP, rL };
}
verdict.A2 = A2ok ? 'not killed' : 'KILLED';

// A3, A4
log('A3/A4: paired impulses on the merged clocks, clock 2 from 0.3h₁, 100 orbits');
out.A34 = {};
const T100 = 100 * TAU * 1.02;
let A3ok = true;
for (const [k, tag] of [[2, '2'], [Math.SQRT2, '√2']]) {
  const r = paired(0.5, 0.5, hA, k * hA, T100, 0.3 * hA);
  const Eorb = r.Eorb.slice(0, 100), fit = fitLine(Eorb);
  const sE = spread(r.Ewin.slice(0, 10)), sL = spread(r.Ewin.slice(90, 100));
  log(`  h₂ = ${tag}h₁: events ${r.events}, momentum ${r.dP.toExponential(3)}, angular momentum ${r.dL.toExponential(3)}`);
  log(`    energy band orbits 1–10 ${sE.toExponential(4)}, 91–100 ${sL.toExponential(4)} (ratio ${(sL / sE).toFixed(4)}); once-an-orbit slope ${fit.slope.toExponential(4)} ± ${fit.se.toExponential(3)} (${(fit.slope / fit.se).toFixed(2)} se); E at orbit 1 − E₀ ${(Eorb[0] - r.E0).toExponential(3)}, at 100 ${(Eorb[99] - r.E0).toExponential(3)}`);
  if (!(r.dP <= 1e-12 && r.dL <= 1e-12)) A3ok = false;
  out.A34[tag] = { events: r.events, dP: r.dP, dL: r.dL, bandEarly: sE, bandLate: sL, slope: fit.slope, se: fit.se, Eorb: Eorb.map(e => e - r.E0) };
}
verdict.A3 = A3ok ? 'not killed' : 'KILLED';
const a42 = out.A34['2'], a4r = out.A34['√2'];
const band2 = Math.abs(a42.bandLate / a42.bandEarly - 1) <= 0.5 && Math.abs(a42.slope / a42.se) <= 3;
const driftR = Math.abs(a4r.slope / a4r.se) > 3;
verdict.A4 = band2 && driftR ? 'not killed' : 'KILLED';
out.A4parts = { band2, driftR2: driftR };

log('\nverdicts', verdict);
out.verdict = verdict;
writeFileSync(new URL('./rwc3-out.json', import.meta.url), JSON.stringify(out, null, 1));
