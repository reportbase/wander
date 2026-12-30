// TBT run 4 (29 Dec 2026, plans/tbt-plan.md): a ball that stays against a cushion, in the pool engine and in relations.mjs.
// node runs/tbt/cushion.mjs breaks SEED N | shots SEED N [OLD_ENGINE] | old OLD_ENGINE
import fs from 'fs'; import vm from 'vm'; import { relationsOf, play } from '../rle/relations.mjs';
const c = vm.createContext({ Math, console, Float32Array, Float64Array, Int8Array, Int32Array, performance: { now: () => 0 } }); vm.runInContext(fs.readFileSync(new URL('../../pool-engine.js', import.meta.url), 'utf8'), c); const E = s => vm.runInContext(s, c);
const LX = E('LX'), LZ = E('LZ'), R = E('R'), G = E('G'), sim = E('simulate'), strike = E('strikeOf'), pd = E('pairOfDeg'), q = E('RATIO'), own = E('LAYOUTS').rack().B, h3 = Math.sqrt(3) / 2;
const ratio = Object.fromEntries(['roll', 'slide', 'spin', 'eBall', 'gripA', 'gripB', 'gripC', 'eps', 'eRail', 'fadeRail', 'muRail', 'cushH', 'eTable', 'bounce', 'gone'].map(k => [k, q[k]])), V0 = Math.sqrt(E('TOP0').R * E('TOP0').G);
const turn = { press: q.press, sink: q.sink }, once = { ...turn, together: true };   // the ratios of a speed are over √(GR), as eps is
let sd = 23; const rnd = () => (sd = sd * 48271 % 2147483647) / 2147483647, mix = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const scene = ({ B, st }, x, d = 0) => ({ G, ratio: { ...ratio, ...x }, ref: R, marks: [[-LX / 2, 0], [LX / 2, 0]], tableV: [0, 0], segs: E('RAIL_SEGS'), noses: E('NOSES'), sides: [[-1, 0], [1, 0], [0, -1], [0, 1]].map(o => ({ p: [o[0] * LX / 2, o[1] * LZ / 2], o })), holes: E('HOLES'),
    balls: B.map(b => ({ n: b.n, p: [b.x + (b.cue ? d : 0), b.z], r: b.r, vy: b.cue ? st.vy || 0 : 0, v: b.cue ? [st.speed * st.u[0], st.speed * st.u[1]] : [0, 0], w: b.cue ? st.w : [0, 0, 0] })) });
const go = (s, x, d, peek) => { const S = relationsOf(scene(s, x, d)), r = play(S, null, peek); r.o = {}; S.name.forEach((n, i) => { if (i) r.o[n] = r.at[i]; }); r.pots = r.log.filter(l => l.startsWith('pot')).map(l => +l.split(' ')[1]).sort((a, b) => a - b).join(' ') || 'none'; return r; };
const gap = (a, b) => Math.max(...Object.keys(a.o).map(k => !a.o[k] !== !b.o[k] ? 99 : a.o[k] ? Math.hypot(a.o[k][0] - b.o[k][0], a.o[k][1] - b.o[k][1]) * LX / R : 0));   // in R
const moving = (S => (w, e) => { let s = 0; for (let i = 1; i < e.length; i++) s += w[0][i][0] ** 2 + w[0][i][1] ** 2 + .4 * (e[i][0] ** 2 + e[i][1] ** 2 + e[i][2] ** 2); return s; })();   // for balls of one size
const last = { ...once, last: q.piece, part: true, rest: true }; sd = +process.argv[3] || 7; const N = +process.argv[4], part = process.argv[2];
const ends = s => { const o = {}; s.final.forEach(b => { o[b.n] = b.sunk ? null : [b.x / LX + .5, b.z / LX]; }); return { o }; };
const engine = (file, watch) => { const x = vm.createContext({ Math, console, Float32Array, Float64Array, Int8Array, Int32Array, performance: { now: () => 0 }, watch: null }); let t = fs.readFileSync(file, 'utf8');
    if (watch) { const a = "        t += dt; events++;\n"; if (!t.includes(a)) throw Error('no place to watch'); t = t.replace(a, "        t += dt; events++; if (watch) watch(dt);\n"); } vm.runInContext(t, x); return x; };
