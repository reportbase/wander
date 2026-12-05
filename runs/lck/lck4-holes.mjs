// LCK run 4, post hoc (after the results): simulateEvents asks for a ball's holes only outside CUSH_BOX less its reach, but the
// corner holes' circles reach inside that box. Patched here (in a copy, the engine unchanged: the hole loop taken out of the box
// test), and every shot of runs 1–3 flown both ways. Run as: node runs/lck/lck4-holes.mjs
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
import { execSync } from 'node:child_process';
// the engine as it stood before the fix (Dec 5, R1477: the hole loop is now out of the box test in pool-engine.js itself)
const src = execSync('git show 7129217:pool-engine.js', { encoding: 'utf8', maxBuffer: 1 << 26 });
const A = '\n                for (let k = 0; k < HOLES.length; k++) {\n                    const hl = HOLES[k], P = [X[0] - hl.c[0], X[1] - hl.c[1]];';
if (src.split(A).length !== 2) throw new Error('hole loop not found once');
const patched = src.replace(A, '\n            }\n            {' + A);
const EX = '\n;this.E = { simulate, simulateEvents, refShots, LAYOUTS, strikeOf, D, MU_TIP, ballOf, HEAD: () => HEAD, R: () => R, HOLES: () => HOLES, CUSH_BOX: () => CUSH_BOX };';
const mk = s => { const c = vm.createContext({ Math, Float32Array, console }); vm.runInContext(s + EX, c); return c.E; };
const E0 = mk(src), E1 = mk(patched);
const box = E0.CUSH_BOX(), R = E0.R();
for (const r of [R, R / 2]) { const h = E0.HOLES().find(h => h.name === 5); const x = box[0] - r, z = box[1] - r; console.log(`ball r ${r}: the box's corner for it (${x}, ${z}) lies ${(Math.hypot(h.c[0] - x, h.c[1] - z) / h.r).toFixed(3)} hole radii from the corner hole's centre`); }
const rng = s => { let a = s >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
const shots = E0.refShots().map(s => ({ id: s.id, B: s.B, st: s.st }));
{ const rnd = rng(20261204); for (let k = 0; k < 20; k++) { const B = E0.LAYOUTS.rack().B, deg = (rnd() - 0.5) * 6, pw = 20 + 40 * rnd(), fx = (rnd() - 0.5) * 0.6, fy = (rnd() - 0.5) * 0.6; shots.push({ id: 'break' + k, B, st: E0.strikeOf(deg * E0.D, fx, fy, pw, E0.MU_TIP, 0) }); } }
const CR = R / 2, HEAD = E0.HEAD();
for (const rows of [9, 11]) for (let k = 0; k < 3; k++) {
    const rnd = rng(rows * 7919 + k * 104729 + 53), sp = 2 * CR + 0.012, x0 = 0.8 + 0.8 * rnd(), B = [E0.ballOf(0, HEAD[0], (rnd() - 0.5) * 1.6)];
    for (let row = 0; row < rows; row++) for (let j = 0; j <= row; j++) B.push({ ...E0.ballOf(B.length, x0 + row * sp * 0.866, (j - row / 2) * sp), r: CR, m: 1 / 8 });
    const w = B[0], o = B[1], deg = (rnd() - 0.5) * 6;
    shots.push({ id: 'crowd' + rows + '-' + k, crowd: true, B, st: E0.strikeOf(Math.atan2(o.z - w.z, o.x - w.x) + deg * E0.D, 0, 0, 52, E0.MU_TIP, 0) });
}
const pots = r => JSON.stringify(r.sunk.map(s => [s.n, s.pocket]).sort((a, b) => a[0] - b[0]));
let differ = 0, timeMoved = 0;
for (const sh of shots) {
    const f = E => (sh.crowd ? E.simulateEvents : E.simulate)(sh.B.map(b => ({ ...b })), sh.st.dir, sh.st.speed, sh.st.w, sh.st.vy);
    const a = f(E0), b = f(E1); if (a.airTicks > 0) continue;
    const same = pots(a) === pots(b), dt = Math.max(0, ...a.sunk.map(s => { const q = b.sunk.find(x => x.n === s.n); return q ? Math.abs(q.t - s.t) : 0; }));
    if (!same) differ++; if (dt > 1e-9) timeMoved++;
    if (!same || dt > 1e-9) console.log(`${sh.id}: pots ${same ? 'same' : 'DIFFER ' + pots(a) + ' → ' + pots(b)}, a sinking moved up to ${dt.toFixed(4)} s`);
}
console.log(`${shots.length} shots: pots differ on ${differ}, a sinking's time moved on ${timeMoved}`);
