// PEX runs (plans/pex-plan.md): node runs/pex/pex.mjs scale|han|squirt|roll|jaws|solve|spin
import { createRequire } from 'module'; const require = createRequire('/opt/node22/lib/node_modules/');
const { chromium } = require('playwright');
const mode = process.argv[2] || 'scale';
const b = await chromium.launch(); const pg = await b.newPage(); const errs = [];
pg.on('pageerror', e => errs.push(String(e)));
await pg.goto('file://' + process.cwd() + '/play-trick.html'); await pg.waitForTimeout(800);
const ref = mode === 'han' ? JSON.parse(require('fs').readFileSync('runs/pex/han_ref.json', 'utf8')) : null;
const out = await pg.evaluate(async ([mode, ref]) => {
    const T = window.__trick, D = Math.PI / 180;
    // twenty seeded break shots: the rack, the cue's line within ±3° of straight, power 20–60, a tip within the grip
    let a = 20261204 >>> 0; const rnd = () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; };
    const breaks = () => { const S = []; for (let k = 0; k < 20; k++) { const B = T.layouts.rack().B, deg = (rnd() - 0.5) * 6, pw = 20 + 40 * rnd(), fx = (rnd() - 0.5) * 0.6, fy = (rnd() - 0.5) * 0.6;
        const st = T.strikeOf(deg, fx, fy, pw); S.push({ id: 'break' + k, B, st: { dir: st.dir * D, speed: st.speed, w: st.w, vy: st.vy } }); } return S; };
    if (mode === 'scale') {
        const shots = T.refShots().concat(breaks()), r = {};
        r.x1 = T.scaleTest(4, shots);
        T.absSlip(true); r.x1b = T.scaleTest(4, shots); T.absSlip(false);
        r.ctl = T.scaleTest(4, shots, { keepTick: true });
        return { x1same: r.x1.filter(x => x.same).length, x1worst: Math.max(...r.x1.map(x => x.worst)), x1: r.x1.filter(x => !x.same),
                 x1bsame: r.x1b.filter(x => x.same).length, x1bworst: Math.max(...r.x1b.map(x => x.worst)), ctlSame: r.ctl.filter(x => x.same).length, ctlWorst: Math.max(...r.ctl.map(x => x.worst)), n: shots.length };
    }
    if (mode === 'han') {   // X2: the page's cushion against pooltool's han2005, frames mapped (pool x, y, z) = (x, −z, y)
        let calls = 0; const names = ['sin', 'cos', 'tan', 'atan', 'atan2', 'asin', 'acos'], keep = {};
        for (const k of names) { keep[k] = Math[k]; Math[k] = (...a) => { calls++; return keep[k](...a); }; }
        let worst = 0, worstAbs = 0;
        for (const r of ref) {
            const b = T.han({ vx: r.v[0], vz: -r.v[1], vy: 0, wx: r.w[0], wy: r.w[2], wz: -r.w[1] }, [r.n[0], -r.n[1]]);
            const got = [b.vx, -b.vz, b.vy, b.wx, -b.wz, b.wy], want = [...r.v2, ...r.w2], scale = Math.max(...want.map(Math.abs), 1e-300);
            for (let i = 0; i < 6; i++) { if (i === 2) continue; const d = Math.abs(got[i] - want[i]); worstAbs = Math.max(worstAbs, d); worst = Math.max(worst, d / scale); }
        }
        for (const k of names) Math[k] = keep[k];
        return { n: ref.length, worstRel: worst, worstAbs, trigCalls: calls };
    }
    if (mode === 'squirt') {   // X3: the departure's slope off the cue's line against the formula
        const f = b => 2.5 * b * Math.sqrt(1 - b * b) / (1 + 20 + 2.5 * (1 - b * b)); let worst = 0; const rows = [];
        for (const fx of [-0.5, -0.4, -0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3, 0.4, 0.5]) {
            const st = T.strikeOf(0, fx, 0, 14), slope = -Math.tan(st.turn * D);   // away from the side struck: −turn
            worst = Math.max(worst, Math.abs(slope - f(fx))); rows.push([fx, slope, f(fx), st.grip]); }
        return { worst, rows, at05: f(0.5) };
    }
    if (mode === 'roll') {   // X4: a rolling ball down a slope of 0.005; and one set down at rest
        const s = 0.005, h = 1 / 60 / 4, G = T.top().G, MU = T.top().ratios.roll * G; T.slope(s, 0);
        const shot = v => { const sim = T.simulate([{ ...T.layouts.rack().B[0], x: -6, z: 0 }], 0, v, [0, 0, -v / 0.45], 0); return sim; };
        // speed change per unit time, read from frames 60–120 of a rolling ball shot downhill at 4 units a second
        const sim = shot(4), x = sim.frames.map(f => f[0]), vA = (x[61] - x[59]) / (2 / 60), vB = (x[121] - x[119]) / (2 / 60);
        const acc = (vB - vA) / 1;
        const rest = T.simulate([{ ...T.layouts.rack().B[0], x: 0, z: 0 }], 0, 0, [0, 0, 0], 0);
        T.slope(0, 0);
        T.slope(0.02, 0); const rest2 = T.simulate([{ ...T.layouts.rack().B[0], x: 0, z: 0 }], 0, 0, [0, 0, 0], 0); T.slope(0, 0);
        return { acc, want57: 5 / 7 * G * s, wantNet: 5 / 7 * G * s - MU, MU, restMoved2pc: rest2.frames.length > 1 && rest2.frames[rest2.frames.length - 1][0] !== 0, restMoved: rest.frames.length > 1 && rest.frames[rest.frames.length - 1][0] !== 0 };
    }
    if (mode === 'jaws') {   // X5
        const R = T.top().R, LX = 20, LZ = 10, ball = (x, z) => ({ ...T.layouts.rack().B[0], x, z });
        const roll = (x, z, ux, uz, v) => { const sim = T.simulate([ball(x, z)], Math.atan2(uz, ux), v, [uz * v / R, 0, -ux * v / R], 0);
            const p = sim.sunk.find(q => q.n === 0); return p ? p.pocket : null; };
        const s2 = Math.SQRT1_2, out = {};
        // (a) along the corner's bisector toward (−,−), slowly
        out.a = [2, 4, 8].map(v => roll(-LX / 2 + 3, -LZ / 2 + 3, -s2, -s2, v));
        // (b) frozen to the rail, rolled into the corner (−,−) along the long rail
        out.b = [5, 10, 15, 20].map(v => roll(-LX / 2 + 4, -LZ / 2 + R, -1, 0, v));
        // (c) toward the corner, the line off the bisector by d (in R), speed 8
        out.c = [1.2, 1.5, 2, 2.5, 3].map(d => { const off = d * R; return [d, roll(-LX / 2 + 3 + off * s2, -LZ / 2 + 3 - off * s2, -s2, -s2, 8)]; });
        // (d) frozen to the long rail, rolled past the side pocket (0, −)
        out.d = [3, 5, 10, 20].map(v => [v, roll(-4, -LZ / 2 + R, 1, 0, v)]);
        // and straight into the side pocket, across the table
        out.side = [3, 10].map(v => roll(0, 2, 0, -1, v));
        return out;
    }
    if (mode === 'solve') {   // X6: each challenge's recorded shot; where it misses, a search about it (aim ±4°, the power ×0.6–1.6)
        const res = [];
        for (const c of T.challenges) {
            T.setChallenge(c.id); const o = c.sol, tip = o.tip || [0, 0], el = o.el || 0;
            const why = T.trial(o.a, o.p, tip[0], tip[1], el); let found = why ? null : { a: o.a, p: o.p }, win = 0;
            if (!found) {
                outer: for (const pf of [1, 0.9, 1.1, 0.8, 1.25, 0.7, 1.4, 0.6, 1.6]) for (let k = 0; k <= 160; k++) {
                    const da = (k % 2 ? 1 : -1) * Math.ceil(k / 2) * 0.05, p = Math.round(o.p * pf * 2) / 2;
                    if (!T.trial(o.a + da, p, tip[0], tip[1], el)) { found = { a: +(o.a + da).toFixed(2), p }; break outer; } }
            }
            if (found) for (let k = -200; k <= 200; k++) if (!T.trial(found.a + k * 0.01, found.p, tip[0], tip[1], el)) win++;
            res.push({ id: c.id, was: why, found, window: win * 0.01 });
        }
        return res;
    }
    return null;
}, [mode, ref]);
console.log(JSON.stringify(out, null, 1)); if (errs.length) console.log('page errors', errs);
await b.close();
