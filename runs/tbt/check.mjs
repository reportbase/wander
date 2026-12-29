// TBT (29 Dec 2026): three balls touching at once, taken in turn, at once, by springs, and on the table. plans/tbt-plan.md.
// node runs/tbt/check.mjs   (about a minute); an engine file as argument plays the table's rows on that one
import fs from 'fs'; import vm from 'vm';
let sd = 7; const rnd = () => (sd = sd * 48271 % 2147483647) / 2147483647, mix = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const h3 = Math.sqrt(3) / 2, dot = (a, b) => a[0] * b[0] + a[1] * b[1], len = a => Math.hypot(...a);
// ── places in widths of a ball; the pairs that touch, each with its way n
const V = [[-h3, 0], [0, -.5], [0, .5]], line = k => Array.from({ length: k + 1 }, (_, i) => [i, 0]);
const rack = [[-1, 0]]; for (let r = 0; r < 5; r++) for (let j = 0; j <= r; j++) rack.push([r * h3, j - r / 2]);
const touching = P => { const T = []; P.forEach((p, i) => P.forEach((q, j) => { if (j > i && Math.abs(Math.hypot(q[0] - p[0], q[1] - p[1]) - 1) < 1e-9) T.push({ i, j, n: [q[0] - p[0], q[1] - p[1]] }); })); return T; };
const start = (P, u) => P.map((_, i) => i ? [0, 0] : [...u]), clos = (v, c) => dot([v[c.i][0] - v[c.j][0], v[c.i][1] - v[c.j][1]], c.n);
const push = (v, c, J) => { for (const k of [0, 1]) { v[c.i][k] -= J * c.n[k]; v[c.j][k] += J * c.n[k]; } };
function inTurn(T, v0, e) { const v = v0.map(a => [...a]); for (let g = 0; g < 1e5; g++) { let any = false; for (const c of T) { const w = clos(v, c); if (w > 1e-13) { push(v, c, (1 + e) / 2 * w); any = true; } } if (!any) return v; } return null; }
// the pushes, none pulling, that together stop the closing pairs (projected Gauss–Seidel); then e as far again
const stop = (T, v0) => { const v = v0.map(a => [...a]), J = T.map(() => 0); for (let g = 0; g < 1e5; g++) { let d = 0; T.forEach((c, k) => { const n = Math.max(0, J[k] + clos(v, c) / 2); push(v, c, n - J[k]); d = Math.max(d, Math.abs(n - J[k])); J[k] = n; }); if (d < 1e-15) break; } return v; };
function atOnce(T, v0) { let v = v0.map(a => [...a]); for (let g = 0; g < 1e4; g++) { const C = T.filter(c => clos(v, c) > 1e-13); if (!C.length) return v; const s = stop(C, v); v = v.map((a, i) => [2 * s[i][0] - a[0], 2 * s[i][1] - a[1]]); } return null; }
function springs(T, v0, p, h = 1e-3) { const n = v0.length, f = x => { const a = Array(2 * n).fill(0); let on = false; for (const c of T) { const s = (x[2 * c.i] - x[2 * c.j]) * c.n[0] + (x[2 * c.i + 1] - x[2 * c.j + 1]) * c.n[1]; if (s > 0) { on = true; const F = s ** p; a[2 * c.i] -= F * c.n[0]; a[2 * c.i + 1] -= F * c.n[1]; a[2 * c.j] += F * c.n[0]; a[2 * c.j + 1] += F * c.n[1]; } } a.on = on; return a; };
    let x = Array(2 * n).fill(0), v = v0.flat(), t = 0;   // Runge and Kutta's fourth-order step
    for (;;) { const k1 = f(x); if (t > 1 && !k1.on && T.every(c => (v[2 * c.i] - v[2 * c.j]) * c.n[0] + (v[2 * c.i + 1] - v[2 * c.j + 1]) * c.n[1] <= 1e-12)) break; if (t > 400) break;
        const at = (a, s) => x.map((q, k) => q + s * a[k]), v2 = v.map((q, k) => q + h / 2 * k1[k]), k2 = f(at(v, h / 2)), v3 = v.map((q, k) => q + h / 2 * k2[k]), k3 = f(at(v2, h / 2)), v4 = v.map((q, k) => q + h * k3[k]), k4 = f(at(v3, h));
        x = x.map((q, k) => q + h / 6 * (v[k] + 2 * v2[k] + 2 * v3[k] + v4[k])); v = v.map((q, k) => q + h / 6 * (k1[k] + 2 * k2[k] + 2 * k3[k] + k4[k])); t += h; }
    return v0.map((_, i) => [v[2 * i], v[2 * i + 1]]); }
const far = (a, b) => Math.max(...a.map((p, i) => Math.hypot(p[0] - b[i][0], p[1] - b[i][1]))), en = v => v.reduce((s, a) => s + dot(a, a), 0), f3 = x => x.toFixed(3), show = v => v.map(a => `(${f3(a[0])}, ${f3(a[1])})`).join(' ');
const lop = v => { let m = 0; rack.forEach((p, i) => rack.forEach((q, j) => { if (Math.abs(p[0] - q[0]) < 1e-9 && Math.abs(p[1] + q[1]) < 1e-9) m = Math.max(m, Math.hypot(v[i][0] - v[j][0], v[i][1] + v[j][1])); })); return m; };
{ const T = touching(V), v = start(V, [1, 0]); console.log('THE V. white, one, other'); console.log('  in turn', show(inTurn(T, v, 1)), '| listed the other way', show(inTurn([...T].reverse(), v, 1))); console.log('  in turn, 0.96 back', show(inTurn(T, v, .96)));
  console.log('  at once', show(atOnce(T, v))); for (const p of [1.5, 1]) console.log(`  springs ${p}`, show(springs(T, v, p))); }
