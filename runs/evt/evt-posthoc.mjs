// EVT post hoc (written after run 1): why the throw challenge does not solve under events. node runs/evt/evt-posthoc.mjs
import { readFileSync } from 'node:fs'; import vm from 'node:vm';
const ctx = vm.createContext({ Math, Float32Array, console });
vm.runInContext(readFileSync('pool-engine.js', 'utf8') + '\n;this.E = { simulate, useEvents, CHALLENGES, strikeOf, D, MU_TIP, R: () => R, POCKETS };', ctx);
const E = ctx.E, c = E.CHALLENGES.find(c => c.id === 'throw'), o = c.sol, B = c.B();
const gap = Math.hypot(B[1].x - B[2].x, B[1].z - B[2].z) - B[1].r - B[2].r;
console.log('balls', B.map(b => [b.n, +b.x.toFixed(4), +b.z.toFixed(4)]).join(' | '), 'gap 1–2 in R', (gap / E.R()).toExponential(3));
for (const ev of [false, true]) {
    E.useEvents(ev); const st = E.strikeOf(o.a * E.D, 0, 0, o.p, E.MU_TIP, 0), s = E.simulate(c.B(), st.dir, st.speed, st.w, st.vy);
    const two = s.contacts.filter(k => (k.a === 1 && k.b === 2) || (k.a === 2 && k.b === 1));
    const f2 = s.final.find(b => b.n === 2);
    console.log(ev ? 'events' : 'tick  ', 'contacts', s.contacts.map(k => `${k.a}-${k.b}@${k.t.toFixed(4)}`).join(' '),
        '| 2 leaves', two.map(k => { const v = k.a === 2 ? k.va : k.vb; return (Math.atan2(v[1], v[0]) / E.D).toFixed(3) + '°'; }).join(','),
        '| 2 sunk', f2.sunk, 'goal', c.goal(s, c) || 'solved');
}
