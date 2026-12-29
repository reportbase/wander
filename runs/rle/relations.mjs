// RLE runs 2 and 3 (plans/rle-plan.md): a pool shot played on relations only. Nothing here is a length, a speed, a mass or a time in a unit.
// The state: z[i][j], w[i][j] how every two things stand and how that changes (thing 0 the table, i < j), e[i] how a ball's
// face turns, k[i] its size, all against one link of the table's and the white's rate at the strike; N the cloth's pull against the going.
// Run 3: y[i] how high a ball stands above the table and u[i] how fast that rises, against the same link and rate; off the cloth it falls at N.
const div = (a, b) => { const n = b[0] * b[0] + b[1] * b[1]; return [(a[0] * b[0] + a[1] * b[1]) / n, (a[1] * b[0] - a[0] * b[1]) / n]; };
const dot = (a, b) => a[0] * b[0] + a[1] * b[1], len = a => Math.sqrt(dot(a, a));

/* from a scene in amounts to the state. sc: { G, marks: [A, B], tableV, segs, noses, holes, ref, balls: [{ n, p, v, w: [x, y, z], r }], ratio };
   the white is balls[0]. Whatever the whole is doing falls out here. */
export function relationsOf(sc) {
    const O = sc.marks[0], K = [sc.marks[1][0] - O[0], sc.marks[1][1] - O[1]], L = len(K), un = [K[0] / L, K[1] / L];
    const V = Math.hypot(sc.balls[0].v[0] - sc.tableV[0], sc.balls[0].v[1] - sc.tableV[1]);
    const at = p => div([p[0] - O[0], p[1] - O[1]], K), face = u => div(u, un), going = (u, v) => face([(u[0] - v[0]) / V, (u[1] - v[1]) / V]);
    const things = [{ p: O, v: sc.tableV }, ...sc.balls], n = things.length, z = [], w = [];
    for (let i = 0; i < n; i++) { z.push([]); w.push([]); for (let j = 0; j < n; j++) if (j > i) {
        z[i][j] = div([things[j].p[0] - things[i].p[0], things[j].p[1] - things[i].p[1]], K); w[i][j] = going(things[j].v, things[i].v); } }
    const e = [null, ...sc.balls.map(b => { const f = face([b.w[0] * b.r / V, b.w[2] * b.r / V]); return [f[0], b.w[1] * b.r / V, f[1]]; })];
    return { z, w, e, k: [null, ...sc.balls.map(b => b.r / L)], y: [0, ...sc.balls.map(b => (b.y || 0) / L)], u: [0, ...sc.balls.map(b => (b.vy || 0) / V)], N: sc.G * L / (V * V), name: [null, ...sc.balls.map(b => b.n)], c: sc.ratio,
             table: { ref: sc.ref / L, sides: (sc.sides || []).map(s => ({ p: at(s.p), o: face(s.o) })), segs: sc.segs.map(s => ({ p: at(s.p), q: at(s.q), o: face(s.o), whole: !!s.whole })), noses: sc.noses.map(s => ({ c: at(s.c), k: s.r / L })), holes: sc.holes.map(s => ({ c: at(s.c), k: s.r / L, name: s.name })) } };
}

const pev = (c, x) => { let s = 0; for (let i = c.length - 1; i >= 0; i--) s = s * x + c[i]; return s; }, pder = c => c.slice(1).map((v, i) => v * (i + 1));
function roots(c, a, b) {
    c = c.slice(); while (c.length > 1 && c[c.length - 1] === 0) c.pop();
    if (c.length <= 1) return [];
    if (c.length === 2) { const r = -c[0] / c[1]; return r >= a && r <= b ? [r] : []; }
    const pts = [a, ...roots(pder(c), a, b), b], out = [];
    for (let i = 0; i < pts.length - 1; i++) { let lo = pts[i], hi = pts[i + 1]; const fl = pev(c, lo), fh = pev(c, hi);
        if (fl === 0) { out.push(lo); continue; } if (fl * fh > 0) continue;
        for (let q = 0; q < 200; q++) { const m = (lo + hi) / 2; if (m <= lo || m >= hi) break; if ((pev(c, m) < 0) === (fl < 0)) lo = m; else hi = m; }
        out.push(hi); }
    return out;
}
const quart = (P, Q, A, c2) => [dot(P, P) - c2, 2 * dot(P, Q), dot(Q, Q) + 2 * dot(P, A), 2 * dot(Q, A), dot(A, A)];

