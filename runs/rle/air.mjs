// RLE run 3's checks: node runs/rle/air.mjs ENGINE.js, the engine as it was when it stepped the air (git show 6f3b881b:pool-engine.js)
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
const rel = shots.map(s => play(relationsOf(scene(s.B, s.st)))), SUBS = [4, 16, 64, 256, 1024], far = SUBS.map(() => []), stat = { alike: 0, unsettled: 0, kill: [] };
const runs = shots.map(s => SUBS.map(k => { E('SUB = ' + k); const r = engine(s.B, s.st); E('SUB = 4'); return r; }));
console.log('1. the pool engine at smaller and smaller steps');
console.log('  shots', shots.length, ' events', rel.reduce((a, r) => a + r.log.length, 0), ' off the table', rel.filter(r => r.log.some(x => x.endsWith(' -1'))).length);
shots.forEach((s, i) => { const a = runs[i], gap = apart(a[3], a[4]), x = apart(a[4], rel[i]);
    if (!(gap.d < 1e-3)) { stat.unsettled++; console.log(`  ${s.id}: its last two part from each other ${JSON.stringify(gap)}, from the relations ${JSON.stringify(x)}, of ${rel[i].log.length}`); return; }
    if (x.d <= Math.max(3 * gap.d, 1e-9)) { stat.alike++; a.forEach((r, j) => far[j].push(apart(r, rel[i]).d ?? 1)); } else stat.kill.push(`${s.id} ${JSON.stringify(x)} gap ${JSON.stringify(gap)}`); });
console.log(`  alike ${stat.alike}, not settled ${stat.unsettled}, kills ${stat.kill.length} ${stat.kill.join('; ')}`);
const mid = far.map(v => v.sort((a, b) => a - b)[v.length >> 1]);
console.log('2. the middle distance at', SUBS.join(', '), 'steps:', mid.map(x => x.toExponential(2)).join(', '), ' falls by', mid.slice(1).map((x, i) => (mid[i] / x).toFixed(2)).join(', '));
for (const id of ['jump', 'masse']) { const i = shots.findIndex(s => s.id === id); console.log('  ' + id + ':', rel[i].log.join(', '), ' from the page\'s own steps', JSON.stringify(apart(runs[i][0], rel[i])), ' from the smallest', JSON.stringify(apart(runs[i][4], rel[i]))); }
console.log('3. nothing of the whole is kept');
const shift = (sc, g, len, pace) => { const sv = u => { const x = g(u); return [x[0] * len * pace + 3 * pace, x[1] * len * pace - 5 * pace]; }, pt = p => { const x = g(p); return [x[0] * len + 40, x[1] * len - 17]; }, so = s => ({ ...s, p: pt(s.p), q: s.q && pt(s.q), o: g(s.o) });
    return { ...sc, G: sc.G * len * pace * pace, ref: sc.ref * len, marks: sc.marks.map(pt), tableV: sv([0, 0]), segs: sc.segs.map(so), sides: sc.sides.map(so), noses: sc.noses.map(s => ({ c: pt(s.c), r: s.r * len })), holes: sc.holes.map(s => ({ ...s, c: pt(s.c), r: s.r * len })),
        balls: sc.balls.map(b => { const t = g([b.w[0], b.w[2]]); return { n: b.n, p: pt(b.p), v: sv(b.v), vy: b.vy * len * pace, r: b.r * len, w: [t[0] * pace, b.w[1] * pace, t[1] * pace] }; }) }; };
const flat = x => typeof x === 'number' ? [x] : x && typeof x === 'object' ? Object.values(x).flatMap(flat) : [];
let worst = 0, same = 0, self = 0, bad = [];
shots.forEach((s, i) => { const a = 6 * rnd(), g = p => [p[0] * Math.cos(a) - p[1] * Math.sin(a), p[0] * Math.sin(a) + p[1] * Math.cos(a)], sc = scene(s.B, s.st), A = relationsOf(sc), B = relationsOf(shift(sc, g, .3 + 4 * rnd(), .3 + 4 * rnd())), fa = flat(A), fb = flat(B);
    fa.forEach((x, j) => worst = Math.max(worst, Math.abs(x - fb[j]))); if (agree(apart(rel[i], play(B)))) same++;
    else if (!agree(apart(rel[i], play(relationsOf(scene(s.B.map(b => ({ ...b, x: b.x + (b.cue ? 1e-15 * LX : 0) })), s.st)))))) self++; else bad.push(s.id + JSON.stringify(apart(rel[i], play(B)))); });
console.log(`  the state apart by ${worst.toExponential(1)} at most; the same play ${same}, parted where the relations part from themselves ${self}, otherwise ${bad.length} ${bad.join()}`);
