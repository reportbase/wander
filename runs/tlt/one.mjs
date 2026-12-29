// TLT run 1 (29 Dec 2026, plans/tlt-plan.md): one ball on a slope, by the tick and by pieces, against the exact form. node runs/tlt/one.mjs SEED N
import fs from 'fs'; import vm from 'vm';
const c = vm.createContext({ Math, console, Float32Array, Float64Array, Int8Array, Int32Array, performance: { now: () => 0 } }); vm.runInContext(fs.readFileSync(new URL('../../pool-engine.js', import.meta.url), 'utf8'), c); const E = s => vm.runInContext(s, c);
const R = E('R'), G = E('G'), MU = E('MU'), MU_S = E('MU_S'), H = E('FRAME / SUB'), cloth = E('cloth'), ballOf = E('ballOf'), setSlope = E('s => { SLOPE = s; }'), len = Math.hypot;
let sd = +process.argv[2] || 7; const N = +process.argv[3] || 200, rnd = () => (sd = sd * 48271 % 2147483647) / 2147483647;
// q' = A - K q/|q|, exactly: when it is gone, and [q, its sum] after t
const gone = (q, A, K) => { const a2 = A[0] ** 2 + A[1] ** 2, l = len(...q), top = K * l + A[0] * q[0] + A[1] * q[1]; return l === 0 ? 0 : K * K > a2 ? top / (K * K - a2) : Infinity; };
function exact(q, A, K, t) { const a = len(...A), l = len(...q), e = [A[0] / a, A[1] / a], al = q[0] * e[0] + q[1] * e[1], ac = q[1] * e[0] - q[0] * e[1], s = Math.sign(ac) || 1, k = K / a, t0 = Math.abs(ac) / (l + al);
    const c = l / (1 + t0 * t0), P = (y, p, j) => t0 ** j * -Math.expm1(p * Math.log(y)) / p, time = y => c / a * (P(y, k - 1, 0) + P(y, k + 1, 2)); let lo = 0, hi = 1;   // y: τ over what it was, so that no power runs over
    for (let i = 0; i < 2000; i++) { const m = (lo + hi) / 2; if (m === lo || m === hi) break; if (time(m) > t) lo = m; else hi = m; } const y = hi, x = y * t0, g = c * y ** (k - 1);
    const Q = [g * (1 - x * x), s * 2 * g * x], D = [c * c / a * (P(y, 2 * k - 2, 0) - P(y, 2 * k + 2, 4)), s * 2 * c * c / a * (P(y, 2 * k - 1, 1) + P(y, 2 * k + 1, 3))], back = v => [v[0] * e[0] - v[1] * e[1], v[0] * e[1] + v[1] * e[0]]; return [back(Q), back(D), k > 1 ? c / a * (1 / (k - 1) + t0 * t0 / (k + 1)) : Infinity]; }
// the whole of a shot to tE: slide, then roll. How q goes for t: `go`
const add = (a, b, k = 1) => [a[0] + k * b[0], a[1] + k * b[1]];
function path(b, a, tE, go) { let x = [b.x, b.z], v = [b.vx, b.vz], t = 0, n = 0; const u0 = [b.vx + b.r * b.wz, b.vz - b.r * b.wx], T = gone(u0, a, 3.5 * MU_S), t1 = Math.min(T, tE);
    { const [u, D, k] = go(u0, a, 3.5 * MU_S, t1, T); n += k; x = [0, 1].map(h => x[h] + v[h] * t1 + 5 / 14 * a[h] * t1 * t1 + 2 / 7 * (D[h] - u0[h] * t1)); v = [0, 1].map(h => v[h] + 5 / 7 * a[h] * t1 + 2 / 7 * (u[h] - u0[h])); t = t1; }
    if (t < tE) { const A = [5 / 7 * a[0], 5 / 7 * a[1]], T2 = gone(v, A, MU), t2 = Math.min(T2, tE - t), [w, D, k] = go(v, A, MU, t2, T2); n += k; x = add(x, D); v = w; } return { x, v, n }; }
