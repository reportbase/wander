// EVT run 2, post hoc (written after the run): where the 2 goes under each integrator on the throw's set-up.
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
const ctx = vm.createContext({ Math, Float32Array, console });
vm.runInContext(readFileSync('pool-engine.js', 'utf8') + '\n;this.E = { simulate, useEvents, CHALLENGES, strikeOf, D, MU_TIP, LX, LZ, R: () => R };', ctx);
const E = ctx.E, D = E.D, C = E.CHALLENGES.find(c => c.id === 'throw'), P = [E.LX / 2, -E.LZ / 2];
const go = (a, p, ev) => { E.useEvents(ev); const st = E.strikeOf(a * D, 0, 0, p, E.MU_TIP, 0); const s = E.simulate(C.B(), st.dir, st.speed, st.w, st.vy); E.useEvents(false); return s; };
for (const p of [10, 12, 14]) for (let a = -70; a <= -66; a += 0.5) {
    const row = [false, true].map(ev => { const s = go(a, p, ev); const c12 = s.contacts.find(c => (c.a === 1 && c.b === 2) || (c.a === 2 && c.b === 1));
        const f = s.final.find(b => b.n === 2); const why = C.goal(s, C);
        return `${ev ? 'ev' : 'tk'} ${why ? 'miss' : 'POT '} 2 at ${f.sunk ? 'sunk' : f.x.toFixed(3) + ',' + f.z.toFixed(3)} c12 t=${c12 ? c12.t.toFixed(4) : '-'} w=${c12 ? c12.w.toFixed(3) : '-'}`; });
    console.log(p, a.toFixed(1), row.join(' | '));
}
