// LCK (plans/lck-plan.md): the pool engine with no table-wide clock. node runs/lck/lck.mjs
// The local engine is appended to pool-engine.js in a vm and uses its own pieces (motionOf, advanceBall, quart, rootsIn, meet,
// han, the rails, noses and holes); the engine is not changed.
import { readFileSync, writeFileSync } from 'node:fs';
import vm from 'node:vm';

const LOCAL = String.raw`
function simulateLocal(B0, ang, power, w, vy, opts = {}) {
    const B = B0.map(b => ({ y: 0, vy: 0, wx: 0, wy: 0, wz: 0, ...b })), n = B.length, cue = B.find(b => b.cue && !b.sunk);
    if (!cue) return null;
    cue.vx = power * Math.cos(ang); cue.vz = power * Math.sin(ang);
    [cue.wx, cue.wy, cue.wz] = w || [0, 0, 0]; cue.vy = vy || 0;
    let seed = (opts.seed || 1) >>> 0; const rnd = () => { seed = (seed + 0x6D2B79F5) >>> 0; let t = seed; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; };
    const TU = Math.sqrt(R / G), TOL = 1e-12 * TU, tEnd = 60 * 45 * FRAME;
    // the one shared number: a bound on any ball's speed for the whole shot, from the energy at the strike (motion and spin)
    let E0 = 0, mMin = Infinity;
    for (const b of B) { if (b.sunk) continue; mMin = Math.min(mMin, b.m); E0 += 0.5 * b.m * (b.vx * b.vx + b.vz * b.vz + b.vy * b.vy) + 0.2 * b.m * b.r * b.r * (b.wx * b.wx + b.wy * b.wy + b.wz * b.wz); }
    const V = Math.sqrt(2 * E0 / mMin);
    const T = B.map(() => 0), M = B.map(motionOf);
    const moving = m => m.ph === 'slide' || m.ph === 'roll';
    const contacts = [], sunk = [], cushions = []; let commits = 0, violations = 0, now = 0;
    const share = [];
    const log = (A, Bb, ia, ib, ra) => contacts.push({ t: now - ra.tau, a: A.n, b: Bb.n });
    const at = (i, t) => { const c = { ...B[i] }; const dt = t - T[i]; if (dt !== 0) advanceBall(c, M[i], dt, false); return c; };
    // a ball's next events, as simulateEvents finds them, the ball's own and with each other ball, from both brought to the later time
    function nextOf(i) {
        const b = B[i], m = M[i]; if (b.sunk) return { t: Infinity, items: [] };
        let tBest = moving(m) ? T[i] + m.T : Infinity, items = moving(m) ? [{ k: 'end', i }] : [];
        const consider = (tt, e) => { if (tt < tBest - TOL) { tBest = tt; items = [e]; } else if (tt <= tBest + TOL) items.push(e); };
        const endI = moving(m) ? T[i] + m.T : Infinity;
        for (let j = 0; j < n; j++) {
            if (j === i || B[j].sunk) continue; const mj = M[j];
            if (!moving(m) && !moving(mj)) continue;
            const T0 = Math.max(T[i], T[j]), endJ = moving(mj) ? T[j] + mj.T : Infinity;
            if ((moving(m) && T0 > endI + TOL) || (moving(mj) && T0 > endJ + TOL)) continue;   // a law ends before both are there: wait for it
            const bi = at(i, T0), bj = at(j, T0), hor = Math.min(endI, endJ, tBest + TOL) - T0;
            if (!(hor >= 0)) continue;
            const ai = moving(m) ? [m.ax, m.az] : [0, 0], aj = moving(mj) ? [mj.ax, mj.az] : [0, 0];
            const P = [bj.x - bi.x, bj.z - bi.z], Q = [(moving(mj) ? bj.vx : 0) - (moving(m) ? bi.vx : 0), (moving(mj) ? bj.vz : 0) - (moving(m) ? bi.vz : 0)];
            const A2 = [(aj[0] - ai[0]) / 2, (aj[1] - ai[1]) / 2], rr = bi.r + bj.r, tm = isFinite(hor) ? hor : 1e6 * TU;
            if (Math.hypot(P[0], P[1]) - rr > Math.hypot(Q[0], Q[1]) * tm + Math.hypot(A2[0], A2[1]) * tm * tm + 1e-9 * R) continue;
            const poly = quart(P, Q, A2, rr);
            const pe = { k: 'ball', i: Math.min(i, j), j: Math.max(i, j) };
            // touching now: closing only above a tolerance of the top (run 1b hung on break10: a ball rolling along the tangent of a still
            // one read closing by a rounding, meet found it not approaching and did nothing, and the same touch came back without end)
            if (poly[0] <= 1e-12 * rr * rr) { if (-poly[1] / (2 * rr) > 1e-12 * Math.sqrt(G * R)) consider(T0, pe); continue; }
            for (const r of rootsIn(poly, 0, tm, TU)) if (pev(pder(poly), r) < 0) { consider(T0 + r, pe); break; }
        }
        if (moving(m)) {
            const Ab = [m.ax / 2, m.az / 2], tm = Math.min(tBest + TOL, endI) - T[i], reach = Math.hypot(b.vx, b.vz) * tm + Math.hypot(Ab[0], Ab[1]) * tm * tm;
            const X = [b.x, b.z], Vv = [b.vx, b.vz], t0 = T[i];
            if (!(Math.abs(b.x) < CUSH_BOX[0] - b.r - reach && Math.abs(b.z) < CUSH_BOX[1] - b.r - reach)) {
                for (let k = 0; k < RAIL_SEGS.length; k++) {
                    const sg = RAIL_SEGS[k], o = sg.o, dx = sg.q[0] - sg.p[0], dz = sg.q[1] - sg.p[1], L2 = dx * dx + dz * dz;
                    const g = [(sg.p[0] - X[0]) * o[0] + (sg.p[1] - X[1]) * o[1] - b.r, -(Vv[0] * o[0] + Vv[1] * o[1]), -(Ab[0] * o[0] + Ab[1] * o[1])];
                    const along = tt => { const x = X[0] + Vv[0] * tt + Ab[0] * tt * tt, z = X[1] + Vv[1] * tt + Ab[1] * tt * tt; return ((x - sg.p[0]) * dx + (z - sg.p[1]) * dz) / L2; };
                    if (g[0] <= 1e-12 * R) { if (g[1] < 0 && g[0] > -b.r && (sg.whole || (along(0) >= 0 && along(0) <= 1))) consider(t0, { k: 'seg', i, s: k }); }
                    else for (const r of rootsIn(g, 0, tm, TU)) if (pev(pder(g), r) < 0) { const a = along(r); if (sg.whole || (a >= 0 && a <= 1)) consider(t0 + r, { k: 'seg', i, s: k }); break; }
                    if (sg.whole) continue;
                    for (const [ei, e] of [[0, sg.p], [1, sg.q]]) {
                        const P = [X[0] - e[0], X[1] - e[1]];
                        if (Math.hypot(P[0], P[1]) - b.r > reach + 1e-9 * R) continue;
                        const poly = quart(P, Vv, Ab, b.r);
                        if (poly[0] <= 1e-12 * b.r * b.r) { if (poly[1] < 0) consider(t0, { k: 'pt', i, c: e, rr: 0, id: 's' + k + ei }); continue; }
                        for (const r of rootsIn(poly, 0, tm, TU)) if (pev(pder(poly), r) < 0) { consider(t0 + r, { k: 'pt', i, c: e, rr: 0, id: 's' + k + ei }); break; }
                    }
                }
                NOSES.forEach((ns, k) => {
                    const P = [X[0] - ns.c[0], X[1] - ns.c[1]], rho = b.r + ns.r;
                    if (Math.hypot(P[0], P[1]) - rho > reach + 1e-9 * R) return;
                    const poly = quart(P, Vv, Ab, rho);
                    if (poly[0] <= 1e-12 * rho * rho) { if (poly[1] < 0) consider(t0, { k: 'pt', i, c: ns.c, rr: ns.r, id: 'n' + k }); return; }
                    for (const r of rootsIn(poly, 0, tm, TU)) if (pev(pder(poly), r) < 0) { consider(t0 + r, { k: 'pt', i, c: ns.c, rr: ns.r, id: 'n' + k }); break; }
                });
                for (let k = 0; k < HOLES.length; k++) {
                    const hl = HOLES[k], P = [X[0] - hl.c[0], X[1] - hl.c[1]];
                    if (Math.hypot(P[0], P[1]) - hl.r > reach + 1e-9 * R) continue;
                    const poly = quart(P, Vv, Ab, hl.r);
                    if (poly[0] < 0) { consider(t0, { k: 'hole', i, h: k }); continue; }
                    for (const r of rootsIn(poly, 0, tm, TU)) if (pev(pder(poly), r) < 0) { consider(t0 + r, { k: 'hole', i, h: k }); break; }
                }
            }
        }
        return { t: tBest, items };
    }
    // run 2: the table's energy now (each ball at its own clock), a ball's exact travel to a time within its own law,
    // and rule 2's flood of disturbed regions (plans/lck-plan.md, run 2)
    const energy = () => { let e = 0; for (const b of B) if (!b.sunk) e += 0.5 * b.m * (b.vx * b.vx + b.vz * b.vz + b.vy * b.vy) + 0.2 * b.m * b.r * b.r * (b.wx * b.wx + b.wy * b.wy + b.wz * b.wz); return e; };
    const trav = (j, t) => { const m = M[j]; if (!moving(m)) return 0; const dt = Math.max(0, Math.min(t, T[j] + m.T) - T[j]); return Math.hypot(B[j].vx, B[j].vz) * dt + 0.5 * Math.hypot(m.ax, m.az) * dt * dt; };
    let Vnow = opts.cap || V, Erise = 0, Elast = energy(); let ooo = 0; const oooShare = [], grazes = [];   // (run 3: a constant cap in place of the energy; the commits with any other ball earlier)
    function flood(c) {   // the disturbed balls for candidate c, or null when a participant's exact path meets one
        const tau = c.tau, rho = new Array(n).fill(0), dist = new Array(n).fill(false); let tmin = Infinity;
        for (let k = 0; k < n; k++) { if (B[k].sunk || c.C.includes(k)) continue;
            if (N[k].t < tau - TOL) { dist[k] = true; tmin = Math.min(tmin, N[k].t); rho[k] = B[k].r + trav(k, N[k].t) + Vnow * (tau - N[k].t); }
            else rho[k] = B[k].r + trav(k, tau); }
        const gap = (a, b) => Math.hypot(B[a].x - B[b].x, B[a].z - B[b].z) - rho[a] - rho[b] <= 1e-9 * R;
        let grew = true;
        while (grew) { grew = false;
            for (let j = 0; j < n; j++) { if (B[j].sunk || dist[j] || c.C.includes(j)) continue;
                for (let k = 0; k < n; k++) if (dist[k] && gap(j, k)) { dist[j] = true; rho[j] += Vnow * (tau - tmin); grew = true; break; } } }
        for (const i of c.C) { rho[i] = B[i].r + trav(i, tau); for (let k = 0; k < n; k++) if (dist[k] && gap(i, k)) return null; }
        let d = 0, o = 0; for (let k = 0; k < n; k++) if (!B[k].sunk && !c.C.includes(k)) { o++; if (dist[k]) d++; }
        return o ? d / o : 0;
    }
    const reachOf = (i, k, tau) => { const d = Math.hypot(B[i].x - B[k].x, B[i].z - B[k].z); return d <= B[i].r + B[k].r + V * (tau - T[i]) + V * (tau - T[k]) + 1e-9 * R; };
    let N = B.map((_, i) => nextOf(i)), lastKey = '', repeats = 0;
    while (commits < 200000) {
        // the candidate events: a ball's next event, joined through its pairs with the balls they name (one moment, TOL)
        const cands = [], seen = new Set();
        for (let i = 0; i < n; i++) {
            if (B[i].sunk || !isFinite(N[i].t) || N[i].t > tEnd || seen.has(i)) continue;
            const tau = N[i].t, C = new Set([i]), stack = [i]; let ok = true;
            while (stack.length) { const a = stack.pop(); for (const e of N[a].items) if (e.k === 'ball') for (const q of [e.i, e.j]) if (!C.has(q)) {
                if (opts.naive) continue;
                if (Math.abs(N[q].t - tau) > TOL) { ok = false; continue; }   // its partner has an earlier event of its own: not yet
                C.add(q); stack.push(q); } }
            if (!ok) continue;
            for (const q of C) seen.add(q);
            cands.push({ tau, C: [...C] });
        }
        if (!cands.length) break;
        if (opts.group) {   // run 2, change 1: candidates at one instant whose participants touch are one event
            const pos = (i, t) => { const c = at(i, Math.max(t, T[i])); return [c.x, c.z]; };
            let merged = true;
            while (merged) { merged = false;
                outer: for (let a = 0; a < cands.length; a++) for (let b = a + 1; b < cands.length; b++) {
                    if (Math.abs(cands[a].tau - cands[b].tau) > TOL) continue;
                    const t = Math.max(cands[a].tau, cands[b].tau);
                    for (const i of cands[a].C) for (const j of cands[b].C) { const p = pos(i, t), q = pos(j, t);
                        if (Math.hypot(p[0] - q[0], p[1] - q[1]) - B[i].r - B[j].r <= 1e-9 * R) {
                            cands[a] = { tau: Math.min(cands[a].tau, cands[b].tau), C: [...cands[a].C, ...cands[b].C].sort((x, y) => x - y) };
                            cands.splice(b, 1); merged = true; break outer; } } } }
        }
        if (opts.lumpAll && cands.length) {   // (run 4, post hoc: as the global engine, every candidate within TOL of the earliest is one event, touching or not)
            const t0 = Math.min(...cands.map(c => c.tau)), L = cands.filter(c => c.tau <= t0 + TOL), rest = cands.filter(c => c.tau > t0 + TOL);
            cands.length = 0; cands.push({ tau: t0, C: [...new Set(L.flatMap(c => c.C))].sort((x, y) => x - y) }, ...rest);
        }
        if (opts.rule2) { const e = energy(); if (e > Elast * (1 + 1e-12)) Erise = Math.max(Erise, e / Elast - 1); Elast = e; if (!opts.cap) Vnow = Math.sqrt(2 * e / mMin); }
        let pick;
        if (opts.naive) pick = cands[Math.floor(rnd() * cands.length)];
        else {
            // committable: every other ball with an earlier next event is out of reach of every participant
            if (opts.rule2) {
                const ok2 = []; for (const c of cands) { const f = flood(c); if (f !== null) ok2.push({ c, f }); }
                if (!ok2.length) throw new Error('nothing committable');
                const p2 = opts.earliest ? ok2.slice().sort((a, b) => a.c.tau - b.c.tau || Math.min(...a.c.C) - Math.min(...b.c.C))[0] : ok2[Math.floor(rnd() * ok2.length)]; pick = p2.c; share.push(p2.f);   // (run 4: earliest, the global order)
                if (B.some((b, k) => !b.sunk && !pick.C.includes(k) && N[k].t < pick.tau - TOL)) { ooo++; oooShare.push(p2.f); }
            } else {
            const ok = cands.filter(c => { for (let k = 0; k < n; k++) { if (B[k].sunk || c.C.includes(k) || !(N[k].t < c.tau - TOL)) continue; if (c.C.some(i => reachOf(i, k, c.tau))) return false; } return true; });
            if (!ok.length) throw new Error('nothing committable');
            pick = ok[Math.floor(rnd() * ok.length)];
            let others = 0, inReach = 0;
            for (let k = 0; k < n; k++) { if (B[k].sunk || pick.C.includes(k)) continue; others++; if (pick.C.some(i => reachOf(i, k, pick.tau))) inReach++; }
            if (others) share.push(inReach / others);
            }
        }
        const tau = pick.tau, C = pick.C; now = tau; commits++;
        // a guard (after runs 1 and 1b): one event come back a thousand times at one moment ends the shot as stuck, reported
        const key = tau + ':' + C.join(','); if (key === lastKey) { if (++repeats > 1000) return { stuck: key }; } else { lastKey = key; repeats = 0; }
        const items = []; const ids = new Set();
        for (const i of C) for (const e of N[i].items) { const key = e.k + ':' + e.i + ':' + (e.j ?? e.s ?? e.h ?? e.id ?? ''); if (!ids.has(key)) { ids.add(key); items.push(e); } }
        if (opts.naive) for (const e of items) if (e.k === 'ball') for (const q of [e.i, e.j]) if (!C.includes(q)) C.push(q);
        for (const i of C) { if (T[i] > tau + TOL) violations++; const m = M[i], end = moving(m) && Math.abs(T[i] + m.T - tau) <= TOL;
            // a law that ends here is run its own whole length (run 1 hung: a slip ending within a rounding of the ball's clock gave
            // dt = 0, which advanceBall skips, so the slip never ended and the same event came back without end)
            advanceBall(B[i], m, end ? m.T : tau - T[i], end); T[i] = tau; }
        const ord = { hole: 0, ball: 1, seg: 2, pt: 2, end: 3 };
        items.sort((a, b) => ord[a.k] - ord[b.k] || a.i - b.i || (a.j ?? 0) - (b.j ?? 0) || String(a.s ?? a.id ?? '').localeCompare(String(b.s ?? b.id ?? '')));
        for (const e of items) if (e.k === 'hole') { const b = B[e.i]; if (b.sunk) continue; b.sunk = true; b.vx = b.vz = b.wx = b.wy = b.wz = 0; sunk.push({ n: b.n, pocket: HOLES[e.h].name, t: tau }); }
        for (const e of items) if (e.k === 'ball') {   // (run 4: how square each contact is, closing over relative speed)
            const A = B[e.i], Bb = B[e.j], nx = Bb.x - A.x, nz = Bb.z - A.z, d = Math.hypot(nx, nz), rx = Bb.vx - A.vx, rz = Bb.vz - A.vz, rel = Math.hypot(rx, rz);
            grazes.push({ t: tau, a: A.n, b: Bb.n, sq: rel > 0 ? -(rx * nx + rz * nz) / (d * rel) : NaN });
            meet(A, Bb, log, true); }
        for (const e of items) {
            if (e.k !== 'seg' && e.k !== 'pt') continue;
            const b = B[e.i]; if (b.sunk) continue; let nn;
            if (e.k === 'seg') nn = RAIL_SEGS[e.s].o; else { const ex = e.c[0] - b.x, ez = e.c[1] - b.z, d = Math.hypot(ex, ez); nn = [ex / d, ez / d]; }
            if (!(b.vx * nn[0] + b.vz * nn[1] > 0)) continue;
            han(b, nn); cushions.push({ n: b.n, t: tau });
        }
        for (const i of C) M[i] = motionOf(B[i]);
        if (opts.sync) for (let k = 0; k < n; k++) {   // (run 4: every other ball carried to this time, as the global engine carries all)
            if (B[k].sunk || C.includes(k) || !(T[k] < tau) || !(N[k].t > tau + TOL)) continue;
            advanceBall(B[k], M[k], tau - T[k], false); T[k] = tau; M[k] = motionOf(B[k]); }
        if (M.some(m => m.ph === 'air')) return { air: true };
        N = B.map((_, i) => nextOf(i));
    }
    let overlap = 0;
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) { if (B[i].sunk || B[j].sunk) continue; const d = Math.hypot(B[i].x - B[j].x, B[i].z - B[j].z); overlap = Math.max(overlap, (B[i].r + B[j].r - d) / R); }
    contacts.sort((a, b) => a.t - b.t); sunk.sort((a, b) => a.t - b.t);
    return { final: B, contacts, sunk, cushions, commits, violations, overlap, share, V, Erise, ooo, oooShare, grazes };
}`;
const EXPOSE = '\n;this.E = { HOLES: () => HOLES, FRAME: () => FRAME, simulate, simulateEvents, ballOf, HEAD: () => HEAD, simulateLocal, refShots, LAYOUTS, strikeOf, setTop, D, MU_TIP, R: () => R, G: () => G, LX: () => LX };';
const ctx = vm.createContext({ Math, Float32Array, console });
vm.runInContext(readFileSync('pool-engine.js', 'utf8') + LOCAL + EXPOSE, ctx);
const E = ctx.E;
if (process.argv[2] === 'run4post') { const P = await import('./lck4-posthoc.mjs'); await (process.argv[3] === 'b' ? P.post4b(E) : process.argv[3] === 'c' ? P.post4c(E) : process.argv[3] === 'd' ? P.post4d(E) : P.post4(E)); process.exit(0); }
if (process.argv[2] === 'run4') { const { run4 } = await import('./lck4.mjs'); await run4(E); process.exit(0); }
if (process.argv[2] === 'run3post') { const { post } = await import('./lck3-posthoc.mjs'); await post(E); process.exit(0); }
if (process.argv[2] === 'run3') { const { run3 } = await import('./lck3.mjs'); await run3(E); process.exit(0); }

