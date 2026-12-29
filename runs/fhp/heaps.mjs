// FHP (29 Dec 2026, plans/fhp-plan.md): heaps on a slope, faster. The engine is loaded as a page loads it, not in Node's vm, which looks each global up afresh.
// node runs/fhp/heaps.mjs same OLD SEED N | rest SEED N OLD [piece …] | level OLD | down | scale
import fs from 'fs';
const NEW = new URL('../../pool-engine.js', import.meta.url), load = f => (0, eval)('(()=>{' + fs.readFileSync(f, 'utf8') + '\n;return s=>eval(s)})()'), [, , part, ...arg] = process.argv, E = load(NEW), R = E('R'), LX = E('LX'), LZ = E('LZ'), MUR = E('MU');
let sd = 7; const rnd = () => (sd = sd * 48271 % 2147483647) / 2147483647, mid = a => [...a].sort((x, y) => x - y)[a.length >> 1], q = a => a.reduce((x, y) => x + y, 0), g = x => x.toPrecision(2);
const way = () => { for (;;) { const p = [2 * rnd() - 1, 2 * rnd() - 1], l = Math.hypot(...p); if (l > .1 && l < 1) return [p[0] / l, p[1] / l]; } };
// 5 to 15 balls, a slope the drag does not hold, one of them pushed
const heap = () => { const n = 5 + Math.floor(11 * rnd()), sl = way().map(x => x * (.015 + .02 * rnd())), B = []; while (B.length < n) { const x = (rnd() - .5) * (LX - 3 * R), z = (rnd() - .5) * (LZ - 3 * R); if (B.every(b => Math.hypot(b.x - x, b.z - z) > 2.04 * R)) B.push(E('ballOf')(B.length, x, z)); } return { B, sl, u: way() }; };
const play = (F, h, piece) => { if (piece) F(`RATIO.piece = ${piece}`); F('s => { SLOPE = s; }')(h.sl); const t = performance.now(), r = F(`(B, u) => withTable({ pockets: 'none' }, () => simulate(B, u, 1, [0, 0, 0], 0))`)(h.B.map(b => ({ ...b })), h.u); F('SLOPE = [0, 0]'); if (piece) F('RATIO.piece = 0.02'); return { r, ms: performance.now() - t }; };
const key = r => JSON.stringify([r.final, r.contacts, r.sunk, r.cushions, r.events, r.frames.map(x => [...x])]);
if (part === 'rest') { sd = +arg[0]; const N = +arg[1], O = load(arg[2]), P = arg.slice(3).map(Number), who = [['before', O, 0], ['now', E, 0], ...P.map(p => [`pieces of ${p}`, E, p])], off = who.map(() => []), ms = who.map(() => []), ev = who.map(() => []), bad = who.map(() => 0);
    for (let i = 0; i < N; i++) { const h = heap(), ref = play(O, h, .005).r.final; who.forEach(([, F, p], k) => { const { r, ms: m } = play(F, h, p); ms[k].push(m); ev[k].push(r.events ?? NaN); if (r.events === undefined || r.spent || r.final.some(b => b.vx || b.vz)) bad[k]++; r.final.forEach((b, j) => off[k].push(Math.hypot(b.x - ref[j].x, b.z - ref[j].z) / R)); }); }
    who.forEach(([w], k) => console.log(JSON.stringify({ seed: +arg[0], w, off: off[k].map(x => +x.toPrecision(3)), ms: ms[k].map(Math.round), ev: ev[k], bad: bad[k] }))); }
