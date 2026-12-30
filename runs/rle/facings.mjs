// RLE run 2, after the fact: the jaws’ facings given a length of 1. node runs/rle/facings.mjs
import fs from 'fs'; import vm from 'vm'; import { relationsOf, play } from './relations.mjs';
const ctx = vm.createContext({ Math, console, Float32Array, Float64Array, Int8Array, Int32Array, performance: { now: () => 0 } });
vm.runInContext(fs.readFileSync(new URL('../../pool-engine.js', import.meta.url), 'utf8'), ctx); const E = s => vm.runInContext(s, ctx);
const LX = E('LX'), LZ = E('LZ'), R = E('R'), G = E('G'), sim = E('simulate'), strike = E('strikeOf');
const q = E('RATIO'), ratio = Object.fromEntries(['roll', 'slide', 'spin', 'eBall', 'gripA', 'gripB', 'gripC', 'eps', 'eRail', 'fadeRail', 'muRail', 'cushH'].map(k => [k, q[k]]));
const scene = (B, st) => ({ G, ratio, ref: R, marks: [[-LX / 2, 0], [LX / 2, 0]], tableV: [0, 0], segs: E('RAIL_SEGS'), noses: E('NOSES'), holes: E('HOLES'),
    balls: B.map(b => ({ n: b.n, p: [b.x, b.z], r: b.r, v: b.cue ? [st.speed * st.u[0], st.speed * st.u[1]] : [0, 0], w: b.cue ? st.w : [0, 0, 0] })) });
function engine(B, st, nudge = 0) {   // the pool engine's own play, its events in order
    const s = sim(B.map(b => ({ ...b, x: b.x + (b.cue ? nudge : 0) })), st.u, st.speed, st.w, st.vy), ev = [];
    for (const c of s.contacts) ev.push([c.t, 1, `ball ${c.a} ${c.b}`]); for (const c of s.cushions) ev.push([c.t, 2, `rail ${c.n}`]); for (const c of s.sunk) ev.push([c.t, 0, `pot ${c.n} ${c.pocket}`]);
    ev.sort((a, b) => Math.abs(a[0] - b[0]) < 1e-9 ? a[1] - b[1] : a[0] - b[0]);
    return { log: ev.map(x => x[2]), at: [null, ...s.final.map(b => b.sunk ? null : [b.x / LX + .5, b.z / LX])] };
}
const apart = (a, b) => { if (a.log.join() !== b.log.join()) { let i = 0; while (a.log[i] === b.log[i]) i++; return { i }; } let d = 0; a.at.forEach((p, i) => { if (!p !== !b.at[i]) d = 1; else if (p) d = Math.max(d, Math.hypot(p[0] - b.at[i][0], p[1] - b.at[i][1])); }); return { d }; };
const agree = x => x.d !== undefined && x.d < 1e-6;
let sd = 7; const rnd = () => { sd = (sd * 48271) % 2147483647; return sd / 2147483647; };
const ref = E('refShots()').filter(s => !s.st.vy), made = [];
while (made.length < 60) { const B = [];
    for (let n = 0; n < 7;) { const x = (rnd() - .5) * (LX - 3 * R), z = (rnd() - .5) * (LZ - 3 * R); if (B.every(b => Math.hypot(b.x - x, b.z - z) > 2.05 * R)) B.push(E('ballOf')(n++, x, z)); }
    const o = B[1 + Math.floor(rnd() * 6)], st = strike([o.x - B[0].x + (rnd() - .5) * R, o.z - B[0].z + (rnd() - .5) * R], (rnd() - .5) * .6, (rnd() - .5) * .6, 10 + 35 * rnd()); if (!st.vy) made.push({ id: 'made ' + made.length, B, st }); }

for (const d of ['cDir', 'sDir']) { const v = E('JAW.' + d); console.log(`${d} (${v}): its square ${(v[0] ** 2 + v[1] ** 2).toFixed(6)}`); }
const before = made.concat(ref).map(s => engine(s.B, s.st));
const count = nm => { let ok = 0, both = 0, bad = []; for (const s of [...ref, ...made]) { const a = engine(s.B, s.st), x = apart(a, play(relationsOf(scene(s.B, s.st)))); if (agree(x)) ok++; else if (!agree(apart(a, engine(s.B, s.st, 1e-15 * LX)))) both++; else bad.push(s.id); }
    const solved = E(`refShots().filter((s, i) => { const r = simulate(s.B, s.st.u, s.st.speed, s.st.w, s.st.vy), w = CHALLENGES[i].goal(r, CHALLENGES[i]); return !w; }).length`);
    console.log(`${nm}: alike ${ok} of ${ref.length + made.length}, both part ${both}, relations alone ${bad.length} ${bad.join()}; reference shots solved ${solved} of 15`); };
count('as written');
E(`for (const d of ['cDir', 'sDir']) { const v = JAW[d], l = Math.sqrt(v[0] * v[0] + v[1] * v[1]); JAW[d] = [v[0] / l, v[1] / l]; } buildTable();`);
count('at length 1');
const moved = made.concat(ref).map((s, i) => [s.id, apart(before[i], engine(s.B, s.st))]).filter(x => !(x[1].d < 1e-9));
console.log(`the pool engine's own shots changed by it: ${moved.length} of ${before.length}: ${moved.map(x => x[0] + ' ' + (x[1].d !== undefined ? x[1].d.toExponential(1) : 'order at ' + x[1].i)).join('; ')}`);