// TBT run 2 (29 Dec 2026, plans/tbt-plan.md): c.together takes the contacts of one moment all at once (Smith and others 2012), c.press and
// c.sink are the pool engine's rule for a ball leaning on another; without them it plays as RLE's runs did. peek(z, w, e) sees each round
export function play(S0, watch, peek) {
    const S = structuredClone(S0), { z, w, e, k, y, u: up, N, c, table: T, name } = S, n = k.length, out = k.map(() => false), log = [];
    const t0 = Math.sqrt(T.ref / N), v0 = Math.sqrt(T.ref * N), TOL = 1e-12 * t0, EPS = c.eps * v0;   // the thing's own pace, for the thresholds
    const muS = c.slide * N, mu = c.roll * N, muSp = c.spin * N;
    const nose = c.cushH * T.ref, high = i => y[i] > 0 || up[i] > 0, yAt = (i, t) => high(i) ? y[i] + up[i] * t - N * t * t / 2 : 0;
    // when a ball in the air next comes down through a height, if it does
    const down = (i, h) => { const q = up[i] * up[i] + 2 * N * (y[i] - h); return y[i] > h || (up[i] > 0 && q > 0) ? (up[i] + Math.sqrt(q)) / N : Infinity; };
    const shift = (i, d) => { for (let m = 0; m < n; m++) { if (m === i || out[m]) continue; const q = m < i ? z[m][i] : z[i][m], s = m < i ? 1 : -1; q[0] += s * d[0]; q[1] += s * d[1]; } };
    const live = i => i > 0 && !out[i], tell = (i, d) => { for (let m = 0; m < n; m++) { if (m === i || out[m]) continue; const q = m < i ? w[m][i] : w[i][m], s = m < i ? 1 : -1; q[0] += s * d[0]; q[1] += s * d[1]; } };
    const slip = i => [w[0][i][0] + e[i][2], w[0][i][1] - e[i][0]];
    const motion = i => { const still = { ph: 'still', a: [0, 0], T: Infinity }; if (!live(i)) return still;
        if (high(i)) return { ph: 'air', a: [0, 0], T: down(i, 0) };
        const u = slip(i), us = len(u); if (us > EPS) return { ph: 'slide', a: [-muS * u[0] / us, -muS * u[1] / us], T: us / (3.5 * muS) };
        const s = len(w[0][i]); return s > 0 ? { ph: 'roll', a: [-mu * w[0][i][0] / s, -mu * w[0][i][1] / s], T: s / mu } : still; };
    function touch(i, j) {   // a + b = 1: the push along z itself, each side's part by the masses' ratio, no root; then the grip
        const Z = z[i][j], W = w[i][j], zz = dot(Z, Z), cl = dot(Z, W); if (!(cl < 0)) return;
        const m = (k[j] / k[i]) ** 3, fi = m / (1 + m), fj = 1 / (1 + m), g = (1 + c.eBall) * cl / zz;
        // the faces' slide where they touch: across the line, and upright. Their own ratio to the closing sets the grip
        const l = Math.sqrt(zz), nx = Z[0] / l, nz = Z[1] / l, tx = nz, tz = -nx;
        const s = -(W[0] * tx + W[1] * tz) + e[i][1] + e[j][1], sv = e[i][2] * nx - e[i][0] * nz + e[j][2] * nx - e[j][0] * nz, ss = Math.hypot(s, sv);
        const J = -g * l * fi;   // the push on i, over its mass
        log.push(['ball', name[i], name[j]].join(' '));
        tell(i, [g * fi * Z[0], g * fi * Z[1]]); tell(j, [-g * fj * Z[0], -g * fj * Z[1]]);
        if (ss > EPS) {
            const q = (3.5 * s * s + 2.5 * sv * sv) / (ss * ss), grip = c.gripA + c.gripB * Math.exp(-c.gripC * ss / v0), F = Math.min(grip * J, ss / (q * (1 + 1 / m))), Ft = F * s / ss, Fv = F * sv / ss;
            tell(i, [-Ft * tx, -Ft * tz]); tell(j, [Ft * tx / m, Ft * tz / m]);
            e[i][1] -= 2.5 * Ft; e[j][1] -= 2.5 * Ft / m;
            e[i][0] += 2.5 * Fv * nz; e[i][2] -= 2.5 * Fv * nx; e[j][0] += 2.5 * Fv * nz / m; e[j][2] -= 2.5 * Fv * nx / m;
        }
    }
    function aloft(i, j) {   // one of them off the cloth: the same a + b = 1 with the height in it, the push along z in three parts, no grip
        const Z = [...z[i][j], y[j] - y[i]], W = [...w[i][j], up[j] - up[i]], d3 = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cl = d3(Z, W); if (!(cl < 0)) return;
        const m = (k[j] / k[i]) ** 3, g = (1 + c.eBall) * cl / d3(Z, Z), gi = g * m / (1 + m), gj = -g / (1 + m);
        log.push(['ball', name[i], name[j]].join(' ')); tell(i, [gi * Z[0], gi * Z[1]]); tell(j, [gj * Z[0], gj * Z[1]]);
        if (y[i] > 0 || gi * Z[2] > 0) up[i] += gi * Z[2]; if (y[j] > 0 || gj * Z[2] > 0) up[j] += gj * Z[2];   // the slate takes a push down
    }
    function together(P) {   // every closing pair of a moment: pushes, none pulling, that together stop them, then eBall as far again; then each pair's grip
        const C = P.map(([i, j]) => { const air = y[i] > 0 || y[j] > 0, Z = [...z[i][j], air ? y[j] - y[i] : 0], W = [...w[i][j], air ? up[j] - up[i] : 0], l = Math.hypot(...Z), m = (k[j] / k[i]) ** 3;
            return { i, j, air, m, n: Z.map(a => a / l), W, g: 0 }; }).filter(a => a.n[0] * a.W[0] + a.n[1] * a.W[1] + a.n[2] * a.W[2] < -EPS);
        if (!C.length) return; const M3 = i => (k[i] / k[1]) ** 3, d3 = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], g = {};
        for (const a of C) for (const i of [a.i, a.j]) g[i] = [0, 0, 0];   // what the pushes change each ball's going by
        for (let r = 0; r < 100000; r++) { let d = 0; for (const a of C) { const A = g[a.i], B = g[a.j], mi = 1 / M3(a.i), mj = 1 / M3(a.j);
            const cl = d3(a.n, a.W) + d3(a.n, B) - d3(a.n, A), q = Math.max(0, a.g - cl / (mi + mj)), x = q - a.g; a.g = q; d = Math.max(d, Math.abs(x));
            for (let h = 0; h < 3; h++) { A[h] -= x * mi * a.n[h]; B[h] += x * mj * a.n[h]; } } if (d < 1e-3 * EPS) break; }
        const F = []; for (const a of C) { a.J = (1 + c.eBall) * a.g / M3(a.i);   // the push on i, over its mass
            log.push(['ball', name[a.i], name[a.j]].join(' ')); if (a.air || !(a.J > 0)) continue;
            const { i, j, m } = a, [nx, nz] = a.n, tx = nz, tz = -nx, s = -(a.W[0] * tx + a.W[1] * tz) + e[i][1] + e[j][1], sv = e[i][2] * nx - e[i][0] * nz + e[j][2] * nx - e[j][0] * nz, ss = Math.hypot(s, sv);
            if (ss > EPS) { const q = (3.5 * s * s + 2.5 * sv * sv) / (ss * ss), f = Math.min((c.gripA + c.gripB * Math.exp(-c.gripC * ss / v0)) * a.J, ss / (q * (1 + 1 / m))); F.push([i, j, m, nx, nz, f * s / ss, f * sv / ss]); } }
        for (const i in g) { const d = g[i].map(a => a * (1 + c.eBall)); tell(+i, d); if (y[i] > 0 || d[2] > 0) up[i] += d[2]; }
        for (const [i, j, m, nx, nz, Ft, Fv] of F) { tell(i, [-Ft * nz, Ft * nx]); tell(j, [Ft * nz / m, -Ft * nx / m]); e[i][1] -= 2.5 * Ft; e[j][1] -= 2.5 * Ft / m;
            e[i][0] += 2.5 * Fv * nz; e[i][2] -= 2.5 * Fv * nx; e[j][0] += 2.5 * Fv * nz / m; e[j][2] -= 2.5 * Fv * nx / m; }
    }
    function cushion(i, o) {   // Han's, in rates of the ball's own mass: his R and ω only ever come together, as e
        const v = w[0][i], E = e[i], sm = c.cushH - 1, sr = c.cushH * T.ref / k[i] - 1, sh = Math.abs(sr) > sm * 1.000001 ? Math.sign(sr) * sm : sr, ch = Math.sqrt(1 - sh * sh), t = [o[1], -o[0]];
        const vX = dot(v, o), vY = dot(v, t), eX = E[0] * o[0] + E[2] * o[1], eY = E[0] * t[0] + E[2] * t[1], eZ = E[1];
        const sx = vX * sh - (y[i] > 0 ? up[i] : 0) * ch + eY, sy = -vY - eZ * ch + eX * sh, P = (1 + c.eRail) * vX * ch, s0 = Math.hypot(sx, sy);
        const stick = s0 / 3.5 <= c.muRail * P, px = stick ? sx / 3.5 : c.muRail * P * sx / s0, py = stick ? sy / 3.5 : c.muRail * P * sy / s0;
        const dX = -px * sh - P * ch, dZ = px * ch - P * sh;
        tell(i, [dX * o[0] + py * t[0], dX * o[1] + py * t[1]]);
        const fX = eX - 2.5 * py * sh, fY = eY + 2.5 * (dX * sh - dZ * ch); E[0] = fX * o[0] + fY * t[0]; E[2] = fX * o[1] + fY * t[1]; E[1] = eZ + 2.5 * py * ch;
        log.push('rail ' + name[i]);
    }
    let step = 0; for (; step < (c.most || 20000); step++) {
        const M = k.map((_, i) => motion(i)), mv = M.map(m => m.ph !== 'still'); let Tm = Infinity; for (const m of M) Tm = Math.min(Tm, m.T);
        if (!isFinite(Tm)) break;
        let best = Tm, found = []; const ask = (t, x) => { if (t < best - TOL) { best = t; found = [x]; } else if (t <= best + TOL) found.push(x); };
        const meets = (P, Q, A, r, x, ok, H) => { const p = quart(P, Q, A, r * r); if (H) { const h = quart([H[0], 0], [H[1], 0], [H[2], 0], 0); for (let q = 0; q < 5; q++) p[q] += h[q]; } if (p[0] <= 1e-12 * r * r) { 
                if (c.press && x.ball) { if (p[1] < -2 * EPS * r) return ask(0, x);   // touching: as the pool engine asks it
                    const back = q => roots(q, 0, Math.min(best + TOL, Tm)).find(t => pev(pder(q), t) < 0), b = back(p), t = b !== undefined && pev(pder(p), b) < -2 * c.press * v0 * r ? b : back([p[0] + 2 * c.sink * r * r, ...p.slice(1)]);
                    if (t !== undefined) ask(t, x); return; }
                if (p[1] < 0 && (!ok || ok(0))) ask(0, x); return; }
            const tm = Math.min(best + TOL, Tm), reach = len(Q) * tm + len(A) * tm * tm; if (!H && len(P) - r > reach * 1.000001) return;
            for (const t of roots(p, 0, tm)) if (pev(pder(p), t) < 0) { if (!ok || ok(t)) ask(t, x); break; } };
        for (let i = 1; i < n; i++) { if (!live(i)) continue;
            for (let j = i + 1; j < n; j++) if (live(j) && (mv[i] || mv[j])) meets(z[i][j], w[i][j], [(M[j].a[0] - M[i].a[0]) / 2, (M[j].a[1] - M[i].a[1]) / 2], k[i] + k[j], { ball: [i, j] }, null,
                high(i) || high(j) ? [y[j] - y[i], up[j] - up[i], (N * high(i) - N * high(j)) / 2] : null);
            if (!mv[i]) continue;
            const air = high(i), low = air ? t => yAt(i, t) <= nose : null, deep = air ? t => yAt(i, t) <= 0.3 * k[i] : null;
            if (air) { ask(down(i, nose), { lev: nose, i }); ask(down(i, 0.3 * k[i]), { lev: 0.3 * k[i], i });
                for (const s of T.sides) { const g = [(s.p[0] - z[0][i][0]) * s.o[0] + (s.p[1] - z[0][i][1]) * s.o[1] + k[i], -dot(w[0][i], s.o)]; if (g[1] < 0) { const t = Math.max(0, -g[0] / g[1]); if (yAt(i, t) > nose) ask(t, { off: true, i }); } } }
            const X = z[0][i], v = w[0][i], A = [M[i].a[0] / 2, M[i].a[1] / 2];
            for (const s of T.sides) { const g = [(s.p[0] - X[0]) * s.o[0] + (s.p[1] - X[1]) * s.o[1] + (c.gone || Infinity) * T.ref, -dot(v, s.o), -dot(A, s.o)]; if (!isFinite(g[0])) break;   // past any pocket: off at any height
                if (g[0] <= 0) { if (g[1] < 0) ask(0, { off: true, i }); } else for (const t of roots(g, 0, Math.min(best + TOL, Tm))) if (pev(pder(g), t) < 0) { ask(t, { off: true, i }); break; } }
            for (const s of T.segs) { const o = s.o, d = [s.q[0] - s.p[0], s.q[1] - s.p[1]], g = [(s.p[0] - X[0]) * o[0] + (s.p[1] - X[1]) * o[1] - k[i], -dot(v, o), -dot(A, o)];
                const on = t => { const a = ((X[0] + v[0] * t + A[0] * t * t - s.p[0]) * d[0] + (X[1] + v[1] * t + A[1] * t * t - s.p[1]) * d[1]) / dot(d, d); return s.whole || (a >= 0 && a <= 1); };
                if (g[0] <= 1e-12 * T.ref) { if (g[1] < 0 && g[0] > -k[i] && on(0) && (!low || low(0))) ask(0, { i, o }); }
                else for (const t of roots(g, 0, Math.min(best + TOL, Tm))) if (pev(pder(g), t) < 0) { if (on(t) && (!low || low(t))) ask(t, { i, o }); break; }
                if (!s.whole) for (const p of [s.p, s.q]) meets([X[0] - p[0], X[1] - p[1]], v, A, k[i], { i, p }, low); }
            for (const s of T.noses) meets([X[0] - s.c[0], X[1] - s.c[1]], v, A, k[i] + s.k, { i, p: s.c }, low);
            for (const h of T.holes) { const P = [X[0] - h.c[0], X[1] - h.c[1]]; if (dot(P, P) < h.k * h.k) { if (!deep || deep(0)) ask(0, { hole: h, i }); } else meets(P, v, A, h.k, { hole: h, i }, deep); }
        }
        const t = best;
        for (let i = 0; i < n; i++) if (!out[i]) for (let j = i + 1; j < n; j++) if (!out[j]) { const a = [M[j].a[0] - M[i].a[0], M[j].a[1] - M[i].a[1]], Z = z[i][j], W = w[i][j];
            Z[0] += W[0] * t + a[0] * t * t / 2; Z[1] += W[1] * t + a[1] * t * t / 2; W[0] += a[0] * t; W[1] += a[1] * t; }
        for (let i = 1; i < n; i++) { const m = M[i], E = e[i]; if (!live(i)) continue; const end = Math.abs(m.T - t) <= TOL;
            if (m.ph === 'air') { y[i] = Math.max(0, yAt(i, t)); up[i] -= N * t;
                if (end) { y[i] = 0; up[i] = -up[i] * c.eTable > c.bounce * v0 ? -up[i] * c.eTable : 0; }   // the slate gives back half, or it stays down
                continue; }
            { const d = muSp * t; E[1] = Math.abs(E[1]) <= d ? 0 : E[1] - Math.sign(E[1]) * d; }
            if (m.ph === 'slide') { const a = watch && [w[0][i][0] - m.a[0] * t, w[0][i][1] - m.a[1] * t, E[0], E[2]]; E[0] -= 2.5 * m.a[1] * t; E[2] += 2.5 * m.a[0] * t; if (watch) watch(a, [w[0][i][0], w[0][i][1], E[0], E[2]]); }
            if (m.ph === 'roll' && end) tell(i, [-w[0][i][0], -w[0][i][1]]);
            if (m.ph === 'roll' || (m.ph === 'slide' && end)) { E[0] = w[0][i][1]; E[2] = -w[0][i][0]; } }
        for (const f of found) if (f.lev !== undefined && live(f.i)) { const i = f.i; y[i] = f.lev;
            if (f.lev !== nose) continue;   // come down level with the nose while over a cushion: out to touching it, as the pool engine does
            for (const s of [...T.segs, ...T.noses]) { const X = z[0][i]; let d, r = k[i];
                if (s.c) { d = [s.c[0] - X[0], s.c[1] - X[1]]; r += s.k; } else { const l = [s.q[0] - s.p[0], s.q[1] - s.p[1]], a = Math.max(0, Math.min(1, dot([X[0] - s.p[0], X[1] - s.p[1]], l) / dot(l, l))), sd = dot([s.p[0] - X[0], s.p[1] - X[1]], s.o);
                    d = sd <= 0 && a > 0 && a < 1 ? null : [s.p[0] + a * l[0] - X[0], s.p[1] + a * l[1] - X[1]]; if (!d) { shift(i, [-(r - sd) * s.o[0], -(r - sd) * s.o[1]]); if (dot(w[0][i], s.o) > 0) cushion(i, s.o); continue; } }
                const l = len(d); if (!(r > l) || l === 0) continue; const o = [d[0] / l, d[1] / l]; shift(i, [-(r - l) * o[0], -(r - l) * o[1]]); if (dot(w[0][i], o) > 0) cushion(i, o); } }
        for (const f of found) if (f.off && live(f.i)) { out[f.i] = true; log.push('pot ' + name[f.i] + ' -1'); }
        for (const f of found) if (f.hole && !out[f.i]) { out[f.i] = true; log.push('pot ' + name[f.i] + ' ' + f.hole.name); }
        const P = c.together ? found.filter(f => f.ball && !out[f.ball[0]] && !out[f.ball[1]]).map(f => f.ball) : [];
        if (peek && found.some(f => f.ball)) peek(z, w, e, 0);
        if (c.together) together(P); else for (const f of found) if (f.ball && !out[f.ball[0]] && !out[f.ball[1]]) (y[f.ball[0]] > 0 || y[f.ball[1]] > 0 ? aloft : touch)(...f.ball);
        if (peek && found.some(f => f.ball)) peek(z, w, e, 1);
        for (const f of found) if ((f.o || f.p) && !f.hole && !out[f.i]) { let o = f.o; if (!o) { const d = [f.p[0] - z[0][f.i][0], f.p[1] - z[0][f.i][1]], l = len(d); o = [d[0] / l, d[1] / l]; } if (dot(w[0][f.i], o) > 0) cushion(f.i, o); }
    }
    return { log, steps: step, at: k.map((_, i) => i && !out[i] ? z[0][i].slice() : null) };
}
