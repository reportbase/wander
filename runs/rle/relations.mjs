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
// c.sink are the pool engine's rule for a ball leaning on another; without them it plays as RLE's runs did. c.last (run 3) is contacts that last: the length of a piece while any pair is held, over √(R/G). peek(z, w, e) sees each round
// c.rest (run 4): a cushion met slower than c.press gives nothing back, and the ball stays against it, held and rubbed as a pair is.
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
    const SLOW = (c.press || 0) * v0, near = (i, j) => live(i) && live(j) && !high(i) && !high(j) && (c.part ? len(z[i][j]) / (k[i] + k[j]) < 1 + 1e-9 : Math.abs(len(z[i][j]) / (k[i] + k[j]) - 1 + c.sink) < c.sink + 1e-9);   // c.part: as the pool engine has it, however far sunk
    const HELD = c.rest ? Math.max(EPS, 1e-6 * SLOW) : 1e-6 * SLOW;
    const touchingPairs = () => { const P = []; for (let i = 1; i < n; i++) for (let j = i + 1; j < n; j++) if (near(i, j)) P.push([i, j]); return P; };
    // c.rest (TBT run 4): a cushion is a contact like the rest. Those a ball is against: its way out o, the reach r, and b as the event asks of it
    const walls = () => { const Q = []; if (!c.rest) return Q; for (let i = 1; i < n; i++) { if (!live(i) || high(i)) continue; const X = z[0][i], pt = (p, r, b) => { const d = [p[0] - X[0], p[1] - X[1]], l = len(d); if (l > 0 && l < r * (1 + 1e-9)) Q.push({ i, o: [d[0] / l, d[1] / l], p, r, b }); };
        for (const s of T.segs) { const d = [s.q[0] - s.p[0], s.q[1] - s.p[1]], a = dot([X[0] - s.p[0], X[1] - s.p[1]], d) / dot(d, d); if (!s.whole && a < 0) pt(s.p, k[i], s.p); else if (!s.whole && a > 1) pt(s.q, k[i], s.q); else { const h = dot([s.p[0] - X[0], s.p[1] - X[1]], s.o); if (h > 0 && h < k[i] * (1 + 1e-9)) Q.push({ i, o: s.o, line: s.p, r: k[i], b: s }); } }
        for (const s of T.noses) pt(s.c, k[i] + s.k, s.c); } return Q; };
    // the nose's rubbing for a level push of f over the ball's mass, never more than ends the slide: [what the going gets, what e gets]
    function rub(i, o, f) { const v = w[0][i], E = e[i], sm = c.cushH - 1, sr = c.cushH * T.ref / k[i] - 1, sh = Math.abs(sr) > sm * 1.000001 ? Math.sign(sr) * sm : sr, ch = Math.sqrt(1 - sh * sh), t = [o[1], -o[0]];
        const sx = dot(v, o) * sh + E[0] * t[0] + E[2] * t[1], sy = -dot(v, t) - E[1] * ch + (E[0] * o[0] + E[2] * o[1]) * sh, s0 = Math.hypot(sx, sy); if (!(s0 > EPS)) return null;
        const q = Math.min(s0 / 3.5, c.muRail * f / ch) / s0, a = q * sx, b = q * sy; return [[b * t[0] - a * sh * o[0], b * t[1] - a * sh * o[1]], [-2.5 * (b * sh * o[0] + a * t[0]), 2.5 * b * ch, -2.5 * (b * sh * o[1] + a * t[1])]]; }
    function together(P, wall) {   // every closing pair of a moment: pushes, none pulling, that together stop them, then eBall as far again; then each pair's grip
        // at a crawl, where contacts may last: nothing given back, and every touching pair settled as one
        const soft = wall || c.last && P.every(([i, j]) => !high(i) && !high(j) && -dot(z[i][j], w[i][j]) / len(z[i][j]) < SLOW), eB = soft ? 0 : c.eBall; if (soft) { if (!P.length && !wall) return; P = [...P.filter(p => !near(...p)), ...touchingPairs()]; }
        const C = P.map(([i, j]) => { const air = y[i] > 0 || y[j] > 0, Z = [...z[i][j], air ? y[j] - y[i] : 0], W = [...w[i][j], air ? up[j] - up[i] : 0], l = Math.hypot(...Z), m = (k[j] / k[i]) ** 3;
            return { i, j, air, m, n: Z.map(a => a / l), W, g: 0 }; }).filter(a => a.n[0] * a.W[0] + a.n[1] * a.W[1] + a.n[2] * a.W[2] < -EPS || soft);
        const Q = soft ? walls().map(a => ({ ...a, cl: dot(w[0][a.i], a.o), g: 0 })) : [];
        if (!C.length && !Q.length) return; const M3 = i => (k[i] / k[1]) ** 3, d3 = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], g = {};
        for (const a of C) for (const i of [a.i, a.j]) g[i] = [0, 0, 0];   // what the pushes change each ball's going by
        for (let r = 0; r < 100000; r++) { let d = 0; for (const a of C) { const A = g[a.i], B = g[a.j], mi = 1 / M3(a.i), mj = 1 / M3(a.j);
            const cl = d3(a.n, a.W) + d3(a.n, B) - d3(a.n, A), q = Math.max(0, a.g - cl / (mi + mj)), x = q - a.g; a.g = q; d = Math.max(d, Math.abs(x));
            for (let h = 0; h < 3; h++) { A[h] -= x * mi * a.n[h]; B[h] += x * mj * a.n[h]; } }
            for (const a of Q) { const A = g[a.i] = g[a.i] || [0, 0, 0], q = Math.max(0, a.g + a.cl + dot(A, a.o)), x = q - a.g; a.g = q; d = Math.max(d, Math.abs(x)); A[0] -= x * a.o[0]; A[1] -= x * a.o[1]; } if (d < 1e-3 * EPS) break; }
        const U = Q.map(a => a.g > 0 && [a.i, rub(a.i, a.o, a.g)]);
        const F = []; for (const a of C) { a.J = (1 + eB) * a.g / M3(a.i); if (soft && !(a.g > 0)) continue;   // the push on i, over its mass
            log.push(['ball', name[a.i], name[a.j]].join(' ')); if (a.air || !(a.J > 0)) continue;
            const { i, j, m } = a, [nx, nz] = a.n, tx = nz, tz = -nx, s = -(a.W[0] * tx + a.W[1] * tz) + e[i][1] + e[j][1], sv = e[i][2] * nx - e[i][0] * nz + e[j][2] * nx - e[j][0] * nz, ss = Math.hypot(s, sv);
            if (ss > EPS) { const q = (3.5 * s * s + 2.5 * sv * sv) / (ss * ss), f = Math.min((c.gripA + c.gripB * Math.exp(-c.gripC * ss / v0)) * a.J, ss / (q * (1 + 1 / m))); F.push([i, j, m, nx, nz, f * s / ss, f * sv / ss]); } }
        for (const i in g) { const d = g[i].map(a => a * (1 + eB)); tell(+i, d); if (y[i] > 0 || d[2] > 0) up[i] += d[2]; }
        for (const [i, j, m, nx, nz, Ft, Fv] of F) { tell(i, [-Ft * nz, Ft * nx]); tell(j, [Ft * nz / m, -Ft * nx / m]); e[i][1] -= 2.5 * Ft; e[j][1] -= 2.5 * Ft / m;
            e[i][0] += 2.5 * Fv * nz; e[i][2] -= 2.5 * Fv * nx; e[j][0] += 2.5 * Fv * nz / m; e[j][2] -= 2.5 * Fv * nx / m; }
        for (const u of U) if (u && u[1]) { tell(u[0], u[1][0]); for (const h of [0, 1, 2]) e[u[0]][h] += u[1][1][h]; }
    }
    // CONTACTS THAT LAST (TBT run 3): the steady pushes, none pulling, that keep touching pairs from closing, and how each ball then goes
    function hold(M) {
        const C = touchingPairs().map(([i, j]) => { const Z = z[i][j], W = w[i][j], l = len(Z), nn = [Z[0] / l, Z[1] / l], cl = dot(nn, W); return { i, j, nn, cl, turn: Math.max(0, dot(W, W) - cl * cl) / l, f: 0 }; }).filter(a => Math.abs(a.cl) <= HELD);
        const Q = walls().map(a => { const v = w[0][a.i], cl = dot(v, a.o); return { ...a, cl, f: 0, turn: a.line ? 0 : Math.max(0, dot(v, v) - cl * cl) / len([a.p[0] - z[0][a.i][0], a.p[1] - z[0][a.i][1]]) }; }).filter(a => Math.abs(a.cl) <= HELD), all = [...C.flatMap(a => [a.i, a.j]), ...Q.map(a => a.i)];
        if (!all.length) return null;
        // a slip the cloth would end in a thousandth of a piece is none: a ball in a lasting contact would flicker between sliding and rolling
        for (const i of new Set(all)) if (M[i].ph === 'slide' && len(slip(i)) < 3.5e-3 * muS * c.last * t0) { const u = slip(i); tell(i, [-u[0] / 3.5, -u[1] / 3.5]); e[i][0] = w[0][i][1]; e[i][2] = -w[0][i][0]; const s = len(w[0][i]); M[i] = { ph: 'roll', a: [-mu * w[0][i][0] / s, -mu * w[0][i][1] / s], T: s / mu }; }
        // and one going slower than its drag would end in a thousandth of a piece is at rest
        for (const i of new Set(all)) if (M[i].ph === 'roll' && len(w[0][i]) < 1e-3 * mu * c.last * t0) { tell(i, [-w[0][i][0], -w[0][i][1]]); e[i][0] = e[i][2] = 0; M[i] = { ph: 'still', a: [0, 0], T: Infinity }; }
        const on = {}, M3 = i => (k[i] / k[1]) ** 3;
        for (const i of all) on[i] = on[i] || { F: [0, 0], q: [0, 0, 0], g: [0, 0], ph: M[i].ph, a: M[i].a };
        const acc = i => { const o = on[i], F = [o.F[0] + o.g[0], o.F[1] + o.g[1]]; if (o.ph === 'slide') return [o.a[0] + F[0], o.a[1] + F[1]];
            const r = [(5 * F[0] - 2 * o.q[2]) / 7, (5 * F[1] + 2 * o.q[0]) / 7]; if (o.ph === 'roll') return [o.a[0] + r[0], o.a[1] + r[1]];
            const l = len(r); return l <= mu ? [0, 0] : [r[0] * (1 - mu / l), r[1] * (1 - mu / l)]; };   // at rest: no stirring under less than its drag
        const settle = () => { for (let q = 0; q < 20000; q++) { let d = 0; for (const a of C) { const mi = 1 / M3(a.i), mj = 1 / M3(a.j), A = acc(a.i), B = acc(a.j), r = a.nn[0] * (B[0] - A[0]) + a.nn[1] * (B[1] - A[1]) + a.turn;
            const f = Math.max(0, a.f - r / (mi + mj)), x = f - a.f; a.f = f; d = Math.max(d, Math.abs(x)); for (const h of [0, 1]) { on[a.i].F[h] -= x * mi * a.nn[h]; on[a.j].F[h] += x * mj * a.nn[h]; } }
            for (const a of Q) { const f = Math.max(0, a.f + dot(acc(a.i), a.o) - a.turn), x = f - a.f; a.f = f; d = Math.max(d, Math.abs(x)); on[a.i].F[0] -= x * a.o[0]; on[a.i].F[1] -= x * a.o[1]; } if (d < 1e-13 * N) return; } };
        settle();
        for (let g = 0; g < 3 && [...C, ...Q].some(a => a.f > 0); g++) {   // the faces' grip, by the pushes just found; then the pushes again
            for (const i in on) { on[i].g = [0, 0]; on[i].q = [0, 0, 0]; }
            for (const a of C) { if (!(a.f > 0)) continue; const { i, j } = a, [nx, nz] = a.nn, W = w[i][j], m = (k[j] / k[i]) ** 3, fi = a.f / M3(i), s = -(W[0] * nz - W[1] * nx) + e[i][1] + e[j][1], sv = e[i][2] * nx - e[i][0] * nz + e[j][2] * nx - e[j][0] * nz, ss = Math.hypot(s, sv); if (!(ss > EPS)) continue;
                const q = (3.5 * s * s + 2.5 * sv * sv) / (ss * ss), f = Math.min((c.gripA + c.gripB * Math.exp(-c.gripC * ss / v0)) * fi, ss / (q * (1 + 1 / m)) / (c.last * t0)), T = f * s / ss, U = f * sv / ss, A = on[i], B = on[j];
                A.g[0] -= T * nz; A.g[1] += T * nx; B.g[0] += T * nz / m; B.g[1] -= T * nx / m; A.q[1] -= 2.5 * T; B.q[1] -= 2.5 * T / m;
                A.q[0] += 2.5 * U * nz; A.q[2] -= 2.5 * U * nx; B.q[0] += 2.5 * U * nz / m; B.q[2] -= 2.5 * U * nx / m; }
            for (const a of Q) { const u = a.f > 0 && rub(a.i, a.o, a.f * c.last * t0), A = on[a.i]; if (u) { for (const h of [0, 1]) A.g[h] += u[0][h] / (c.last * t0); for (const h of [0, 1, 2]) A.q[h] += u[1][h] / (c.last * t0); } }
            settle(); }
        const H = C.filter(a => a.f > 0), HQ = Q.filter(a => a.f > 0); if (!H.length && !HQ.length) return null; const by = {};
        for (const i of [...H.flatMap(a => [a.i, a.j]), ...HQ.map(a => a.i)]) by[i] = { a: acc(i), q: on[i].q, drag: on[i].a, F: len([on[i].F[0] + on[i].g[0], on[i].F[1] + on[i].g[1]]) };
        return { H: [...H, ...HQ], by, pair: new Set(H.map(a => a.i * n + a.j)), on: (i, b) => HQ.some(a => a.i === i && a.b === b) };
    }
    function partSunk(H) {
        for (let q = 0; q < 500; q++) { let d = 0; for (const { i, j, o: face, p, line, r } of H) {
            if (face) { const X = z[0][i], D = p ? [p[0] - X[0], p[1] - X[1]] : null, l = p ? len(D) : dot([line[0] - X[0], line[1] - X[1]], face), m = p ? [D[0] / l, D[1] / l] : face, x = r - l; if (!q) off = Math.max(off, Math.abs(x) / r); shift(i, [-x * m[0], -x * m[1]]); d = Math.max(d, Math.abs(x) / r); continue; }
            const Z = z[i][j], l = len(Z), x = k[i] + k[j] - l, fi = k[j] ** 3 / (k[i] ** 3 + k[j] ** 3); if (!q) off = Math.max(off, Math.abs(x) / (k[i] + k[j])); d = Math.max(d, Math.abs(x) / l); const o = [Z[0] / l * x, Z[1] / l * x]; shift(i, [-o[0] * fi, -o[1] * fi]); shift(j, [o[0] * (1 - fi), o[1] * (1 - fi)]); } if (d < 1e-14) break; }
    }
    function mend(H) {   // a piece's end: the held put back to touching, and to neither closing nor parting
        partSunk(H);
        for (let q = 0; q < 500; q++) { let d = 0; for (const { i, j, o: face, p } of H) {
            if (face) { const X = z[0][i], D = p ? [p[0] - X[0], p[1] - X[1]] : face, l = len(D), x = dot(w[0][i], D) / l; tell(i, [-x * D[0] / l, -x * D[1] / l]); if (phase[i] !== 'slide') { e[i][0] = w[0][i][1]; e[i][2] = -w[0][i][0]; } d = Math.max(d, Math.abs(x)); continue; }
            const Z = z[i][j], x = dot(Z, w[i][j]) / dot(Z, Z), fi = k[j] ** 3 / (k[i] ** 3 + k[j] ** 3), go = (b, g) => { const r = b.ph !== 'slide'; tell(b.i, g); if (r && !high(b.i)) { e[b.i][0] = w[0][b.i][1]; e[b.i][2] = -w[0][b.i][0]; } };
            d = Math.max(d, Math.abs(x) * len(Z)); go({ i, ph: phase[i] }, [x * Z[0] * fi, x * Z[1] * fi]); go({ i: j, ph: phase[j] }, [-x * Z[0] * (1 - fi), -x * Z[1] * (1 - fi)]); } if (d < 1e-2 * EPS) break; }
    }
    let off = 0, held = 0, phase = [];
    function cushion(i, o) {   // Han's, in rates of the ball's own mass: his R and ω only ever come together, as e
        const v = w[0][i], E = e[i], sm = c.cushH - 1, sr = c.cushH * T.ref / k[i] - 1, sh = Math.abs(sr) > sm * 1.000001 ? Math.sign(sr) * sm : sr, ch = Math.sqrt(1 - sh * sh), t = [o[1], -o[0]];
        const vX = dot(v, o), vY = dot(v, t), eX = E[0] * o[0] + E[2] * o[1], eY = E[0] * t[0] + E[2] * t[1], eZ = E[1];
        const sx = vX * sh - (y[i] > 0 ? up[i] : 0) * ch + eY, sy = -vY - eZ * ch + eX * sh, P = (1 + c.eRail / (1 + (c.fadeRail || 0) * (vX / v0) ** 2)) * vX * ch, s0 = Math.hypot(sx, sy);
        const stick = s0 / 3.5 <= c.muRail * P, px = stick ? sx / 3.5 : c.muRail * P * sx / s0, py = stick ? sy / 3.5 : c.muRail * P * sy / s0;
        const dX = -px * sh - P * ch, dZ = px * ch - P * sh;
        tell(i, [dX * o[0] + py * t[0], dX * o[1] + py * t[1]]);
        const fX = eX - 2.5 * py * sh, fY = eY + 2.5 * (dX * sh - dZ * ch); E[0] = fX * o[0] + fY * t[0]; E[2] = fX * o[1] + fY * t[1]; E[1] = eZ + 2.5 * py * ch;
        log.push('rail ' + name[i]);
    }
    let step = 0; for (; step < (c.most || 20000); step++) {
        const M = k.map((_, i) => motion(i)), mv = M.map(m => m.ph !== 'still'); let Tm = Infinity; for (const m of M) Tm = Math.min(Tm, m.T);
        
        const K = c.last ? hold(M) : null; if (K) { held++; for (const i in K.by) { M[i].a = K.by[i].a; M[i].by = K.by[i]; if (M[i].ph === 'still' && len(M[i].a) > 0) { M[i].ph = 'roll'; mv[i] = true; } } phase = M.map(m => m.ph); }
        if (K) { Tm = c.last * t0; M.forEach((m, i) => { if (m.by) m.T = Infinity; else Tm = Math.min(Tm, m.T); }); if (!mv.some(m => m)) break; }
        if (!isFinite(Tm)) break;
        let best = Tm, found = []; const ask = (t, x) => { if (t < best - TOL) { best = t; found = [x]; } else if (t <= best + TOL) found.push(x); };
        const meets = (P, Q, A, r, x, ok, H) => { const p = quart(P, Q, A, r * r); if (H) { const h = quart([H[0], 0], [H[1], 0], [H[2], 0], 0); for (let q = 0; q < 5; q++) p[q] += h[q]; } if (p[0] <= 1e-12 * r * r) { 
                if (c.press && (x.ball || c.rest && !high(x.i) && !x.hole)) { if (p[1] < -2 * (c.last ? Math.max(EPS, 1e-6 * SLOW) : EPS) * r) return ask(0, x);   // touching: as the pool engine asks it
                    const back = q => roots(q, 0, Math.min(best + TOL, Tm)).find(t => pev(pder(q), t) < 0), b = back(c.rest ? [0, ...p.slice(1)] : p), t = b !== undefined && pev(pder(p), b) < -2 * (c.last ? 1e-6 : 1) * SLOW * r ? b : back([(c.rest ? 0 : c.part ? Math.max(0, p[0]) : p[0]) + 2 * c.sink * r * r, ...p.slice(1)]);
                    if (t !== undefined) ask(t, x); return; }
                if (p[1] < 0 && (!ok || ok(0))) ask(0, x); return; }
            const tm = Math.min(best + TOL, Tm), reach = len(Q) * tm + len(A) * tm * tm; if (!H && len(P) - r > reach * 1.000001) return;
            for (const t of roots(p, 0, tm)) if (pev(pder(p), t) < 0) { if (!ok || ok(t)) ask(t, x); break; } };
        for (let i = 1; i < n; i++) { if (!live(i)) continue;
            for (let j = i + 1; j < n; j++) if (live(j) && (mv[i] || mv[j]) && !(K && K.pair.has(i * n + j))) meets(z[i][j], w[i][j], [(M[j].a[0] - M[i].a[0]) / 2, (M[j].a[1] - M[i].a[1]) / 2], k[i] + k[j], { ball: [i, j] }, null,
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
                if (K && c.rest && K.on(i, s)) ;
                else if (c.rest && !air && g[0] <= 1e-12 * T.ref && g[0] > -k[i] && on(0)) { const tm = Math.min(best + TOL, Tm), least = -Math.max(EPS, 1e-6 * SLOW), back = q => roots(q, 0, tm).find(t => pev(pder(q), t) < 0), b = back([0, g[1], g[2]]), t = g[1] < least ? 0 : b !== undefined && pev(pder(g), b) < least ? b : back([c.sink * T.ref, g[1], g[2]]); if (t !== undefined && on(t)) ask(t, { i, o }); }
                else if (g[0] <= 1e-12 * T.ref) { if (g[1] < 0 && g[0] > -k[i] && on(0) && (!low || low(0))) ask(0, { i, o }); }
                else for (const t of roots(g, 0, Math.min(best + TOL, Tm))) if (pev(pder(g), t) < 0) { if (on(t) && (!low || low(t))) ask(t, { i, o }); break; }
                if (!s.whole) for (const p of [s.p, s.q]) if (!(K && K.on(i, p))) meets([X[0] - p[0], X[1] - p[1]], v, A, k[i], { i, p }, low); }
            for (const s of T.noses) if (!(K && K.on(i, s.c))) meets([X[0] - s.c[0], X[1] - s.c[1]], v, A, k[i] + s.k, { i, p: s.c }, low);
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
            if (m.by) { const v = w[0][i], b = m.by, u0 = [v[0] - m.a[0] * t + E[2], v[1] - m.a[1] * t - E[0]], v0_ = [v[0] - m.a[0] * t, v[1] - m.a[1] * t]; E[1] += b.q[1] * t;
                if (m.ph === 'slide') { E[0] += (b.q[0] - 2.5 * b.drag[1]) * t; E[2] += (b.q[2] + 2.5 * b.drag[0]) * t; const u = slip(i); if (dot(u, u0) <= 0) { const g = [-u[0] / 3.5, -u[1] / 3.5]; tell(i, g); phase[i] = 'roll'; } else continue; }
                else if (dot(v0_, v0_) > 0 && dot(v, v0_) <= 0) tell(i, [-v[0], -v[1]]);   // it came to a stop in the piece
                E[0] = v[1]; E[2] = -v[0]; continue; }
            if (m.ph === 'slide') { const a = watch && [w[0][i][0] - m.a[0] * t, w[0][i][1] - m.a[1] * t, E[0], E[2]]; E[0] -= 2.5 * m.a[1] * t; E[2] += 2.5 * m.a[0] * t; if (watch) watch(a, [w[0][i][0], w[0][i][1], E[0], E[2]]); }
            if (m.ph === 'roll' && end) tell(i, [-w[0][i][0], -w[0][i][1]]);
            if (m.ph === 'roll' || (m.ph === 'slide' && end)) { E[0] = w[0][i][1]; E[2] = -w[0][i][0]; } }
        if (K) mend(K.H);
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
        if (c.together) { const crawl = c.part && P.length && P.some(([i, j]) => !high(i) && !high(j) && -dot(z[i][j], w[i][j]) / len(z[i][j]) < SLOW); together(P); if (crawl) partSunk([...touchingPairs().map(([i, j]) => ({ i, j })), ...walls()]); } else for (const f of found) if (f.ball && !out[f.ball[0]] && !out[f.ball[1]]) (y[f.ball[0]] > 0 || y[f.ball[1]] > 0 ? aloft : touch)(...f.ball);
        if (peek && found.some(f => f.ball)) peek(z, w, e, 1);
        let slowly = false;
        for (const f of found) if ((f.o || f.p) && !f.hole && !out[f.i]) { let o = f.o; if (!o) { const d = [f.p[0] - z[0][f.i][0], f.p[1] - z[0][f.i][1]], l = len(d); o = [d[0] / l, d[1] / l]; } const cl = dot(w[0][f.i], o); if (cl > 0 && c.rest && cl < SLOW && !high(f.i)) slowly = true; else if (cl > 0) cushion(f.i, o); }
        if (slowly) { together([], true); partSunk([...touchingPairs().map(([i, j]) => ({ i, j })), ...walls()]); }
    }
    return { log, steps: step, held, off, at: k.map((_, i) => i && !out[i] ? z[0][i].slice() : null) };
}
