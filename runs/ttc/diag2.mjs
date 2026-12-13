// TTC run 1, diagnosis 2 (written after run1.txt and diag.txt): the contacts both engines class alike, their error absolute and relative,
// against how grazing they are (closing speed over the whole relative speed). node runs/ttc/diag2.mjs [boards=100]
// TTC run 1: plans/ttc-plan.md. The tilt table (runs/ttc/table.js, from games at 960cc4f) played by the SHV engine (pool-engine.js as
// it is) and by a DHV referee (the same text, meet's two respond calls replaced by respondDHV, one impulse in the table's frame).
// node runs/ttc/ttc.mjs [boards=100] [timings=5]
import fs from 'fs'; import vm from 'vm'; import crypto from 'crypto';
const SRC = fs.readFileSync(new URL('../../pool-engine.js', import.meta.url), 'utf8');
const TABLE = fs.readFileSync(new URL('./table.js', import.meta.url), 'utf8');
const NB = +(process.argv[2] || 100), NT = +(process.argv[3] || 5), CAP = 60;
const out = []; const say = (...a) => { const l = a.join(' '); out.push(l); console.log(l); };
const sha = s => crypto.createHash('sha256').update(s).digest('hex');
say(`TTC run 1 diagnosis 2, ${new Date().toISOString()}; pool-engine.js sha256 ${sha(SRC)}; table.js sha256 ${sha(TABLE)}; boards 0–${NB - 1}, levels 1–5, cap ${CAP} s`);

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
const Q = { n: 0, maxAbs: 0, maxRel: 0, out: 0, outGraze: [], outAbs: 0 };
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
    if (clsOk){ let ab = 0; for (const [s, d, b] of [[ra, da, A], [rb, db, B]]) ab = Math.max(ab, Math.hypot((s.du[0] - d.du[0]) * b.r, (s.du[1] - d.du[1]) * b.r));
      const g = Math.abs((B.vx - A.vx) * da.n[0] + (B.vz - A.vz) * da.n[1]) / (Math.hypot(B.vx - A.vx, B.vz - A.vz) || 1);
      Q.n++; Q.maxAbs = Math.max(Q.maxAbs, ab); Q.maxRel = Math.max(Q.maxRel, rel); if (!ok){ Q.out++; Q.outGraze.push(g); Q.outAbs = Math.max(Q.outAbs, ab); } }
    if (big === 1){ C.sub.bs[0]++; if (!ok) C.sub.bs[1]++; } if (fx){ C.sub.fixed[0]++; if (!ok) C.sub.fixed[1]++; }
  };
}

const S = engine('shv'); S.__CMP = compareHook(S);
const FR = S.E('FRAME'), MAXF = Math.round(CAP / FR);
for (let lv = 1; lv <= 5; lv++) for (let idx = 0; idx < NB; idx++){ const { B, L } = S.rackTiltMake(idx, lv), N = S.ttNew();
  for (let f = 1; f <= MAXF && S.ttOpen(B, L).length; f++){ N.t += FR; S.ttFrame(B, L, S.ttBot(B, L, N), null, null); } }
const gs = Q.outGraze.sort((a, b) => a - b);
say(`contacts ${C.all}; outside 1e-12 ${C.bad}, of them class disagreements ${C.cls} (as run1.txt: ${C.bad === 1068 && C.cls === 75})`);
say(`classed alike: ${Q.n}; outside 1e-12 ${Q.out}; max relative ${Q.maxRel.toExponential(2)}, max absolute ${Q.maxAbs.toExponential(2)} (outside the bound ${Q.outAbs.toExponential(2)})`);
say(`their closing speed over the relative speed: median ${gs[gs.length >> 1]?.toExponential(2)}, largest ${gs[gs.length - 1]?.toExponential(2)}`);
fs.writeFileSync(new URL('./diag2.txt', import.meta.url), out.join('\n') + '\n');
