// VSK run 3: swarm-engine.js against vicsek.py (plans/vsk-plan.md, V8-V11). Run from the repository's root:
//   python3 runs/vsk/engine-ref.py state /tmp/s.json && python3 runs/vsk/engine-ref.py order /tmp/o.json
//   node runs/vsk/engine-check.mjs /tmp/s.json /tmp/o.json
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
const ctx = { Math, Float64Array }; vm.createContext(ctx);
vm.runInContext(readFileSync(new URL('../../swarm-engine.js', import.meta.url), 'utf8') + '\n;this.E = SWARM_ENGINE;', ctx);
const E = ctx.E, kills = [];
const say = (name, ok, text) => { console.log(`${name}: ${text} -> ${ok ? 'not killed' : 'KILLED'}`); if (!ok) kills.push(name); };
function mulberry(a){ return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

// V8
const S = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const F = { x: Float64Array.from(S.start.x), y: Float64Array.from(S.start.y), c: Float64Array.from(S.start.c), s: Float64Array.from(S.start.s) };
const R0 = mulberry(1);
for (let t = 0; t < 200; t++) E.vicsekStep(F, { L: 10, v: 0.03, ca: 1, sa: 0 }, R0);
let worst = 0;
const dwrap = (a, b) => { let d = Math.abs(a - b) % 10; return Math.min(d, 10 - d); };
for (let i = 0; i < 400; i++) worst = Math.max(worst, dwrap(F.x[i], S.end.x[i]), dwrap(F.y[i], S.end.y[i]), Math.abs(F.c[i] - S.end.c[i]), Math.abs(F.s[i] - S.end.s[i]));
say('V8', worst <= 1e-9, `largest difference after 200 steps at eta 0: ${worst.toExponential(2)}`);

// V9
function ks(u, a){ u.sort((p, q) => p - q); let d = 0; const n = u.length; for (let i = 0; i < n; i++){ const F = (u[i] + a) / (2 * a); d = Math.max(d, Math.abs(F - i / n), Math.abs(F - (i + 1) / n)); }
  const lam = (Math.sqrt(n) + 0.12 + 0.11 / Math.sqrt(n)) * d; let p = 0; for (let j = 1; j < 100; j++) p += 2 * (-1) ** (j - 1) * Math.exp(-2 * j * j * lam * lam); return [d, Math.min(1, Math.max(0, p))]; }
for (const a of [0.3, 1.0, 2.5]){
  let calls = 0; const base = mulberry(Math.round(a * 1000)), R = () => { calls++; return base(); };
  const [ca, sa] = E.boundOfTurn(a), u = [];
  for (let k = 0; k < 200000; k++){ const [p, q] = E.noise(R, ca, sa); u.push(Math.atan2(q, p)); }
  const kept = 200000 / (calls / 2), pred = a <= Math.PI / 2 ? a / (2 * Math.sin(a)) : a / (2 * (1 - Math.cos(a)));
  const [d, p] = ks(u, a);
  say('V9', p > 0.001 && Math.abs(kept / pred - 1) <= 0.01, `a ${a}: KS D ${d.toFixed(5)} p ${p.toFixed(3)}; kept ${kept.toFixed(5)} vs ${pred.toFixed(5)}`);
}

// V10
const names = ['sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'atan2', 'exp', 'log'], saved = {}, count = {};
const [cb, sb] = E.boundOfSlope(Math.tan(1));   // the slope given as a number; tan here is the check's, before counting starts
for (const n of names){ saved[n] = Math[n]; count[n] = 0; Math[n] = (...z) => { count[n]++; return saved[n](...z); }; }
const R3 = mulberry(7), G = { x: new Float64Array(400), y: new Float64Array(400), c: new Float64Array(400), s: new Float64Array(400) };
for (let i = 0; i < 400; i++){ G.x[i] = 10 * R3(); G.y[i] = 10 * R3(); [G.c[i], G.s[i]] = E.anyHeading(R3); }
for (let t = 0; t < 100; t++) E.vicsekStep(G, { L: 10, v: 0.03, ca: cb, sa: sb }, R3);
for (const n of names) Math[n] = saved[n];
const total = names.reduce((z, n) => z + count[n], 0);
say('V10', total === 0, `calls in 100 steps at N 400: ${total}`);

// V11
const O = JSON.parse(readFileSync(process.argv[3], 'utf8')).va;
const [ca, sa] = E.boundOfTurn(1.0), mine = [];
for (let seed = 0; seed < 8; seed++){
  const R = mulberry(1000 + seed), H = { x: new Float64Array(400), y: new Float64Array(400), c: new Float64Array(400), s: new Float64Array(400) };
  for (let i = 0; i < 400; i++){ H.x[i] = 10 * R(); H.y[i] = 10 * R(); [H.c[i], H.s[i]] = E.anyHeading(R); }
  let sum = 0;
  for (let t = 0; t < 2000; t++){ const va = E.vicsekStep(H, { L: 10, v: 0.03, ca, sa }, R); if (t >= 1000) sum += va; }
  mine.push(sum / 1000);
}
const mean = v => v.reduce((a, b) => a + b, 0) / v.length, se = v => { const m = mean(v); return Math.sqrt(v.reduce((a, b) => a + (b - m) ** 2, 0) / (v.length - 1) / v.length); };
const z = (mean(mine) - mean(O)) / Math.sqrt(se(mine) ** 2 + se(O) ** 2);
say('V11', Math.abs(z) <= 3, `v_a engine ${mean(mine).toFixed(4)} (${se(mine).toFixed(4)}), vicsek.py angle ${mean(O).toFixed(4)} (${se(O).toFixed(4)}), z ${z.toFixed(2)}`);
console.log(`\nkilled: ${kills.length ? [...new Set(kills)].join(', ') : 'none'}`);
