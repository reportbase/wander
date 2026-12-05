// EVC probe: crowd pool racks on the tick and by events (forced past eventsFit), times and pots. node runs/evc/probe.mjs [engine.js]
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
const file = process.env.ENGINE || new URL('../../pool-engine.js', import.meta.url).pathname;
const ctx = vm.createContext({ Math, Float32Array, Float64Array, console, Map, Set });
vm.runInContext(readFileSync(file, 'utf8') + '\n;this.E={simulate,simulateEvents,useEvents,strikeOf,ballOf,D,MU_TIP,R:()=>R,HEAD:()=>HEAD,refShots,scaleTest,CHALLENGES};', ctx);
const E = ctx.E;
const rng = s => { let a = s >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
export function crowds(rowsList = [9, 11, 13, 15, 17], per = 3) {
  const S = [], R = E.R(), CR = R / 2, HEAD = E.HEAD();
  for (const rows of rowsList) for (let k = 0; k < per; k++) {
    const rnd = rng(rows * 7919 + k * 104729 + 53), sp = 2 * CR + 0.012, x0 = 0.8 + 0.8 * rnd(), B = [E.ballOf(0, HEAD[0], (rnd() - 0.5) * 1.6)];
    for (let row = 0; row < rows; row++) for (let j = 0; j <= row; j++) B.push({ ...E.ballOf(B.length, x0 + row * sp * 0.866, (j - row / 2) * sp), r: CR, m: 1 / 8 });
    const w = B[0], o = B[1], deg = (rnd() - 0.5) * 6;
    S.push({ id: 'crowd' + rows + '-' + k, B, st: E.strikeOf(Math.atan2(o.z - w.z, o.x - w.x) + deg * E.D, 0, 0, 52, E.MU_TIP, 0) });
  }
  return S;
}
const cp = B => B.map(b => ({ ...b }));
const pots = s => JSON.stringify((s.sunk || []).map(p => [p.n, p.pocket]).sort((a, b) => a[0] - b[0]));
if (process.argv[1].endsWith('probe.mjs')) {
  for (const sh of crowds()) {
    E.useEvents(false); let t = Date.now(); const a = E.simulate(cp(sh.B), sh.st.dir, sh.st.speed, sh.st.w, sh.st.vy); const tt = Date.now() - t;
    t = Date.now(); const b = E.simulateEvents(cp(sh.B), sh.st.dir, sh.st.speed, sh.st.w, sh.st.vy); const te = Date.now() - t;
    console.log(sh.id, sh.B.length, 'tick', tt, 'ms', 'events', te, 'ms', 'pots same', pots(a) === pots(b), 'sunk', (a.sunk||[]).length, (b.sunk||[]).length);
  }
}
export { E, cp, pots, ctx };
