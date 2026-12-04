// EVT (plans/evt-plan.md): the event integrator in pool-engine.js against its predictions. node runs/evt/evt.mjs <main-engine.js>
// argv[2]: a copy of pool-engine.js as it stood on main before the change (for V1)
import { readFileSync, writeFileSync } from 'node:fs';
import vm from 'node:vm';
const EXPOSE = '\n;this.E = { simulate, simulateEvents: typeof simulateEvents === "function" ? simulateEvents : null, useEvents: typeof useEvents === "function" ? useEvents : () => {}, scaleTest, refShots, CHALLENGES, LAYOUTS, strikeOf, spinChecks, setTop, D, MU_TIP, sub: v => { if (v != null) SUB = v; return SUB; }, R: () => R };';
const load = src => { const ctx = vm.createContext({ Math, Float32Array, console }); vm.runInContext(readFileSync(src, 'utf8') + EXPOSE, ctx); return ctx; };
const NEW = load('pool-engine.js').E, OLD = load(process.argv[2]).E;
const D = NEW.D;

// the 35 shots: the fifteen reference shots and PEX's twenty seeded breaks (the same seed and draws as runs/pex/pex.mjs)
function shotsOf(E) {
    const S = E.refShots().map(s => ({ id: s.id, B: s.B, st: s.st }));
    let a = 20261204 >>> 0; const rnd = () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; };
    for (let k = 0; k < 20; k++) { const B = E.LAYOUTS.rack().B, deg = (rnd() - 0.5) * 6, pw = 20 + 40 * rnd(), fx = (rnd() - 0.5) * 0.6, fy = (rnd() - 0.5) * 0.6;
        const st = E.strikeOf(deg * D, fx, fy, pw, E.MU_TIP, 0); S.push({ id: 'break' + k, B, st }); }
    return S;
}
const run = (E, sh) => E.simulate(sh.B.map(b => ({ ...b })), sh.st.dir, sh.st.speed, sh.st.w, sh.st.vy);
const sameRun = (a, b) => {
    if (a.frames.length !== b.frames.length) return false;
    for (let f = 0; f < a.frames.length; f++) for (let i = 0; i < a.frames[f].length; i++) { const x = a.frames[f][i], y = b.frames[f][i]; if (!(x === y || (Number.isNaN(x) && Number.isNaN(y)))) return false; }
    return a.final.every((p, i) => { const q = b.final[i]; return p.sunk === q.sunk && p.x === q.x && p.z === q.z; });
};
const out = {};

// V1: switch off, against main
NEW.useEvents(false);
const shN = shotsOf(NEW), shO = shotsOf(OLD);
out.V1 = shN.map((s, k) => sameRun(run(NEW, s), run(OLD, shO[k])));
console.log('V1 same as main:', out.V1.filter(Boolean).length, 'of', out.V1.length);

// V2: switch on, the scale test; V6 trig calls; timing
NEW.useEvents(true);
const names = ['sin', 'cos', 'tan', 'atan', 'atan2', 'asin', 'acos'], keep = {}; let calls = {};
for (const k of names) { keep[k] = Math[k]; Math[k] = (...a) => { calls[k] = (calls[k] || 0) + 1; return keep[k](...a); }; }
let t0 = performance.now(); const evRuns = shN.map(s => run(NEW, s)); const tEv = performance.now() - t0;
for (const k of names) Math[k] = keep[k];
out.V6 = { calls, shots: shN.length };
NEW.useEvents(false); t0 = performance.now(); const tkRuns = shN.map(s => run(NEW, s)); const tTk = performance.now() - t0; NEW.useEvents(true);
out.timing = { eventsMs: tEv, tickMs: tTk, events: evRuns.map(r => r.events), airTicks: evRuns.map(r => r.airTicks) };
console.log('V6 trig calls during 35 event shots:', JSON.stringify(calls), '| ms events', tEv.toFixed(0), 'tick', tTk.toFixed(0));
const sc = NEW.scaleTest(4, shN);
out.V2 = sc.map(x => ({ id: x.id, same: x.same, worst: x.worst }));
console.log('V2 scale test bit for bit:', sc.filter(x => x.same).length, 'of', sc.length, sc.filter(x => !x.same).map(x => x.id + ':' + x.worst.toExponential(2)).join(' '));

// V3: as predicted, spinChecks with the switch on
const sp = NEW.spinChecks(); out.V3 = sp;
console.log('V3 spinChecks (switch on):', JSON.stringify(sp).slice(0, 300));

// V4: the challenges, switch on
const goalOf = id => NEW.CHALLENGES.find(c => c.id === id);
out.V4 = NEW.CHALLENGES.map(c => {
    const o = c.sol, trial = (a, p) => { const st = NEW.strikeOf(a * D, ...(o.tip || [0, 0]), p, NEW.MU_TIP, (o.el || 0) * D); const s = NEW.simulate(c.B(), st.dir, st.speed, st.w, st.vy); return c.goal(s, c) || null; };
    const why = trial(o.a, o.p); if (!why) return { id: c.id, solved: true };
    for (let da = -2; da <= 2.0001; da += 0.05) for (let dp = -3; dp <= 3; dp += 0.5) if (!trial(o.a + da, o.p + dp)) return { id: c.id, solved: false, why, near: [+(o.a + da).toFixed(2), o.p + dp] };
    return { id: c.id, solved: false, why, near: null };
});
console.log('V4:', out.V4.filter(x => x.solved).length, 'of 15 solve;', JSON.stringify(out.V4.filter(x => !x.solved)));

// V5: the tick at SUB 4, 16, 64 against events, the reference shots' final places
const ref = shN.slice(0, 15), evFinal = evRuns.slice(0, 15).map(r => r.final);
NEW.useEvents(false);
const gap = (fin, ev) => { let g = 0; fin.forEach((p, i) => { const q = ev[i]; if (p.sunk || q.sunk) { if (p.sunk !== q.sunk) g = Infinity; return; } g = Math.max(g, Math.hypot(p.x - q.x, p.z - q.z)); }); return g / NEW.R(); };
const gaps = [4, 16, 64].map(sub => { NEW.sub(sub); const g = ref.map((s, k) => gap(run(NEW, s).final, evFinal[k])); return g; });
NEW.sub(4);
out.V5 = ref.map((s, k) => ({ id: s.id, g4: gaps[0][k], g16: gaps[1][k], g64: gaps[2][k], ok: gaps[0][k] / gaps[1][k] >= 2 && gaps[1][k] / gaps[2][k] >= 2 }));
for (const r of out.V5) console.log('V5', r.id.padEnd(10), [r.g4, r.g16, r.g64].map(x => x.toExponential(2)).join(' '), r.ok);
console.log('V5 shots converging (≥2 each fourfold):', out.V5.filter(r => r.ok).length, 'of 15');

out.verdict = {
    V1: out.V1.every(Boolean), V2: sc.every(x => x.same),
    V4: out.V4.filter(x => x.solved).length >= 13 && out.V4.every(x => x.solved || x.near),
    V5: out.V5.filter(r => r.ok).length >= 10,
    V6: Object.keys(calls).every(k => k === 'asin') && (calls.asin || 0) <= shN.length,
};
console.log(JSON.stringify(out.verdict));
writeFileSync('runs/evt/evt-out.json', JSON.stringify(out, null, 1));
