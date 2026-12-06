// TCK run 3 (plans/tck-plan.md, "Run 3"): aimed takes against binary pulsars.
// RWC run 3's late-take engine (runs/rwc/rwc3.mjs, lateRun, copied with three changes: an eccentric start from the exact
// Kepler orbit, an 'accel' aim adding ½a·τ², and the energy read at each orbit boundary). G = 1, M = 1, a = 1, P = 2π.
// Run: node runs/tck/tck4.mjs   (prints the report; writes runs/tck/tck4-out.json)
import { writeFileSync } from 'node:fs';
const TAU = 2 * Math.PI;
const cross = (ax, ay, bx, by) => ax * by - ay * bx;

// the exact Kepler orbit (relative a = 1, GM = 1, n = 1, periapsis at t = 0); body 1 at (m2/M)·rel, body 2 at −(m1/M)·rel
function startE(m1, m2, e) {
  const M = m1 + m2, b = Math.sqrt(1 - e * e);
  const EA = (t) => { let E = t; for (let i = 0; i < 60; i++) E -= (E - e * Math.sin(E) - t) / (1 - e * Math.cos(E)); return E; };
  const rel = (t) => { const E = EA(t); return [Math.cos(E) - e, b * Math.sin(E), E]; };
  const at = (t) => { const [x, y] = rel(t); return [(m2 / M) * x, (m2 / M) * y, -(m1 / M) * x, -(m1 / M) * y]; };
  const vel = (t) => {
    const E = EA(t), d = 1 / (1 - e * Math.cos(E)), vx = -Math.sin(E) * d, vy = b * Math.cos(E) * d;
    return [(m2 / M) * vx, (m2 / M) * vy, -(m1 / M) * vx, -(m1 / M) * vy];
  };
  return { at, vel };
}

// ---------- L: shared leapfrog, each body taking the partner's pull from the retarded place (or carried, or now)
function lateRun({ m1, m2, vc, mode, orbits, stepsPerP = 2000, e = 0, maxSteps = 4e7 }) {
  const M = m1 + m2, mu = m1 * m2 / M, m = [m1, m2];
  const c = mode === 'now' ? Infinity : 1 / vc;          // v_rel = 1 at the start
  const h = TAU / stepsPerP;
  const S = startE(m1, m2, e);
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
    const e0 = 2 - s, e1 = 3 * s - 5, e2 = 4 - 3 * s, e3 = s - 1;          // second derivatives of the weights
    const xs = X[j], ys = Y[j];
    return [
      w0 * xs[i] + w1 * xs[i + 1] + w2 * xs[i + 2] + w3 * xs[i + 3],
      w0 * ys[i] + w1 * ys[i + 1] + w2 * ys[i + 2] + w3 * ys[i + 3],
      (d0 * xs[i] + d1 * xs[i + 1] + d2 * xs[i + 2] + d3 * xs[i + 3]) / h,
      (d0 * ys[i] + d1 * ys[i + 1] + d2 * ys[i + 2] + d3 * ys[i + 3]) / h,
      (e0 * xs[i] + e1 * xs[i + 1] + e2 * xs[i + 2] + e3 * xs[i + 3]) / (h * h),
      (e0 * ys[i] + e1 * ys[i + 1] + e2 * ys[i + 2] + e3 * ys[i + 3]) / (h * h),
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
    const tau = t - tr;
    if (mode === 'carried') return [p[0] + p[2] * tau, p[1] + p[3] * tau];
    if (mode === 'accel') return [p[0] + p[2] * tau + 0.5 * p[4] * tau * tau, p[1] + p[3] * tau + 0.5 * p[5] * tau * tau];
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
  const Lb = [L0], Eb = [m0.E];    // L and E at each orbit boundary
  const Pmax = [];                 // largest |P − P0| in each orbit
  let curPmax = 0, unw = 0, prevAng = m0.ang, prevL = L0, prevE = m0.E, orbit = 0;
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
      Lb.push(prevL + f * (me.L - prevL)); Eb.push(prevE + f * (me.E - prevE));
      Pmax.push(curPmax); curPmax = 0; orbit++;
    }
    unw = newU; prevAng = me.ang; prevL = me.L; prevE = me.E;
  }
  return { L0, Lb, Eb, Pmax, steps: n, mu, M };
}


// ---------- reading a run: per-orbit gains in L and in the Kepler period of the energy
const periodOf = (E, mu) => TAU * Math.pow(mu / (-2 * E), 1.5);     // M = 1: a = m1m2/(−2E), P = 2π a^(3/2)
function gains(r) {
  const out = [];
  for (let k = 1; k < r.Lb.length; k++) {
    const dL = (r.Lb[k] - r.Lb[k - 1]) / r.Lb[k - 1];
    const P0 = periodOf(r.Eb[k - 1], r.mu), P1 = periodOf(r.Eb[k], r.mu);
    out.push({ dL, dP: (P1 - P0) / P0 });
  }
  return out;
}
const rows = []; const log = (s) => { console.log(s); rows.push(s); };
const OUT = {};
const ratio = (a, b) => (a / b).toFixed(4);

