/* ═══ SPECIAL EFFECTS ON THE POOL ENGINE ═══════════════════════════════════════════════════════════════════════════════
   (30 Dec 2026; Tom: "take a look at the pool engine, seems like this could be used for special effects", then "do it in
   wander for now. with demos.") A layer over pool-engine.js, which is loaded before it and is not changed. effects.html
   shows it. The engine moves everything here: its fall and its bounce, its cloth, its contacts, its breaking and its
   blast ring. This file adds only what an effect needs beside them:
   - bits: small balls with a life, which shrink away at its end. They meet what is solid, and each other only if asked
     (`meet`), since a spark that passes through a spark is not seen to;
   - height: a blast throws up as well as out, a broken ball's pieces are thrown up as well as apart, and a ball that comes
     down hard breaks. The engine's own ring and its own breaking are flat, along the cloth;
   - air, for a firework's sparks alone: each frame takes a set share of their speed. The engine has none;
   - dust: a piece too small to be worth a ball is ground into bits that hold the same volume between them, where the
     engine takes it off the table;
   - a contact off the cloth between two balls of different sizes. The engine takes heights at the feet, which is right
     for balls of one size. Here they are raised to the centres for the contact and put back (`touch`).
   The floor is a rougher one than a table's cloth (`world` sets MU and MU_S), since rubble does not roll as a ball does.
   Every amount is a ratio of the engine's top: lengths of R, speeds of √(GR), times of √(R/G) but for a life, in seconds
   at the page's top. All chance is drawn from one seed, so an effect is the same each time. No angle and no trigonometric
   call: a way to go is a pair. An effect is a picture of a thing breaking. It is no evidence about anything. ══ */
