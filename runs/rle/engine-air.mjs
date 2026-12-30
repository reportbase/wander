// RLE, the pool engine's air by events (29 Dec 2026): against the engine before it on every shot that stays down, against
// relations.mjs on shots that leave the cloth, and the scale test. node runs/rle/engine-air.mjs [the engine before it]
import fs from 'fs'; import vm from 'vm'; import { relationsOf, play } from './relations.mjs';
const load = f => { const c = vm.createContext({ Math, console, Float32Array, Float64Array, Int8Array, Int32Array, performance: { now: () => 0 } }); vm.runInContext(fs.readFileSync(f, 'utf8'), c); return s => vm.runInContext(s, c); };
const E = load(new URL('../../pool-engine.js', import.meta.url)), O = process.argv[2] && load(process.argv[2]);
const LX = E('LX'), LZ = E('LZ'), R = E('R'), G = E('G'), sim = E('simulate'), strike = E('strikeOf'), q = E('RATIO');
const ratio = Object.fromEntries(['roll', 'slide', 'spin', 'eBall', 'gripA', 'gripB', 'gripC', 'eps', 'eRail', 'fadeRail', 'muRail', 'cushH', 'eTable', 'bounce', 'gone'].map(k => [k, q[k]]));
let sd = 23; const rnd = () => { sd = (sd * 48271) % 2147483647; return sd / 2147483647; };
const table = n0 => { const B = []; for (let n = 0; n < n0;) { const x = (rnd() - .5) * (LX - 3 * R), z = (rnd() - .5) * (LZ - 3 * R); if (B.every(b => Math.hypot(b.x - x, b.z - z) > 2.05 * R)) B.push(E('ballOf')(n++, x, z)); } return B; };
const shot = up => { const B = table(7), o = B[1 + Math.floor(rnd() * 6)], st = strike([o.x - B[0].x + (rnd() - .5) * R, o.z - B[0].z + (rnd() - .5) * R], (rnd() - .5) * .6, (rnd() - .5) * .6, 15 + 45 * rnd(), undefined, up ? [1, 1 / 3 + rnd() * 5 / 3] : 0); return !!st.vy === up ? { B, st } : shot(up); };
const scene = ({ B, st }) => ({ G, ratio, ref: R, marks: [[-LX / 2, 0], [LX / 2, 0]], tableV: [0, 0], segs: E('RAIL_SEGS'), noses: E('NOSES'), sides: [[-1, 0], [1, 0], [0, -1], [0, 1]].map(o => ({ p: [o[0] * LX / 2, o[1] * LZ / 2], o })), holes: E('HOLES'),
    balls: B.map(b => ({ n: b.n, p: [b.x, b.z], r: b.r, vy: b.cue ? st.vy : 0, v: b.cue ? [st.speed * st.u[0], st.speed * st.u[1]] : [0, 0], w: b.cue ? st.w : [0, 0, 0] })) });
const fly = (S, { B, st }, d = 0) => S(B.map(b => ({ ...b, x: b.x + (b.cue ? d : 0) })), st.u, st.speed, st.w, st.vy);
const ends = s => { const ev = [...s.contacts.map(c => [c.t, 1, `ball ${c.a} ${c.b}`]), ...s.cushions.map(c => [c.t, 2, `rail ${c.n}`]), ...s.sunk.map(c => [c.t, 0, `pot ${c.n} ${c.pocket}`])].sort((a, b) => Math.abs(a[0] - b[0]) < 1e-9 ? a[1] - b[1] : a[0] - b[0]);
    return { log: ev.map(x => x[2]), at: [null, ...s.final.map(b => b.sunk ? null : [b.x / LX + .5, b.z / LX])] }; };
const apart = (a, b) => { if (a.log.join() !== b.log.join()) return 1; let d = 0; a.at.forEach((p, i) => { if (!p !== !b.at[i]) d = 1; else if (p) d = Math.max(d, Math.hypot(p[0] - b.at[i][0], p[1] - b.at[i][1])); }); return d; };
if (O) { let same = 0, n = 0; const os = O('simulate'); for (const s of [...E('refShots()').filter(s => !s.st.vy), ...Array.from({ length: 150 }, () => shot(false))]) { n++; const a = fly(sim, s), b = fly(os, s), k = x => JSON.stringify([x.final, x.contacts, x.sunk, x.cushions, x.frames.map(f => [...f])]); if (k(a) === k(b)) same++; }
    console.log(`shots that stay on the cloth, bit for bit as before: ${same} of ${n}`); }
let ok = 0, self = 0, bad = 0, d = [], most = 0, off = 0, gone = 0; const air = [...E('refShots()').filter(s => s.st.vy), ...Array.from({ length: 300 }, () => shot(true))];
for (const s of air) { const a = fly(sim, s), x = apart(ends(a), play(relationsOf(scene(s)))); most = Math.max(most, a.events); off += a.sunk.some(p => p.pocket < 0); gone += a.final.some(b => !b.sunk && !(Math.abs(b.x) < LX / 2 + R && Math.abs(b.z) < LZ / 2 + R));
    if (x < 1e-6) { ok++; d.push(x); } else if (apart(ends(a), ends(fly(sim, s, 1e-15 * LX))) > 1e-6) self++; else { bad++; console.log('  parted by', x, ends(a).log.join(', ')); } }
d.sort((a, b) => a - b); console.log(`shots that leave it, against the relations: alike ${ok} of ${air.length}, the middle one to ${d[d.length >> 1].toExponential(1)}, the most ${d[d.length - 1].toExponential(1)}; parted where the engine parts from itself ${self}; otherwise ${bad}. Most events in a shot ${most}; off the table ${off}; at rest outside it ${gone}`);
const sc = E('scaleTest')(4, [...E('refShots()'), ...air.slice(2, 62).map((s, i) => ({ id: i, ...s }))]); console.log(`four times the top, bit for bit: ${sc.filter(r => r.same).length} of ${sc.length}`);
const t0 = performance.now(); for (const s of air) fly(sim, s); const t1 = performance.now(); console.log(`ms a shot in the air: ${((t1 - t0) / air.length).toFixed(2)}` + (O ? `, before ${(() => { const t = performance.now(), os = O('simulate'); for (const s of air) fly(os, s); return ((performance.now() - t) / air.length).toFixed(2); })()}` : ''));
console.log('reference shots solved:', E('refShots()').map((s, i) => { const c = E('CHALLENGES')[i], w = c.goal(fly(sim, s), c); return w ? `${s.id} no (${w})` : ''; }).filter(Boolean).join('; ') || 'all 15');
