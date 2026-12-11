// RUB run 2: plans/rub-plan.md, K6 and K7. node runs/rub/rub2.mjs
import fs from 'fs'; import vm from 'vm';
const SRC = fs.readFileSync(new URL('../../pool-engine.js', import.meta.url), 'utf8');
function engine(b){
  const src = SRC.replace('const DUST_B = 0.53;', `const DUST_B = ${b};`); if (b !== 0.53 && src === SRC) throw new Error('draw not found');
  const ctx = vm.createContext({ Math, console, Number, Infinity, NaN, Object, Array, JSON, Set, Map });
  vm.runInContext(src, ctx); vm.runInContext('setTop(TOP0.R, TOP0.G); useEvents(false)', ctx);
  return s => vm.runInContext(s, ctx);
}
const out = []; const say = (...a) => { const l = a.join(' '); out.push(l); console.log(l); };
const mean = a => a.reduce((x, y) => x + y, 0) / a.length;
const fit = P => { const mx = mean(P.map(p => p[0])), my = mean(P.map(p => p[1])); return P.reduce((a, p) => a + (p[0] - mx) * (p[1] - my), 0) / P.reduce((a, p) => a + (p[0] - mx) ** 2, 0); };
function cumSlope(rs, lo, hi){ const s = rs.slice().sort((a, b) => b - a), P = [];
  for (let i = 0; i < s.length; i++) if (s[i] >= lo && s[i] <= hi) P.push([Math.log(s[i]), Math.log(i + 1)]); return P.length > 5 ? fit(P) : NaN; }
// the scene of run 1, unchanged; `firstOnly`: stop three seconds after the first charge
function demolish(b, seed, firstOnly){
  const E = engine(b), R = E('R'), FRAME = E('FRAME'), SUB = E('SUB'), ballOf = E('ballOf'), rng = E('rng'), sp = 2 * R + 0.002, B = [];
  for (let i = 0; i < 5; i++) for (let j = 0; j < 5; j++) B.push({ ...ballOf(B.length + 1, (i - 2) * sp * 0.866 + 2, (j - 2) * sp + (i % 2 ? R : 0) - R / 2), brk: true });
  E('setTable({ pockets: "none" })');
  const C = [], rnd = rng(seed), up = () => B.filter(q => !q.sunk && q.brk);
  const still = () => C.every(c => c.done) && B.every(q => q.sunk || q.vx * q.vx + q.vz * q.vz < 0.09);
  const bot = () => { const S = up(); let best = null, bs = -1; for (const p of S){ let sc = 0; for (const q of S){ const d = Math.hypot(q.x - p.x, q.z - p.z); if (d < 3 * R) sc += (q.r / R) ** 3 * (1 - d / (3 * R)); } if (sc > bs){ bs = sc; best = p; } } return best; };
  let f = 0, charges = 0; const h = FRAME / SUB;
  while (up().length && f < (firstOnly ? 3 : 120) * 60){
    if (!(firstOnly && charges) && still()){ const p = bot(); C.push(E('charge')(p.x, p.z, 2)); charges++; }
    for (let s = 0; s < SUB; s++){ for (const c of C) E('blastStep')(B, c, h); E('own')(B, h); E('pairs')(B, null); }
    E('breakUp')(B, rnd); f++;
  }
  return B.filter(q => !q.sunk).map(q => q.r / R);
}
const seeds = [11, 12, 13, 14], end = {}, first = {};
for (const b of [0.53, 1]){
  const A = [], F = []; for (const s of seeds){ A.push(...demolish(b, s, false)); F.push(...demolish(b, s, true)); }
  end[b] = cumSlope(A, 0.22, 0.44); first[b] = cumSlope(F, 0.44, 1.0);
  say(`draw ${b}: at the end ${A.length} pieces, slope over 0.22–0.44 R ${end[b].toFixed(3)}; after the first charge ${F.length} pieces (${F.filter(r => r >= 0.44).length} of 0.44 R or more), slope over 0.44–1 R ${first[b].toFixed(3)}`);
}
const d6 = Math.abs(end[0.53] - end[1]); say('K6 floor-band slope difference:', d6.toFixed(3), d6 > 0.3 ? 'holds' : 'KILLED');
const d7 = Math.abs(first[0.53] - first[1]), u7 = Math.abs(first[1] + 1.59);
say('K7 first-charge slope difference:', d7.toFixed(3), '; uniform draw from −1.59:', u7.toFixed(3), d7 > 0.3 && u7 > 0.15 ? 'holds' : 'KILLED');
fs.writeFileSync(new URL('./run2.txt', import.meta.url), out.join('\n') + '\n');
