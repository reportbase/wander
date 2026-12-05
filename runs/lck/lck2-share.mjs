// LCK run 2, post hoc: what the shares of run 1 and run 2 each count, on the 21 breaks (node runs/lck/lck2-share.mjs)
import { readFileSync } from 'node:fs'; import vm from 'node:vm';
const src = readFileSync('runs/lck/lck.mjs','utf8'); let LOCAL = src.slice(src.indexOf('String.raw`')+11, src.indexOf('}`;')+1);
// at each commit under rule 2, also count: balls with an earlier next event (active), and run 1's share (in reach at all, strike's V)
LOCAL = LOCAL.replace('const p2 = ok2[Math.floor(rnd() * ok2.length)]; pick = p2.c; share.push(p2.f);',
  'const p2 = ok2[Math.floor(rnd() * ok2.length)]; pick = p2.c; share.push(p2.f); { let o = 0, act = 0, r1 = 0; for (let k = 0; k < n; k++) { if (B[k].sunk || pick.C.includes(k)) continue; o++; if (N[k].t < pick.tau - TOL) act++; if (pick.C.some(i => reachOf(i, k, pick.tau))) r1++; } (opts.extra ||= []).push([act / o, r1 / o, p2.f, Vnow / V]); }');
const ctx = vm.createContext({ Math, Float32Array, console });
vm.runInContext(readFileSync('pool-engine.js','utf8') + LOCAL + '\n;this.E={simulateLocal,LAYOUTS,strikeOf,D,MU_TIP};', ctx);
const E = ctx.E; let a = 20261204 >>> 0; const rnd = () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const all = [];
for (let k = 0; k < 20; k++) { const B = E.LAYOUTS.rack().B, deg = (rnd() - 0.5) * 6, pw = 20 + 40 * rnd(), fx = (rnd() - 0.5) * 0.6, fy = (rnd() - 0.5) * 0.6;
  const st = E.strikeOf(deg * E.D, fx, fy, pw, E.MU_TIP, 0), o = { group: true, rule2: true, seed: 1 };
  const r = E.simulateLocal(B.map(b => ({ ...b })), st.dir, st.speed, st.w, st.vy, o); if (r && !r.air && o.extra) all.push(...o.extra); }
const col = c => all.map(x => x[c]).sort((p, q) => p - q), q = (s, f) => s[Math.min(s.length - 1, Math.floor(f * s.length))];
const mean = s => s.reduce((p, x) => p + x, 0) / s.length;
for (const [c, name] of [[0, 'active (earlier next event)'], [1, 'run 1 share (in reach at all, strike V)'], [2, 'run 2 share (disturbed)'], [3, 'V now / V at the strike']]) {
  const s = col(c); console.log(`${name}: mean ${mean(s).toFixed(3)} median ${q(s, 0.5).toFixed(3)} p90 ${q(s, 0.9).toFixed(3)} share > 0 ${(s.filter(x => x > 0).length / s.length).toFixed(3)}`); }
console.log('commits', all.length);
