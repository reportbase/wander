// EVT run 2, post hoc: the tick's own solved set on the grid (from evt2's search, recomputed): how scattered is it?
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
const ctx = vm.createContext({ Math, Float32Array, console });
vm.runInContext(readFileSync('pool-engine.js', 'utf8') + '\n;this.E = { simulate, useEvents, CHALLENGES, strikeOf, D, MU_TIP };', ctx);
const E = ctx.E, D = E.D, C = E.CHALLENGES.find(c => c.id === 'throw');
const ok = (a, p) => { const st = E.strikeOf(a * D, 0, 0, p, E.MU_TIP, 0); return !C.goal(E.simulate(C.B(), st.dir, st.speed, st.w, st.vy), C); };
for (let p = 9; p <= 15; p += 0.25) { const runs = []; let r = 0, start = 0, n = 0;
    for (let k = 0; k <= 800; k++) { const a = -72 + k * 0.01, s = ok(a, p); n += s; if (s) { if (!r) start = a; r++; } else if (r) { runs.push([+start.toFixed(2), r]); r = 0; } }
    if (r) runs.push([+start.toFixed(2), r]);
    if (n) console.log(p, 'solved', n, 'runs', runs.length, 'longest', Math.max(...runs.map(x => x[1])) * 0.01 + '°', JSON.stringify(runs.slice(0, 8))); }
