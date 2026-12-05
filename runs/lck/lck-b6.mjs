// LCK post hoc: break6 under five random orders (node runs/lck/lck-b6.mjs)
import { readFileSync } from 'node:fs'; import vm from 'node:vm';
const src = readFileSync('runs/lck/lck.mjs','utf8'); const LOCAL = src.slice(src.indexOf('String.raw`')+11, src.indexOf('}`;')+1);
const ctx = vm.createContext({ Math, Float32Array, console });
vm.runInContext(readFileSync('pool-engine.js','utf8') + LOCAL + '\n;this.E={simulate,simulateLocal,LAYOUTS,strikeOf,D,MU_TIP};', ctx);
const E = ctx.E; let a = 20261204 >>> 0; const rnd = () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; };
let sh; for (let k = 0; k <= 6; k++) { const B = E.LAYOUTS.rack().B, deg = (rnd() - 0.5) * 6, pw = 20 + 40 * rnd(), fx = (rnd() - 0.5) * 0.6, fy = (rnd() - 0.5) * 0.6; sh = { B, st: E.strikeOf(deg * E.D, fx, fy, pw, E.MU_TIP, 0) }; }
const cp = B => B.map(b => ({...b}));
const R = [1,2,3,4,5].map(seed => E.simulateLocal(cp(sh.B), sh.st.dir, sh.st.speed, sh.st.w, sh.st.vy, {seed}));
for (const r of R) { let k = 0; const c0 = R[0].contacts; while (k < Math.min(c0.length, r.contacts.length) && c0[k].t === r.contacts[k].t && c0[k].a === r.contacts[k].a) k++;
  const dx = Math.max(...r.final.map((b,i)=> b.sunk||R[0].final[i].sunk ? 0 : Math.abs(b.x-R[0].final[i].x)));
  console.log('commits', r.commits, 'contacts', r.contacts.length, 'same contacts to', k, k < c0.length ? JSON.stringify([c0[k], r.contacts[k]]) : '', 'max dx', dx, JSON.stringify(r.sunk.map(s=>[s.n,s.pocket]))); }