// U1: the mass scaling at v/c = 0.01, circle
log('U1: carried aim, circle, v/c = 0.01: first-orbit ΔL/L against (π/3)(v/c)³·(4μ/M)');
OUT.U1 = [];
for (const [m1, m2] of [[0.5, 0.5], [0.25, 0.75], [1 / 11, 10 / 11]]) {
  const r = lateRun({ m1, m2, vc: 0.01, mode: 'carried', orbits: 1 });
  const g = gains(r)[0], pred = (Math.PI / 3) * 1e-6 * 4 * r.mu;
  log(`  ${m1.toFixed(4)} : ${m2.toFixed(4)}  ΔL/L ${g.dL.toExponential(4)}  predicted ${pred.toExponential(4)}  ratio ${ratio(g.dL, pred)}`);
  OUT.U1.push({ m1, m2, dL: g.dL, pred });
}

// U2: the period pumped, secular
log('U2: carried aim, circle, v/c = 0.01, ten orbits: ΔP/P against 3·ΔL/L; orbits 9–10 against orbit 1');
OUT.U2 = [];
for (const [m1, m2] of [[0.5, 0.5], [0.25, 0.75]]) {
  const r = lateRun({ m1, m2, vc: 0.01, mode: 'carried', orbits: 10 });
  const g = gains(r);
  const late = (g[8].dP + g[9].dP) / 2;
  log(`  ${m1} : ${m2}  orbit 1 ΔP/P ${g[0].dP.toExponential(4)}, 3ΔL/L ${(3 * g[0].dL).toExponential(4)} (ratio ${ratio(g[0].dP, 3 * g[0].dL)}); orbits 9–10 ${late.toExponential(4)} (ratio to orbit 1 ${ratio(late, g[0].dP)})`);
  OUT.U2.push({ m1, m2, g });
}

// U3, U4: the pulsars' own masses and eccentricities, carried and accel aims, gain per orbit over orbits 1–3
const PSR = {
  double: { name: 'double pulsar J0737−3039A/B', mA: 1.338185, mB: 1.248868, e: 0.0877775 },
  ht: { name: 'Hulse–Taylor B1913+16', mA: 1.438, mB: 1.390, e: 0.6171334 },
};
OUT.psr = {};
for (const key of Object.keys(PSR)) {
  const p = PSR[key], M = p.mA + p.mB, m1 = p.mA / M, m2 = p.mB / M;
  log(`${key === 'double' ? 'U3' : 'U4'}: ${p.name}, e = ${p.e}, masses ${m1.toFixed(4)} : ${m2.toFixed(4)}; ΔP/P per orbit (orbits 1–3 mean, orbit 1)`);
  OUT.psr[key] = { p, runs: [] };
  for (const mode of ['now', 'carried', 'accel']) {
    const list = mode === 'now' ? [0.02] : mode === 'carried' ? [0.01, 0.02, 0.04] : [0.02, 0.04, 0.08];
    for (const vc of list) {
      const r = lateRun({ m1, m2, vc, mode, orbits: 3, stepsPerP: key === 'ht' ? 8000 : 4000 });
      const g = gains(r), mean = (g[0].dP + g[1].dP + g[2].dP) / 3;
      log(`  ${mode.padEnd(7)} v/c ${vc}: ${mean.toExponential(4)}  (orbit 1 ${g[0].dP.toExponential(4)}; ΔL/L mean ${((g[0].dL + g[1].dL + g[2].dL) / 3).toExponential(4)})`);
      OUT.psr[key].runs.push({ mode, vc, mean, g });
    }
  }
}

// U5: the accel aim's order, circle, 1:1
log('U5: accel aim, circle, 1:1: first-orbit ΔL/L per doubling of v/c');
OUT.U5 = [];
let prev = null;
for (const vc of [0.01, 0.02, 0.04, 0.08]) {
  const r = lateRun({ m1: 0.5, m2: 0.5, vc, mode: 'accel', orbits: 1 });
  const g = gains(r)[0];
  log(`  v/c ${vc}: ΔL/L ${g.dL.toExponential(4)}, ΔP/P ${g.dP.toExponential(4)}${prev ? `  per doubling ${ratio(g.dL, prev)}` : ''}`);
  OUT.U5.push({ vc, dL: g.dL, dP: g.dP }); prev = g.dL;
}
const fine = lateRun({ m1: 0.5, m2: 0.5, vc: 0.04, mode: 'accel', orbits: 1, stepsPerP: 4000 });
log(`  control: accel at 0.04 with h halved ΔL/L ${gains(fine)[0].dL.toExponential(4)}`);
writeFileSync(new URL('./tck4-out.json', import.meta.url), JSON.stringify(OUT));