for (const k of [2, 3, 4]) { const P = line(k), T = touching(P), v = start(P, [1, 0]), a = inTurn(T, v, 1); let d = 0; for (let i = 0; i < 50; i++) d = Math.max(d, far(a, inTurn(mix(T), v, 1)));
  console.log(`WHITE AND ${k} IN A LINE. in turn`, a.map(x => f3(x[0])).join(' '), `(50 orders, apart by ${d.toExponential(0)}) | at once`, atOnce(T, v).map(x => f3(x[0])).join(' '), '| springs 1.5', springs(T, v, 1.5).map(x => f3(x[0])).join(' '), '| springs 1', springs(T, v, 1).map(x => f3(x[0])).join(' ')); }
{ const T = touching(rack), v = start(rack, [1, 0]), S = springs(T, v, 1.5), S2 = springs(T, v, 1.5, 2e-3), L = springs(T, v, 1), A = atOnce(T, v);
  for (const e of [1, .96]) { const O = Array.from({ length: 200 }, () => inTurn(mix(T), v, e)), sp = rack.map((_, i) => { const s = O.map(o => len(o[i])); return Math.max(...s) - Math.min(...s); }); const m = O.map(o => far(o, S)).sort((a, b) => a - b);
    console.log(`THE TIGHT RACK, dead straight, ${e} back. 200 orders: a ball's speed goes over a span of up to ${f3(Math.max(...sp))}; mirror broken by ${f3(Math.min(...O.map(lop)))} to ${f3(Math.max(...O.map(lop)))}; from the 3/2 springs, middle order ${f3(m[100])}, best ${f3(m[0])}, worst ${f3(m[199])}`); }
  console.log(`  the engine's own listing from the springs ${f3(far(inTurn(T, v, 1), S))}, at once ${f3(far(A, S))}, its mirror ${lop(A).toExponential(0)}; springs' mirror ${lop(S).toExponential(0)}, energy kept ${f3(en(S))} (at once ${f3(en(A))}); 3/2 against 1 ${f3(far(S, L))}; half the step moves it ${far(S, S2).toExponential(0)}`);
  console.log('  speeds: at once', A.map(x => f3(len(x))).join(' ')); console.log('          springs', S.map(x => f3(len(x))).join(' ')); console.log('        springs 1', L.map(x => f3(len(x))).join(' ')); }
// ── on the table
const ctx = vm.createContext({ Math, console, Float32Array, Float64Array, Int8Array, Int32Array, performance: { now: () => 0 } }); vm.runInContext(fs.readFileSync(process.argv[2] || new URL('../../pool-engine.js', import.meta.url), 'utf8'), ctx); const E = s => vm.runInContext(s, ctx);
const R = E('R'), sim = E('simulate'), strike = E('strikeOf'), pd = E('pairOfDeg'), own = E('LAYOUTS').rack().B;
const tight = own.map(b => ({ ...b })); { const x0 = own[1].x; let k = 1; for (let r = 0; r < 5; r++) for (let j = 0; j <= r; j++, k++) { tight[k].x = x0 + r * 2 * R * h3; tight[k].z = (j - r / 2) * 2 * R; } }
const play = (B, a, d = 0) => { const st = strike(pd(a), 0, 0, 45); return sim(B.map(b => ({ ...b, x: b.x + (b.cue ? d : 0) })), st.u, st.speed, st.w, st.vy); };
const ends = s => { const o = {}; s.final.forEach(b => { o[b.n] = b.sunk ? null : [b.x / R, b.z / R]; }); return { o, pots: s.sunk.map(p => p.n).sort((a, b) => a - b).join(' ') || 'none', n: s.contacts.length }; };
const gap = (a, b) => Math.max(...Object.keys(a.o).map(k => !a.o[k] !== !b.o[k] ? 99 : a.o[k] ? Math.hypot(a.o[k][0] - b.o[k][0], a.o[k][1] - b.o[k][1]) : 0));
for (const [nm, B, a] of [['tight, 3.25° off', tight, 3.25], ['tight, dead straight', tight, 0], ['the page\'s, 3.25° off', own, 3.25], ['the page\'s, dead straight', own, 0]]) {
    const s0 = ends(play(B, a)), O = Array.from({ length: 20 }, () => ends(play([B[0], ...mix(B.slice(1))], a))), N = Array.from({ length: 10 }, (_, i) => ends(play(B, a, (i + 1) * 1e-15 * R)));
    console.log(`ON THE TABLE, ${nm}: pots ${s0.pots} (${s0.n} contacts); other listings: other pots in ${O.filter(o => o.pots !== s0.pots).length} of 20, farthest ball moved by ${Math.max(...O.map(o => gap(o, s0))).toExponential(1)} R (99: potted in one and not the other); nudged 1e-15: other pots in ${N.filter(o => o.pots !== s0.pots).length} of 10, ${Math.max(...N.map(o => gap(o, s0))).toExponential(1)} R`); }
{ const out = []; for (const s of E('refShots()')) { const c = sim(s.B, s.st.u, s.st.speed, s.st.w, s.st.vy).contacts; let k = 0; for (let i = 1; i < c.length; i++) if (Math.abs(c[i].t - c[i - 1].t) < 1e-12 && [c[i].a, c[i].b].some(n => n === c[i - 1].a || n === c[i - 1].b)) k++; if (k) out.push(`${s.id} ${k}`); } console.log('REFERENCE SHOTS with two contacts sharing a ball at one moment:', out.join(', ') || 'none'); }