const byForm = (q, A, K, t, T) => { const [Q, D] = exact(q, A, K, t); return [t >= T ? [0, 0] : Q, D, 1]; };
// one piece: how q goes, by four looks (Runge and Kutta), the last piece ending at rest when q is gone in it
const pull = (q, A, K) => { const l = len(...q); return l ? add(A, q, -K / l) : A; };
const look = (q, A, K, h) => { const a = pull(q, A, K), b = pull(add(q, a, h / 2), A, K), d = pull(add(q, b, h / 2), A, K), e = pull(add(q, d, h), A, K); return [add(q, [0, 1].map(i => a[i] + 2 * b[i] + 2 * d[i] + e[i]), h / 6), add([q[0] * h, q[1] * h], [0, 1].map(i => a[i] + b[i] + d[i]), h * h / 6)]; };
// pieces of steady pull: q carried rightly to the end of each, the place by the steady pull that takes q there
const pieces = cut => (q, A, K, t, T) => { let s = 0, n = 0, D = [0, 0]; while (s < t) { let h = Math.min(cut(q, A), t - s); if (t - s - h < 1e-9 * t || T <= t && len(...q) * (t - s) < 1e-9 * R) h = t - s;   // what is left to go is a billionth of a radius: to the end
     const Q = s + h >= T ? [0, 0] : look(q, A, K, h)[0]; D = add(D, add(q, Q), h / 2); q = Q; s = s + h >= t ? t : s + h; if (++n > 1e6) throw Error('stuck'); } return [q, D, n]; };
const byTurn = d => (q, A) => { const x = Math.abs(q[0] * A[1] - q[1] * A[0]), l2 = q[0] ** 2 + q[1] ** 2; return x > 0 ? d * l2 / x : Infinity; };   // |q| over what bends it, a share d of it
const byLook = d => (q, A) => q[0] * A[0] + q[1] * A[1] > 0 ? byTurn(d)(q, A) : d * len(...q) / len(...A);   // 4b, after 4 was killed: one going uphill hardly bends until it swings round, so look at how soon it may
const tick = (b, tE, h) => { b = { ...b }; const n = Math.round(tE / h); for (let i = 0; i < n; i++) { cloth(b, h); b.x += b.vx * h; b.z += b.vz * h; } return { x: [b.x, b.z], v: [b.vx, b.vz], n }; };
const off = (p, q) => len(p.x[0] - q.x[0], p.x[1] - q.x[1]) / R, mid = a => [...a].sort((x, y) => x - y)[a.length >> 1], f = x => x.toExponential(1);
let miss1 = 0; const T1 = [], T2 = [], rT = [], P = [.4, .2, .1, .05, .025].map(d => ({ d, e: [], n: [] })), W = [.02, .01, .005].map(d => ({ d, e: [] })); const L = [.4, .2, .1, .05, .025].map(d => ({ d, e: [], n: [] })); let better = 0, better2 = 0, ticks = [], bad = 0;
for (let i = 0; i < N; i++) { const pair = () => { for (;;) { const p = [2 * rnd() - 1, 2 * rnd() - 1], l = len(...p); if (l > .1 && l < 1) return [p[0] / l, p[1] / l]; } };
    const s = .0005 + .03 * rnd(), n = pair(), sl = [s * n[0], s * n[1]], a = [G * sl[0], G * sl[1]], d = pair(), sp = (2 + 18 * rnd()) * R / .0286, w = [(rnd() - .5) * 2, 0, (rnd() - .5) * 2].map(x => x * sp * .1 / R), k = .1; setSlope(sl);
    const b = { ...ballOf(0, 0, 0), y: 0, vy: 0, vx: k * sp * d[0], vz: k * sp * d[1], wx: w[0], wy: 0, wz: w[2] }, tE = 96 * H * Math.ceil((.5 + 1.5 * rnd()) / (96 * H)), ref = path(b, a, tE, byForm);
    // 1: when the slip is gone, against the form's own time to τ = 0
    const u0 = [b.vx + b.r * b.wz, b.vz - b.r * b.wx], T = gone(u0, a, 3.5 * MU_S), z = exact(u0, a, 3.5 * MU_S, T); miss1 = Math.max(miss1, Math.abs(z[2] / T - 1));
    const e1 = off(tick(b, tE, H), ref), e2 = off(tick(b, tE, H / 2), ref); T1.push(e1); T2.push(e2); rT.push(e2 / e1); ticks.push(Math.round(tE / H));
    for (const p of P) { const r = path(b, a, tE, pieces(byTurn(p.d))); p.e.push(off(r, ref)); p.n.push(r.n); if (p.d === .05) { if (off(r, ref) < e1 && r.n < Math.round(tE / H)) better++; } }
    for (const p of L) { const r = path(b, a, tE, pieces(byLook(p.d))); p.e.push(off(r, ref)); p.n.push(r.n); if (p.d === .05 && off(r, ref) < e1 && r.n < Math.round(tE / H)) better2++; }
    for (const p of W) p.e.push(off(path(b, a, tE, pieces(() => p.d)), ref)); }
