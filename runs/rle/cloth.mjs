// RLE run 2's checks: node runs/rle/cloth.mjs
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

console.log('1. nothing of the whole is kept');
const shift = (sc, f, g, len, pace) => { const sv = u => { const x = g(u); return [x[0] * len * pace + 3 * pace, x[1] * len * pace - 5 * pace]; }, pt = p => { const x = g(p); return [x[0] * len + 40, x[1] * len - 17]; };
    return { ...sc, G: sc.G * len * pace * pace, ref: sc.ref * len, marks: sc.marks.map(pt), tableV: sv([0, 0]), segs: sc.segs.map(s => ({ ...s, p: pt(s.p), q: pt(s.q), o: g(s.o) })), noses: sc.noses.map(s => ({ c: pt(s.c), r: s.r * len })), holes: sc.holes.map(s => ({ ...s, c: pt(s.c), r: s.r * len })),
        balls: sc.balls.map(b => { const t = g([b.w[0], b.w[2]]); return { n: b.n, p: pt(b.p), v: sv(b.v), r: b.r * len, w: [t[0] * pace, b.w[1] * pace, t[1] * pace] }; }) }; };
const flat = x => typeof x === 'number' ? [x] : x && typeof x === 'object' ? Object.values(x).flatMap(flat) : [];
let worst = 0, samePlay = 0, partBoth = 0, bad = [];
for (const s of [...ref, ...made]) { const a = 6 * rnd(), g = p => [p[0] * Math.cos(a) - p[1] * Math.sin(a), p[0] * Math.sin(a) + p[1] * Math.cos(a)], sc = scene(s.B, s.st);
    const A = relationsOf(sc), B = relationsOf(shift(sc, null, g, .3 + 4 * rnd(), .3 + 4 * rnd())), fa = flat(A), fb = flat(B); fa.forEach((x, i) => worst = Math.max(worst, Math.abs(x - fb[i])));
    if (agree(apart(play(A), play(B)))) samePlay++; else if (!agree(apart(engine(s.B, s.st), engine(s.B, s.st, 1e-15 * LX)))) partBoth++; else bad.push(s.id); }
console.log(`  ${ref.length + made.length} shots, each moved, set going, turned, resized and repaced: largest difference in the state ${worst.toExponential(1)}`);
console.log(`  the same play ${samePlay}; parted where the pool engine parts from itself too ${partBoth}; parted otherwise ${bad.length} ${bad.join(', ')}`);

console.log('2. against pool-engine.js');
for (const [nm, set] of [['reference shots', ref], ['made shots', made]]) { let ok = 0, both = 0, w = [], kill = [], ev = 0;
    for (const s of set) { const a = engine(s.B, s.st), b = play(relationsOf(scene(s.B, s.st))), x = apart(a, b), self = apart(a, engine(s.B, s.st, 1e-15 * LX)); ev += a.log.length;
        if (agree(x)) { ok++; w.push(x.d); } else if (!agree(self)) { both++; console.log(`  ${s.id}: relations part ${JSON.stringify(x)}, the pool engine from itself ${JSON.stringify(self)}, of ${a.log.length} events`); } else kill.push(s.id + ' ' + JSON.stringify(x) + ' self ' + JSON.stringify(self)); }
    w.sort((a, b) => a - b); console.log(`  ${nm}: alike ${ok} of ${set.length} (${ev} events); balls at rest apart by ${w[w.length >> 1].toExponential(1)} of the table in the middle shot, ${w[w.length - 1].toExponential(1)} at most; both part ${both}; kills ${kill.length} ${kill.join('; ')}`); }

console.log('3. the one number'); let part = 0; const alike = [];
for (const s of made) { const A = relationsOf(scene(s.B, s.st)), x = apart(play(A), play({ ...A, N: 2 * A.N })); if (agree(x)) alike.push(s.id); else part++; }
console.log(`  N doubled: ${part} of ${made.length} part ${alike.join()}`);

console.log('4. what the cloth keeps'); let kept = 0, line = 0, en = 0, slides = 0;
for (const s of made) play(relationsOf(scene(s.B, s.st)), (a, b) => { slides++; const u = x => [x[0] + x[3], x[1] - x[2]], c = x => { const y = u(x); return [x[0] - 2 / 7 * y[0], x[1] - 2 / 7 * y[1]]; }, U = u(a), U2 = u(b), C = c(a), C2 = c(b);
    kept = Math.max(kept, Math.hypot(C[0] - C2[0], C[1] - C2[1])); line = Math.max(line, Math.abs(U[0] * U2[1] - U[1] * U2[0]), Math.hypot(...U2) - Math.hypot(...U));
    en = Math.max(en, Math.abs((b[0] ** 2 + b[1] ** 2) / 2 + (b[2] ** 2 + b[3] ** 2) / 5 - .7 * (C2[0] ** 2 + C2[1] ** 2) - (U2[0] ** 2 + U2[1] ** 2) / 7)); });
console.log(`  ${slides} slides: kept to ${kept.toExponential(1)}, along its own line to ${line.toExponential(1)}, the energy's two parts to ${en.toExponential(1)}`);
