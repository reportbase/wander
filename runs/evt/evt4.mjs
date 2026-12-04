// EVT run 4 (plans/evt-plan.md, "Run 4 predictions"): massé's and the break's reference shots, both integrators.
// node runs/evt/evt4.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import vm from 'node:vm';
const ctx = vm.createContext({ Math, Float32Array, console });
vm.runInContext(readFileSync('pool-engine.js', 'utf8') + '\n;this.E = { simulate, useEvents, CHALLENGES, strikeOf, D, MU_TIP };', ctx);
const E = ctx.E, D = E.D, byId = id => E.CHALLENGES.find(c => c.id === id);
const ok = (C, o, ev) => { E.useEvents(ev); const st = E.strikeOf(o.a * D, ...(o.tip || [0, 0]), o.p, E.MU_TIP, (o.el || 0) * D); const s = E.simulate(C.B(), st.dir, st.speed, st.w, st.vy); E.useEvents(false); return !C.goal(s, C); };
function search(id, a0, a1, da, p0, p1, dp) {
    const C = byId(id), base = C.sol, A = []; for (let k = 0; k * da <= a1 - a0 + 1e-9; k++) A.push(+(a0 + k * da).toFixed(2));
    let best = null, nT = 0, nE = 0; const perPower = [];
    for (let p = p0; p <= p1 + 1e-9; p += dp) { let r = 0, w = 0;
        A.forEach((a, i) => { const o = { ...base, a, p }, t = ok(C, o, false), e = ok(C, o, true); nT += t; nE += e;
            r = t && e ? r + 1 : 0; w = Math.max(w, r); if (r && (!best || r > best.n)) best = { p, n: r, i }; });
        perPower.push([p, +(w * da).toFixed(2)]); }
    const res = { id, nT, nE, perPower };
    if (best) res.best = { p: best.p, from: A[best.i - best.n + 1], to: A[best.i], width: +(best.n * da).toFixed(2), mid: A[best.i - Math.floor((best.n - 1) / 2)] };
    console.log(id, 'solves tick', nT, 'events', nE, '| widest joint', JSON.stringify(res.best), '\n  by power', perPower.map(x => x.join(':')).join(' '));
    return res;
}
const out = { masse: search('masse', 22, 30, 0.05, 22, 30, 0.5), brk: search('break', 3, 12, 0.05, 40, 60, 1) };
const newSol = { masse: out.masse.best && { ...byId('masse').sol, a: out.masse.best.mid, p: out.masse.best.p }, break: out.brk.best && { ...byId('break').sol, a: out.brk.best.mid, p: out.brk.best.p } };
out.A1 = [false, true].map(ev => E.CHALLENGES.map(c => [c.id, ok(c, newSol[c.id] || c.sol, ev)]));
out.A1.forEach((r, k) => console.log(k ? 'events' : 'tick', 'solve', r.filter(x => x[1]).length, 'of 15', r.filter(x => !x[1]).map(x => x[0]).join(' ')));
out.verdict = { M1: !!out.masse.best && out.masse.best.width >= 0.2, B1: !!out.brk.best && out.brk.best.width >= 0.2, A1: out.A1.every(r => r.every(x => x[1])) };
console.log(JSON.stringify(out.verdict));
writeFileSync('runs/evt/evt4-out.json', JSON.stringify(out, null, 1));
