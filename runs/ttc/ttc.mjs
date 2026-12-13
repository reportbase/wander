// TTC run 1: plans/ttc-plan.md. The tilt table (runs/ttc/table.js, from games at 960cc4f) played by the SHV engine (pool-engine.js as
// it is) and by a DHV referee (the same text, meet's two respond calls replaced by respondDHV, one impulse in the table's frame).
// node runs/ttc/ttc.mjs [boards=100] [timings=5]
import fs from 'fs'; import vm from 'vm'; import crypto from 'crypto';
const SRC = fs.readFileSync(new URL('../../pool-engine.js', import.meta.url), 'utf8');
const TABLE = fs.readFileSync(new URL('./table.js', import.meta.url), 'utf8');
const NB = +(process.argv[2] || 100), NT = +(process.argv[3] || 5), CAP = 60;
const out = []; const say = (...a) => { const l = a.join(' '); out.push(l); console.log(l); };
const sha = s => crypto.createHash('sha256').update(s).digest('hex');
say(`TTC run 1, ${new Date().toISOString()}; pool-engine.js sha256 ${sha(SRC)}; table.js sha256 ${sha(TABLE)}; boards 0–${NB - 1}, levels 1–5, cap ${CAP} s`);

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

// ── contact by contact (T1, T2), logged inside the SHV's own games
const C = { all: 0, bs: 0, bb: 0, ss: 0, fixed: 0, want: 0, gate: 0, cls: 0, clsWant: 0, bad: 0, badWant: 0, maxRel: 0, maxRelWant: 0, maxStep: 0, exact: 0, over: 0,
  sub: { bs: [0, 0], fixed: [0, 0] } };
function compareHook(E){
  const tick = E.E('FRAME / SUB'), e = E.E('E_BALL');
  return (A, B, ia, ib, uA, uB, ra, rb) => {
    if (!(ra.hit || rb.hit)) return;
    const [da, db] = E.respondDHV(A, B, e, tick), rb0 = E.respond(B, ib, ia, uA, e, tick);
    const want = ra.hit && rb0.exact !== ra.exact;
    C.all++; const big = (A.big ? 1 : 0) + (B.big ? 1 : 0), fx = !!(A.fixed || B.fixed);
    if (big === 1) C.bs++; else if (big === 2) C.bb++; else C.ss++; if (fx) C.fixed++; if (want) C.want++;
    if (ra.exact) C.exact++; else C.over++;
    const clsOk = ra.hit === da.hit && rb.hit === db.hit && !!ra.exact === !!da.exact && !!rb.exact === !!db.exact;
    let rel = 0, ok = clsOk;
    for (const [s, d, b] of [[ra, da, A], [rb, db, B]]){
      const sx = s.du[0] * b.r, sz = s.du[1] * b.r, dx = d.du[0] * b.r, dz = d.du[1] * b.r, err = Math.hypot(sx - dx, sz - dz), mag = Math.hypot(dx, dz);
      if (!(err <= 1e-12 * mag + 1e-15)) ok = false;
      rel = Math.max(rel, mag > 0 ? err / mag : err);
      C.maxStep = Math.max(C.maxStep, Math.hypot((s.step[0] - d.step[0]) * b.r, (s.step[1] - d.step[1]) * b.r));
    }
    if (want){ if (!clsOk) C.clsWant++; if (!(rel <= 1e-9)) C.badWant++; C.maxRelWant = Math.max(C.maxRelWant, rel); return; }
    if (!clsOk) C.cls++; if (!ok) C.bad++; C.maxRel = Math.max(C.maxRel, rel);
    if (big === 1){ C.sub.bs[0]++; if (!ok) C.sub.bs[1]++; } if (fx){ C.sub.fixed[0]++; if (!ok) C.sub.fixed[1]++; }
  };
}