// the 35 shots of runs/evt/evt.mjs: the fifteen reference shots and PEX's twenty seeded breaks
const S = E.refShots().map(s => ({ id: s.id, B: s.B, st: s.st }));
{ let a = 20261204 >>> 0; const rnd = () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  for (let k = 0; k < 20; k++) { const B = E.LAYOUTS.rack().B, deg = (rnd() - 0.5) * 6, pw = 20 + 40 * rnd(), fx = (rnd() - 0.5) * 0.6, fy = (rnd() - 0.5) * 0.6;
    S.push({ id: 'break' + k, B, st: E.strikeOf(deg * E.D, fx, fy, pw, E.MU_TIP, 0) }); } }
const cp = B => B.map(b => ({ ...b }));
const glob = (sh, d = 0) => E.simulate(cp(sh.B), sh.st.dir * (1 + d), sh.st.speed, sh.st.w, sh.st.vy);
const CFG = { run1: {}, group: { group: true }, both: { group: true, rule2: true } }[process.argv[2] || 'run1'];
const OUT = process.argv[2] ? 'runs/lck/lck2-' + process.argv[2] + '.json' : 'runs/lck/lck-out.json';
const ONLY = process.argv[3];
const loc = (sh, o) => E.simulateLocal(cp(sh.B), sh.st.dir, sh.st.speed, sh.st.w, sh.st.vy, { ...CFG, ...o });
const pots = r => JSON.stringify(r.sunk.slice().sort((a, b) => a.t - b.t).map(s => [s.n, s.pocket]));
const diff = (a, b) => { let w = 0; for (let i = 0; i < a.final.length; i++) { const p = a.final[i], q = b.final[i];
    if (p.sunk !== q.sunk) { w = Math.max(w, 1); continue; } if (!p.sunk) w = Math.max(w, Math.abs(p.x - q.x) / E.LX(), Math.abs(p.z - q.z) / E.LX()); } return w; };
