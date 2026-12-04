// EVT run 3 (plans/evt-plan.md, "Run 3 predictions"): the throw's reference shot near −60°, both integrators. node runs/evt/evt3.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import vm from 'node:vm';
const ctx = vm.createContext({ Math, Float32Array, console });
vm.runInContext(readFileSync('pool-engine.js', 'utf8') + '\n;this.E = { simulate, useEvents, CHALLENGES, strikeOf, D, MU_TIP, grip: v => { muB = v; } };', ctx);
const E = ctx.E, D = E.D, C = E.CHALLENGES.find(c => c.id === 'throw');
const ok = (a, p, ev) => { E.useEvents(ev); const st = E.strikeOf(a * D, 0, 0, p, E.MU_TIP, 0); const s = E.simulate(C.B(), st.dir, st.speed, st.w, st.vy); E.useEvents(false); return !C.goal(s, C); };
const A = []; for (let k = 0; k <= 400; k++) A.push(+(-62 + k * 0.01).toFixed(2));
let best = null; const perPower = [];
for (let p = 14; p <= 16; p += 0.25) { let r = 0, w = 0;
    A.forEach((a, i) => { const j = ok(a, p, false) && ok(a, p, true); r = j ? r + 1 : 0; w = Math.max(w, r);
        if (j && (!best || r > best.n)) best = { p, n: r, i }; });
    perPower.push([p, +(w * 0.01).toFixed(2)]); }
console.log('widest joint run by power:', perPower.map(x => x.join(':')).join(' '));
const out = { perPower };
if (best) { const from = A[best.i - best.n + 1], to = A[best.i], mid = A[best.i - Math.floor((best.n - 1) / 2)];
    out.best = { p: best.p, from, to, width: +(best.n * 0.01).toFixed(2), mid };
    E.grip(0); out.S2 = { tick: ok(mid, best.p, false), events: ok(mid, best.p, true) }; E.grip(null);
    console.log('widest:', JSON.stringify(out.best), '| grip off pots:', JSON.stringify(out.S2)); }
out.S3 = E.CHALLENGES.map(c => { const o = c.id === 'throw' && out.best ? { a: out.best.mid, p: out.best.p } : c.sol;
    const st = E.strikeOf(o.a * D, ...(o.tip || [0, 0]), o.p, E.MU_TIP, (o.el || 0) * D); return [c.id, !c.goal(E.simulate(c.B(), st.dir, st.speed, st.w, st.vy), c)]; });
out.verdict = { S1: !!out.best && out.best.width >= 0.1, S2: !!out.S2 && !out.S2.tick && !out.S2.events, S3: out.S3.every(x => x[1]) };
console.log('S3 tick solves', out.S3.filter(x => x[1]).length, 'of 15;', JSON.stringify(out.verdict));
writeFileSync('runs/evt/evt3-out.json', JSON.stringify(out, null, 1));