const NOW = new URL('../../pool-engine.js', import.meta.url), play1 = (x, s, d = 0) => vm.runInContext('simulate', x)(s.B.map(b => ({ ...b, x: b.x + (b.cue ? d : 0) })), s.st.u, s.st.speed, s.st.w, s.st.vy);
const count = (x, s) => { let n = 0, most = 0; x.watch = dt => { n = dt > 0 ? 0 : n + 1; most = Math.max(most, n); }; const r = play1(x, s); x.watch = null; return [most, r]; };
if (part === 'breaks') { const X = engine(NOW, true); let most = 0, ev = 0, frozen = 0, tick = 0; for (let i = 0; i < N; i++) { const s = { B: own, st: strike(pd(-12 + 24 * rnd()), (rnd() - .5) * .8, (rnd() - .5) * .8, 10 + 50 * rnd()) }, [m, r] = count(X, s); most = Math.max(most, m); if (r.events === undefined) tick++; else ev = Math.max(ev, r.events); if (r.events >= 200000) frozen++; }
    console.log(`1. ${N} BREAKS (seed ${process.argv[3]}): frozen ${frozen}, by the tick ${tick}, most events ${ev}, most at one moment ${most}`); }
// the white as a head-on hit leaves it, hardly going and with its follow kept, close to a cushion: by itself; behind a ball on it; behind two on it.
// (Shots struck from afar, 540 of them, never pressed a ball against a cushion: nothing to see in them.)
const ball = (n, x, z) => E('ballOf')(n, x, z), top = LZ / 2 - R;
const made = i => { const x = LX / 4 + (rnd() - .5) * .2 * LX, c = i % 3, a = pd(90 + (rnd() - .5) * 50), v = .5 * rnd(), f = 6 + 30 * rnd(), side = (rnd() - .5) * 10, g = () => rnd() < .5 ? 0 : .05 * rnd() * R;
    const st = { u: a, speed: v, w: [f * a[1] / R, side / R, -f * a[0] / R], vy: 0 }, near = 1e-9 * R + .5 * R * rnd();
    if (c === 0) return { c, st, B: [ball(0, x, top - near), ball(1, -x, 0)] };
    if (c === 1) { const y = top - g(); return { c, st, B: [ball(0, x - (2 * R + near) * a[0], y - (2 * R + near) * a[1]), ball(1, x, y)] }; }
    const h = R * (1 + 1e-9 + .3 * rnd()); return { c, st, B: [ball(0, x + (rnd() - .5) * .2 * R, top - Math.sqrt(4 * R * R - (h - .1 * R) ** 2) - .2 * R * rnd() - .02 * R), ball(1, x - h, top - g()), ball(2, x + h, top - g())] }; };
if (part === 'shots') { const X = engine(NOW, true), O = process.argv[5] && engine(process.argv[5], true), names = ['the white by itself', 'behind a ball on the cushion', 'behind two on the cushion'], half = engine(NOW), tenth = engine(NOW); vm.runInContext('RATIO.piece /= 2', half); vm.runInContext('RATIO.press /= 10; setTop(R, G)', tenth);
    const T = names.map(() => ({ n: 0, most: 0, was: 0, old: [], half: [], tenth: [], rel: [], self: 0, odd: 0, off: 0 })), g2 = (a, b) => gap(ends(a), ends(b)), mid = a => [...a].sort((x, y) => x - y)[a.length >> 1]?.toExponential(1) + ' / ' + Math.max(...a).toExponential(1);
    for (let i = 0; i < N; i++) { const s = made(i), o = T[s.c], [m, r] = count(X, s); o.n++; o.most = Math.max(o.most, m); if (O) { const [w, p] = count(O, s); o.was = Math.max(o.was, w); o.old.push(g2(r, p)); } o.half.push(g2(r, play1(half, s))); o.tenth.push(g2(r, play1(tenth, s)));
        const d = gap(ends(r), go(s, last)); if (d < 1e-3) o.rel.push(d); else if (g2(r, play1(X, s, 1e-12 * R)) > 1e-3) o.self++; else { o.odd++; if (o.odd < 4) console.log('  parted', i, names[s.c], d.toExponential(1)); }
        if (gap(ends(r), go(s, { ...last, rest: false })) > 1e-3) o.off++; }
    T.forEach((o, c) => console.log(`${names[c]}: ${o.n} shots; most events at one moment ${o.most}${O ? ', before ' + o.was + '; from before, R, middle / most ' + mid(o.old) : ''}; 3. pieces half as long ${mid(o.half)}, press a tenth ${mid(o.tenth)}; 4. like the relations ${o.rel.length} (${mid(o.rel)}), where a nudge parts it ${o.self}, otherwise ${o.odd}; without the rule there, other in ${o.off}`)); }
