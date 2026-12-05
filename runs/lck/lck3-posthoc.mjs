// LCK run 3, post hoc (after the results): on the crowd breaks that parted, is it the cap? Each compared under the table's
// energy (run 2's rule 2), under the cap, against simulateEvents with the aim turned 2^-50, and seed against seed.
// Run as: node runs/lck/lck.mjs run3post
export async function post(E) {
    const rng = s => { let a = s >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
    const R = E.R(), CR = R / 2, HEAD = E.HEAD(), S = [];
    for (const rows of [9, 11]) for (let k = 0; k < 3; k++) {
        const rnd = rng(rows * 7919 + k * 104729 + 53), sp = 2 * CR + 0.012, x0 = 0.8 + 0.8 * rnd(), B = [E.ballOf(0, HEAD[0], (rnd() - 0.5) * 1.6)];
        for (let row = 0; row < rows; row++) for (let j = 0; j <= row; j++) B.push({ ...E.ballOf(B.length, x0 + row * sp * 0.866, (j - row / 2) * sp), r: CR, m: 1 / 8 });
        const w = B[0], o = B[1], deg = (rnd() - 0.5) * 6;
        S.push({ id: 'crowd' + rows + '-' + k, B, st: E.strikeOf(Math.atan2(o.z - w.z, o.x - w.x) + deg * E.D, 0, 0, 52, E.MU_TIP, 0) });
    }
    const cp = B => B.map(b => ({ ...b })), CAP = 2 * E.strikeOf(0, 0, 0, 60, E.MU_TIP, 0).speed;
    const pots = r => JSON.stringify(r.sunk.slice().sort((a, b) => a.t - b.t).map(s => [s.n, s.pocket]));
    const diff = (a, b) => { let w = 0; for (let i = 0; i < a.final.length; i++) { const p = a.final[i], q = b.final[i];
        if (p.sunk !== q.sunk) { w = Math.max(w, 1); continue; } if (!p.sunk) w = Math.max(w, Math.abs(p.x - q.x) / E.LX(), Math.abs(p.z - q.z) / E.LX()); } return w; };
    // where two runs' contact records first part
    const firstPart = (a, b) => { const n = Math.min(a.contacts.length, b.contacts.length); for (let i = 0; i < n; i++) { const p = a.contacts[i], q = b.contacts[i]; if (p.a !== q.a || p.b !== q.b || Math.abs(p.t - q.t) > 1e-9) return { i, t: Math.min(p.t, q.t), p: [p.a, p.b, p.t], q: [q.a, q.b, q.t] }; } return a.contacts.length === b.contacts.length ? null : { i: n }; };
    for (const sh of S) {
        const g = E.simulateEvents(cp(sh.B), sh.st.dir, sh.st.speed, sh.st.w, sh.st.vy), gp = E.simulateEvents(cp(sh.B), sh.st.dir * (1 + 2 ** -50), sh.st.speed, sh.st.w, sh.st.vy);
        const run = o => E.simulateLocal(cp(sh.B), sh.st.dir, sh.st.speed, sh.st.w, sh.st.vy, { group: true, rule2: true, ...o });
        const en = [1, 2].map(seed => run({ seed })), cap = [1, 2].map(seed => run({ seed, cap: CAP }));
        console.log(sh.id, JSON.stringify({ perturbed: { potsSame: pots(gp) === pots(g), d: diff(g, gp) },
            energy: en.map(r => ({ potsSame: pots(r) === pots(g), d: diff(g, r) })), cap: cap.map(r => ({ potsSame: pots(r) === pots(g), d: diff(g, r) })),
            capVsEnergy: diff(cap[0], en[0]), seedPart: firstPart(cap[0], cap[1]), globalPart: firstPart(g, cap[0]) }));
    }
}
