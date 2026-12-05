// LCK run 3 (plans/lck-plan.md): rule 2's flood with a constant cap in place of the table's energy, on run 1's 33 shots and on
// six crowd pool breaks (games' rackCr). Run as: node runs/lck/lck.mjs run3 [crowd|shots] [capWhite]
import { writeFileSync } from 'node:fs';
export async function run3(E) {
    const which = process.argv[3] || 'all';
    const rng = s => { let a = s >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
    const S = [];
    if (which !== 'crowd') {
        for (const s of E.refShots()) S.push({ id: s.id, B: s.B, st: s.st });
        const rnd = rng(20261204);
        for (let k = 0; k < 20; k++) { const B = E.LAYOUTS.rack().B, deg = (rnd() - 0.5) * 6, pw = 20 + 40 * rnd(), fx = (rnd() - 0.5) * 0.6, fy = (rnd() - 0.5) * 0.6;
            S.push({ id: 'break' + k, B, st: E.strikeOf(deg * E.D, fx, fy, pw, E.MU_TIP, 0) }); }
    }
    if (which !== 'shots') {   // crowd pool's racks as games' rackCr builds them (balls half a ball across, an eighth of its weight)
        const R = E.R(), CR = R / 2, HEAD = E.HEAD();
        for (const rows of [9, 11]) for (let k = 0; k < 3; k++) {
            const rnd = rng(rows * 7919 + k * 104729 + 53), sp = 2 * CR + 0.012, x0 = 0.8 + 0.8 * rnd(), B = [E.ballOf(0, HEAD[0], (rnd() - 0.5) * 1.6)];
            for (let row = 0; row < rows; row++) for (let j = 0; j <= row; j++) B.push({ ...E.ballOf(B.length, x0 + row * sp * 0.866, (j - row / 2) * sp), r: CR, m: 1 / 8 });
            const w = B[0], o = B[1], deg = (rnd() - 0.5) * 6;
            S.push({ id: 'crowd' + rows + '-' + k, crowd: true, B, st: E.strikeOf(Math.atan2(o.z - w.z, o.x - w.x) + deg * E.D, 0, 0, 52, E.MU_TIP, 0) });
        }
    }
    const cp = B => B.map(b => ({ ...b }));
    const v60 = E.strikeOf(0, 0, 0, 60, E.MU_TIP, 0).speed, CAP = 2 * v60;
    const glob = sh => (sh.crowd ? E.simulateEvents : E.simulate)(cp(sh.B), sh.st.dir, sh.st.speed, sh.st.w, sh.st.vy);
    const loc = (sh, o) => E.simulateLocal(cp(sh.B), sh.st.dir, sh.st.speed, sh.st.w, sh.st.vy, { group: true, rule2: true, ...o });
    const pots = r => JSON.stringify(r.sunk.slice().sort((a, b) => a.t - b.t).map(s => [s.n, s.pocket]));
    const diff = (a, b) => { let w = 0; for (let i = 0; i < a.final.length; i++) { const p = a.final[i], q = b.final[i];
        if (p.sunk !== q.sunk) { w = Math.max(w, 1); continue; } if (!p.sunk) w = Math.max(w, Math.abs(p.x - q.x) / E.LX(), Math.abs(p.z - q.z) / E.LX()); } return w; };
    const bits = (a, b) => a.final.every((p, i) => { const q = b.final[i]; return p.sunk === q.sunk && p.x === q.x && p.z === q.z && p.vx === q.vx; })
        && JSON.stringify(a.contacts.map(c => [c.t, c.a, c.b])) === JSON.stringify(b.contacts.map(c => [c.t, c.a, c.b]));
    const median = a => { const s = a.slice().sort((x, y) => x - y); return s.length ? (s.length % 2 ? s[(s.length - 1) / 2] : (s[s.length / 2 - 1] + s[s.length / 2]) / 2) : NaN; };
    const out = { cap: CAP, v60, shots: [] }, rows = [];
    for (const sh of S) {
        const t0 = performance.now(); console.error('start', sh.id, sh.B.length);
        const g = glob(sh); if (g.airTicks > 0) { rows.push(`${sh.id}: left out (air ticks ${g.airTicks})`); continue; }
        const runs = [1, 2, 3, 4, 5].map(seed => loc(sh, { seed, cap: CAP }));
        if (runs.some(r => r.stuck || r.air)) { rows.push(`${sh.id}: left out (${runs.find(r => r.stuck) ? 'stuck' : 'a ball left the cloth'} in the local engine)`); continue; }
        const l = runs[0], w = loc(sh, { seed: 1, cap: sh.st.speed });
        const o = { id: sh.id, n: sh.B.length, crowd: !!sh.crowd, potsSame: pots(l) === pots(g), dL: diff(g, l), seedsBitSame: runs.every(r => bits(r, l)),
            violations: runs.reduce((a, r) => a + r.violations, 0), overlap: Math.max(...runs.map(r => r.overlap)), commits: l.commits, ooo: l.ooo,
            oooFrac: l.ooo / l.commits, oooShareMed: median(l.oooShare), shareMed: median(l.share),
            white: w.stuck || w.air ? { left: true } : { potsSame: pots(w) === pots(g), d: diff(g, w), violations: w.violations, overlap: w.overlap },
            ms: Math.round(performance.now() - t0) };
        out.shots.push(o); console.error(sh.id, o.ms, 'ms');
        rows.push(`${o.id} (${o.n}): pots ${o.potsSame ? '=' : 'DIFF'} dL ${o.dL.toExponential(1)} seeds ${o.seedsBitSame} viol ${o.violations} overlap ${o.overlap.toExponential(1)}; commits ${o.commits}, out of order ${o.ooo} (${(100 * o.oooFrac).toFixed(1)}%), disturbed there med ${isNaN(o.oooShareMed) ? '-' : o.oooShareMed.toFixed(3)}; white's cap: ${o.white.left ? 'left out' : `pots ${o.white.potsSame ? '=' : 'DIFF'} d ${o.white.d.toExponential(1)} viol ${o.white.violations}`}`);
    }
    const K = out.shots, Sh = K.filter(o => !o.crowd), Cr = K.filter(o => o.crowd);
    const sum = (A, f) => A.reduce((a, o) => a + f(o), 0);
    out.M1 = { kept: Sh.length, potsSame: Sh.filter(o => o.potsSame).length, seedsBitSame: Sh.filter(o => o.seedsBitSame).length, violations: sum(Sh, o => o.violations), medDL: median(Sh.map(o => o.dL)) };
    out.M2 = { kept: Cr.length, potsSame: Cr.filter(o => o.potsSame).length, seedsBitSame: Cr.filter(o => o.seedsBitSame).length, violations: sum(Cr, o => o.violations), maxOverlap: Math.max(0, ...Cr.map(o => o.overlap)), medDL: median(Cr.map(o => o.dL)) };
    out.M3 = { crowdOooFrac: sum(Cr, o => o.ooo) / (sum(Cr, o => o.commits) || 1), shotsOooFrac: sum(Sh, o => o.ooo) / (sum(Sh, o => o.commits) || 1) };
    out.M4 = { crowdMedianDisturbedAtOoo: median(Cr.map(o => o.oooShareMed).filter(x => !isNaN(x))) };
    out.M5 = { crowdDiffer: Cr.filter(o => !o.white.left && (!o.white.potsSame || o.white.d > 1e-9 || o.white.violations)).map(o => o.id), shotsDiffer: Sh.filter(o => !o.white.left && (!o.white.potsSame || o.white.d > 1e-9 || o.white.violations)).map(o => o.id) };
    const summary = ['M1', 'M2', 'M3', 'M4', 'M5'].map(k => k + ' ' + JSON.stringify(out[k])).join('\n');
    console.log(rows.join('\n') + '\n\ncap ' + CAP + ' (2·v60, v60 ' + v60 + ')\n' + summary);
    writeFileSync('runs/lck/lck3-' + which + '.json', JSON.stringify(out, null, 1));
}