console.log(`${N} shots (seed ${process.argv[2]}), a tick ${f(H)} s; places against the exact form, in R`);
console.log(`1. when the slip is gone, against the form: furthest ${f(miss1)} of it`);
console.log(`2. the tick: middle ${f(mid(T1))}, most ${f(Math.max(...T1))}; half as long: ${f(mid(T2))}; the ratio, middle ${mid(rT).toFixed(3)}; ticks, middle ${mid(ticks)}`);
console.log('3. pieces of one length (s): ' + W.map(p => `${p.d}: ${f(mid(p.e))}`).join(', ') + '; ratios, middle ' + [1, 2].map(j => mid(W[j].e.map((e, i) => e / W[j - 1].e[i])).toFixed(3)).join(' '));
console.log('   pieces by the turn: ' + P.map(p => `δ ${p.d}: middle ${f(mid(p.e))}, most ${f(Math.max(...p.e))}, pieces ${mid(p.n)} (most ${Math.max(...p.n)})`).join('; ') + '; ratios ' + P.slice(1).map((p, j) => mid(p.e.map((e, i) => e / P[j].e[i])).toFixed(3)).join(' '));
console.log(`4. at δ 0.05 nearer than the tick and fewer: ${better} of ${N}`);
const say = P => P.map(p => `δ ${p.d}: middle ${f(mid(p.e))}, most ${f(Math.max(...p.e))}, pieces ${mid(p.n)} (most ${Math.max(...p.n)})`).join('; ');
console.log('4b. going uphill, cut by how soon it may turn: ' + say(L) + `; at δ 0.05 nearer than the tick and fewer: ${better2} of ${N}`);
// 4c: a piece as long as keeps its steady pull within ε R of the way: the pull turns at |A| across/|q|, so in h the way is off by up to K·(that)·h³/(9√3·... ) < K·|A×q|/|q|²·h³/12; and never longer than half of |q| over |A|
// going uphill, where it may swing round. The end of each is placed by the four looks, so that only what falls inside a piece is off by ε
const fine = eps => (q, A, K, t, T) => { let s = 0, n = 0, D = [0, 0], sag = 0; while (s < t) { const l = len(...q), x = Math.abs(q[0] * A[1] - q[1] * A[0]) / (l * l || 1), up = q[0] * A[0] + q[1] * A[1] < 0;
    let h = Math.min(x > 0 ? Math.cbrt(12 * eps * R / (K * x)) : Infinity, x > 0 ? .5 / x : Infinity, up ? .5 * l / len(...A) : Infinity, t - s); if (t - s - h < 1e-9 * t || T <= t && l * (t - s) < 1e-9 * R) h = t - s;
    let [Q, d] = look(q, A, K, h); if (s + h >= T) { Q = [0, 0]; d = [q[0] * h / 2, q[1] * h / 2]; } D = add(D, d); q = Q; s = s + h >= t ? t : s + h; if (++n > 1e6) throw Error('stuck'); } return [q, D, n]; };
sd = +process.argv[2] || 7; const F = [1e-3, 1e-4, 1e-5, 1e-6].map(d => ({ d, e: [], n: [] })); let b3 = 0; const worst = [];
for (let i = 0; i < N; i++) { const pair = () => { for (;;) { const p = [2 * rnd() - 1, 2 * rnd() - 1], l = len(...p); if (l > .1 && l < 1) return [p[0] / l, p[1] / l]; } };
    const s = .0005 + .03 * rnd(), n = pair(), sl = [s * n[0], s * n[1]], a = [G * sl[0], G * sl[1]], d = pair(), sp = (2 + 18 * rnd()) * R / .0286, w = [(rnd() - .5) * 2, 0, (rnd() - .5) * 2].map(x => x * sp * .1 / R), k = .1; setSlope(sl);
    const b = { ...ballOf(0, 0, 0), y: 0, vy: 0, vx: k * sp * d[0], vz: k * sp * d[1], wx: w[0], wy: 0, wz: w[2] }, tE = 96 * H * Math.ceil((.5 + 1.5 * rnd()) / (96 * H)), ref = path(b, a, tE, byForm);
    for (const p of F) { const r = path(b, a, tE, fine(p.d)); p.e.push(off(r, ref)); p.n.push(r.n); if (p.d === 1e-5) { worst.push([off(r, ref), s, 5 / 7 * s * G / MU]); if (off(r, ref) < T1[i] && r.n < Math.round(tE / H)) b3++; } } }
console.log('4c. cut by the miss it makes: ' + F.map(p => `ε ${p.d}: middle ${f(mid(p.e))}, most ${f(Math.max(...p.e))}, pieces ${mid(p.n)} (most ${Math.max(...p.n)})`).join('; ') + `; at ε 1e-5 nearer than the tick and fewer: ${b3} of ${N}`);
console.log('    the furthest three at ε 1e-5 [R, slope, pull over drag]: ' + worst.sort((x, y) => y[0] - x[0]).slice(0, 3).map(w => w.map(x => x.toPrecision(3)).join(' ')).join('; '));
