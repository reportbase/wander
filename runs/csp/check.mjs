// CSP (plans/csp-plan.md): what a cushion gives back, by speed. node runs/csp/check.mjs, from wander's root
import { readFileSync } from 'node:fs'; import vm from 'node:vm';
const load = src => { const c = vm.createContext({ Math, Float32Array, console }); vm.runInContext(src + '\n;this.E = { ballOf, han, railGives, simulate, scaleTest, refShots, CHALLENGES, R, G };', c); return c.E; };
const src = readFileSync('pool-engine.js', 'utf8'), N = load(src), O = load(src.replace(/fadeRail: [\d.e-]+/, 'fadeRail: 0'));
if (src === src.replace(/fadeRail: [\d.e-]+/, 'fadeRail: 0')) throw new Error('no fadeRail');
const U = Math.sqrt(N.G * N.R) / Math.sqrt(9.81 * 0.028575);   // m/s → the page's speed
const square = (E, x) => { const b = E.ballOf(0, 0, 0), v = x * U; b.vx = v; b.wz = -v / E.R; E.han(b, [1, 0]);
    return { back: -b.vx / v, rolls: -(b.vx - 2 / 7 * (b.vx + E.R * b.wz)) / v }; };   // just off the rail; once it rolls again, the cloth's drag left out
const fit = x => (-0.0877 * x * x + 1.131 * x - 0.0953) / x;
console.log('1. a ball rolling square into the rail: m/s, share of its speed kept before, now, measured (snooker, their fit), and once it rolls again');
for (const x of [0.5, 1, 1.38, 1.5, 2, 2.5, 3, 3.5, 5, 8]) console.log(' ', x, square(O, x).back.toFixed(3), square(N, x).back.toFixed(3), x <= 3.5 ? fit(x).toFixed(3) : '-', square(N, x).rolls.toFixed(3));
console.log('2. the shape alone, each over its own value at 1 m/s: now, measured');
let worst = 0; for (const x of [1, 1.5, 2, 2.5, 3, 3.5]) { const a = square(N, x).back / square(N, 1).back, b = fit(x) / fit(1); worst = Math.max(worst, Math.abs(a - b)); console.log(' ', x, a.toFixed(3), b.toFixed(3)); } console.log('  farthest apart', worst.toFixed(3));
const st = N.scaleTest(4, N.refShots()); console.log(`3. four times as large: ${st.filter(s => s.same).length} of ${st.length} reference shots the same, bit for bit`);
const sol = N.refShots().filter((s, i) => { const c = N.CHALLENGES[i]; return !c.goal(N.simulate(s.B, s.st.u, s.st.speed, s.st.w, s.st.vy), c); }); console.log(`4. reference shots that do what they are for: ${sol.length} of ${st.length}`);
