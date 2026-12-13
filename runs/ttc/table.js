// TTC (plans/ttc-plan.md): the tilt table, reproduced from games' games.html at 960cc4f (13 Dec 2026), the tilt kind only (no wells).
// Evaluated in the same context as the engine (pool-engine.js, or the referee's text), after it: it reads the engine's globals
// (R, G, LX, LZ, FRAME, SUB, SLOPE, MU, TRAP, HOLES, withTable, own, pairs, ballOf, COLS, rng) as the game does inside TRICK_APP.
// Function by function as in games; what is left out is said where it stood (the layout and rack caches, the wells, the sounds).
const TT_SMALL = 0.7;
const TT_N = [16, 22, 30, 38, 48], TT_H = [6, 8, 10, 12, 14], TT_R = [0.46, 0.42, 0.38, 0.35, 0.32], TT_MAX = 0.06;
const ttLv = lv => Math.max(1, Math.min(5, lv || 1));
function ttLayout(idx, lv){   // games: ttLayout(idx, lv, 'tilt'), without TT_LAYS
  lv = ttLv(lv);
  const rnd = rng((idx || 0) * 7919 + 313 + 31 * lv), r = TT_R[lv - 1], holes = [], wells = [];
  for (let k = 0; k < 4000 && holes.length < TT_H[lv - 1]; k++){
    const x = (rnd() * 2 - 1) * (LX / 2 - 1.4), z = (rnd() * 2 - 1) * (LZ / 2 - 1.4);
    if (holes.every(h => Math.hypot(h[0] - x, h[1] - z) >= 2.6)) holes.push([x, z, r]);
  }
  return { idx: idx || 0, lv, kind: 'tilt', holes, wells };
}
function rackTiltMake(idx, lv){   // games: rackTiltMake(idx, lv, false)
  const L = ttLayout(idx, lv), rnd = rng((idx || 0) * 7919 + 717 + 13 * lv), B = [];
  for (let k = 0, tries = 0; k < TT_N[lv - 1] && tries < 20000; tries++){
    const x = (rnd() * 2 - 1) * (LX / 2 - R - 0.15), z = (rnd() * 2 - 1) * (LZ / 2 - R - 0.15);
    if (L.holes.some(h => Math.hypot(h[0] - x, h[1] - z) < h[2] + R + 0.5) || B.some(b => Math.hypot(b.x - x, b.z - z) < 2 * R + 0.06)) continue;
    const face = k % 15 + 1, big = k % 2 === 1;
    B.push({ ...ballOf(k + 1, x, z), face, col: COLS[face], stripe: face >= 9, cue: false, lay: idx || 0, tlv: lv, ...(big ? { big: true } : { r: TT_SMALL * R, m: TT_SMALL ** 3 }) }); k++;
  }
  return { B, L };
}
const ttNew = () => ({ t: 0, botAt: 0, botT: null, bot: null });
const ttOpen = (B, L) => { const full = new Set(B.filter(b => b.cup != null).map(b => b.cup)); return L.holes.map((h, i) => i).filter(i => !full.has(i)); };
function ttFrame(B, L, tilt, onHit, onDown){   // games: ttFrame without the wells and the slingshot
  const s0 = SLOPE, mu0 = MU, open = ttOpen(B, L); SLOPE = [tilt[0], tilt[1]];
  TRAP = b => { if (b.fixed){ b.x = b.hx; b.z = b.hz; b.y = 0; b.vx = b.vz = b.vy = b.wx = b.wy = b.wz = 0; }
    else if (b.big) for (const i of open){ const o = L.holes[i]; if ((b.x - o[0]) ** 2 + (b.z - o[1]) ** 2 < o[2] * o[2]){ b.y = 0.3 * b.r; b.vy = 0; break; } } };
  try { withTable({ pockets: open.map(i => [L.holes[i][0], L.holes[i][1]]) }, () => {
    HOLES.forEach((h, k) => { h.r = L.holes[open[k]][2]; });
    const h = FRAME / SUB;
    for (let s = 0; s < SUB; s++){
      own(B, h, (b, k) => { const i = open[k], o = L.holes[i]; HOLES[k].r = 0;
        Object.assign(b, { sunk: false, fixed: true, cup: i, x: o[0], z: o[1], hx: o[0], hz: o[1], y: 0, vx: 0, vz: 0, vy: 0, wx: 0, wy: 0, wz: 0 }); if (onDown) onDown(b); },
        null);
      pairs(B, (A, Bb) => { if (onHit) onHit(A, Bb); });
    }
  }); } finally { SLOPE = s0; MU = mu0; TRAP = null; }
}
const TT_LOOK = 0.35;
function ttBot(B, L, N){
  if (N.botT && N.t - N.botAt < TT_LOOK && !(N.bot && N.bot.fixed)) return N.botT;
  N.botAt = N.t; N.botT = ttBotNow(B, L, N); return N.botT;
}
function ttBotNow(B, L, N){   // games: ttBotNow, the wells' pull (gwPull, zero here) left out
  const open = ttOpen(B, L).map(i => L.holes[i]); if (!open.length) return [0, 0];
  let b = N.bot && !N.bot.fixed ? N.bot : null;
  if (!b){ let best = Infinity; for (const q of B){ if (q.fixed || q.sunk || q.big) continue; for (const h of open){ const d = Math.hypot(h[0] - q.x, h[1] - q.z); if (d < best){ best = d; b = q; } } } N.bot = b; }
  if (!b) return [0, 0];
  let H = open[0], dmin = Infinity; for (const h of open){ const d = Math.hypot(h[0] - b.x, h[1] - b.z); if (d < dmin){ dmin = d; H = h; } }
  const ux = (H[0] - b.x) / (dmin || 1), uz = (H[1] - b.z) / (dmin || 1), sp = Math.min(6, 1 + 2 * dmin);
  let tx = (ux * sp - b.vx) / (0.6 * 5 / 7 * G), tz = (uz * sp - b.vz) / (0.6 * 5 / 7 * G); const m = Math.hypot(tx, tz);
  if (m > TT_MAX){ tx *= TT_MAX / m; tz *= TT_MAX / m; }
  return [tx, tz];
}
