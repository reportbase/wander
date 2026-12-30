// Aiming by the write (plans/aim-write.md): node run.mjs [n a kind] ; kinds run side by side in processes of their own
import fs from 'node:fs'; import vm from 'node:vm'; import { fork } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const KINDS = ['cut', 'bank', 'combo'], EXTRA = [0, 5], BUD = [1, 3, 5, 8, 12, 16], me = fileURLToPath(import.meta.url);
const NS = { cut: 200, bank: 48, combo: 200 }, ARMS = ['guess', 'fan', 'write', 'chord', 'both'], HEAD = ['pots', 'hand 0.8', 'hand 0.4', 'hand 0.15'];
if (process.argv[2] !== 'part') {
    const part = +(process.argv[2] || 1), CH = 8, jobs = [], sum = {}; let i = 0;   // (a share of the counts, for a quick look; each kind in eight draws of its own)
    for (const e of EXTRA) for (const k of KINDS) for (let c = 0; c < CH; c++) jobs.push([k, e, Math.max(1, Math.round(NS[k] * part / CH)), c]); jobs.sort((a, b) => (b[0] === 'bank') - (a[0] === 'bank'));
    await Promise.all([0, 1, 2].map(async () => { while (i < jobs.length) { const [k, e, n, c] = jobs[i++]; await new Promise(ok => fork(me, ['part', k, e, n, c]).on('message', m => { const S = sum[k + e] ||= []; S[c] = m; }).on('exit', ok)); } }));
    for (const e of EXTRA) for (const k of KINDS) { const S = sum[k + e], tot = f => S.reduce((a, m) => a + f(m), 0), N = tot(m => m.N);
        console.log(`${k}, ${e} balls more: ${N} kept of ${tot(m => m.tried)}; the fan pots in 41 and the write misses in 16: ${tot(m => m.lost)}, the other way about: ${tot(m => m.won)}; flights with no telling in the write's 16: ${tot(m => m.none)}\n  flights         ${BUD.map(b => String(b).padStart(4)).join('')}`);
        HEAD.forEach((h, q) => ARMS.forEach(a => console.log('  ' + (h + ' ' + a).padEnd(16) + BUD.map((_, j) => (100 * tot(m => m.res[a][j][q]) / N).toFixed(0).padStart(4)).join('')))); console.log(''); }
} else {
    const [, , , kind, ex, NN, ch] = process.argv, extra = +ex, N = +NN;
    const ctx = vm.createContext({ console, Math, Float32Array, Float64Array, performance });
    vm.runInContext(fs.readFileSync(new URL('../../pool-engine.js', import.meta.url), 'utf8'), ctx);
    const E = vm.runInContext('({R,LX,LZ,POCKETS,simulate,strikeOf,ballOf,MU_TIP})', ctx), { R, LX, LZ, POCKETS } = E, P = 18;
    let sd = 7919 * (KINDS.indexOf(kind) + 1) + 101 * extra + 1000003 * (100 + +ch); const rnd = () => { sd = (sd + 0x6D2B79F5) | 0; let t = Math.imul(sd ^ (sd >>> 15), 1 | sd); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
    const XL = LX / 2 - R - 0.15, ZL = LZ / 2 - R - 0.15, sub = (a, b) => [a[0] - b[0], a[1] - b[1]], dot = (a, b) => a[0] * b[0] + a[1] * b[1], crs = (a, b) => a[0] * b[1] - a[1] * b[0], len = a => Math.hypot(a[0], a[1]), uni = a => { const l = len(a) || 1; return [a[0] / l, a[1] / l]; };
    const mouth = k => { const [x, z] = POCKETS[k]; return [Math.sign(x) * Math.min(Math.abs(x), LX / 2 - 0.25), Math.sign(z) * (LZ / 2 - 0.25)]; };
    const RAILS = [[0, -LX / 2 + R], [0, LX / 2 - R], [1, -LZ / 2 + R], [1, LZ / 2 - R]], mirror = (p, r) => r[0] === 0 ? [2 * r[1] - p[0], p[1]] : [p[0], 2 * r[1] - p[1]];
    const ghost = (T, to) => { const n = uni(sub(to, T)); return [T[0] - 2 * R * n[0], T[1] - 2 * R * n[1]]; };
    const clear = (pts, a, b) => { const L = len(sub(b, a)), u = uni(sub(b, a)); return pts.every(o => { const w = sub(o, a), t = dot(w, u); return t < 0 || t > L || Math.abs(crs(u, w)) > 2 * R + 0.02; }); };
    const spot = () => [-XL + rnd() * 2 * XL, -ZL + rnd() * 2 * ZL];
    const turn = (u, s) => { const k = 1 / Math.sqrt(1 + s * s); return [k * (u[0] - s * u[1]), k * (u[1] + s * u[0])]; }, half = s => s / (1 + Math.sqrt(1 + s * s)), add = (s, t) => (s + t) / (1 - s * t);
    // a layout with its guess: the ball that is to go down (n), where, and which way its going turns as the aim turns (flip)
    function layout() { for (;;) {
        const pts = [spot(), spot()]; if (kind === 'combo') pts.push(spot()); for (let i = 0; i < extra; i++) pts.push(spot());
        if (pts.some((a, i) => pts.some((b, j) => j < i && len(sub(a, b)) < 2 * R + 0.05))) continue;
        const q = Math.floor(rnd() * 6), M = mouth(q), W = pts[0], T = pts[1], good = (a, g, to) => dot(uni(sub(g, a)), uni(sub(to, g))) >= 0.35; let G, rl = null, n = 1, flip = -1;
        if (kind === 'cut') { G = ghost(T, M); if (!good(W, G, M) || !clear(pts.slice(2), W, G) || !clear(pts.slice(2), T, M)) continue; }
        else if (kind === 'bank') { rl = RAILS[Math.floor(rnd() * 4)]; const M2 = mirror(M, rl); G = ghost(T, M2); flip = 1; if (!good(W, G, M2) || !clear(pts.slice(2), W, G)) continue;
            const d = sub(M2, T), k = (rl[1] - T[rl[0]]) / d[rl[0]]; if (!(k > 0 && k < 1)) continue; const hit = [T[0] + k * d[0], T[1] + k * d[1]]; if (Math.abs(hit[1 - rl[0]]) > (rl[0] ? XL : ZL) - 0.6 || !clear(pts.slice(2), T, hit) || !clear(pts.slice(2), hit, M)) continue; }
        else { const U = pts[2], g2 = ghost(U, M); n = 2; flip = 1; if (!good(T, g2, M) || len(sub(U, T)) > 5) continue; G = ghost(T, g2); if (!good(W, G, g2) || !clear(pts.slice(2), W, G) || !clear(pts.slice(3), T, g2) || !clear([T, ...pts.slice(3)], U, M)) continue; }
        if (Math.abs(G[0]) > LX / 2 - R || Math.abs(G[1]) > LZ / 2 - R) continue;
        return { pts, q, M, n, rl, flip, u: uni(sub(G, W)) }; } }
    // one flight: potted, and by how much the ball passed the pocket, signed so that + asks the aim to turn + (null: no telling)
    function fly(L, u) {
        const st = E.strikeOf(u, 0, 0, P, E.MU_TIP), s = E.simulate(L.pts.map((p, i) => E.ballOf(i, p[0], p[1])), st.u, st.speed, st.w, st.vy), at = i => L.pts[i];
        const pot = s.sunk.some(p => p.n === L.n && p.pocket === L.q) && !s.sunk.some(p => p.n === 0), side = (w, dir, p) => crs(dir, sub(p, w));   // + : p lies on the + side of the way
        if (!s.first || s.first.n !== 1) return { pot, m: s.first ? null : side(at(0), u, at(1)) };
        const c = s.contacts.find(c => c.a === 1 || c.b === 1), v1 = uni(c.a === 1 ? c.va : c.vb); let from = at(1), dir = v1, k0 = c;
        if (L.n === 2) { const c2 = s.contacts.find(c => (c.a === 1 && c.b === 2) || (c.a === 2 && c.b === 1)), hit = s.contacts.find(c => c.a === 2 || c.b === 2);
            if (!c2) return { pot, m: hit ? null : -side(from, v1, at(2)) }; if (hit !== c2) return { pot, m: null };   // (ball 1 has to turn + : the aim turns −)
            from = at(2); dir = uni(c2.a === 2 ? c2.va : c2.vb); }
        if (L.rl) { const h = s.cushions.find(x => x.n === 1), i = h && Math.ceil(h.t * 60) + 1, f = i && s.frames[i]; if (!f || !(f[2] === f[2])) return { pot, m: null };
            if (Math.abs((L.rl[0] ? f[3] : f[2]) - L.rl[1]) > 2) return { pot, m: null };
            // its way curves after the cushion: the side is told where it passes nearest the pocket, before it next meets a cushion, a ball or a pocket
            const h2 = s.cushions.filter(x => x.n === 1)[1], c2 = s.contacts.find(x => x.t > h.t && (x.a === 1 || x.b === 1)), d2 = s.sunk.find(x => x.n === 1), end = Math.min(s.frames.length - 1, Math.floor(60 * Math.min(h2 ? h2.t : 99, c2 ? c2.t : 99, d2 ? d2.t : 99)));
            let bj = i, bd = Infinity; for (let j = i; j <= end; j++) { const p = s.frames[j], d = Math.hypot(p[2] - L.M[0], p[3] - L.M[1]); if (d < bd) { bd = d; bj = j; } }
            let k = Math.max(i, bj - 3); if (bj - k < 2) { k = i; bj = Math.min(i + 3, end); } const e = s.frames[bj], b = s.frames[k]; if (!(e[2] === e[2]) || bj <= k || len([e[2] - b[2], e[3] - b[3]]) < 1e-6) return { pot, m: null };
            from = [e[2], e[3]]; dir = uni(sub(from, [b[2], b[3]])); }
        return { pot, m: L.flip * side(from, dir, L.M) }; }
    const arms = {
        guess: () => 0,
        fan: (f, b) => { const st = 0.18 * Math.PI / 180; for (let k = 0; k < Math.min(b, 41); k++) { const s = (k % 2 ? 1 : -1) * Math.ceil(k / 2) * st; if (f(s).pot) return s; } return 0; },
        write: (f, b) => search(f, b, (a, c) => add(a.s, half(add(c.s, -a.s)))),
        chord: (f, b) => search(f, b, (a, c) => add(a.s, add(c.s, -a.s) * a.m / (a.m - c.m)), true),
        both: (f, b) => { let n = 0, got = null; const seen = new Set(), g = s => { const r = f(s); if (!seen.has(s)) { seen.add(s); n++; if (r.pot && got === null) got = s; } return r; };
            let h = 0; for (let k = 1; k <= Math.min(5, b); k++) { const was = h; h = arms.write(g, k); if (n > b) return was; if (seen.has(h) && f(h).pot) return h; }
            const st = 0.18 * Math.PI / 180; for (let k = 0; n < b && k < 41; k++) { const s = add(h, (k % 2 ? 1 : -1) * Math.ceil(k / 2) * st); if (g(s).pot) return s; } return got === null ? h : got; } };
    function search(f, b, next, amt) {
        let n = 1, a = { s: 0, m: f(0).m }, c = null, w = 1 / 64; if (!a.m) return 0; const sg = Math.sign(a.m);
        while (n < b) { const s = sg * w, r = f(s); n++; if (r.m === null || r.m === undefined) return a.s; if (Math.sign(r.m) === sg) { a = { s, m: r.m }; w = add(w, w); if (w > 1) return a.s; } else { c = { s, m: r.m }; break; } }
        if (!c) return a.s;
        let h = next(a, c), last = 0; while (n < b) { const r = f(h); n++; if (r.m === null || !r.m) return h;
            if (Math.sign(r.m) === sg) { a = { s: h, m: r.m }; if (amt && last === 1) c.m /= 2; last = 1; } else { c = { s: h, m: r.m }; if (amt && last === 2) a.m /= 2; last = 2; }
            h = next(a, c); }
        return h; }
    const GR = 0.001, res = {}; for (const a in arms) res[a] = BUD.map(() => [0, 0, 0, 0]); let kept = 0, tried = 0, lost = 0, won = 0, none = 0;
    while (kept < N) { const L = layout(); tried++; const mem = new Map(), at = s => { if (!mem.has(s)) mem.set(s, fly(L, turn(L.u, s))); return mem.get(s); };
        // the scan: within 0.12 of the guess, coarse first, for a layout that can be potted; then wider, for the hand's error
        const row = new Map(), ok = i => { if (!row.has(i)) row.set(i, fly(L, turn(L.u, i * GR)).pot); return row.get(i); };
        let any = false; for (let i = -120; i <= 120 && !any; i += 2) any = ok(i); if (!any) continue; kept++;
        const chance = s => [0.8, 0.4, 0.15].map(e => { const g = e * Math.PI / 180; let p = 0, q = 0; for (let k = -30; k <= 30; k++) { const w = Math.exp(-(k * k) / 200); q += w; if (ok(Math.round((s + k / 10 * g) / GR))) p += w; } return p / q; });
        for (const a in arms) BUD.forEach((b, j) => { const s = arms[a](at, b), r = [at(s).pot ? 1 : 0, ...chance(s)]; r.forEach((v, k) => res[a][j][k] += v); });
        const w = at(arms.write(at, 16)).pot, f41 = at(arms.fan(at, 41)).pot; if (!w && f41) lost++; if (w && !f41) won++; arms.write(s => { const r = at(s); if (r.m === null) none++; return r; }, 16); }
    process.send({ N, tried, lost, won, none, res }, () => process.exit());
}
