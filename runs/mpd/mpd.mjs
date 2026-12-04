// MPD (plans/mpd-plan.md): the pool engine, as it stands, against measured shots. node runs/mpd/mpd.mjs
// Mathavan, Jackson and Parkin 2014 (Sports Eng., Tables 1–2): five rolling shots; Mathavan et al. 2009 (AJP): the cushion.
import { readFileSync, writeFileSync } from 'node:fs';
import vm from 'node:vm';
const ctx = vm.createContext({ Math, Float32Array, console });
vm.runInContext(readFileSync('pool-engine.js', 'utf8') + '\n;this.E = { setTable, ballOf, own, pairs, han, slipOf, R: () => R, G: () => G, EPS: () => EPS, FRAME: () => FRAME, SUB: () => SUB };', ctx);
const E = ctx.E;
E.setTable({ pockets: 'none' });
const R = E.R(), G = E.G(), toEng = Math.sqrt(G * R) / Math.sqrt(9.81 * 0.028575);   // m/s → engine speed (the page top)
const D = Math.PI / 180;

// the measured rows: V0 m/s, cut θ°, measured post-slip speed cue, object (m/s), measured cue exit angle (°)
const SHOTS = [
    [1.539, 33.83, 0.816, 0.836, 35.96],
    [1.032, 26.36, 0.52, 0.629, 33.20],
    [1.364, 40.52, 0.925, 0.7, 30.50],
    [1.731, 46.5, 1.275, 0.787, 27.97],
    [0.942, 18.05, 0.365, 0.581, 29.86],
];
const rolling = b => { const u = E.slipOf(b); return Math.abs(u[0]) + Math.abs(u[1]) <= E.EPS(); };
function shot([V0, th]) {
    const v = V0 * toEng, L = 6 * R;
    const c = E.ballOf(0, -L, 0), o = E.ballOf(1, 2 * R * Math.cos(th * D), 2 * R * Math.sin(th * D));
    c.vx = v; c.wz = -v / R;                      // rolling: slip u = vx + r·wz = 0
    const B = [c, o], h = E.FRAME() / E.SUB(); let hit = false, done = [null, null], tHit = 0, t = 0, line = null;
    for (let s = 0; s < 400000 && !(done[0] && done[1]); s++) {
        t += h; E.own(B, h); E.pairs(B, (A, Bb, ia, ib, ra) => { hit = true; tHit = t; line = ra.n; });
        if (!hit) continue;
        B.forEach((b, k) => { if (!done[k] && t > tHit && rolling(b)) done[k] = { vx: b.vx, vz: b.vz, t: t - tHit }; });
    }
    const sp = d => Math.hypot(d.vx, d.vz) / toEng;
    const ang = d => Math.abs(Math.atan2(d.vz, d.vx)) / D;
    return { cue: sp(done[0]), obj: sp(done[1]), cueAng: ang(done[0]), objAng: ang(done[1]),
             lineDeg: line ? Math.abs(Math.atan2(line[1], line[0])) / D : null, tSlipCue: done[0].t, tSlipObj: done[1].t };
}
const rows = SHOTS.map(r => { const p = shot(r); return { V0: r[0], cut: r[1], measCue: r[2], measObj: r[3], measCueAng: r[4], ...p,
    errObj: (p.obj - r[3]) / r[3], errCue: (p.cue - r[2]) / r[2], dAng: p.cueAng - r[4] }; });
for (const r of rows) console.log(JSON.stringify(Object.fromEntries(Object.entries(r).map(([k, v]) => [k, typeof v === 'number' ? +v.toPrecision(5) : v]))));

// the cushion: a ball rolling square into a rail, the rebound speed just after Han's impulse
const fit = x => -0.0877 * x * x + 1.131 * x - 0.0953;
const cush = [0.28, 0.5, 1, 1.5, 2, 2.5, 3, 3.5].map(x => {
    const b = E.ballOf(0, 0, 0), v = x * toEng; b.vx = v; b.wz = -v / R;
    E.han(b, [1, 0]);
    const reb = Math.hypot(b.vx, b.vz) / toEng;
    return { x, engine: reb, engRatio: reb / x, fit: fit(x), fitRatio: fit(x) / x, dRatio: reb / x - fit(x) / x };
});
for (const c of cush) console.log(JSON.stringify(Object.fromEntries(Object.entries(c).map(([k, v]) => [k, +v.toPrecision(5)]))));

const r0 = cush[0].engRatio;
const verdict = {
    S1: rows.every(r => Math.abs(r.errObj) <= 0.05), S2: rows.every(r => Math.abs(r.errCue) <= 0.10), S3: rows.every(r => Math.abs(r.dAng) <= 3),
    C1: cush.every(c => Math.abs(c.engRatio / r0 - 1) <= 1e-6) && r0 >= 0.80 && r0 <= 0.95,
    C2: cush.every(c => Math.abs(c.dRatio) <= 0.05),
};
console.log(JSON.stringify(verdict));
writeFileSync('runs/mpd/mpd-out.json', JSON.stringify({ rows, cush, verdict }, null, 1));
