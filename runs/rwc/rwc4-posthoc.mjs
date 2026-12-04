// RWC run 4, post hoc (written after the run): is the breakup at h = T₈/500 and /1000 the pair clocks', or first order's?
// Control: one shared tick h, drift all, then every pair kicked by h (symplectic Euler, first order, the same rule with the
// three clocks made one). Also the pair clocks with every clock at h but still offset (never together).
const T8 = 6.32591398;
const X0 = [0.97000436, -0.24308753, -0.97000436, 0.24308753, 0, 0];
const V0 = [0.466203685, 0.43236573, 0.466203685, 0.43236573, -0.93240737, -0.86473146];
const PAIRS = [[0, 1], [1, 2], [2, 0]];
const energy = (x, u) => { let K = 0, U = 0; for (let i = 0; i < 3; i++) K += 0.5 * (u[2 * i] ** 2 + u[2 * i + 1] ** 2);
  for (const [i, j] of PAIRS) U -= 1 / Math.hypot(x[2 * i] - x[2 * j], x[2 * i + 1] - x[2 * j + 1]); return K + U; };
function run(steps, offs, periods = 100) {
  const n = [1, 1, 1], last = [0, 0, 0], x = X0.slice(), u = V0.slice(), E0 = energy(x, u), T = periods * T8;
  let tp = 0, band = 0, maxR = 0;
  for (;;) {
    const ts = [0, 1, 2].map((p) => offs[p] + n[p] * steps[p]); const t = Math.min(...ts); if (t > T) break;
    const dt = t - tp; tp = t; for (let q = 0; q < 6; q++) x[q] += u[q] * dt;
    for (let p = 0; p < 3; p++) if (ts[p] === t) {
      const [i, j] = PAIRS[p], dx = x[2 * j] - x[2 * i], dy = x[2 * j + 1] - x[2 * i + 1], f = (t - last[p]) / Math.hypot(dx, dy) ** 3;
      u[2 * i] += f * dx; u[2 * i + 1] += f * dy; u[2 * j] -= f * dx; u[2 * j + 1] -= f * dy; last[p] = t; n[p]++;
    }
    band = Math.max(band, Math.abs((energy(x, u) - E0) / E0));
    for (let b = 0; b < 3; b++) maxR = Math.max(maxR, Math.hypot(x[2 * b], x[2 * b + 1]));
  }
  return { band: +band.toExponential(3), maxR: +maxR.toFixed(3) };
}
for (const div of [500, 1000, 2000, 4000]) {
  const h = T8 / div;
  console.log(div, 'shared Euler', JSON.stringify(run([h, h, h], [0, 0, 0])),
    'clocks equal, offset', JSON.stringify(run([h, h, h], [0, h / 3, 2 * h / 3])),
    'run 4 clocks', JSON.stringify(run([h, Math.SQRT2 * h, Math.sqrt(3) * h], [0, h / Math.PI, h / Math.E])),
    'run 4 clocks, mean step matched', JSON.stringify(run([h, Math.SQRT2 * h, Math.sqrt(3) * h].map((s) => s / 1.3825), [0, h / Math.PI / 1.3825, h / Math.E / 1.3825])));
}
