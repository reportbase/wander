// TBT, the freeze put right (29 Dec 2026): breaks of the page's own rack, how many end with a ball still going, how far two balls
// sink into each other, and how many are handed to the tick. node runs/tbt/freeze.mjs [ENGINE.js] [seed] [breaks]
import fs from 'fs'; import vm from 'vm';
const c = vm.createContext({ Math, console, Float32Array, Float64Array, Int8Array, Int32Array, performance: { now: () => 0 } });
vm.runInContext(fs.readFileSync(process.argv[2] || new URL('../../pool-engine.js', import.meta.url), 'utf8'), c); const E = s => vm.runInContext(s, c);
let sd = +process.argv[3] || 7; const rnd = () => (sd = sd * 48271 % 2147483647) / 2147483647, sim = E('simulate'), strike = E('strikeOf'), pd = E('pairOfDeg'), R = E('R'), rack = E('LAYOUTS').rack().B, N = +process.argv[4] || 1000;
let frozen = 0, tick = 0, most = 0, ms = 0; const sank = [];
for (let q = 0; q < N; q++) {
    const st = strike(pd(-12 + 24 * rnd()), (rnd() - .5) * .8, (rnd() - .5) * .8, 10 + 50 * rnd()), t = Date.now(), x = sim(rack.map(b => ({ ...b })), st.u, st.speed, st.w, st.vy); ms += Date.now() - t;
    if (x.final.some(b => !b.sunk && Math.hypot(b.vx, b.vz) > 1e-9)) frozen++;
    if (x.events === undefined) { tick++; continue; } most = Math.max(most, x.events);
    const gone = {}; x.sunk.forEach(p => { gone[p.n] = 1; }); let m = 0; const on = x.final.map((b, i) => i).filter(i => !gone[x.final[i].n]);
    for (const f of x.frames) for (const i of on) for (const j of on) if (j > i) m = Math.max(m, 1 - Math.hypot(f[2 * i] - f[2 * j], f[2 * i + 1] - f[2 * j + 1]) / (2 * R)); sank.push(m); }
console.log(`${N} breaks: frozen ${frozen}, played by the tick ${tick}, most events ${most}, the farthest two balls sank into each other ${Math.max(...sank).toExponential(1)} of the way between them, ${(ms / N).toFixed(1)} ms a break`);