const bits = (a, b) => a.final.every((p, i) => { const q = b.final[i]; return p.sunk === q.sunk && p.x === q.x && p.z === q.z && p.vx === q.vx; })
    && JSON.stringify(a.contacts.map(c => [c.t, c.a, c.b])) === JSON.stringify(b.contacts.map(c => [c.t, c.a, c.b]));
const median = a => { const s = a.slice().sort((x, y) => x - y); return s.length ? (s.length % 2 ? s[(s.length - 1) / 2] : (s[s.length / 2 - 1] + s[s.length / 2]) / 2) : NaN; };

const rows = [], out = { shots: [] };
for (const sh of S) {
    if (ONLY && sh.id !== ONLY) continue;
    const t0 = performance.now(); console.error('start', sh.id);
    const g = glob(sh); if (g.airTicks > 0) { rows.push(`${sh.id}: left out (air ticks ${g.airTicks})`); continue; }
    const p = glob(sh, 2 ** -50), runs = [1, 2, 3, 4, 5].map(seed => loc(sh, { seed }));
    if (runs.some(r => r.stuck)) { rows.push(`${sh.id}: STUCK ${runs.find(r => r.stuck).stuck}`); console.error(sh.id, 'stuck'); continue; }
    if (runs.some(r => r.air)) { rows.push(`${sh.id}: left out (a ball left the cloth in the local engine)`); continue; }
    const l = runs[0], naive = loc(sh, { seed: 1, naive: true }); if (naive.stuck) naive.air = true;
    const o = { id: sh.id, potsG: pots(g), potsP: pots(p), potsL: pots(l), potsN: naive.air ? null : pots(naive),
        dP: diff(g, p), dL: diff(g, l), dN: naive.air ? null : diff(g, naive), seedsBitSame: runs.every(r => bits(r, l)),
        commits: l.commits, events: g.events, violationsL: l.violations, violationsN: naive.violations ?? null, overlapN: naive.overlap ?? null,
        shareMedian: median(l.share), shares: l.share, Erise: Math.max(...runs.map(r => r.Erise || 0)), overlapL: l.overlap };
    out.shots.push(o);
    console.error(`${sh.id} ${(performance.now() - t0) | 0} ms`); rows.push(`${sh.id}: pots G ${o.potsG} P ${o.potsP === o.potsG ? '=' : o.potsP} L ${o.potsL === o.potsG ? '=' : o.potsL} naive ${o.potsN === o.potsG ? '=' : o.potsN}; dP ${o.dP.toExponential(1)} dL ${o.dL.toExponential(1)} dN ${o.dN?.toExponential(1)}; seeds same ${o.seedsBitSame}; commits ${o.commits} (global events ${o.events}); viol L ${o.violationsL} N ${o.violationsN} overlapN ${o.overlapN?.toExponential(1)}; share med ${o.shareMedian.toFixed(3)}`);
}
const K = out.shots, br = K.filter(o => o.id.startsWith('break'));
out.L1 = { kept: K.length, potsSameP: K.filter(o => o.potsP === o.potsG).length, potsSameL: K.filter(o => o.potsL === o.potsG).length, medDP: median(K.map(o => o.dP)), medDL: median(K.map(o => o.dL)) };
out.L2 = { allSeedsBitSame: K.every(o => o.seedsBitSame), shotsDiffering: K.filter(o => !o.seedsBitSame).map(o => o.id) };
out.L3 = { breaks: br.length, causalityBrokenBreaks: br.filter(o => o.violationsN > 0 || o.overlapN > 1e-6).length, potsSameNaive: K.filter(o => o.potsN === o.potsG).length };
out.L4 = { medianShareBreaks: median(br.flatMap(o => o.shares)), medianShareAll: median(K.flatMap(o => o.shares)) };

