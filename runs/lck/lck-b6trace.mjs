// LCK post hoc: where break6's orders part, commit by commit (node runs/lck/lck-b6trace.mjs)
import { readFileSync } from 'node:fs'; import vm from 'node:vm';
const src = readFileSync('runs/lck/lck.mjs','utf8'); let LOCAL = src.slice(src.indexOf('String.raw`')+11, src.indexOf('}`;')+1);
LOCAL = LOCAL.replace('now = tau; commits++;', 'now = tau; commits++; if (opts.trace) opts.trace.push({ tau, C: C.slice(), T: T.slice(), Nt: N.map(x => x.t), Ni: N.map(x => x.items.map(e => e.k + (e.j ?? e.s ?? e.h ?? \'\')).join(\'/\')), S: B.map(b => [b.x, b.z, b.vx, b.vz]) });');
const ctx = vm.createContext({ Math, Float32Array, console });
vm.runInContext(readFileSync('pool-engine.js','utf8') + LOCAL + '\n;this.E={simulate,simulateLocal,LAYOUTS,strikeOf,D,MU_TIP};', ctx);
const E = ctx.E; let a = 20261204 >>> 0; const rnd = () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; };
let sh; for (let k = 0; k <= 6; k++) { const B = E.LAYOUTS.rack().B, deg = (rnd() - 0.5) * 6, pw = 20 + 40 * rnd(), fx = (rnd() - 0.5) * 0.6, fy = (rnd() - 0.5) * 0.6; sh = { B, st: E.strikeOf(deg * E.D, fx, fy, pw, E.MU_TIP, 0) }; }
const cp = B => B.map(b => ({...b}));
const tr = [1,2].map(seed => { const t = []; E.simulateLocal(cp(sh.B), sh.st.dir, sh.st.speed, sh.st.w, sh.st.vy, {seed, trace: t}); return t; });
// commits as a set of (participants, time): compare each ball's own sequence of events, which order cannot change if the engine is order-free
const per = t => { const m = new Map(); t.forEach((e, k) => e.C.forEach(i => { if (!m.has(i)) m.set(i, []); m.get(i).push({ k, tau: e.tau, C: e.C.join(','), S: e.S[i] }); })); return m; };
const A = per(tr[0]), Bm = per(tr[1]); let first = null;
for (const [i, sa] of A) { const sb = Bm.get(i) || []; for (let q = 0; q < Math.max(sa.length, sb.length); q++) { const x = sa[q], y = sb[q];
  if (!x || !y || x.tau !== y.tau || x.C !== y.C) { if (!first || Math.min(x?.tau ?? Infinity, y?.tau ?? Infinity) < first.tau) first = { i, q, tau: Math.min(x?.tau ?? Infinity, y?.tau ?? Infinity), x, y }; break; } } }
console.log('first ball event to differ:', JSON.stringify({ i: first.i, q: first.q, x: first.x && { k: first.x.k, tau: first.x.tau, C: first.x.C }, y: first.y && { k: first.y.k, tau: first.y.tau, C: first.y.C } }));
for (const [s, t, ev] of [[1, tr[0], first.x], [2, tr[1], first.y]]) { if (!ev) continue; console.log(`seed ${s}, the commits just before ball ${first.i}'s event (commit ${ev.k}):`);
  for (let k = Math.max(0, ev.k - 6); k <= ev.k; k++) { const e = t[k]; console.log(`  ${k}: tau ${e.tau} C ${e.C}  T[C] ${e.C.map(i => e.T[i]).join(' ')}  next of ${first.i}: ${e.Nt[first.i]} ${e.Ni[first.i]}`); } }
