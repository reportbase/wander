// EVT run 2, post hoc: the throw's set-up rebuilt at other angles off the pocket (the page uses 13°), searched under events
// and under the tick: aim −80° to −56° by 0.05°, power 8 to 16 by 0.5. With the grip off, does each still miss?
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
const ctx = vm.createContext({ Math, Float32Array, console });
vm.runInContext(readFileSync('pool-engine.js', 'utf8') + '\n;this.E = { simulate, useEvents, CHALLENGES, strikeOf, ballOf, D, MU_TIP, LX, LZ, R, grip: v => { muB = v; } };', ctx);
const E = ctx.E, D = E.D, C = E.CHALLENGES.find(c => c.id === 'throw');
const setup = off => { const P = [E.LX / 2, -E.LZ / 2], u = [Math.SQRT1_2, -Math.SQRT1_2], turn = (v, a) => [v[0] * Math.cos(a) - v[1] * Math.sin(a), v[0] * Math.sin(a) + v[1] * Math.cos(a)];
    const n = turn(u, off * D), T2 = [P[0] - 5 * u[0], P[1] - 5 * u[1]], T1 = [T2[0] - (2 * E.R + 0.002) * n[0], T2[1] - (2 * E.R + 0.002) * n[1]], w = turn(n, -35 * D);
    const W = [T1[0] - 4 * w[0], T1[1] - 4 * w[1]]; return () => [E.ballOf(0, ...W), E.ballOf(1, ...T1), E.ballOf(2, ...T2)]; };
const ok = (B, a, p, ev) => { E.useEvents(ev); const st = E.strikeOf(a * D, 0, 0, p, E.MU_TIP, 0); const s = E.simulate(B(), st.dir, st.speed, st.w, st.vy); E.useEvents(false); return !C.goal(s, C); };
for (const off of [8, 9, 10, 11, 12, 13]) {
    const B = setup(off), res = {};
    for (const ev of [false, true]) { let n = 0, nOff = 0, best = 0, bestAt = null;
        for (let p = 8; p <= 16; p += 0.5) { let r = 0;
            for (let k = 0; k <= 480; k++) { const a = -80 + k * 0.05; if (ok(B, a, p, ev)) { n++; r++; if (r > best) { best = r; bestAt = [+(a - (r - 1) * 0.025).toFixed(3), p]; }
                    E.grip(0); nOff += ok(B, a, p, ev); E.grip(null); } else r = 0; } }
        res[ev ? 'events' : 'tick'] = { solved: n, potsWithGripOff: nOff, widestDeg: +(best * 0.05).toFixed(2), middle: bestAt }; }
    console.log(off + '°', JSON.stringify(res));
}
