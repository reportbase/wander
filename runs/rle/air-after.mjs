// RLE run 3, after the fact: the two kills, and finer steps still. node runs/rle/air-after.mjs ENGINE.js, the engine as it was when it stepped the air (git show 6f3b881b:pool-engine.js)
import fs from 'fs'; import vm from 'vm'; import { relationsOf, play } from './relations.mjs';
const ctx = vm.createContext({ Math, console, Float32Array, Float64Array, Int8Array, Int32Array, performance: { now: () => 0 } });
vm.runInContext(fs.readFileSync(process.argv[2] || new URL('../../pool-engine.js', import.meta.url), 'utf8'), ctx); const E = s => vm.runInContext(s, ctx);
const LX = E('LX'), LZ = E('LZ'), R = E('R'), G = E('G'), sim = E('simulate'), strike = E('strikeOf');
const q = E('RATIO'), ratio = Object.fromEntries(['roll', 'slide', 'spin', 'eBall', 'gripA', 'gripB', 'gripC', 'eps', 'eRail', 'fadeRail', 'muRail', 'cushH', 'eTable', 'bounce'].map(k => [k, q[k]]));
const scene = (B, st) => ({ G, ratio, ref: R, marks: [[-LX / 2, 0], [LX / 2, 0]], tableV: [0, 0], segs: E('RAIL_SEGS'), noses: E('NOSES'), sides: [[-1, 0], [1, 0], [0, -1], [0, 1]].map(o => ({ p: [o[0] * LX / 2, o[1] * LZ / 2], o })), holes: E('HOLES'),
    balls: B.map(b => ({ n: b.n, p: [b.x, b.z], r: b.r, vy: b.cue ? st.vy : 0, v: b.cue ? [st.speed * st.u[0], st.speed * st.u[1]] : [0, 0], w: b.cue ? st.w : [0, 0, 0] })) });
function engine(B, st, nudge = 0) {   // the pool engine's own play, its events in order
    const s = sim(B.map(b => ({ ...b, x: b.x + (b.cue ? nudge : 0) })), st.u, st.speed, st.w, st.vy), ev = [];
    for (const c of s.contacts) ev.push([c.t, 1, `ball ${c.a} ${c.b}`]); for (const c of s.cushions) ev.push([c.t, 2, `rail ${c.n}`]); for (const c of s.sunk) ev.push([c.t, 0, `pot ${c.n} ${c.pocket}`]);
    ev.sort((a, b) => Math.abs(a[0] - b[0]) < 1e-9 ? a[1] - b[1] : a[0] - b[0]);
    return { log: ev.map(x => x[2]), at: [null, ...s.final.map(b => b.sunk ? null : [b.x / LX + .5, b.z / LX])] };
}
const apart = (a, b) => { if (a.log.join() !== b.log.join()) { let i = 0; while (a.log[i] === b.log[i]) i++; return { i }; } let d = 0; a.at.forEach((p, i) => { if (!p !== !b.at[i]) d = 1; else if (p) d = Math.max(d, Math.hypot(p[0] - b.at[i][0], p[1] - b.at[i][1])); }); return { d }; };
const agree = x => x.d !== undefined && x.d < 1e-6;
let sd = 11; const rnd = () => { sd = (sd * 48271) % 2147483647; return sd / 2147483647; };
const old = E('refShots()').filter(s => !s.st.vy), shots = E('refShots()').filter(s => s.st.vy);
while (shots.length < 62) { const B = [];
    for (let n = 0; n < 7;) { const x = (rnd() - .5) * (LX - 3 * R), z = (rnd() - .5) * (LZ - 3 * R); if (B.every(b => Math.hypot(b.x - x, b.z - z) > 2.05 * R)) B.push(E('ballOf')(n++, x, z)); }
    const o = B[1 + Math.floor(rnd() * 6)], sl = 1 / 3 + rnd() * 5 / 3, st = strike([o.x - B[0].x + (rnd() - .5) * R, o.z - B[0].z + (rnd() - .5) * R], (rnd() - .5) * .6, (rnd() - .5) * .6, 20 + 40 * rnd(), undefined, [1, sl]); if (st.vy) shots.push({ id: 'made ' + (shots.length - 2), B, st }); }
for (const id of ['made 3', 'made 52', 'made 55', 'jump', 'masse']) { const s = shots.find(x => x.id === id), r = play(relationsOf(scene(s.B, s.st)));
    console.log(id, r.log.join(', '));
    for (const k of [64, 200, 256, 700, 1024, 1500, 2048, 3000, 4096]) { E('SUB = ' + k); const a = engine(s.B, s.st), x = apart(a, r); const per = a.at.map((p, i) => p && r.at[i] ? Math.hypot(p[0] - r.at[i][0], p[1] - r.at[i][1]).toExponential(1) : '-').slice(1).join(' ');
        console.log('  ', k, JSON.stringify(x), per, x.i !== undefined ? a.log.join(', ') : ''); } E('SUB = 4'); }
console.log('all 62 shots');
const all = shots.map(s => play(relationsOf(scene(s.B, s.st))));
for (const k of [4, 64, 1024, 4096]) { E('SUB = ' + k); const x = shots.map((s, i) => apart(engine(s.B, s.st), all[i])); E('SUB = 4'); const d = x.filter(v => v.d !== undefined).map(v => v.d).sort((a, b) => a - b);
    console.log(`  ${k} steps: the same order ${d.length}, of them within 0.01 of the table ${d.filter(v => v < .01).length}, the middle one ${d[d.length >> 1].toExponential(1)}, the most ${d[d.length - 1].toExponential(1)}`); }
for (const id of ['jump', 'masse']) { const s = shots.find(x => x.id === id); for (const k of [4, 8, 16, 4096]) { E('SUB = ' + k); console.log(`  ${id} at ${k}: ${engine(s.B, s.st).log.join(', ')}`); } E('SUB = 4'); }
