// Placing the white by the share (plans/place-white.md): node run.mjs [n a kind] [seed]; three processes, a kind each
import fs from 'node:fs'; import vm from 'node:vm'; import { fork } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const BUD = [1, 2, 4, 8, 16], ARMS = ['look', 'near', 'share', 'even', 'both'], KIND = ['no cushion', 'one cushion', 'two or more'], me = fileURLToPath(import.meta.url);
if (process.argv[2] !== 'part') {
    const n = +(process.argv[2] || 200), seed = +(process.argv[3] || 1), win = +(process.argv[4] || 2);   // (win: done within so many balls' widths)
    const out = await Promise.all([0, 1, 2].map(k => new Promise(ok => fork(me, ['part', k, n, seed, win]).on('message', ok))));
    out.forEach((m, k) => { console.log(`${KIND[k]}: ${m.N} places; done in 100, by flights ${BUD.join(', ')}; then the middle miss in balls' widths`);
        for (const a of ARMS) console.log('  ' + a.padEnd(7) + m.res[a].map(r => String(Math.round(100 * r.done / m.N)).padStart(5)).join('') + '    ' + m.res[a].map(r => r.mid.toFixed(2).padStart(6)).join('')); });
} else {
    const [, , , kind, NN, seed, win] = process.argv, N = +NN, ctx = vm.createContext({ console, Math, Float32Array, Float64Array, performance });
    vm.runInContext(fs.readFileSync(new URL('../../pool-engine.js', import.meta.url), 'utf8'), ctx);
    const E = vm.runInContext('({R,LX,LZ,POCKETS,simulate,strikeOf,ballOf,MU_TIP,MU,MU_S,E_BALL})', ctx), { R, LX, LZ, POCKETS, MU, MU_S } = E;
    let sd = 7919 * (+kind + 1) + 1000003 * +seed; const rnd = () => { sd = (sd + 0x6D2B79F5) | 0; let t = Math.imul(sd ^ (sd >>> 15), 1 | sd); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
    const P0 = 8, P1 = 34, T0 = -0.5, T1 = 0.6, BX = LX / 2 - R, BZ = LZ / 2 - R, C = 0.75;   // (C: what a cushion gives back, put in)
    const len = a => Math.hypot(a[0], a[1]), uni = a => { const l = len(a) || 1; return [a[0] / l, a[1] / l]; }, dot = (a, b) => a[0] * b[0] + a[1] * b[1], sub = (a, b) => [a[0] - b[0], a[1] - b[1]];
    const mouth = k => { const [x, z] = POCKETS[k]; return [Math.sign(x) * Math.min(Math.abs(x), LX / 2 - 0.25), Math.sign(z) * (LZ / 2 - 0.25)]; };
    const fly = (L, p, t) => { const st = E.strikeOf(L.u, 0, t, p, E.MU_TIP), s = E.simulate(L.B.map((q, i) => E.ballOf(i, q[0], q[1])), st.u, st.speed, st.w, st.vy), w = s.final[0], hit = s.contacts[0];
        return { ok: s.sunk.some(q => q.n === 1 && q.pocket === L.q) && !s.sunk.some(q => q.n === 0) && !w.sunk && !w.off, at: [w.x, w.z], c: hit ? s.cushions.filter(x => x.n === 0 && x.t > hit.t).length : -1 }; };
    // the closed form: v the going, q the roll as a going (v = q rolls). Speed and roll at the ball, along the aim
    function toBall(L, p, t) { const st = E.strikeOf(L.u, 0, t, p, E.MU_TIP); let v = st.speed, q = dot([-st.w[2] * R, st.w[0] * R], L.u), s = L.d; const u = v - q, T = Math.abs(u) / (3.5 * MU_S), g = -Math.sign(u) * MU_S;
        const way = v * T + g * T * T / 2; if (way < s) { v += g * T; const v2 = v * v - 2 * MU * (s - way); return v2 > 0 ? [Math.sqrt(v2), Math.sqrt(v2)] : null; }
        const v2 = v * v + 2 * g * s; const v1 = Math.sqrt(Math.max(0, v2)), dt = (v1 - v) / g; return [v1, q - 2.5 * g * dt]; }
    function place(L, p, t, even) { const h = toBall(L, p, t); if (!h) return null; const [v, q] = h, a = even ? 0.5 : L.a, b = 1 - a, k = (1 - E.E_BALL) / 2 * Math.sqrt(a) * v, m = Math.sqrt(b) * v;
        let V = [m * L.n[0] + k * L.g[0], m * L.n[1] + k * L.g[1]], Q = [q * L.u[0], q * L.u[1]], X = L.G.slice();
        for (let i = 0; i < 12; i++) { const S = sub(V, Q), us = len(S), slide = us > 1e-6; let A, T;
            if (slide) { A = [-MU_S * S[0] / us, -MU_S * S[1] / us]; T = us / (3.5 * MU_S); } else { const s = len(V); if (s < 1e-6) break; A = [-MU * V[0] / s, -MU * V[1] / s]; T = s / MU; }
            let hit = -1, tm = T; for (const j of [0, 1]) for (const w of [-1, 1]) { const lim = w * (j ? BZ : BX), aa = A[j] / 2, bb = V[j], cc = X[j] - lim, D = bb * bb - 4 * aa * cc; if (D < 0) continue;
                for (const r of Math.abs(aa) < 1e-9 ? [-cc / bb] : [(-bb - Math.sqrt(D)) / 2 / aa, (-bb + Math.sqrt(D)) / 2 / aa]) if (r > 1e-9 && r < tm && (V[j] + A[j] * r) * w > 0) { tm = r; hit = j; } }
            X = [X[0] + V[0] * tm + A[0] * tm * tm / 2, X[1] + V[1] * tm + A[1] * tm * tm / 2]; V = [V[0] + A[0] * tm, V[1] + A[1] * tm]; if (slide) Q = [Q[0] - 2.5 * A[0] * tm, Q[1] - 2.5 * A[1] * tm]; else Q = V.slice();
            if (hit >= 0) V[hit] *= -C; else if (slide) Q = V.slice(); else break; }
        return X; }
    // the guesses for a place, best first: a coarse net over power and height, its hollows made finer
    const NP = 40, NT = 23, pn = i => P0 * Math.pow(P1 / P0, i / (NP - 1)), tn = j => T0 + (T1 - T0) * j / (NT - 1);
    const net = (L, even) => { const F = []; for (let i = 0; i < NP; i++) for (let j = 0; j < NT; j++) F.push(place(L, pn(i), tn(j), even)); return F; };
    function guesses(L, F, W, even) { const D = F.map(x => x ? len(sub(x, W)) : 1e9), out = [];
        for (let i = 0; i < NP; i++) for (let j = 0; j < NT; j++) { const d = D[i * NT + j]; let low = d < 4; for (let a = -1; a < 2 && low; a++) for (let b = -1; b < 2; b++) { const x = i + a, y = j + b; if (x >= 0 && y >= 0 && x < NP && y < NT && D[x * NT + y] < d) low = false; }
            if (low) out.push({ i, j, d }); }
        return out.sort((a, b) => a.d - b.d).slice(0, 6).map(o => fine(L, W, even, o.i, o.j)).sort((a, b) => a.d - b.d); }
    function fine(L, W, even, i, j, si = 0.5, sj = 0.5) { const f = (i, j) => { const x = place(L, pn(i), tn(j), even); return x ? len(sub(x, W)) : 1e9; }; let d = f(i, j);
        while (si > 0.01) { let got = false; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [-1, -1], [1, -1], [-1, 1]]) { const x = Math.max(0, Math.min(NP - 1, i + a * si)), y = Math.max(0, Math.min(NT - 1, j + b * sj)), e = f(x, y); if (e < d) { d = e; i = x; j = y; got = true; } } if (!got) { si /= 2; sj /= 2; } }
        return { i, j, d, p: pn(i), t: tn(j) }; }
    const hal = (i, b) => { let f = 1, r = 0; while (i) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; }, miss = (r, W) => r.ok ? len(sub(r.at, W)) : 99, near4 = 2 * R * +win;
    // each arm: the misses of its flights in turn (it stops when done)
    const arms = {
        look(L, W, n) { const o = []; for (let k = 1; k <= n && !(o.at(-1) <= near4); k++) o.push(miss(fly(L, P0 * Math.pow(P1 / P0, hal(k, 2)), T0 + (T1 - T0) * hal(k, 3)), W)); return o; },
        near(L, W, n) { const o = []; let best = [0.5, 0.5], bd = 1e9; const go = x => { const m = miss(fly(L, P0 * Math.pow(P1 / P0, x[0]), T0 + (T1 - T0) * x[1]), W); o.push(m); if (m < bd) { bd = m; best = x; return true; } return false; };
            const h = Math.ceil(n / 2); for (let k = 1; k <= h && bd > near4; k++) go([hal(k, 2), hal(k, 3)]); let s = 0.35 / Math.sqrt(h);
            for (let k = h; k < n && bd > near4; k++) { const a = 2 * Math.PI * hal(k, 2), x = [best[0] + s * Math.cos(a), best[1] + s * Math.sin(a)].map(v => Math.max(0, Math.min(1, v))); if (!go(x)) s *= 0.85; } return o; },
        share(L, W, n, even = false, tried = []) { const F = net(L, even), G = guesses(L, F, W, even), o = [], done = () => o.at(-1) <= near4;
            for (const g0 of G) { let g = g0, aim = W, bd = 1e9, bad = 0; while (o.length < n && !done() && bad < 3) { const r = fly(L, g.p, g.t), m = miss(r, W); o.push(m); tried.push([g.i / (NP - 1), g.j / (NT - 1)]); if (m < bd - 0.1) { bd = m; bad = 0; } else bad++; if (!r.ok) break;
                aim = [aim[0] + W[0] - r.at[0], aim[1] + W[1] - r.at[1]].map((v, j) => Math.max(-(j ? BZ : BX), Math.min(j ? BZ : BX, v))); g = fine(L, aim, even, g.i, g.j, 1, 1); } if (o.length >= n || done()) break; }
            return o; },
        both(L, W, n) { const tried = [], o = arms.share(L, W, Math.min(n, 4), false, tried); let bd = Math.min(...o), best = tried[o.indexOf(bd)] || [0.5, 0.5], s = o.length ? 0.12 : 0.35;   // (no guess at all: from the middle)
            for (let k = 1; o.length < n && bd > near4; k++) { const a = 2 * Math.PI * hal(k, 2), x = [best[0] + s * Math.cos(a), best[1] + s * Math.sin(a)].map(v => Math.max(0, Math.min(1, v))), m = miss(fly(L, P0 * Math.pow(P1 / P0, x[0]), T0 + (T1 - T0) * x[1]), W); o.push(m); if (m < bd) { bd = m; best = x; } else s *= 0.85; }
            return o; },
        even(L, W, n) { return arms.share(L, W, n, true); } };
    const res = {}; for (const a of ARMS) res[a] = BUD.map(() => ({ done: 0, m: [] })); let kept = 0;
    while (kept < N) { const W = [(rnd() * 2 - 1) * (BX - 0.2), (rnd() * 2 - 1) * (BZ - 0.2)], T = [(rnd() * 2 - 1) * (BX - 0.2), (rnd() * 2 - 1) * (BZ - 0.2)], q = Math.floor(rnd() * 6), g = uni(sub(mouth(q), T)), G = [T[0] - 2 * R * g[0], T[1] - 2 * R * g[1]], w = sub(G, W), d = len(w), u = uni(w), c = dot(u, g);
        const p = P0 + rnd() * (P1 - P0), t = T0 + rnd() * (T1 - T0); if (c < 0.35 || d < 1 || Math.abs(G[0]) > BX || Math.abs(G[1]) > BZ) continue;
        const n = uni([u[0] - c * g[0], u[1] - c * g[1]]), L = { B: [W, T], q, u, d, g, G, n, a: c * c }, r = fly(L, p, t); if (!r.ok || r.c < 0 || Math.min(2, r.c) !== +kind) continue; kept++;
        for (const a of ARMS) BUD.forEach((b, i) => { const o = arms[a](L, r.at, b), m = Math.min(99, ...o); res[a][i].m.push(m / (2 * R)); if (m <= near4) res[a][i].done++; }); }
    for (const a of ARMS) for (const r of res[a]) { r.m.sort((x, y) => x - y); r.mid = r.m[r.m.length >> 1]; delete r.m; }
    process.send({ N, res }, () => process.exit());
}
