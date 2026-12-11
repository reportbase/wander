// RUB run 1: plans/rub-plan.md, K1–K5, on a copy of pool-engine.js's text (the draw's exponent replaced in the copy only).
// node runs/rub/rub.mjs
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
const moments = a => { const m = mean(a), v = mean(a.map(x => (x - m) ** 2)), s = mean(a.map(x => (x - m) ** 3)) / v ** 1.5, k = mean(a.map(x => (x - m) ** 4)) / v ** 2 - 3; return { m, sd: Math.sqrt(v), skew: s, kurt: k }; };
const fit = P => { const mx = mean(P.map(p => p[0])), my = mean(P.map(p => p[1])); return P.reduce((a, p) => a + (p[0] - mx) * (p[1] - my), 0) / P.reduce((a, p) => a + (p[0] - mx) ** 2, 0); };
// cumulative slope d ln N(>r) / d ln r over pieces with r in [lo, hi] (N counted over all pieces)
function cumSlope(rs, lo, hi){ const s = rs.slice().sort((a, b) => b - a), n = s.length, P = [];
  for (let i = 0; i < n; i++) if (s[i] >= lo && s[i] <= hi) P.push([Math.log(s[i]), Math.log(i + 1)]); return P.length > 5 ? fit(P) : NaN; }

// K1, K2: pure splitting, the engine's draw, no floor
{ const E = engine(0.53); E('RATIO.minFrag = 1e-12'); const R = E('R'), rng = E('rng'), ballOf = E('ballOf'), breakUp = E('breakUp'), lim = E('RATIO.breakV * Math.sqrt(G * R)');
  const rnd = rng(20261211); let B = []; for (let i = 0; i < 4; i++) B.push({ ...ballOf(1, 30 * i * R, 0), brk: true });
  const skew = {};
  for (let g = 1; g <= 8; g++){
    for (const b of B) { b.brk = true; b.jolt = 2 * lim; }
    breakUp(B, rnd); B = B.filter(b => !b.sunk);
    const L = B.map(b => Math.log(b.r / R)), M = moments(L); skew[g] = M.skew;
    say(`K1 g=${g}: pieces ${B.length}, ln r mean ${M.m.toFixed(3)} sd ${M.sd.toFixed(3)} skew ${M.skew.toFixed(4)} excess kurtosis ${M.kurt.toFixed(4)}`);
  }
  const ratio = Math.abs(skew[8] / skew[2]);
  say('K1 |skew(8)/skew(2)|:', ratio.toFixed(3), ratio >= 0.35 && ratio <= 0.65 ? 'holds' : 'KILLED');
  // K2: local cumulative slope over the middle 80% of ln r, at its two ends (an eighth of that span each)
  const rs = B.map(b => b.r / R), L = rs.map(Math.log).sort((a, b) => a - b), q = p => L[Math.floor(p * (L.length - 1))];
  const a = q(0.1), z = q(0.9), w = (z - a) / 8;
  const s0 = cumSlope(rs, Math.exp(a), Math.exp(a + w)), s1 = cumSlope(rs, Math.exp(z - w), Math.exp(z)), ch = Math.abs(s1 - s0);
  say(`K2 local slope at the small end ${s0.toFixed(3)}, at the large end ${s1.toFixed(3)}, change ${ch.toFixed(3)}`, ch > 1.0 ? 'holds' : ch < 0.5 ? 'KILLED' : '(between: neither)');
}

// K3–K5: a building of 25 blocks brought down by the steady hand, the engine's rules only
function demolish(b, seed){
  const E = engine(b), R = E('R'), FRAME = E('FRAME'), SUB = E('SUB'), ballOf = E('ballOf'), rng = E('rng'), sp = 2 * R + 0.002, B = [];
  for (let i = 0; i < 5; i++) for (let j = 0; j < 5; j++) B.push({ ...ballOf(B.length + 1, (i - 2) * sp * 0.866 + 2, (j - 2) * sp + (i % 2 ? R : 0) - R / 2), brk: true });
  E('setTable({ pockets: "none" })');
  const C = [], rnd = rng(seed), up = () => B.filter(q => !q.sunk && q.brk);
  const still = () => C.every(c => c.done) && B.every(q => q.sunk || q.vx * q.vx + q.vz * q.vz < 0.09);
  const bot = () => { const S = up(); let best = null, bs = -1; for (const p of S){ let sc = 0; for (const q of S){ const d = Math.hypot(q.x - p.x, q.z - p.z); if (d < 3 * R) sc += (q.r / R) ** 3 * (1 - d / (3 * R)); } if (sc > bs){ bs = sc; best = p; } } return best; };
  let f = 0, charges = 0; const h = FRAME / SUB;
  while (up().length && f < 120 * 60){
    if (still()){ const p = bot(); C.push(E('charge')(p.x, p.z, 2)); charges++; }
    for (let s = 0; s < SUB; s++){ for (const c of C) E('blastStep')(B, c, h); E('own')(B, h); E('pairs')(B, null); }
    E('breakUp')(B, rnd); f++;
  }
  const rs = B.filter(q => !q.sunk).map(q => q.r / R);
  return { rs, charges, t: f / 60, left: up().length };
}
const seeds = [11, 12, 13, 14], res = {};
for (const b of [0.53, 1]){
  const all = []; let low = 0, n = 0;
  for (const s of seeds){ const d = demolish(b, s); all.push(...d.rs); const lw = d.rs.filter(r => r >= 0.22 && r < 0.44).length; low += lw; n += d.rs.length;
    say(`  draw ${b} seed ${s}: ${d.charges} charges, ${d.t.toFixed(1)} s, ${d.rs.length} pieces, ${d.left} breakable left, ${(100 * lw / d.rs.length).toFixed(1)}% between floor and breakable`); }
  res[b] = { slope: cumSlope(all, 0.44, 1.0), share: low / n, n, big: all.filter(r => r >= 0.44).length };
  say(`draw ${b}: ${n} pieces, ${res[b].big} of 0.44 R or more, share between floor and breakable ${(100 * res[b].share).toFixed(1)}%, cumulative slope over 0.44–1 R ${res[b].slope.toFixed(3)}`);
}
say('K3 share between floor and breakable (draw 0.53):', (100 * res[0.53].share).toFixed(1) + '%', res[0.53].share >= 0.6 ? 'holds' : 'KILLED');
const dk = Math.abs(res[0.53].slope - res[1].slope);
say('K4 slope difference, draw 0.53 against 1:', dk.toFixed(3), dk > 0.3 ? 'holds' : 'KILLED');
const d5 = Math.abs(res[1].slope + 1.59);
say('K5 uniform draw\'s slope from −1.59:', d5.toFixed(3), d5 > 0.15 ? 'holds' : 'KILLED');
fs.writeFileSync(new URL('./run1.txt', import.meta.url), out.join('\n') + '\n');
