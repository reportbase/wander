// LCK run 4 (plans/lck-plan.md): the order of commits against the order of arithmetic, on run 3's six crowd breaks.
// Run as: node runs/lck/lck.mjs run4
import { writeFileSync } from 'node:fs';
export async function run4(E) {
    const rng = s => { let a = s >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
    const R = E.R(), CR = R / 2, HEAD = E.HEAD(), S = [];
    for (const rows of [9, 11]) for (let k = 0; k < 3; k++) {   // run 3's racks, unchanged
        const rnd = rng(rows * 7919 + k * 104729 + 53), sp = 2 * CR + 0.012, x0 = 0.8 + 0.8 * rnd(), B = [E.ballOf(0, HEAD[0], (rnd() - 0.5) * 1.6)];
        for (let row = 0; row < rows; row++) for (let j = 0; j <= row; j++) B.push({ ...E.ballOf(B.length, x0 + row * sp * 0.866, (j - row / 2) * sp), r: CR, m: 1 / 8 });
        const w = B[0], o = B[1], deg = (rnd() - 0.5) * 6;
        S.push({ id: 'crowd' + rows + '-' + k, B, st: E.strikeOf(Math.atan2(o.z - w.z, o.x - w.x) + deg * E.D, 0, 0, 52, E.MU_TIP, 0) });
    }
    const cp = B => B.map(b => ({ ...b })), CAP = 2 * E.strikeOf(0, 0, 0, 60, E.MU_TIP, 0).speed;
    const pots = r => JSON.stringify(r.sunk.slice().sort((a, b) => a.t - b.t).map(s => [s.n, s.pocket]));
    const diff = (a, b) => { let w = 0; for (let i = 0; i < a.final.length; i++) { const p = a.final[i], q = b.final[i];
        if (p.sunk !== q.sunk) { w = Math.max(w, 1); continue; } if (!p.sunk) w = Math.max(w, Math.abs(p.x - q.x) / E.LX(), Math.abs(p.z - q.z) / E.LX()); } return w; };
    const bits = (a, b) => a.final.every((p, i) => { const q = b.final[i]; return p.sunk === q.sunk && p.x === q.x && p.z === q.z && p.vx === q.vx; })
        && JSON.stringify(a.contacts.map(c => [c.t, c.a, c.b])) === JSON.stringify(b.contacts.map(c => [c.t, c.a, c.b]));
    const PART = { 'crowd9-2': [20, 44, 2.6253741], 'crowd11-1': [0, 39, 2.6103890] };   // run 3's post hoc: where the engines first part
    const out = { breaks: [] }, rows = [];
    for (const sh of S) {
        const t0 = performance.now(); console.error('start', sh.id);
        const g = E.simulateEvents(cp(sh.B), sh.st.dir, sh.st.speed, sh.st.w, sh.st.vy);
        const run = o => E.simulateLocal(cp(sh.B), sh.st.dir, sh.st.speed, sh.st.w, sh.st.vy, { group: true, rule2: true, cap: CAP, ...o });
        const base = run({ seed: 1 }), ea = run({ seed: 1, earliest: true }), es = run({ seed: 1, earliest: true, sync: true }), sy = [1, 2, 3, 4, 5].map(seed => run({ seed, sync: true }));
        const o = { id: sh.id,
            earliest: { potsSame: pots(ea) === pots(g), d: diff(g, ea) },
            earliestSync: { potsSame: pots(es) === pots(g), d: diff(g, es) },
            sync: { potsSame: sy.every(r => pots(r) === pots(g)), seedsBitSame: sy.every(r => bits(r, sy[0])), d: Math.max(...sy.map(r => diff(g, r))) },
            base: { potsSame: pots(base) === pots(g), d: diff(g, base) }, ms: 0 };
        const pt = PART[sh.id];
        if (pt) { const near = base.grazes.filter(c => c.a === pt[0] && c.b === pt[1] && Math.abs(c.t - pt[2]) < 1e-6); o.graze = near.map(c => ({ t: c.t, sq: c.sq })); }
        o.squareQuantiles = (() => { const s = base.grazes.map(c => c.sq).filter(x => isFinite(x)).sort((a, b) => a - b); const q = f => s[Math.floor(f * (s.length - 1))]; return { n: s.length, p05: q(0.05), p50: q(0.5) }; })();
        o.ms = Math.round(performance.now() - t0); out.breaks.push(o); console.error(sh.id, o.ms, 'ms');
        rows.push(`${o.id}: base pots ${o.base.potsSame ? '=' : 'DIFF'} d ${o.base.d.toExponential(1)}; earliest pots ${o.earliest.potsSame ? '=' : 'DIFF'} d ${o.earliest.d.toExponential(1)}; earliest+sync pots ${o.earliestSync.potsSame ? '=' : 'DIFF'} d ${o.earliestSync.d.toExponential(1)}; sync×5 pots ${o.sync.potsSame ? '=' : 'DIFF'} seeds ${o.sync.seedsBitSame} d ${o.sync.d.toExponential(1)}` + (o.graze ? `; parting contact ${JSON.stringify(o.graze)}` : '') + `; contacts ${o.squareQuantiles.n}, square p05 ${o.squareQuantiles.p05.toFixed(3)} p50 ${o.squareQuantiles.p50.toFixed(3)}`);
    }
    const K = out.breaks, by = id => K.find(o => o.id === id);
    out.G1 = { crowd92PotsDiffer: !by('crowd9-2').earliest.potsSame, crowd111d: by('crowd11-1').earliest.d };
    out.G2 = { potsSame: K.filter(o => o.earliestSync.potsSame).length, maxD: Math.max(...K.map(o => o.earliestSync.d)) };
    out.G3 = { potsSame: K.filter(o => o.sync.potsSame).length, seedsBitSame: K.filter(o => o.sync.seedsBitSame).length };
    out.G4 = { crowd92: by('crowd9-2').graze, crowd111: by('crowd11-1').graze };
    console.log(rows.join('\n') + '\n\n' + ['G1', 'G2', 'G3', 'G4'].map(k => k + ' ' + JSON.stringify(out[k])).join('\n'));
    writeFileSync('runs/lck/lck4.json', JSON.stringify(out, null, 1));
}
