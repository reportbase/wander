// EVT run 2 (plans/evt-plan.md, "Run 2 predictions"): the throw challenge's reference shot found again, on both integrators.
// node runs/evt/evt2.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import vm from 'node:vm';
const ctx = vm.createContext({ Math, Float32Array, console });
vm.runInContext(readFileSync('pool-engine.js', 'utf8') + '\n;this.E = { simulate, useEvents, CHALLENGES, strikeOf, D, MU_TIP, grip: v => { muB = v; } };', ctx);
const E = ctx.E, D = E.D, C = E.CHALLENGES.find(c => c.id === 'throw');
const solves = (a, p, ev) => { E.useEvents(ev); const st = E.strikeOf(a * D, 0, 0, p, E.MU_TIP, 0); const s = E.simulate(C.B(), st.dir, st.speed, st.w, st.vy); E.useEvents(false); return !C.goal(s, C); };
const A = [], P = [];
for (let k = 0; k <= 800; k++) A.push(+(-72 + k * 0.01).toFixed(2));
for (let k = 0; k <= 24; k++) P.push(9 + k * 0.25);
const grid = { tick: [], ev: [] };
let nT = 0, nE = 0, nJ = 0, best = null;
for (const p of P) {
    const rt = A.map(a => solves(a, p, false)), re = A.map(a => solves(a, p, true));
    grid.tick.push(rt); grid.ev.push(re);
    let run = 0;
    A.forEach((a, i) => { nT += rt[i]; nE += re[i]; const j = rt[i] && re[i]; nJ += j;
        run = j ? run + 1 : 0;
        if (j && (!best || run > best.n)) best = { p, n: run, i1: i }; });
}
console.log('solves: tick', nT, 'events', nE, 'both', nJ, 'of', A.length * P.length);
const out = { nT, nE, nJ };
if (best) {
    const from = A[best.i1 - best.n + 1], to = A[best.i1], width = +(to - from + 0.01).toFixed(2);
    const mid = +(A[best.i1 - Math.floor((best.n - 1) / 2)]).toFixed(2);
    out.best = { p: best.p, from, to, width, mid };
    console.log('widest joint run: power', best.p, 'aims', from, 'to', to, 'width', width, '° (grid 0.01), middle', mid);
    // R3: the new shot on both, and with the grip off
    const onT = solves(mid, best.p, false), onE = solves(mid, best.p, true);
    E.grip(0); const offT = solves(mid, best.p, false), offE = solves(mid, best.p, true); E.grip(null);
    out.R3 = { onT, onE, offT, offE };
    console.log('R3: solves tick', onT, 'events', onE, '| grip off solves tick', offT, 'events', offE);
    // each power's widest joint run, for the record
    out.perPower = P.map((p, k) => { let w = 0, r = 0; A.forEach((_, i) => { r = grid.tick[k][i] && grid.ev[k][i] ? r + 1 : 0; w = Math.max(w, r); }); return [p, +(w * 0.01).toFixed(2)]; });
    console.log('widest joint run by power:', out.perPower.map(([p, w]) => p + ':' + w).join(' '));
}
// R4: the tick solves all 15 as set (the throw's shot replaced by the new one where found)
out.R4 = E.CHALLENGES.map(c => { const o = c.id === 'throw' && out.best ? { a: out.best.mid, p: out.best.p } : c.sol;
    const st = E.strikeOf(o.a * D, ...(o.tip || [0, 0]), o.p, E.MU_TIP, (o.el || 0) * D); return [c.id, !c.goal(E.simulate(c.B(), st.dir, st.speed, st.w, st.vy), c)]; });
console.log('R4 tick solves:', out.R4.filter(x => x[1]).length, 'of 15', out.R4.filter(x => !x[1]).map(x => x[0]).join(' '));
out.verdict = { R1: nE > 0 && nJ > 0, R2: !!out.best && out.best.width >= 0.05, R3: !!out.R3 && out.R3.onT && out.R3.onE && !out.R3.offT && !out.R3.offE, R4: out.R4.every(x => x[1]) };
console.log(JSON.stringify(out.verdict));
writeFileSync('runs/evt/evt2-out.json', JSON.stringify(out, null, 1));
