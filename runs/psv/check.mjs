// PSV: run the reference shots on a given pool-engine.js and report what plan Q1–Q6 compare.
// node runs/psv/check.mjs ENGINE.js OUT.json
import fs from 'fs'; import vm from 'vm';
const [,, file, out] = process.argv;
const TRIG = ['sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'atan2'], ALL = [...TRIG, 'exp', 'sqrt', 'hypot'];
const M = Object.create(Math), count = {}; for (const f of ALL) { count[f] = 0; M[f] = (...a) => { count[f]++; return Math[f](...a); }; }
const ctx = vm.createContext({ Math: M, console, Float32Array, Number, Infinity, NaN, Object, Array, JSON, performance: { now: () => 0 } });
vm.runInContext(fs.readFileSync(file, 'utf8'), ctx, { filename: file });
const E = s => vm.runInContext(s, ctx);
if (E('typeof R') === 'undefined' || E('R') === undefined) E('setTop(TOP0.R, TOP0.G)');
const D = E('D'), CH = E('CHALLENGES'), pair = E('typeof strikeOf') && !!E('strikeOf(0,0,0,1).u');
const zero = () => { for (const f of ALL) count[f] = 0; };
const res = { file, pairRoute: pair, shots: [] };
for (const events of [true, false]) {
  E(`useEvents(${events})`);
  for (const c of CH) {
    const B = c.B(), o = c.sol;
    // the writer's boundary: degrees to the aim (an angle before; a pair after, one cos and one sin), not counted
    const aim = pair ? [Math.cos(o.a * D), Math.sin(o.a * D)] : o.a * D;
    const el = (o.el || 0) * D, elA = pair && o.el ? [Math.cos(el), Math.sin(el)] : el;
    zero();
    const st = E('strikeOf')(aim, ...(o.tip || [0, 0]), o.p, E('MU_TIP'), elA);
    const s = E('simulate')(B, pair ? st.u : st.dir, st.speed, st.w, st.vy);
    const calls = { ...count };   // before anything reads a readout
    const why = c.goal(s, c);
    res.shots.push({ id: c.id, events, solved: why == null || why === false, why: why || null, calls,
      final: s.final.map(b => [b.n, b.sunk ? null : b.x, b.sunk ? null : b.z]),
      cut: s.first ? s.first.cut : null, slope: s.first && 'slope' in s.first ? s.first.slope : null });
  }
}
E('useEvents(true)');
const shots = E('refShots')(); res.scale = E('scaleTest')(4, shots).map(r => ({ id: r.id, same: r.same, worst: r.worst }));
res.spin = JSON.parse(JSON.stringify(E('spinChecks')()));
fs.writeFileSync(out, JSON.stringify(res, null, 1));
const t = res.shots.filter(r => r.events);
console.log(file, 'pair route:', pair);
console.log('solved (events):', t.filter(r => r.solved).length, '/', t.length, ' (tick):', res.shots.filter(r => !r.events && r.solved).length);
console.log('trig calls per shot (events):', t.map(r => TRIG.reduce((a, f) => a + r.calls[f], 0)).join(' '));
console.log('exp calls per shot (events):', t.map(r => r.calls.exp).join(' '));
console.log('scale test bit for bit:', res.scale.filter(r => r.same).length, '/', res.scale.length);
