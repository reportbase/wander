// RWC run 3, post hoc 2 (after a Gemini note on L2, 4 Dec): the first-order net force on the pair,
// F_net = (Gm₁m₂/(r²c))·[3(r̂·(v₁+v₂))r̂ − (v₁+v₂)], against the run's numbers; and whether the carried aim (L3) also
// removes L2's momentum loss. Uses rwc3.mjs's own lateRun, unchanged.
import { readFileSync } from 'node:fs';
const src = readFileSync(new URL('./rwc3.mjs', import.meta.url), 'utf8');
const body = src.slice(src.indexOf('const TAU'), src.indexOf('// ---------- A:'));
const { lateRun } = new Function(body + '; return { lateRun };')();
// 1:3 on the circle: v₁+v₂ ⊥ r̂, so |F_net| = Gm₁m₂|v₁+v₂|/(r²c), turning at ω = 1: |ΔP| reaches 2|F_net|/ω.
{ const m1 = 0.25, m2 = 0.75, vc = 0.005, c = 1 / vc, F = m1 * m2 * Math.abs(m2 - m1) / c;
  const r = lateRun({ m1, m2, vc, mode: 'late', orbits: 1 });
  console.log(`1:3 largest |ΔP|/Σm|v|: formula ${(2 * F / r.norm).toExponential(4)}, run ${(r.Pmax[0] / r.norm).toExponential(4)}`); }
// drift V in the orbit's plane: the orbit average of the bracket is (3/2)(2V) − 2V = V, a steady push along V.
{ const V = 0.1, vc = 0.005, c = 1 / vc, F = 0.25 * V / c;
  const r = lateRun({ m1: 0.5, m2: 0.5, vc, mode: 'late', orbits: 3, u: V });
  const T = r.steps * (2 * Math.PI / 2000);
  console.log(`drift: steady push alone over ${T.toFixed(3)} time units ${(F * T / r.norm).toExponential(4)}, run's largest ${Math.max(...r.Pmax) / r.norm > 0 ? (Math.max(...r.Pmax) / r.norm).toExponential(4) : 0}`); }
// the carried aim on L2's two broken cases
for (const [m1, m2, u, tag] of [[0.25, 0.75, 0, '1:3'], [0.5, 0.5, 0.1, 'drift']]) {
  const out = [];
  for (const vc of [0.005, 0.01, 0.02]) {
    const late = lateRun({ m1, m2, vc, mode: 'late', orbits: 3, u }), car = lateRun({ m1, m2, vc, mode: 'carried', orbits: 3, u });
    out.push([vc, Math.max(...late.Pmax) / late.norm, Math.max(...car.Pmax) / car.norm]);
  }
  console.log(`${tag}: v/c, late, carried: ` + out.map(o => `${o[0]}: ${o[1].toExponential(3)}, ${o[2].toExponential(3)}`).join(' | '));
}