// ── game by game (T3, T4): the two engines in lockstep, each hand reading its own engine
const S = engine('shv'), D = engine('ref');
S.__CMP = compareHook(S); S.__GATE = () => { C.gate++; };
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
  for (let idx = 0; idx < NB; idx++){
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
say(`contacts on the cloth: ${C.all} (big–small ${C.bs}, big–big ${C.bb}, small–small ${C.ss}; with a fixed ball ${C.fixed}); exact ${C.exact}, overlap ${C.over}; want used ${C.want}`);
say(`T1: outside 1e-12 ${C.bad}, exact/overlap disagreements ${C.cls} (want excluded); max relative ${C.maxRel.toExponential(2)}; want cases: outside 1e-9 ${C.badWant}, class disagreements ${C.clsWant}, max ${C.maxRelWant.toExponential(2)}`);
say(`T2: big–small ${C.sub.bs[0]} compared, outside ${C.sub.bs[1]}; with a fixed ball ${C.sub.fixed[0]}, outside ${C.sub.fixed[1]}`);
say(`contact found by d < r_a + r_b but not by h + v > 1 (the SHV's gate): ${C.gate}; largest difference in a ball's move at a contact ${C.maxStep.toExponential(2)}`);

// ── T5: the cost. Time per tick, each engine alone (no hooks), median of NT timings; square roots per push, counted
S.__CMP = null; S.__GATE = null;
for (let lv = 1; lv <= 5; lv++){
  const tick = E => { let fr = 0; const t0 = process.hrtime.bigint();
    for (let idx = 0; idx < NB; idx++){ const g = play(E, idx, lv); while (!g.done) g.step(); fr += g.f; }
    return Number(process.hrtime.bigint() - t0) / 1e6 / fr; };
  const ts = [], td = []; for (let k = 0; k < NT; k++){ ts.push(tick(S)); td.push(tick(D)); }
  const med = a => [...a].sort((x, y) => x - y)[Math.floor(a.length / 2)];
  LV[lv].ratio = med(ts) / med(td);
  say(`T5 level ${lv}: ms a tick SHV ${med(ts).toFixed(4)}, referee ${med(td).toFixed(4)}, ratio ${LV[lv].ratio.toFixed(3)} (timings ${ts.map(t => t.toFixed(4)).join(' ')} | ${td.map(t => t.toFixed(4)).join(' ')})`);
}
{
  const Sc = engine('shv', true), Dc = engine('ref', true); let hS = 0, hD = 0;
  Sc.__CMP = (A, B, ia, ib, uA, uB, ra) => { if (ra.hit) hS++; };
  const playC = (E, idx, lv, on) => { const g = play(E, idx, lv); while (!g.done) g.step(); };
  for (let lv = 1; lv <= 5; lv++) for (let idx = 0; idx < 10; idx++) playC(Sc, idx, lv);
  // the referee's pushes counted by its own hits: wrap its function
  const f = Dc.respondDHV; Dc.respondDHV = (...a) => { const r = f(...a); if (r[0].hit) hD++; return r; };
  for (let lv = 1; lv <= 5; lv++) for (let idx = 0; idx < 10; idx++) playC(Dc, idx, lv);
  say(`T5 roots: SHV ${Sc.M.__c.n} square roots and hypots in image and respond over ${hS} pushes (${(Sc.M.__c.n / hS).toFixed(3)} a push, the gate's misses included); referee ${Dc.M.__c.n} in respondDHV over ${hD} (${(Dc.M.__c.n / hD).toFixed(3)}); ratio ${((Sc.M.__c.n / hS) / (Dc.M.__c.n / hD)).toFixed(3)}`);
}

// ── T6: a steel small ball (m = 1 at r = 0.7 R), struck by a big ball at 5 units a second, e = 0.96
{
  const E = S, Rr = E.E('R'), tick = E.E('FRAME / SUB'), e = 0.96, t6 = [];
  for (const deg of [0, 30]){
    const A = E.ballOf(1, 0, 0), B = { ...E.ballOf(2, 0, 0), r: 0.7 * Rr, m: 1 }; A.vx = 5;
    const rr = A.r + B.r, c = Math.cos(deg * Math.PI / 180), s = Math.sin(deg * Math.PI / 180), t0 = tick / 2;
    B.x = rr * c - 5 * t0; B.z = rr * s;   // where B stands now: at contact, t0 ago, rr along (c, s); since then closed by Δu·t0 = (−5, 0)·t0
    const ia = E.image(A, B), ib = E.image(B, A), uA = [A.vx / A.r, A.vz / A.r], uB = [B.vx / B.r, B.vz / B.r];
    const ra = E.respond(A, ia, ib, uB, e, tick), rb = E.respond(B, ib, ia, uA, e, tick, ra), [da, db] = E.respondDHV(A, B, e, tick);
    const mag = (r, b) => Math.hypot(r.du[0] * b.r, r.du[1] * b.r);
    const qS = mag(rb, B) / mag(db, B), qB = mag(ra, A) / mag(da, A);
    const dirS = Math.abs(rb.du[0] * db.du[1] - rb.du[1] * db.du[0]) / (Math.hypot(...rb.du) * Math.hypot(...db.du));
    t6.push({ deg, qS, qB, dirS, exact: ra.exact && da.exact });
    say(`T6 ${deg}°: exact ${ra.exact}/${da.exact}; small ball SHV/referee ${qS.toPrecision(15)} (predicted ${(2 / 1.343).toPrecision(15)}, off ${Math.abs(qS - 2 / 1.343).toExponential(2)}); big ball ${qB.toPrecision(15)} (predicted ${(0.686 / 1.343).toPrecision(15)}, off ${Math.abs(qB - 0.686 / 1.343).toExponential(2)}); direction |sin| ${dirS.toExponential(2)}`);
  }
}
fs.writeFileSync(new URL('./run1.txt', import.meta.url), out.join('\n') + '\n');