// L5: four times the top
const r0 = E.R(), g0 = E.G(); let l5 = [];
for (const sh of S) {
    if (!K.find(o => o.id === sh.id)) continue;
    const a = loc(sh, { seed: 1 }); E.setTop(r0 * 4, g0);
    const b = E.simulateLocal(sh.B.map(x => ({ ...x, x: x.x * 4, z: x.z * 4, r: x.r * 4 })), sh.st.dir, sh.st.speed * 2, sh.st.w.map(x => x / 2), sh.st.vy * 2, { ...CFG, seed: 1 });
    E.setTop(r0, g0);
    const same = pots(a) === pots(b) && a.final.every((p, i) => { const q = b.final[i]; return p.sunk === q.sunk && (p.sunk || (p.x === q.x / 4 && p.z === q.z / 4)); });
    l5.push({ id: sh.id, same });
}
out.L6 = { violations: K.reduce((a, o) => a + o.violationsL, 0), maxOverlap: Math.max(...K.map(o => o.overlapL)), maxErise: Math.max(...K.map(o => o.Erise)) };
out.L5 = { same: l5.filter(x => x.same).length, of: l5.length, differ: l5.filter(x => !x.same).map(x => x.id) };
for (const o of K) delete o.shares;
const summary = ['L1 ' + JSON.stringify(out.L1), 'L2 ' + JSON.stringify(out.L2), 'L3 ' + JSON.stringify(out.L3), 'L4 ' + JSON.stringify(out.L4), 'L5 ' + JSON.stringify(out.L5), 'L6 ' + JSON.stringify(out.L6)];
console.log(rows.join('\n') + '\n\n' + summary.join('\n'));
writeFileSync(OUT, JSON.stringify(out, null, 1));
