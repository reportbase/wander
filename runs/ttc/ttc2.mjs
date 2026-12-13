// TTC run 2: plans/ttc-plan.md, "Run 2: predictions". Run 1's engines, table and referee (this file is ttc.mjs with the comparison
// and the board range changed), on fresh boards 100–199: the bound (1e-12 + 64ε/g²) on every collision both engines class alike,
// the classing allowed apart only within 1e-9 of the tick's edge, the SHV's own pair never split, and T3/T4's thresholds again.
// node runs/ttc/ttc2.mjs [first=100] [boards=100]
import fs from 'fs'; import vm from 'vm'; import crypto from 'crypto';
const SRC = fs.readFileSync(new URL('../../pool-engine.js', import.meta.url), 'utf8');
const TABLE = fs.readFileSync(new URL('./table.js', import.meta.url), 'utf8');
const B0 = +(process.argv[2] || 100), NB = +(process.argv[3] || 100), CAP = 60;
const RUN1 = { engine: 'a0c18a2b025fbb37026fba81b3ae245f2c4550e07d655e7cea0f3b3f1ef1f1df', table: '01c8fca8a5df24f62ffe702cac8e94a39bccddfe48ba277c7deb01f056e689e7' };
const out = []; const say = (...a) => { const l = a.join(' '); out.push(l); console.log(l); };
const sha = s => crypto.createHash('sha256').update(s).digest('hex');
say(`TTC run 2, ${new Date().toISOString()}; pool-engine.js sha256 ${sha(SRC)} (run 1's: ${sha(SRC) === RUN1.engine}); table.js sha256 ${sha(TABLE)} (run 1's: ${sha(TABLE) === RUN1.table}); boards ${B0}–${B0 + NB - 1}, levels 1–5, cap ${CAP} s`);
if (sha(SRC) !== RUN1.engine || sha(TABLE) !== RUN1.table) throw new Error('not run 1\'s engine or table');

// the referee's push: worked out once, in the table's frame, positions, radii and masses as amounts
const DHV = `
function respondDHV(A, B, e, tick){
  const px = B.x - A.x, pz = B.z - A.z, d = Math.hypot(px, pz), n0 = [px / d, pz / d], rr = A.r + B.r, half = (rr - d) / 2;
  const wx = B.vx - A.vx, wz = B.vz - A.vz, vr = wx * n0[0] + wz * n0[1];
  if (!(vr < 0)) return [{ step: [-half * n0[0] / A.r, -half * n0[1] / A.r], du: [0, 0], hit: false, n: n0, tau: 0 },
                         { step: [half * n0[0] / B.r, half * n0[1] / B.r], du: [0, 0], hit: false, n: [-n0[0], -n0[1]], tau: 0 }];
  const ww = wx * wx + wz * wz, pw = px * wx + pz * wz;   // |Δp − Δu·τ| = r_a + r_b, τ ≥ 0, back within the tick
  let tau = ww > 0 ? (pw + Math.sqrt(Math.max(0, pw * pw - ww * (px * px + pz * pz - rr * rr)))) / ww : NaN, m = n0;
  if (tau >= 0 && tau <= tick){ const cx = px - wx * tau, cz = pz - wz * tau, l = Math.hypot(cx, cz); m = [cx / l, cz / l]; } else tau = NaN;
  const ia = A.fixed ? 0 : 1 / A.m, ib = B.fixed ? 0 : 1 / B.m;   // a fixed ball: no push taken, the whole rebound given
  const J = ia + ib > 0 ? (1 + e) * (wx * m[0] + wz * m[1]) / (ia + ib) : 0, exact = !isNaN(tau);
  const dA = [J * ia * m[0], J * ia * m[1]], dB = [-J * ib * m[0], -J * ib * m[1]];
  const sA = A.fixed ? [0, 0] : exact ? [dA[0] * tau, dA[1] * tau] : [-half * n0[0], -half * n0[1]];
  const sB = B.fixed ? [0, 0] : exact ? [dB[0] * tau, dB[1] * tau] : [half * n0[0], half * n0[1]];
  const t = exact ? tau : 0;
  return [{ step: [sA[0] / A.r, sA[1] / A.r], du: [dA[0] / A.r, dA[1] / A.r], hit: true, exact, n: m, tau: t },
          { step: [sB[0] / B.r, sB[1] / B.r], du: [dB[0] / B.r, dB[1] / B.r], hit: true, exact, n: [-m[0], -m[1]], tau: t }];
}
var __CMP = null, __GATE = null, __ON = 0;
`;
const CALL = 'const ra = respond(A, ia, ib, uB, E_BALL, FRAME / SUB), rb = respond(Bb, ib, ia, uA, E_BALL, FRAME / SUB, ra.hit ? ra : null);';
const IMG = 'const ia = image(A, Bb), ib = image(Bb, A);';
const GATE = 'if (!touch && !(ib.v + ia.v > 1)) return;';
for (const s of [CALL, IMG, GATE]) if (SRC.split(s).length !== 2) throw new Error('engine text not as the plan read it: ' + s);
const variant = (kind, count) => {
  let s = SRC;
  if (kind === 'shv'){
    s = s.replace(GATE, 'if (!touch && !(ib.v + ia.v > 1)) { if (__GATE) __GATE(A, Bb); return; }');
    s = s.replace(CALL, (count ? '__ON = 1; ' : '') + CALL + (count ? ' __ON = 0;' : '') + ' if (__CMP) __CMP(A, Bb, ia, ib, uA, uB, ra, rb);');
    if (count) s = s.replace(IMG, '__ON = 1; ' + IMG + ' __ON = 0;').replace('{ if (__GATE) __GATE(A, Bb); return; }', '{ __ON = 0; return; }');
  } else {
    s = s.replace(IMG, 'const ia = null, ib = null;').replace(GATE, '');
    s = s.replace(CALL, (count ? '__ON = 1; ' : '') + 'const [ra, rb] = respondDHV(A, Bb, E_BALL, FRAME / SUB);' + (count ? ' __ON = 0;' : ''));
  }
  return s;
};
function engine(kind, count){
  let M = Math, ctx;
  if (count){ M = Object.create(Math); const c = { n: 0, calls: 0 };
    M.sqrt = x => { if (ctx.__ON) c.n++; return Math.sqrt(x); }; M.hypot = (...a) => { if (ctx.__ON) c.n++; return Math.hypot(...a); };
    M.__c = c; }
  ctx = vm.createContext({ Math: M, console, Number, Infinity, NaN, Object, Array, JSON, Set, Map, Float32Array });
  vm.runInContext(DHV + variant(kind, count) + '\n' + TABLE + '\nuseEvents(false);', ctx);
  if (vm.runInContext('R', ctx) !== 0.45 || vm.runInContext('G', ctx) !== 154 || vm.runInContext('SUB', ctx) !== 4) throw new Error('top not the page\'s');
  ctx.E = s => vm.runInContext(s, ctx); ctx.M = M;
  for (const k of ['ballOf', 'ttNew', 'ttOpen']) ctx[k] = ctx.E(k);   // (const bindings, not the context's properties)
  return ctx;
}

