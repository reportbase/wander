// LCK run 4, post hoc (after the results): the global engine resolves every event within TOL of the earliest at one instant,
// table-wide. Does the local engine, made to do the same (lumpAll) in the global order with the global arithmetic, give the
// global game? Run as: node runs/lck/lck.mjs run4post
export async function post4(E) {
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
    const firstPart = (a, b) => { const n = Math.min(a.contacts.length, b.contacts.length); for (let i = 0; i < n; i++) { const p = a.contacts[i], q = b.contacts[i]; if (p.a !== q.a || p.b !== q.b || Math.abs(p.t - q.t) > 1e-9) return { i, p: [p.a, p.b, p.t], q: [q.a, q.b, q.t] }; } return null; };
    for (const sh of S) {
        const g = E.simulateEvents(cp(sh.B), sh.st.dir, sh.st.speed, sh.st.w, sh.st.vy);
        const run = o => E.simulateLocal(cp(sh.B), sh.st.dir, sh.st.speed, sh.st.w, sh.st.vy, { group: true, rule2: true, cap: CAP, seed: 1, ...o });
        const lump = run({ earliest: true, sync: true, lumpAll: true }), lumpOnly = run({ earliest: true, lumpAll: true });
        console.log(sh.id, JSON.stringify({ lumpSync: { potsSame: pots(lump) === pots(g), d: diff(g, lump), part: firstPart(g, lump) }, lumpNoSync: { potsSame: pots(lumpOnly) === pots(g), d: diff(g, lumpOnly) } }));
    }
}
// (second post hoc check: the global engine with the same balls listed in another order, an arithmetic order of its own)
export async function post4b(E) {
    const rng = s => { let a = s >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
    const R = E.R(), CR = R / 2, HEAD = E.HEAD();
    for (const rows of [9, 11]) for (let k = 0; k < 3; k++) {
        const rnd = rng(rows * 7919 + k * 104729 + 53), sp = 2 * CR + 0.012, x0 = 0.8 + 0.8 * rnd(), B = [E.ballOf(0, HEAD[0], (rnd() - 0.5) * 1.6)];
        for (let row = 0; row < rows; row++) for (let j = 0; j <= row; j++) B.push({ ...E.ballOf(B.length, x0 + row * sp * 0.866, (j - row / 2) * sp), r: CR, m: 1 / 8 });
        const w = B[0], o = B[1], deg = (rnd() - 0.5) * 6, st = E.strikeOf(Math.atan2(o.z - w.z, o.x - w.x) + deg * E.D, 0, 0, 52, E.MU_TIP, 0);
        const potsSet = r => JSON.stringify(r.sunk.map(s => [s.n, s.pocket]).sort((a, b) => a[0] - b[0]));
        const g = E.simulateEvents(B.map(b => ({ ...b })), st.dir, st.speed, st.w, st.vy);
        const rev = [B[0], ...B.slice(1).reverse()].map(b => ({ ...b })), gr = E.simulateEvents(rev, st.dir, st.speed, st.w, st.vy);
        const shuf = B.slice(1).map(b => ({ ...b })); const r2 = rng(99 + k); for (let i = shuf.length - 1; i > 0; i--) { const j = Math.floor(r2() * (i + 1)); [shuf[i], shuf[j]] = [shuf[j], shuf[i]]; }
        const gs = E.simulateEvents([{ ...B[0] }, ...shuf], st.dir, st.speed, st.w, st.vy);
        console.log('crowd' + rows + '-' + k, JSON.stringify({ reversedSamePots: potsSet(gr) === potsSet(g), shuffledSamePots: potsSet(gs) === potsSet(g), sunk: g.sunk.length }));
    }
}
// (third: the local engine's pots as a set, and the two pots' times where only the order differs)
export async function post4c(E) {
    const rng = s => { let a = s >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
    const R = E.R(), CR = R / 2, HEAD = E.HEAD(), CAP = 2 * E.strikeOf(0, 0, 0, 60, E.MU_TIP, 0).speed;
    for (const [rows, k] of [[9, 2], [11, 1]]) {
        const rnd = rng(rows * 7919 + k * 104729 + 53), sp = 2 * CR + 0.012, x0 = 0.8 + 0.8 * rnd(), B = [E.ballOf(0, HEAD[0], (rnd() - 0.5) * 1.6)];
        for (let row = 0; row < rows; row++) for (let j = 0; j <= row; j++) B.push({ ...E.ballOf(B.length, x0 + row * sp * 0.866, (j - row / 2) * sp), r: CR, m: 1 / 8 });
        const w = B[0], o = B[1], deg = (rnd() - 0.5) * 6, st = E.strikeOf(Math.atan2(o.z - w.z, o.x - w.x) + deg * E.D, 0, 0, 52, E.MU_TIP, 0);
        const g = E.simulateEvents(B.map(b => ({ ...b })), st.dir, st.speed, st.w, st.vy), l = E.simulateLocal(B.map(b => ({ ...b })), st.dir, st.speed, st.w, st.vy, { group: true, rule2: true, cap: CAP, seed: 1 });
        const set = r => r.sunk.map(s => [s.n, s.pocket, +s.t.toFixed(9)]).sort((a, b) => a[0] - b[0]);
        console.log('crowd' + rows + '-' + k, JSON.stringify({ global: set(g), local: set(l) }));
    }
}
// (fourth: where each engine says a ball went down, how far it was from that pocket in the global engine's frames then)
export async function post4d(E) {
    const rng = s => { let a = s >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
    const R = E.R(), CR = R / 2, HEAD = E.HEAD(), CAP = 2 * E.strikeOf(0, 0, 0, 60, E.MU_TIP, 0).speed, HOLES = E.HOLES(), FR = E.FRAME();
    for (const [rows, k] of [[9, 2], [11, 1]]) {
        const rnd = rng(rows * 7919 + k * 104729 + 53), sp = 2 * CR + 0.012, x0 = 0.8 + 0.8 * rnd(), B = [E.ballOf(0, HEAD[0], (rnd() - 0.5) * 1.6)];
        for (let row = 0; row < rows; row++) for (let j = 0; j <= row; j++) B.push({ ...E.ballOf(B.length, x0 + row * sp * 0.866, (j - row / 2) * sp), r: CR, m: 1 / 8 });
        const w = B[0], o = B[1], deg = (rnd() - 0.5) * 6, st = E.strikeOf(Math.atan2(o.z - w.z, o.x - w.x) + deg * E.D, 0, 0, 52, E.MU_TIP, 0);
        const g = E.simulateEvents(B.map(b => ({ ...b })), st.dir, st.speed, st.w, st.vy), l = E.simulateLocal(B.map(b => ({ ...b })), st.dir, st.speed, st.w, st.vy, { group: true, rule2: true, cap: CAP, seed: 1 });
        const at = (i, t) => { const f = g.frames[Math.min(g.frames.length - 1, Math.round(t / FR))]; return [f[2 * i], f[2 * i + 1]]; };
        const rows2 = [];
        for (const [name, r] of [['global', g], ['local', l]]) for (const s of r.sunk) {
            const i = B.findIndex(b => b.n === s.n), h = HOLES.find(h => h.name === s.pocket), p = at(i, s.t - FR);
            rows2.push([name, s.n, s.pocket, +s.t.toFixed(4), isNaN(p[0]) ? 'gone' : +(Math.hypot(p[0] - h.c[0], p[1] - h.c[1]) / h.r).toFixed(3)]);
        }
        console.log('crowd' + rows + '-' + k + ' [engine, ball, pocket, t, global distance to that hole a frame before, in hole radii]\n' + rows2.map(r => JSON.stringify(r)).join('\n'));
    }
}