const POOL_FX = (() => {
    const V = () => Math.sqrt(G * R), DUST = 0.5, GRAIN = 0.17, LIFT = 0.75, CAP = 1500, THROW = 4.5;
    // S what is solid, F the bits, C the charges, Q what is still to come, at a tick; say(what, x, y, z, how hard) tells the page
    function world(seed = 1, o = {}) {
        setTable({ pockets: 'none', out: 40 * R }); MU = 0.25 * G; MU_S = 0.5 * G;
        return { S: [], F: [], C: [], Q: [], rnd: rng(seed), k: 0, meet: !!o.meet, say: o.say || null };
    }
    const solid = (w, x, z, r, col, more) => { const b = { ...ballOf(1, x, z), stripe: false, r: r * R, m: r ** 3, col, age: 0, life: Infinity, jolt: 0, ...more }; w.S.push(b); return b; };
    function bit(w, p, v, r, col, life, more) {
        if (w.F.length >= CAP) w.F.shift();   // the oldest goes first
        const b = { ...ballOf(1, p[0], p[2]), stripe: false, y: p[1], vx: v[0], vy: v[1], vz: v[2], r: r * R, m: r ** 3, col, age: 0, life, ...more }; w.F.push(b); return b;
    }
    // an even direction in space: an even height and an even way round, each drawn with no angle
    function evenWay(rnd) { const h = 2 * rnd() - 1, l = Math.sqrt(1 - h * h), u = evenPair(rnd); return [u[0] * l, h, u[1] * l]; }
    // two that may touch. On the cloth the engine's own contact; off it the engine's too, with the heights told at the centres
    function touch(a, b) {
        if (a.sunk || b.sunk || (a.fixed && b.fixed)) return;
        if (!(a.y > 0) && !(b.y > 0)) { meet(a, b, null); return; }
        const dx = a.x - b.x, dy = a.y + a.r - b.y - b.r, dz = a.z - b.z, rr = a.r + b.r; if (dx * dx + dy * dy + dz * dz >= rr * rr) return;
        const va = [a.vx, a.vy, a.vz], vb = [b.vx, b.vy, b.vz]; a.y += a.r; b.y += b.r; meet(a, b, null);
        for (const [c, v] of [[a, va], [b, vb]]) { c.y = Math.max(0, c.y - c.r); if (!(c.y > 0) && c.vy < 0) c.vy = 0; if (c.brk) c.jolt = Math.max(c.jolt || 0, Math.hypot(c.vx - v[0], c.vy - v[1], c.vz - v[2])); }
    }
    // every two that are near, by a grid of cells as wide as the widest pair; the few large ones asked of all
    function near(L, f) {
        const big = [], small = []; for (const b of L) if (!b.sunk) (b.r > 1.1 * R ? big : small).push(b);
        for (let i = 0; i < big.length; i++) { for (let j = i + 1; j < big.length; j++) f(big[i], big[j]); for (const s of small) f(big[i], s); }
        if (small.length < 24) { for (let i = 0; i < small.length; i++) for (let j = i + 1; j < small.length; j++) f(small[i], small[j]); return; }
        let r = 0; for (const b of small) r = Math.max(r, b.r); const c = 2.05 * r, M = new Map(), key = (x, y, z) => (x + 512) * 1048576 + (y + 8) * 1024 + z + 512;
        const at = small.map(b => [Math.floor(b.x / c), Math.floor((b.y + b.r) / c), Math.floor(b.z / c)]);
        small.forEach((b, i) => { const k = key(...at[i]), l = M.get(k); if (l) l.push(i); else M.set(k, [i]); });
        small.forEach((b, i) => { const [x, y, z] = at[i]; for (let p = -1; p < 2; p++) for (let q = -1; q < 2; q++) for (let s = -1; s < 2; s++) { const l = M.get(key(x + p, y + q, z + s)); if (l) for (const j of l) if (j > i) f(b, small[j]); } });
    }
    // what is broken: the engine's own breaking, then the pieces put at the height they broke at and thrown up, and the small ones ground
    function breaking(w) {
        for (const b of w.S) if (b.brk) b.was = b.vy;
        const lim = RATIO.breakV * V();
        const made = breakUp(w.S, w.rnd, (b, P) => {
            let lost = b.r ** 3; for (const q of P) { lost -= q.r ** 3; q.y = b.y; q.vy = Math.max(0, b.was || 0) + LIFT * RATIO.splitV * Math.max(b.jolt, lim) * (0.4 + 1.2 * w.rnd()); q.age = 0; q.life = b.after || 5; q.after = b.after; q.look = b.look; q.stripe = false;
                if (q.r < DUST * R) { lost += q.r ** 3; q.sunk = true; } }
            const n = Math.min(70, Math.round(lost / (GRAIN * R) ** 3)), s = 0.5 * b.jolt, c = P.length ? P : [b];
            for (let i = 0; i < n; i++) { const u = evenWay(w.rnd), a = 0.3 + 0.9 * w.rnd(), q = c[i % c.length];
                bit(w, [b.x + u[0] * b.r * 0.7, b.y + b.r * (1 + 0.7 * u[1]), b.z + u[2] * b.r * 0.7], [q.vx + u[0] * s * a, Math.abs(u[1]) * s * a + 0.6 * s * w.rnd(), q.vz + u[2] * s * a], Math.cbrt(lost / n) / R * (0.75 + 0.5 * w.rnd()), b.col, 1.6 + 1.6 * w.rnd(), { look: b.look }); }
            if (w.say) w.say('break', b.x, b.y + b.r, b.z, b.jolt / V());
        });
        return made.length;
    }
    // the ring's step is the engine's, nothing thrown faster than THROW √(GR), so that it stays in sight, and embers left alone. What it has just reached is thrown up as well, less the farther off it is
    function blast(w, c, h) {
        const L = w.S.concat(w.F.filter(b => !b.glow)), n = c.hit.size, most = RATIO.blastMax; RATIO.blastMax = THROW; blastStep(L, c, h); RATIO.blastMax = most; if (c.hit.size === n) return;
        const front = 0.4 * c.rho / c.t, cap = THROW * V(); let i = 0;
        for (const b of c.hit) if (i++ >= n) { const v = Math.min(cap, RATIO.blastFlow * front * R / b.r); b.vy = Math.max(b.vy, 0) + v * (b.r < DUST * R ? 0.9 : 0.6) * (0.6 + 0.8 * w.rnd()); }
    }
    // one frame: what is due, then the engine's four parts of a tick
    function step(w) {
        const h = FRAME / SUB, S = w.S, F = w.F, lim = 1.2 * RATIO.breakV * V();
        for (const q of w.Q) if (w.k >= q.from && w.k < q.to) q.f(w, w.k - q.from); w.Q = w.Q.filter(q => w.k + 1 < q.to); w.k++;
        for (let s = 0; s < SUB; s++) {
            for (const c of w.C) blast(w, c, h);
            for (const b of S) b.fell = b.brk && b.y > 0 ? -b.vy : 0;
            own(S, h); own(F, h);
            for (const b of S) if (b.fell > lim && !(b.y > 0)) b.jolt = Math.max(b.jolt || 0, b.fell);   // it came down hard
            near(S, touch); if (w.meet) near(S.concat(F), (a, b) => { if (a.life !== Infinity && a.m < 0.1 || b.m < 0.1) touch(a, b); });
            else for (const a of S) if (!a.sunk) for (const b of F) { const d = a.r + b.r; if (Math.abs(a.x - b.x) < d && Math.abs(a.z - b.z) < d) touch(a, b); }
        }
        breaking(w); for (const b of F) if (b.air) { const k = 1 - b.air; b.vx *= k; b.vy *= k; b.vz *= k; }
        const dt = 1 / 60, old = b => { b.age += dt; return !b.sunk && b.age < b.life && Number.isFinite(b.x + b.y + b.z); };
        w.S = w.S.filter(old); for (const b of w.F.slice()) if (b.pop && !(b.vy > 0)) { b.life = 0; b.pop(w, b); } w.F = w.F.filter(old); w.C = w.C.filter(c => !c.done);
        return w;
    }
    const over = (w, from, long, f) => w.Q.push({ from: w.k + from, to: w.k + from + long, f });

    // ── THE EFFECTS: each is laid in a world at a place on the cloth, x and z in R ──
    const pick = (w, a) => a[Math.floor(w.rnd() * a.length)], EMBER = ['#fff2c4', '#ffd36b', '#ffa63d', '#ff7a2a'], WATER = ['#d8f1ff', '#9fd8ff', '#6bbcf2'], ICE = ['#eef7ff', '#d5e9f8'];
    const FX = {
        // a charge goes off: a ring, embers thrown out of it, and whatever stands near broken and thrown
        blast(w, x, z, e = 2.5) {
            w.C.push(charge(x * R, z * R, e)); if (w.say) w.say('blast', x * R, 0, z * R, e);
            for (let i = 0; i < 190; i++) { const u = evenWay(w.rnd), s = V() * (1.5 + 6 * w.rnd()); bit(w, [(x + u[0]) * R, R * 0.4, (z + u[2]) * R], [u[0] * s, Math.abs(u[1]) * s * 1.3 + V() * 2, u[2] * s], 0.07 + 0.07 * w.rnd(), pick(w, EMBER), 0.7 + 1.5 * w.rnd(), { glow: true }); }
        },
        // a heavy ball thrown in low from the left at a place
        throwAt(w, x, z) { const far = -26, long = 34, t = (x - far) * R / (long * V() * 0.45); solid(w, far * R, (z - 3) * R, 1.9, '#5b6470', { m: 60, life: 6, look: 'steel', y: 3.2 * R, vx: long * V() * 0.45, vz: 3 * R / t, vy: G * t / 2 - 2.2 * R / t }); },
        fountain(w, x, z, long = 420) { over(w, 0, long, () => { for (let i = 0; i < 8; i++) { const u = evenPair(w.rnd), s = V() * 1.15 * Math.sqrt(w.rnd()); bit(w, [x * R + u[0] * 0.3 * R, 0.4 * R, z * R + u[1] * 0.3 * R], [u[0] * s, V() * (4.5 + 0.6 * w.rnd()), u[1] * s], 0.16 + 0.12 * w.rnd(), pick(w, WATER), 2.6, { look: 'water' }); } }); },
        // a stream of sparks off a wheel, one way along the cloth
        sparks(w, x, z, long = 420) { over(w, 0, long, () => { for (let i = 0; i < 6; i++) { const u = evenWay(w.rnd), s = V() * (5 + 5 * w.rnd()); bit(w, [x * R, 2.6 * R, z * R], [s * (1 + 0.12 * u[0]), s * (0.22 + 0.16 * u[1]), s * 0.2 * u[2]], 0.05 + 0.04 * w.rnd(), pick(w, EMBER), 0.5 + 1.1 * w.rnd(), { glow: true }); } }); },
        // a shell goes up and, when it stops rising, opens evenly all round
        firework(w, x, z, cols) {
            const col = cols || pick(w, [['#ff6b6b', '#ffd0a8'], ['#6bb6ff', '#d6ecff'], ['#7dffb0', '#eaffd0'], ['#ffd45e', '#fff5cf'], ['#d58bff', '#ffd3f6']]);
            bit(w, [x * R, 0.2 * R, z * R], [V() * (w.rnd() - 0.5), V() * (4.1 + 0.8 * w.rnd()), V() * (w.rnd() - 0.5)], 0.16, '#ffe9b8', 9, { glow: true, pop(w, b) {
                if (w.say) w.say('pop', b.x, b.y, b.z, 1, col[0]);
                for (let i = 0; i < 130; i++) { const u = evenWay(w.rnd), s = V() * (i % 3 ? 4.2 : 2.5) * (0.92 + 0.16 * w.rnd()); bit(w, [b.x, b.y, b.z], [b.vx + u[0] * s, 0.9 * V() + u[1] * s, b.vz + u[2] * s], 0.08, col[i % 3 ? 0 : 1], 1.1 + 0.9 * w.rnd(), { glow: true, air: 0.08 }); } } });
        },
        hail(w, x, z, long = 420) { over(w, 0, long, (_, k) => { if (k % 2) return; const u = evenPair(w.rnd), d = 9 * Math.sqrt(w.rnd()); solid(w, (x + u[0] * d) * R, (z + u[1] * d) * R, 0.3 + 0.35 * w.rnd(), pick(w, ICE), { y: 26 * R, vy: -4 * V(), life: 3.4, look: 'ice' }); }); },
    };
    // what an effect is played among: balls that break, and posts that do not move
    const GLASS = ['#e3c33b', '#2f7fd0', '#d2452f', '#8a55c4', '#e0782a', '#2e9b67'];
    function heap(w, x, z, n = 3, col) { for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const r = 1.25; solid(w, (x + (i - (n - 1) / 2) * 1.76 * r) * R, (z + (j - (n - 1) / 2) * 2.03 * r + (i % 2 ? r : 0) - r / 2) * R, r, col || GLASS[Math.floor(w.rnd() * GLASS.length)], { brk: true, after: 4.5, look: 'glass' }); } }
    const post = (w, x, z, r, col = '#77808d') => solid(w, x * R, z * R, r, col, { fixed: true, look: 'post' });
    return { world, step, solid, bit, heap, post, over, touch, near, evenWay, FX };
})();