// ── contact by contact (R1–R5), logged inside the SHV's own games
const EPSM = 2 ** -52, bound = g => 1e-12 + 64 * EPSM / (g * g);
const blank = () => ({ n: 0, alike: 0, out: 0, apart: 0, apartOff: 0, worst: 0, worstAt: null });
const C = { all: blank(), bs: blank(), fixed: blank(), want: 0, edge: 0, split: 0, gate: 0, exact: 0, over: 0, gHist: [0, 0, 0, 0, 0] };
function compareHook(E){
  const tick = E.E('FRAME / SUB'), e = E.E('E_BALL');
  const tauS = (a, ia, ib, ub) => { const v = ia.v, h = ib.v, n = ia.n, ua = [a.vx / a.r, a.vz / a.r], w = [ub[0] * v / h - ua[0], ub[1] * v / h - ua[1]],
    p = [n[0] / h, n[1] / h], c = 1 + v / h, w2 = w[0] * w[0] + w[1] * w[1], q = p[0] * w[0] + p[1] * w[1];
    return w2 > 0 ? (q + Math.sqrt(Math.max(0, q * q - w2 * (p[0] * p[0] + p[1] * p[1] - c * c)))) / w2 : NaN; };
  return (A, B, ia, ib, uA, uB, ra, rb) => {
    if (!(ra.hit || rb.hit)) return;
    const [da, db] = E.respondDHV(A, B, e, tick), rb0 = E.respond(B, ib, ia, uA, e, tick);
    const want = ra.hit && rb0.exact !== ra.exact; if (want) C.want++;
    if (ra.hit && rb.hit && !!ra.exact !== !!rb.exact) C.split++;   // R5: the SHV's own two balls classed apart
    if (ra.exact) C.exact++; else C.over++;
    const px = B.x - A.x, pz = B.z - A.z, wx = B.vx - A.vx, wz = B.vz - A.vz, rr = A.r + B.r, ww = wx * wx + wz * wz, pw = px * wx + pz * wz;
    const tD = ww > 0 ? (pw + Math.sqrt(Math.max(0, pw * pw - ww * (px * px + pz * pz - rr * rr)))) / ww : NaN;
    const ts = [tD, tauS(A, ia, ib, uB), tauS(B, ib, ia, uA)].map(t => t / tick), edge = ts.some(t => Math.abs(t - 1) <= 1e-9);
    if (edge) C.edge++;
    const g = Math.abs(wx * da.n[0] + wz * da.n[1]) / (Math.sqrt(ww) || 1);
    C.gHist[g < 1e-3 ? 0 : g < 1e-2 ? 1 : g < 1e-1 ? 2 : g < 0.5 ? 3 : 4]++;
    const alike = ra.hit === da.hit && rb.hit === db.hit && !!ra.exact === !!da.exact && !!rb.exact === !!db.exact;
    let ok = true, q = 0;
    for (const [s, d, b] of [[ra, da, A], [rb, db, B]]){
      const err = Math.hypot((s.du[0] - d.du[0]) * b.r, (s.du[1] - d.du[1]) * b.r), mag = Math.hypot(d.du[0] * b.r, d.du[1] * b.r), lim = bound(g) * mag + 1e-15;
      if (!(err <= lim)) ok = false; q = Math.max(q, err / lim);
    }
    const big = (A.big ? 1 : 0) + (B.big ? 1 : 0), fx = !!(A.fixed || B.fixed);
    for (const S of [C.all, big === 1 ? C.bs : null, fx ? C.fixed : null]){ if (!S) continue;
      S.n++;
      if (alike){ S.alike++; if (!ok) S.out++; if (q > S.worst){ S.worst = q; S.worstAt = { g: +g.toPrecision(3), want, exact: !!ra.exact }; } }
      else { S.apart++; if (!edge) S.apartOff++; } }
  };
}

// ── game by game (T3, T4): the two engines in lockstep, each hand reading its own engine
const S = engine('shv'), D = engine('ref');
S.__CMP = compareHook(S); S.__GATE = () => { C.gate++; };
const R6 = { first: true, same: true, means: true, ks: true, cleared: true };
const FR = S.E('FRAME'), MAXF = Math.round(CAP / FR);
function play(E, idx, lv){
  const { B, L } = E.rackTiltMake(idx, lv), N = E.ttNew(), fills = [];
  let first = -1, f = 0;
  return { B, L, N, fills, get first(){ return first; }, done: false, f: 0,
    step(){ if (this.done) return; this.f++; N.t += FR;
      E.ttFrame(B, L, E.ttBot(B, L, N), () => { if (first < 0) first = this.f; }, b => fills.push([b.n, b.cup, this.f]));
      if (!E.ttOpen(B, L).length || this.f >= MAXF) this.done = true; } };
}
const LV = {};
for (let lv = 1; lv <= 5; lv++){
  const R = LV[lv] = { same: 0, n: 0, firstOk: 0, firstMax: 0, tdiv: [], tS: [], tD: [], clS: 0, clD: 0, balls: 0, holes: 0 };
  for (let idx = B0; idx < B0 + NB; idx++){
    const a = play(S, idx, lv), b = play(D, idx, lv);
    if (a.B.length !== b.B.length) throw new Error('racks differ');
    R.balls = a.B.length; R.holes = a.L.holes.length;
    let tdiv = null, maxBeforeFirst = 0, firstF = -1;
    while (!(a.done && b.done)){
      a.step(); b.step();
      let dm = 0; for (let k = 0; k < a.B.length; k++){ const p = a.B[k], q = b.B[k]; dm = Math.max(dm, Math.abs(p.x - q.x), Math.abs(p.z - q.z)); }
      if (firstF < 0 && a.first >= 0) firstF = a.first;
      if (firstF < 0 || a.f <= firstF) maxBeforeFirst = Math.max(maxBeforeFirst, dm);
      if (tdiv == null && dm > 1e-3) tdiv = a.f * FR;
    }
    R.n++; if (maxBeforeFirst <= 1e-12) R.firstOk++; R.firstMax = Math.max(R.firstMax, maxBeforeFirst);
    const cA = !a.L.holes.length || !S.ttOpen(a.B, a.L).length, cB = !D.ttOpen(b.B, b.L).length;
    const tA = cA ? a.f * FR : Infinity, tB = cB ? b.f * FR : Infinity; if (cA) R.clS++; if (cB) R.clD++;
    R.tS.push(tA); R.tD.push(tB); R.tdiv.push(tdiv == null ? Infinity : tdiv);
    if (JSON.stringify(a.fills) === JSON.stringify(b.fills) && a.f === b.f) R.same++;
  }
  const mean = a => { const c = a.filter(Number.isFinite); return c.reduce((x, y) => x + y, 0) / c.length; };
  const med = a => { const s = [...a].sort((x, y) => x - y); return s[Math.floor(s.length / 2)]; };
  const ks = ksTest(R.tS, R.tD);
  R.mS = mean(R.tS); R.mD = mean(R.tD); R.ks = ks;
  if (R.firstOk < R.n) R6.first = false; if ((lv <= 2 && R.same < 80) || (lv >= 4 && R.same < 40)) R6.same = false;
  if (!(Math.abs(R.mS / R.mD - 1) <= 0.05)) R6.means = false; if (!(ks.p > 0.01)) R6.ks = false; if (Math.abs(R.clS - R.clD) > 5) R6.cleared = false;
  say(`level ${lv} (${R.balls} balls, ${R.holes} holes): first contact within 1e-12 on ${R.firstOk}/${R.n} (max ${R.firstMax.toExponential(2)}); identical outcome ${R.same}/${R.n};`
    + ` parted past 1e-3: median ${fmt(med(R.tdiv))} s (never on ${R.tdiv.filter(t => !Number.isFinite(t)).length}); clear mean SHV ${R.mS.toFixed(3)} s, referee ${R.mD.toFixed(3)} s`
    + ` (${(100 * (R.mS / R.mD - 1)).toFixed(2)}%); cleared ${R.clS} vs ${R.clD}; KS D ${ks.D.toFixed(3)}, p ${ks.p.toFixed(3)}`);
}
function fmt(t){ return Number.isFinite(t) ? t.toFixed(2) : 'never'; }
function ksTest(a, b){   // two-sample Kolmogorov–Smirnov; an uncleared board (Infinity) ranks above every time
  const x = [...a].sort((p, q) => p - q), y = [...b].sort((p, q) => p - q), n = x.length, m = y.length; let i = 0, j = 0, D = 0;
  while (i < n && j < m){ const v = Math.min(x[i], y[j]); while (i < n && x[i] === v) i++; while (j < m && y[j] === v) j++; D = Math.max(D, Math.abs(i / n - j / m)); }
  const en = Math.sqrt(n * m / (n + m)), l = (en + 0.12 + 0.11 / en) * D; let p = 0;   // Numerical Recipes' probks
  for (let k = 1; k <= 100; k++){ const t = 2 * (k % 2 ? 1 : -1) * Math.exp(-2 * k * k * l * l); p += t; if (Math.abs(t) < 1e-10) break; }
  return { D, p: l < 1e-3 ? 1 : Math.min(1, Math.max(0, p)) };
}
const per = C.all.apart / C.all.n * 1e6, f = S => `${S.n} collisions (classed alike ${S.alike}, outside the bound ${S.out}, largest error ${S.worst.toFixed(4)} of the bound${S.worstAt ? ' at g ' + S.worstAt.g + (S.worstAt.want ? ', a want case' : '') : ''}; classed apart ${S.apart}, off the edge ${S.apartOff})`;
say(`collisions on the cloth: ${C.all.n}; exact ${C.exact}, overlap ${C.over}; want used ${C.want}; edge cases ${C.edge}; g below 1e-3, 1e-2, 1e-1, 0.5, above: ${C.gHist.join(', ')}`);
say(`R1: ${f(C.all)} -> ${C.all.out === 0 ? 'holds' : 'KILLED'}`);
say(`R2: classed apart off the edge ${C.all.apartOff} -> ${C.all.apartOff === 0 ? 'holds' : 'KILLED'}`);
say(`R3: classed apart ${C.all.apart}, ${per.toFixed(1)} per million -> ${per >= 20 && per <= 200 ? 'holds' : 'KILLED'}`);
say(`R4: big–small ${f(C.bs)}; with a fixed ball ${f(C.fixed)} -> ${C.bs.n >= 100000 && C.fixed.n >= 10000 && !C.bs.out && !C.bs.apartOff && !C.fixed.out && !C.fixed.apartOff ? 'holds' : 'KILLED'}`);
say(`R5: SHV pairs split ${C.split} -> ${C.split === 0 ? 'holds' : 'KILLED'}`);
say(`R6: first collision ${R6.first}, identical shares ${R6.same}, means ${R6.means}, KS ${R6.ks}, cleared ${R6.cleared} -> ${Object.values(R6).every(x => x) ? 'holds' : 'KILLED'}`);
say(`gate: found by d < r_a + r_b but not by h + v > 1: ${C.gate}`);
fs.writeFileSync(new URL('./run2.txt', import.meta.url), out.join('\n') + '\n');
