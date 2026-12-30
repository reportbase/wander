/* ═══ THE POOL ENGINE ══════════════════════════════════════════════════════════════════════════════════════════════════
   (4 Dec 2026; Tom: "Do the correct thing because we will be using the pool engine as a stand alone in both repositories.")
   The table played from inside, as one file with no page in it: wander's play-trick.html loads it (<script src>), and the
   games page carries it verbatim inside its TRICK_APP, between `// >>> copied from wander, unchanged: pool-engine` and
   `// <<< end of pool-engine` (games' tests/pool-sync.mjs fails when the copy drifts). THIS FILE IS THE SOURCE: change it
   here, in wander, then copy it into games.html. A classic script; its top-level names are the engine's.
   It holds: the tower (one top, R and G, every other amount a ratio of its unit: PEX, plans/pex-plan.md; keep it so, a new
   constant goes into RATIO and `scaleTest(4, refShots())` must stay bit for bit), the table (setTop, setTable, withTable:
   six pockets with jaws, no pockets, or plain holes; rails moved out), the physics (contact at h + v = 1 read from inside,
   Han's cushion, the cloth, spin, throw, squirt, jumps, a slope), games' additions (fixed balls, balls on a rail, the TRAP
   hook; Nov 25), the whole shot ahead (`simulate`), what a player sees (`sightOf`), the layouts and the sixteen challenges
   with their reference shots, the strike, and the checks (`spinChecks`, `scaleTest`, `refShots`).
   It reads nothing of a page: a function that needs the balls on a table, the chalk or the cue's rise takes them. ══ */
const TAU = 2 * Math.PI, D = Math.PI / 180;
// ══ THE TOWER (4 Dec 2026, PEX, plans/pex-plan.md; Tom: "expland the pool engine to support more physics, and integrate
//    simplification ideas from the paper such as the tower"). One top: the ball's radius R (a length) and the table's
//    gravity G (an acceleration). Every other amount the engine reads is a ratio of the unit it is: a length in R, a
//    time in √(R/G), a speed in √(G·R), an acceleration in G, a threshold in the unit it compares. Material constants
//    are pure numbers. So the engine has no amount but the top: scaled by k (R ×k, G kept, times and speeds ×√k), the
//    game is the same game bit for bit (X1; PTA and MJA found the amounts where an engine's units enter, this one has
//    none but R and G). The page draws at R = 0.45, G = 154 (9.81 m/s² over a real ball's 0.028575 m, times 0.45: real
//    seconds); the one amount carried in is the real radius, for metres. The ratios are this table's old numbers
//    divided by their units at the page's top, so the page plays as before; setTop() builds the engine at any top. ══
const TOP0 = { R: 0.45, G: 154 }, R_M = 0.028575;
const T0 = Math.sqrt(TOP0.R / TOP0.G), V0 = Math.sqrt(TOP0.G * TOP0.R);
const RATIO = {
    lx: 20 / TOP0.R, lz: 10 / TOP0.R, tip: 0.1 / TOP0.R, cushH: 1.27,
    frame: (1 / 60) / T0, sub: 4,
    roll: 1.2 / TOP0.G, slide: 30 / TOP0.G, spin: 4 / TOP0.G,          // the cloth's drag, its grip on a slip, the spin's wear: of G
    eBall: 0.96, eTable: 0.5, muTip: 0.6,
    gripA: 9.951e-3, gripB: 0.108, gripC: 1.088 * (R_M / TOP0.R) * V0,  // the throw's fit, its slide speed over √(GR)
    bounce: 1.5 / V0, eps: 1e-12 / V0,                                   // a bounce too small to leave the slate; a slip that is none
    // a ball this far past a cushion's line, in R, is off the table at any height: no pocket reaches so far (one flown low over
    // a pocket's mouth, under the nose's height, was neither potted nor off, and rolled on outside; 29 Dec 2026)
    gone: 3,
    // contacts that last (TBT run 3): a meeting slower than press gives nothing back and the two stay together; while any pair is held the shot
    // goes by pieces of `piece` of √(R/G); no pair sinks by more than sink, a share of the distance between them
    press: 1e-2 / V0, sink: 1e-5, piece: 0.02, long: 0.32, bend: 1e-6, rest: 0.02, wait: 20,
    // Han's cushion (2005, as pooltool 0.6.0 carries it): restitution and friction, pure numbers
    eRail: 0.85, muRail: 0.2,
    // and it gives back less the harder it is met (30 Dec 2026, CSP, plans/csp-plan.md): e = eRail/(1 + fadeRail·w²/(G·R)), w the speed straight into
    // it. The shape is a measured snooker cushion's (Mathavan and others 2009, 1 to 3.5 m/s, followed to 0.006); the level is this engine's own.
    fadeRail: 0.00505,
    // squirt (Alciatore TP A-31): the ball's mass over the cue's end mass
    mEnd: 20,
    // the pockets as games aim at them (the old table's points and its pocket's reach, 0.85): in R
    pock: 0.85 / TOP0.R, sideOff: 0.2 / TOP0.R,
    // games' crowded tables (Nov 29): the grid's cell past the widest pair's reach, of the widest ball
    cellPad: 0.05 / TOP0.R,
    // breaking and blasting (11 Dec 2026, DEM, plans/dem-plan.md): a breakable ball splits when one contact changes its speed by more
    // than `breakV` of √(GR); a piece under `minFrag` of R is dust and leaves the table; the pieces fly apart at `splitV` of the speed
    // change; a charge's ring has the reach `blastA` R at one time unit √(R/G) for a charge of size 1, the gas behind it moving at
    // `blastFlow` of the ring's speed (2/(γ + 1), γ = 1.4), no ball pushed faster than `blastMax` √(GR); the ring stops past `blastEnd` R
    breakV: 2.2, minFrag: 0.22, splitV: 0.35, blastA: 4, blastFlow: 0.833, blastMax: 7, blastEnd: 14,
};
let R, G, R_TIP, LX, LZ, FRAME, SUB, MU, MU_S, MU_SP, E_BALL, E_TABLE, MU_TIP, CUSH_H, EPS, PRESS, BOUNCE, HEAD, E_RAIL, MU_RAIL, POCK;
let ABS_SLIP = false;   // X1b: the slip threshold left an absolute amount (10⁻¹² units a second), for the scale test only
let SLOPE = [0, 0];     // the cloth's slope, a share in x and z (PEX 4): downhill pull on a ball's centre G·σ
const gripOf = slide => RATIO.gripA + RATIO.gripB * Math.exp(-RATIO.gripC * slide / Math.sqrt(G * R));
// spin: the cloth's grip on a sliding ball (MU_S), its drag on a rolling one (MU), on a ball's spin about the vertical
// (MU_SP, at its surface), the chalked tip's grip on the white (MU_TIP). Real cloth grips a sliding ball about twenty
// times harder than it drags a rolling one; a chalked tip about 0.6. Between balls the grip is weak (a polished ball on
// a polished ball), enough to throw a struck ball a few degrees and to pass it some of the white's side spin, and it
// falls as they slide past each other faster: the fit to measured throw in Alciatore's TP A-14, μ = 0.00995 +
// 0.108·e^(−1.088·v), v their sliding speed in m/s (CUE run 2), written here with the speed over √(G·R). Off the cloth
// a ball falls (G) and bounces on the slate (E_TABLE).
// (Tried and taken out, 11 Oct: the cloth gripping the white during the instant a raised cue presses it into the slate.
// At real cloth's grip, MU_S/G = 0.195, that stops the white's slip at once, so a massé's whole bend became a kink at
// the strike, though real massés curve: the ball sinks a little into the cloth, which this contact does not model.)
// the cushion's nose stands 0.635 of a ball's height above the cloth (CUSH_H): a ball in the air whose bottom is above
// it flies over the cushion, and off the table once wholly past it.
// ══ pockets with jaws (PEX 5): the rails end at jaw points; from each a facing runs into the pocket at the pocket's
//    mouth angle (WPA: corner mouth 4.5 in, 142°; side 5 in, 104°; a ball 2.25 in, so an inch is R/1.125), with a small
//    round nose at the jaw point. The facings' directions are written as their unit vectors (the blueprint's geometry,
//    given, not turned): corner (0.788, 0.616), side (0.242, 0.970). A ball drops when its centre is over the pocket's
//    hole (a circle just past the mouth). All in R. ══
//    The three-digit pairs are divided by their lengths (29 Dec 2026, RLE run 2: their squares added to 1.0004 and 0.99946, and
//    `han` puts a ball's motion back together on the facing's normal as if to 1, so a ball left a facing up to 0.04% too fast
//    or too slow).
const unit2 = (x, z) => { const l = Math.sqrt(x * x + z * z); return [x / l, z / l]; };
const JAW = { cMouth: 4, sMouth: 4.444, cDir: unit2(0.788, 0.616), sDir: unit2(0.242, 0.970), depth: 1.778, nose: 0.15,
              cHole: [0.3, 1.9], sHole: [0.9, 1.6] };   // a hole: [its centre's distance past the corner or rail, its radius], in R
let RAIL_SEGS = [], NOSES = [], HOLES = [], CUSH_ALL = [], CUSH_BOX = [0, 0];
// the table's kind (setTable): six pockets with jaws (the default), no pockets (`pockets: 'none'`), or plain round holes at
// given points (`pockets: [[x, z], …]`, bumper pool's); `out` moves the rails that far past the cloth's edge (bowling's ditch).
// POCKETS is the table's pockets as a game names and aims at them (index = the pocket's number), CUSHIONS the four rails as
// lines (a ball in the air wholly past one is off the table). Both are kept in place, so a reference to them stays good.
const POCKETS = [], CUSHIONS = [];
let TABLE = {};
function setTop(Rv, Gv) {
    R = Rv; G = Gv; const T = Math.sqrt(R / G), V = Math.sqrt(G * R);
    R_TIP = RATIO.tip * R; LX = RATIO.lx * R; LZ = RATIO.lz * R; CUSH_H = RATIO.cushH * R;
    FRAME = RATIO.frame * T; SUB = RATIO.sub;
    MU = RATIO.roll * G; MU_S = RATIO.slide * G; MU_SP = RATIO.spin * G;
    E_BALL = RATIO.eBall; E_TABLE = RATIO.eTable; MU_TIP = RATIO.muTip; E_RAIL = RATIO.eRail; MU_RAIL = RATIO.muRail;
    EPS = RATIO.eps * V; PRESS = RATIO.press * V; BOUNCE = RATIO.bounce * V; HEAD = [-LX / 4, 0]; POCK = RATIO.pock * R;
    buildTable();
}
function buildTable() {
    RAIL_SEGS = []; NOSES = []; HOLES = []; POCKETS.length = 0;
    const out = TABLE.out || 0, X0 = LX / 2 + out, Z0 = LZ / 2 + out;
    CUSHIONS.splice(0, CUSHIONS.length, [-1, 0, b => b.x + X0], [1, 0, b => X0 - b.x], [0, -1, b => b.z + Z0], [0, 1, b => Z0 - b.z]);
    if (TABLE.pockets == null || TABLE.pockets === 'six') {
        // the cushions: per corner of the table and per long side, the jaw points and their facings
        const a = JAW.cMouth / Math.SQRT2 * R, w = JAW.sMouth / 2 * R, dep = JAW.depth * R, rn = JAW.nose * R;
        const cLen = dep / JAW.cDir[1], sLen = dep / JAW.sDir[1];
        // a jaw: its point p on the rail line, the rail running along +u (into the table's side), out the cushion's outward normal o,
        // the facing toward −u and out by dir; the nose sits inside the cushion, tangent to the rail line
        const jaw = (p, u, o, dir, len) => {
            const f = [-u[0] * dir[0] + o[0] * dir[1], -u[1] * dir[0] + o[1] * dir[1]];
            RAIL_SEGS.push({ p, q: [p[0] + f[0] * len, p[1] + f[1] * len], facing: true, o: [u[0] * dir[1] + o[0] * dir[0], u[1] * dir[1] + o[1] * dir[0]] });
            NOSES.push({ c: [p[0] + o[0] * rn, p[1] + o[1] * rn], r: rn });
        };
        const X = LX / 2, Z = LZ / 2;
        for (const sx of [-1, 1]) for (const sz of [-1, 1]) {   // a corner pocket at (sx·X, sz·Z)
            jaw([sx * (X - a), sz * Z], [-sx, 0], [0, sz], JAW.cDir, cLen);      // on the long rail
            jaw([sx * X, sz * (Z - a)], [0, -sz], [sx, 0], JAW.cDir, cLen);      // on the short rail
            const k = JAW.cHole[0] * R / Math.SQRT2; HOLES.push({ c: [sx * (X + k), sz * (Z + k)], r: JAW.cHole[1] * R, name: (sz < 0 ? 0 : 3) + (sx < 0 ? 0 : 2) });
        }
        for (const sz of [-1, 1]) {                               // a side pocket at (0, sz·Z)
            jaw([w, sz * Z], [1, 0], [0, sz], JAW.sDir, sLen); jaw([-w, sz * Z], [-1, 0], [0, sz], JAW.sDir, sLen);
            HOLES.push({ c: [0, sz * (Z + JAW.sHole[0] * R)], r: JAW.sHole[1] * R, name: sz < 0 ? 1 : 4 });
        }
        // the rails' noses, jaw to jaw: the long rails in two halves either side of the side pocket, the short rails whole
        for (const sz of [-1, 1]) { RAIL_SEGS.push({ p: [-(X - a), sz * Z], q: [-w, sz * Z], o: [0, sz] }, { p: [w, sz * Z], q: [X - a, sz * Z], o: [0, sz] }); }
        for (const sx of [-1, 1]) RAIL_SEGS.push({ p: [sx * X, -(Z - a)], q: [sx * X, Z - a], o: [sx, 0] });
        const so = RATIO.sideOff * R;
        POCKETS.push([-X, -Z], [0, -Z - so], [X, -Z], [-X, Z], [0, Z + so], [X, Z]);
    } else {   // no jaws: four whole rails, each read as its whole line with its side (`whole`), as the old table's were, so nothing
               //   squeezed into a corner gets past one; and plain round holes (a ball drops when its centre is within POCK of one)
        RAIL_SEGS.push({ p: [-X0, -Z0], q: [X0, -Z0], o: [0, -1], whole: true }, { p: [-X0, Z0], q: [X0, Z0], o: [0, 1], whole: true },
                       { p: [-X0, -Z0], q: [-X0, Z0], o: [-1, 0], whole: true }, { p: [X0, -Z0], q: [X0, Z0], o: [1, 0], whole: true });
        if (Array.isArray(TABLE.pockets)) TABLE.pockets.forEach((p, k) => { POCKETS.push([p[0], p[1]]); HOLES.push({ c: [p[0], p[1]], r: POCK, name: k, ...(TABLE.cup || {}) }); });
    }
    CUSH_ALL = RAIL_SEGS.concat(NOSES);
    CUSH_BOX = [X0, Z0];   // every rail, facing and nose lies on or outside this box's edge (the noses tangent to it from outside)
}
function setTable(spec) { TABLE = { ...(spec || {}) }; buildTable(); }
// a table of another kind for one call, the default put back after (games' carom, bowling and bumper pool)
function withTable(spec, f) { const old = TABLE; setTable(spec); try { return f(); } finally { setTable(old); } }
setTop(TOP0.R, TOP0.G);
// a hole's name is the pocket's number as a game names it (0–2 the near rail's corner, side, corner; 3–5 the far rail's)
let muB = null;   // the balls' grip: null, the fit (gripOf); 0 in spinChecks for the textbook results (which assume balls without it)
const COLS = { 1: '#e3c33b', 2: '#2f5fd0', 3: '#d23a2f', 4: '#6b3fa0', 5: '#e0782a', 6: '#2e8b57', 7: '#7a2f2a', 8: '#16161a' };
for (let k = 9; k <= 15; k++) COLS[k] = COLS[k - 8];
for (let k = 16; k <= 25; k++) COLS[k] = k <= 20 ? '#c8312b' : '#ece4cf';   // (games' bumper pool: reds and ivories, Nov 25)
let TRAP = null;  // (games' bowling ditch, Nov 25: a hook on every ball after it moves, which puts the ball on a rail as it falls in)
const ballOf = (n, x, z) => ({ n, x, z, y: 0, vx: 0, vz: 0, vy: 0, wx: 0, wy: 0, wz: 0, r: R, m: 1, col: n === 0 ? '#f2f0ea' : COLS[n], stripe: n >= 9, cue: n === 0, sunk: false });

// ══ played from inside (pool.html, POL runs 1–2) ══
// what arrives at a from b: b's direction and v = r_b/d
// FIXED (29 Dec 2026, FXB; Tom: "yes", to fixed balls by events): a ball marked `fixed` is a post, which nothing moves. Its share of a push was nothing
// already; its share of the faces' rub was one over its mass, so a post not held by its game was set going and turning. Its mass is without end here, so
// one over it is nothing, and a push or a rub on it changes the other ball alone
const massOf = b => b.fixed ? Infinity : b.m;
function image(a, b) { const dx = b.x - a.x, dz = b.z - a.z, d = Math.hypot(dx, dz); return { n: [dx / d, dz / d], v: b.r / d, fix: !!b.fixed, rail: b.rail || null }; }
// what a does with it, in its own size: the other's motion converted by v/h, the mass ratio (h/v)³ (one material)
// want (11 Dec 2026, EOS run 1's E1): the path the pair's first ball took, { exact, tau }. Each ball finds the moment of contact
// in its own frame, and where it lies at the tick's edge (τ = tick) the two roundings can fall either side: one ball met
// exactly, the other as an overlap, pushed along two lines, and the pair lost energy and momentum (one contact in 2.7 million at
// area fraction 0.64). The second ball takes the first's path only where its own disagrees, so every other contact is unchanged.
function respond(a, ia, ib, ub, e, tick, want, now) {   // now: at the moment itself (the event engine), nothing to go back to
    const v = ia.v, h = ib.v, n = ia.n, ua = [a.vx / a.r, a.vz / a.r];
    // over: its part of an overlap, half, or all of it when the other is a post, which stays (FXB run 2)
    const over = a.fixed ? 0 : (h + v - 1) / (ia.fix ? h : 2 * h), ubA = [ub[0] * v / h, ub[1] * v / h];
    const w = [ubA[0] - ua[0], ubA[1] - ua[1]], vr = w[0] * n[0] + w[1] * n[1];
    // a ball on a rail (games' bowling ditch, Nov 25: "The balls can move in the ditch lateraly") moves only along it: what it is pushed it takes
    // along the rail alone, and against a push square to its rail it stands as a fixed ball does
    const rl = a.rail, pr = s => rl ? [(s[0] * rl[0] + s[1] * rl[1]) * rl[0], (s[0] * rl[0] + s[1] * rl[1]) * rl[1]] : s;
    if (!(vr < 0)) return { step: pr([-over * n[0], -over * n[1]]), du: [0, 0], hit: false, n, tau: 0 };
    // exact contact (POL run 9): the reading passed h + v = 1 within this tick. How long ago was it exactly 1? In a's own
    // radii the other is at n/h, the pair touches at 1 + v/h, and they close at w: solve |n/h − w·τ| = 1 + v/h, τ ≥ 0
    const p = [n[0] / h, n[1] / h], c = 1 + v / h, ww = w[0] * w[0] + w[1] * w[1], pw = p[0] * w[0] + p[1] * w[1];
    let tau = ww > 0 ? (pw + Math.sqrt(Math.max(0, pw * pw - ww * (p[0] * p[0] + p[1] * p[1] - c * c)))) / ww : NaN;
    let m = n, step;
    // (29 Dec 2026: a held pair creeping into each other was gone back along its present going, faster than it had crept, which turned its line)
    if (now) tau = 0;
    else if (want && want.exact !== (tau >= 0 && tau <= (tick || 0))) tau = want.exact ? want.tau : NaN;
    if (tau >= 0 && tau <= (tick || 0)) {   // the line of centres then; respond along it; since then it has moved with the new motion
        const pc = [p[0] - w[0] * tau, p[1] - w[1] * tau], l = Math.hypot(...pc); m = [pc[0] / l, pc[1] / l];
    } else tau = NaN;                        // overlapping from before this tick (a ball set down too close): the old push
    // a fixed ball (games' bowling ditch, Nov 25: "The balls in the ditch block other balls") takes no push and gives the whole rebound
    // each side's share of the push along the line of centres: 1 free, 0 fixed, the square of the line's slope to its rail on a rail
    const cOf = (fx, r_) => fx ? 0 : r_ ? (r_[0] * m[0] + r_[1] * m[1]) ** 2 : 1, ca = cOf(a.fixed, rl), cb = cOf(ia.fix, ia.rail), den = ca + (h / v) ** 3 * cb;
    const k = ca && den > 0 ? (1 + e) * (w[0] * m[0] + w[1] * m[1]) / den : 0, du = pr([k * m[0], k * m[1]]);
    step = a.fixed ? [0, 0] : isNaN(tau) ? pr([-over * n[0], -over * n[1]]) : [du[0] * tau, du[1] * tau];
    return { step, du, hit: true, exact: !isNaN(tau), n: m, tau: isNaN(tau) ? 0 : tau, hvC: isNaN(tau) ? h + v : c / Math.hypot(p[0] - w[0] * tau, p[1] - w[1] * tau) };
}
/* MANY BALLS, ONE CELL AT A TIME (Nov 29: "The pool engine is very realistic.   I wonder if we could create a scaled up version of that for more
   complicated situations"): every pair of balls was asked whether it touched, n(n − 1)/2 questions a substep, 11,000 of them for 150 balls. Above
   `CROWD_N` balls the table is cut into cells a little wider than the widest pair can reach (a ratio of the widest ball, so the
   cut scales with the top), and a ball asks only the balls in its own cell and the eight round it, in the same order as before
   (i, then each j > i in turn): two balls in cells apart cannot touch, so what is found is what the whole loop finds. Below `CROWD_N` (every rack of the other games) the loop is as it was, so their shots and their baked games are unchanged. */
const CROWD_N = 40;
// THE SHARE (30 Dec 2026; Tom, asking whether more of the relation space, "such as the Nexus", could go into the engine, then "yes, add the
// share and the nexus shot"): of the energy two balls close with, [a along the line of centres, b across it], a + b = 1, a relation pair
// (papers/pool-engine.md §3). A contact keeps it as `share`, a readout: no push reads it. Two equal balls, one of them still, nothing lost
// and no spin: the struck ball leaves with a and the other with b, and as the cloth stops a ball in a way as long as its energy, their ways
// are as b to a, alike at the nexus, a = b. No angle and no root. (With a ball off the cloth the line of centres is the one through the air.)
function shareOf(A, B, n) {
    const x = B.vx - A.vx, z = B.vz - A.vz; let al, w = x * x + z * z, q = 1;
    if (A.y > 0 || B.y > 0) { const y = B.vy - A.vy, dx = B.x - A.x, dy = B.y - A.y, dz = B.z - A.z; al = x * dx + y * dy + z * dz; w += y * y; q = dx * dx + dy * dy + dz * dz; }
    else al = x * n[0] + z * n[1];
    const a = w > 0 ? Math.min(1, al * al / (w * q)) : 1; return [a, 1 - a];
}
function pairs(B, log) {
    if (B.length > CROWD_N) return pairsGrid(B, log);
    for (let i = 0; i < B.length; i++) for (let j = i + 1; j < B.length; j++) meet(B[i], B[j], log);
}
function pairsGrid(B, log) {
    let rm = 0; for (const b of B) if (!b.sunk && b.r > rm) rm = b.r;
    const cs = (2 + RATIO.cellPad) * rm, cell = new Map(), key = (cx, cz) => cx * 65536 + cz, at = new Array(B.length);
    for (let i = 0; i < B.length; i++) { const b = B[i]; if (b.sunk) continue;
        const cx = Math.floor(b.x / cs), cz = Math.floor(b.z / cs), k = key(cx, cz); at[i] = [cx, cz];
        const L = cell.get(k); if (L) L.push(i); else cell.set(k, [i]); }
    const near = [];
    for (let i = 0; i < B.length; i++) { const c = at[i]; if (!c) continue;
        near.length = 0;
        for (let dx = -1; dx <= 1; dx++) for (let dz = -1; dz <= 1; dz++) { const L = cell.get(key(c[0] + dx, c[1] + dz)); if (L) for (const j of L) if (j > i) near.push(j); }
        near.sort((a, b) => a - b);
        for (const j of near) meet(B[i], B[j], log);
    }
}
function meet(A, Bb, log, touch) {   // touch: the event integrator (EVT) calls it at the moment h + v = 1, not past it
    {
        if (A.sunk || Bb.sunk || (A.fixed && Bb.fixed)) return;
        if (A.y > 0 || Bb.y > 0) { inAir(A, Bb, log, touch); return; }   // one of them off the cloth: the reading takes the height in
        const ex = Bb.x - A.x, ez = Bb.z - A.z, d2 = ex * ex + ez * ez, rr = A.r + Bb.r;
        if (!touch && (!(rr * rr > d2) || d2 === 0)) return;   // the pair's h + v, squared, below 1: no root taken until it nears contact
        const ia = image(A, Bb), ib = image(Bb, A);
        if (!touch && !(ib.v + ia.v > 1)) return;       // contact is h + v = 1
        const uA = [A.vx / A.r, A.vz / A.r], uB = [Bb.vx / Bb.r, Bb.vz / Bb.r];
        const ra = respond(A, ia, ib, uB, E_BALL, FRAME / SUB, null, touch), rb = respond(Bb, ib, ia, uA, E_BALL, FRAME / SUB, ra.hit ? ra : null, touch);
        // the grip between them (throw, spin passed on): where they touch, their surfaces slide across each other at
        // s, along the horizontal t = ŷ × n, from the motions across the line of centres and both side spins (each tells
        // the other its side spin with its motion). Friction pulls against s, up to the grip (gripOf, at their sliding speed) times the push, and stops the
        // sliding if it can (each ball's share 7/2 per unit of mass: 1 from its motion, 5/2 from its spin).
        // The slide has an upright part too, sv, from top and back spin (and any motion up or down): the grip pulls against
        // the whole slide, (s, sv), up to the grip times the push. The upright pull turns only the spins (the slate takes its
        // push), 5/2 per unit of mass, so a rolling white leaves the struck ball a little backspin, gear-fashion.
        let ft = null;
        if (ra.hit) {
            const n = ra.n, tx = n[1], tz = -n[0], s = (A.vx - Bb.vx) * tx + (A.vz - Bb.vz) * tz + A.r * A.wy + Bb.r * Bb.wy;
            const sv = (A.vy - Bb.vy) + A.r * (A.wz * n[0] - A.wx * n[1]) + Bb.r * (Bb.wz * n[0] - Bb.wx * n[1]);   // (ω × n)·ŷ
            const Jn = A.fixed ? Bb.m * Math.hypot(rb.du[0], rb.du[1]) * Bb.r : A.m * Math.hypot(ra.du[0], ra.du[1]) * A.r, ss = Math.hypot(s, sv), mA = massOf(A), mB = massOf(Bb), im = 1 / mA + 1 / mB;
            if (ss > EPS) {
                const k = (3.5 * s * s + 2.5 * sv * sv) / (ss * ss), J = Math.min((muB ?? gripOf(ss)) * Jn, ss / (k * im)), Jt = J * s / ss, Jv = J * sv / ss;
                // the upright pull −Jv·ŷ on A at r_a·n, +Jv·ŷ on B at −r_b·n: each spin turns by −(5/2)·Jv/(m r) about n × ŷ
                const nxy = [-n[1], 0, n[0]];   // n × ŷ, n = (n0, 0, n1)
                ft = { ax: -Jt * tx / mA, az: -Jt * tz / mA, bx: Jt * tx / mB, bz: Jt * tz / mB,
                       wa: -2.5 * Jt / (mA * A.r), wb: -2.5 * Jt / (mB * Bb.r),
                       ua: nxy.map(x => -2.5 * Jv * x / (mA * A.r)), ub: nxy.map(x => -2.5 * Jv * x / (mB * Bb.r)) };
            }
        }
        if (log && (ra.hit || rb.hit)) log(A, Bb, ia, ib, ra);   // before either changes its motion
        A.x += ra.step[0] * A.r; A.z += ra.step[1] * A.r; Bb.x += rb.step[0] * Bb.r; Bb.z += rb.step[1] * Bb.r;
        A.vx += ra.du[0] * A.r; A.vz += ra.du[1] * A.r; Bb.vx += rb.du[0] * Bb.r; Bb.vz += rb.du[1] * Bb.r;
        if (ft) {
            A.vx += ft.ax; A.vz += ft.az; Bb.vx += ft.bx; Bb.vz += ft.bz; A.wy += ft.wa; Bb.wy += ft.wb;
            A.wx += ft.ua[0]; A.wz += ft.ua[2]; Bb.wx += ft.ub[0]; Bb.wz += ft.ub[2];
            A.x += ft.ax * ra.tau; A.z += ft.az * ra.tau; Bb.x += ft.bx * rb.tau; Bb.z += ft.bz * rb.tau;   // moved with it since contact
        }
        // a breakable ball (DEM) keeps the largest change one contact made to its speed, for `breakUp` to read between ticks
        if (A.brk && ra.hit) A.jolt = Math.max(A.jolt || 0, Math.hypot(ra.du[0], ra.du[1]) * A.r);
        if (Bb.brk && rb.hit) Bb.jolt = Math.max(Bb.jolt || 0, Math.hypot(rb.du[0], rb.du[1]) * Bb.r);
    }
}
// ══ a contact with a ball off the cloth (a jump): the pair reads h + v = (r_a + r_b)/d with d through the air, height
//    included; they touch at h + v = 1 and push along the line of centres in three dimensions. A ball on the cloth takes
//    no downward push (the slate takes it). By events it is found at its moment (RLE, 29 Dec 2026), by the tick as an overlap. ══
function inAir(A, Bb, log, touch) {   // touch: the events call it at the moment h + v = 1 (RLE run 3), so there is no overlap to part
    const dx = Bb.x - A.x, dy = Bb.y - A.y, dz = Bb.z - A.z, d = Math.hypot(dx, dy, dz), rr = A.r + Bb.r;
    if (!(touch || d < rr) || d === 0) return;
    const n = [dx / d, dy / d, dz / d], vr = (Bb.vx - A.vx) * n[0] + (Bb.vy - A.vy) * n[1] + (Bb.vz - A.vz) * n[2];
    const push = touch ? 0 : (rr - d) / 2, pA = A.fixed ? 0 : Bb.fixed ? 2 * push : push, pB = Bb.fixed ? 0 : A.fixed ? 2 * push : push, mA = massOf(A), mB = massOf(Bb);
    A.x -= n[0] * pA; A.z -= n[2] * pA; Bb.x += n[0] * pB; Bb.z += n[2] * pB;
    if (A.y > 0) A.y = Math.max(0, A.y - n[1] * pA); if (Bb.y > 0) Bb.y = Math.max(0, Bb.y + n[1] * pB);
    if (!(vr < 0)) return;
    const J = (1 + E_BALL) * vr / (1 / mA + 1 / mB), l2 = Math.hypot(n[0], n[2]) || 1;
    if (log) log(A, Bb, { v: A.r / d }, { v: Bb.r / d }, { n: [n[0] / l2, n[2] / l2], tau: 0, hvC: rr / d });
    A.vx += J / mA * n[0]; A.vz += J / mA * n[2]; Bb.vx -= J / mB * n[0]; Bb.vz -= J / mB * n[2];
    const ay = J / mA * n[1], by = -J / mB * n[1];
    if (A.y > 0 || ay > 0) A.vy += ay; if (Bb.y > 0 || by > 0) Bb.vy += by;
}
// ══ a cushion, met (PEX 2, 5): a rail or a facing is a segment, a jaw's nose a small round post. Each is read as a ball
//    reads anything with an edge: its reach ρ (R for a segment, R + the nose's radius for a nose) over its distance δ to
//    the nearest point, and it touches at ρ/δ = 1, multiplied out, ρ² ≥ δ² (no root until it is met). The normal n points
//    from the ball to that point. ══
function cushionHit(b, c) {
    let ex, ez, rho;
    if (c.q) {   // a segment p–q: the nearest point, its share along the segment clamped to [0, 1]
        const dx = c.q[0] - c.p[0], dz = c.q[1] - c.p[1], t = Math.max(0, Math.min(1, ((b.x - c.p[0]) * dx + (b.z - c.p[1]) * dz) / (dx * dx + dz * dz)));
        // a ball whose centre has passed the segment's line (a fast one, within a substep): the rail's own side, o, out of the
        // table, so it is sent back, not on through (games' pool hockey found the puck leaving the table; Dec 4). Only past
        // the line: a contact from the table's side is read as before, bit for bit
        if (c.o && (c.whole || (t > 0 && t < 1))) { const sd = (c.p[0] - b.x) * c.o[0] + (c.p[1] - b.z) * c.o[1]; if (sd <= 0) return { n: c.o, gap: b.r - sd }; }
        ex = c.p[0] + t * dx - b.x; ez = c.p[1] + t * dz - b.z; rho = b.r;
    } else { ex = c.c[0] - b.x; ez = c.c[1] - b.z; rho = b.r + c.r; }
    const d2 = ex * ex + ez * ez;
    if (!(rho * rho > d2) || d2 === 0) return null;
    const d = Math.sqrt(d2); return { n: [ex / d, ez / d], gap: rho - d };
}
// ══ Han's cushion (2005; as pooltool 0.6.0's han2005, PEX 2). The rail meets the ball above its equator, at its nose,
//    CUSH_H up: from the ball's centre the contact's rise over its reach is a share, s = CUSH_H/R − 1, and the run
//    c = √(1 − s²); Han's θ_a enters only as these two (no angle). In the cushion's frame (X toward the cushion, Y along
//    it, Z up): the slide at the contact, Han's impulse with restitution railGives(VX) and friction MU_RAIL (sticking if the
//    friction can stop the slide within the push, sliding otherwise), the vertical impulse left to the slate. ══
// what a cushion met at w (straight into it) gives back: less at speed, with no change of a slow one (RATIO.fadeRail)
const railGives = w => E_RAIL / (1 + RATIO.fadeRail * w * w / (G * R));
function han(b, n) {
    // (a ball of another size than the pool ball, games' crowd balls half one across or pool hockey's mallets, meets the
    //  cushion no more steeply, up or down, than a pool ball does: its share held to ±(CUSH_H/R − 1), so a ball under the
    //  nose has a contact at all, where Han's own share would pass 1; a pool ball's own share, to rounding, left as it is; Dec 4)
    const sm = RATIO.cushH - 1, sr = CUSH_H / b.r - 1, sh = Math.abs(sr) > sm * 1.000001 ? Math.sign(sr) * sm : sr, ch = Math.sqrt(1 - sh * sh), t = [n[1], -n[0]], m = b.m, Rb = b.r, II = 0.4 * m * Rb * Rb;
    const VX = b.vx * n[0] + b.vz * n[1], VY = b.vx * t[0] + b.vz * t[1], VZ = b.y > 0 ? b.vy : 0;
    const wX = b.wx * n[0] + b.wz * n[1], wY = b.wx * t[0] + b.wz * t[1], wZ = b.wy;
    const sx = VX * sh - VZ * ch + Rb * wY, sy = -VY - Rb * wZ * ch + Rb * wX * sh, cc = -VX * ch;
    const A = 3.5 / m, B = 1 / m, PzE = -(1 + railGives(VX)) * cc / B, s0 = Math.hypot(sx, sy);
    let PxE, PyE;
    if (s0 / A <= MU_RAIL * PzE) { PxE = sx / A; PyE = sy / A; }
    else { PxE = MU_RAIL * PzE * sx / s0; PyE = MU_RAIL * PzE * sy / s0; }
    const PX = -PxE * sh - PzE * ch, PY = PyE, PZ = PxE * ch - PzE * sh;
    const vX = VX + PX / m, vY = VY + PY / m;
    const nwX = wX - Rb / II * PY * sh, nwY = wY + Rb / II * (PX * sh - PZ * ch), nwZ = wZ + Rb / II * PY * ch;
    b.vx = vX * n[0] + vY * t[0]; b.vz = vX * n[1] + vY * t[1];
    b.wx = nwX * n[0] + nwY * t[0]; b.wz = nwX * n[1] + nwY * t[1]; b.wy = nwZ;
}
// ══ spin and the cloth. A ball's state is its motion (vx, vz) and its spin (wx, wy, wz; y up). The point it stands on
//    moves over the cloth at u = (vx + r·wz, vz − r·wx): its slip. While it slips the cloth grips it (MU_S, against u),
//    which slows or speeds the ball and turns its spin, until the slip is gone, after 2/7 of it has gone into the
//    motion and 5/7 into the spin: then it rolls, and only the cloth's drag (MU) slows it, its spin following its motion.
//    Spin about the vertical (side, "English") does not touch the slip; it wears off on its own (MU_SP). ══
const slipOf = b => [b.vx + b.r * b.wz, b.vz - b.r * b.wx];
const pulled = b => !b.sunk && (SLOPE[0] || SLOPE[1]) && 5 / 7 * G * Math.hypot(SLOPE[0], SLOPE[1]) > MU;
function cloth(b, h) {
    let [ux, uz] = slipOf(b), us = Math.hypot(ux, uz);
    if (us > (ABS_SLIP ? 1e-12 : EPS)) {
        b.vx += G * SLOPE[0] * h; b.vz += G * SLOPE[1] * h;   // the slope pulls on the centre (PEX 4); the slip's grip shares it out
        // the slip read again after the pull (13 Dec 2026, Tom: "fix the cloth so a ball rolls on a slope"): read before it, the
        // grip took away the slip the ball had and left the pull's own share, G·σ·h, as slip, so a ball that had once slid slid on
        // every tick after and the rolling drag never acted (a stunned ball on a slope of 0.002, which the drag holds, ran 405
        // downhill and 267 up). Read after, the slip is gone in the tick it can be and the ball rolls: 2.43 down, 1.68 up, 1.98
        // level, as MU against 5/7·G·σ gives. With no slope the slip is the one read above, so a level table is as it was.
        if (SLOPE[0] || SLOPE[1]) { [ux, uz] = slipOf(b); us = Math.hypot(ux, uz); }
        if (us <= 3.5 * MU_S * h) {   // the slip is gone within this tick: the impulse −(2/7)·u, exactly
            b.vx -= 2 / 7 * ux; b.vz -= 2 / 7 * uz; b.wx += 5 / 7 * uz / b.r; b.wz -= 5 / 7 * ux / b.r;
        } else {                       // sliding: the cloth pulls against the slip (torque about the centre from the foot)
            const fx = -MU_S * ux / us, fz = -MU_S * uz / us;
            b.vx += fx * h; b.vz += fz * h; b.wx -= 2.5 * fz * h / b.r; b.wz += 2.5 * fx * h / b.r;
        }
    } else {                           // rolling: the drag, and the spin that goes with rolling
        // rolling down a slope σ: (5/7)·G·σ (the centre's pull, two sevenths of it going into the spin), then the drag
        if (SLOPE[0] || SLOPE[1]) { b.vx += 5 / 7 * G * SLOPE[0] * h; b.vz += 5 / 7 * G * SLOPE[1] * h; }
        const sp = Math.hypot(b.vx, b.vz);
        if (sp > 0) { const ns = Math.max(0, sp - MU * h); b.vx *= ns / sp; b.vz *= ns / sp; }
        b.wx = b.vz / b.r; b.wz = -b.vx / b.r;
    }
    if (b.wy) { const d = MU_SP * h / b.r; b.wy = Math.abs(b.wy) <= d ? 0 : b.wy - Math.sign(b.wy) * d; }
}
// held on its rail: only its motion along the rail kept, and it put back on the rail's line (rp: its place across the rail)
function railOn(b) { const t = b.rail, s = b.vx * t[0] + b.vz * t[1], q = b.z * t[0] - b.x * t[1];
    b.vx = s * t[0]; b.vz = s * t[1]; b.x -= (b.rp - q) * t[1]; b.z += (b.rp - q) * t[0]; b.y = 0; b.vy = 0; }
/* A CUP (29 Dec 2026, CUP, plans/cup-plan.md; games' pool golf, Tom, 12 Dec: "if the ball is going to fast it should no fall in the hole."). A plain hole
   of a table whose spec has `cup: { r, drop, lip }`: r its radius (a length of the game's), drop and lip ratios. A ball on the cloth whose centre comes over it falls: still over it when it
   has fallen `drop` of its radius, `fallOf` later, it has dropped; leaving first it meets the far rim (`lipOut`): its going into the rim cut to `lip`, its going along
   it kept, and it rolls on. While over it a ball goes on as on the cloth. A ball off the cloth goes in as into any hole. */
const fallOf = (b, hl) => Math.sqrt(2 * hl.drop * b.r / G);
function lipOut(b, hl) { const ex = b.x - hl.c[0], ez = b.z - hl.c[1], d = Math.sqrt(ex * ex + ez * ez), nx = ex / d, nz = ez / d, vn = b.vx * nx + b.vz * nz;
    if (vn > 0) { b.vx -= (1 - hl.lip) * vn * nx; b.vz -= (1 - hl.lip) * vn * nz; b.wx = b.vz / b.r; b.wz = -b.vx / b.r; } }
// the tick's: a ball at the tick's end, the moment it crossed the edge had by going back along its line; true when it has dropped (b.over: how long it has been over it)
function cupTick(b, hl, h) {
    const ex = b.x - hl.c[0], ez = b.z - hl.c[1], q = ex * ex + ez * ez - hl.r * hl.r, vv = b.vx * b.vx + b.vz * b.vz, ev = ex * b.vx + ez * b.vz, was = b.over !== undefined;
    if (q >= 0 && !was) return false;
    const root = Math.sqrt(Math.max(0, ev * ev - vv * q)), back = !(vv > 0) ? 0 : Math.min(h, Math.max(0, (ev + (q < 0 ? root : -root)) / vv));   // so long ago: it came in, or it went out
    if (q < 0) { b.over = was ? b.over + h : back; if (b.over < fallOf(b, hl)) return false; delete b.over; return true; }
    const T = b.over + h - back; delete b.over; if (T >= fallOf(b, hl)) return true;
    b.x -= b.vx * back; b.z -= b.vz * back; lipOut(b, hl); b.x += b.vx * back; b.z += b.vz * back; return false;
}
function own(B, h, onSink, onRail) {
    for (const b of B) {
        if (b.sunk) continue;
        if (b.fixed) { if (TRAP) TRAP(b); continue; }   // a post: nothing moves it (FXB)
        if (b.y > 0 || b.vy > 0) {   // off the cloth: no grip, only the fall; on landing, a bounce off the slate (or it stays down)
            b.vy -= G * h; b.y += b.vy * h;
            if (b.y <= 0) { b.y = 0; b.vy = -b.vy * E_TABLE > BOUNCE ? -b.vy * E_TABLE : 0; }
        } else cloth(b, h);
        b.x += b.vx * h; b.z += b.vz * h;
        if (TRAP) TRAP(b);
        if (b.rail) railOn(b);
        if (b.y < 0.3 * b.r) for (let k = 0; k < HOLES.length; k++) {
            const p = HOLES[k].c, ex = b.x - p[0], ez = b.z - p[1], rp = HOLES[k].r;
            if (HOLES[k].drop && !airborne(b)) { if (!cupTick(b, HOLES[k], h)) continue; b.sunk = true; b.vx = b.vz = b.wx = b.wy = b.wz = 0; onSink && onSink(b, HOLES[k].name); break; }
            if (rp * rp > ex * ex + ez * ez) { b.sunk = true; b.vx = b.vz = b.wx = b.wy = b.wz = 0; onSink && onSink(b, HOLES[k].name); break; }   // over the hole: its centre within the hole's radius, squared
        }
        if (b.sunk) continue;
        if (CUSHIONS.some(c => { const past = -c[2](b); return past > RATIO.gone * R || (b.y > CUSH_H && past > b.r); })) {   // over the cushion's nose and wholly past it, or past any pocket: off the table
            b.sunk = true; b.off = true; b.vx = b.vz = b.vy = b.wx = b.wy = b.wz = 0; onSink && onSink(b, -1); continue;
        }
        if (b.y > CUSH_H) continue;                 // its bottom above the cushion's nose: it passes over
        // a ball more than its radius inside the cushions' box can touch none of them: the pieces are not asked (Dec 4: thirty
        // pieces asked of every ball every substep made the jawed table seven times slower than the old four lines; the answer
        // is the same, each skipped piece one that would have found no contact)
        if (Math.abs(b.x) < CUSH_BOX[0] - b.r && Math.abs(b.z) < CUSH_BOX[1] - b.r) continue;
        for (const c of CUSH_ALL) {
            const hit = cushionHit(b, c); if (!hit) continue;
            const n = hit.n, vn = b.vx * n[0] + b.vz * n[1];
            if (!(vn > 0)) {   // touching but not closing (set down too close): out to touching
                b.x -= n[0] * hit.gap; b.z -= n[1] * hit.gap; continue; }
            // in deeper than this tick could take it (gap > vn·h): it did not touch within the tick but was put there, by the pushes
            // between balls (a heap held in a corner by a slope). Out to touching, then Han's impulse. (13 Dec 2026, Tom, of the
            // tilt table: "when I stop tilting the board, and balls are resting in the corner, I still see minor motion": the exact
            // branch stepped such a ball back only v·h, so a slow one stayed in the cushion, deeper each tick as the heap pressed,
            // until it stopped closing and the line above took it out in one tick, up to half a ball, into its neighbour, and the
            // heap burst. The same rule as a pair's: contact within the tick is exact, from before it the old push. No reference
            // shot reaches this line; the scale test stays bit for bit.)
            if (hit.gap > vn * h) { b.x -= n[0] * hit.gap; b.z -= n[1] * hit.gap; han(b, n); if (onRail) onRail(b); continue; }
            // exact contact (POL run 9): it touched gap/vn ago; back to that moment, Han's impulse, on with the new motion
            const tau = hit.gap / vn;
            b.x -= b.vx * tau; b.z -= b.vz * tau;
            han(b, n); if (onRail) onRail(b);
            b.x += b.vx * tau; b.z += b.vz * tau;
        }
    }
}

/* ══ BREAKING AND BLASTING (11 Dec 2026, DEM, plans/dem-plan.md; Tom: "yes, build demolition", for the games page's Demolition).
   Two additions, each read from the pair, with no angle and no trigonometric call, and each a ratio of the top (RATIO), so a
   table scaled by k breaks and blasts the same.
   The split rule: a ball marked `brk` keeps the largest speed change a contact gave it (`jolt`, set in meet). `breakUp(B, rnd)`,
   called between ticks, splits each one jolted past RATIO.breakV·√(GR) into pieces whose volumes add to its own (Σr³ = r³),
   the shares drawn heavy-tailed (u^(1/b), b = 0.53, the belt's exponent, CAS run 1: a few big pieces and many small), a piece
   under RATIO.minFrag·R dust that leaves the table (its share of the mass with it). Each piece leaves along an even direction,
   drawn as a pair (a point of the square inside the unit circle, scaled to length 1: no angle), at RATIO.splitV of the jolt,
   less the mass-weighted mean of those kicks, so the pieces carry the ball's own momentum and no more. A piece is `brk` too if
   it is still larger than two dust grains, so rubble breaks again.
   The blast ring: `charge(x, z, e)` makes a charge of size e (a pure number); `blastStep(B, c, h)` grows its ring by
   Sedov–Taylor, ρ = RATIO.blastA·R·e^(1/5)·(t/√(R/G))^(2/5) (TAY run 1: R ∝ t^(2/5) found in Taylor's own frames to −4.75%
   in the constant), and a ball the ring reaches for the first time is pushed out along its pair from the charge at the gas's
   speed behind the front, RATIO.blastFlow·dρ/dt (dρ/dt = (2/5)·ρ/t), times R/r (a push on its face, its mass as r³), capped at
   RATIO.blastMax·√(GR), and jolted by it. The ring ends past RATIO.blastEnd·R. ══ */
const DUST_B = 0.53;
function evenPair(rnd) { for (;;) { const x = 2 * rnd() - 1, z = 2 * rnd() - 1, q = x * x + z * z; if (q > 1e-6 && q <= 1) { const l = Math.sqrt(q); return [x / l, z / l]; } } }
function breakUp(B, rnd, onBreak) {
    const lim = RATIO.breakV * Math.sqrt(G * R), dust = RATIO.minFrag * R, made = [];
    for (const b of B) {
        if (!b.brk || b.sunk || !(b.jolt > lim)) { b.jolt = 0; continue; }
        const k = 2 + Math.floor(rnd() * 4), w = []; let sw = 0;
        for (let i = 0; i < k; i++) { const x = Math.pow(1 - rnd(), 1 / DUST_B) + 1e-3; w.push(x); sw += x; }
        const P = [];
        for (let i = 0; i < k; i++) { const r = b.r * Math.cbrt(w[i] / sw); if (r >= dust) P.push({ r, m: b.m * (r / b.r) ** 3, u: evenPair(rnd) }); }
        const vx0 = b.vx, vz0 = b.vz; b.sunk = true; b.broke = true; b.vx = b.vz = b.vy = b.wx = b.wy = b.wz = 0;
        if (!P.length) { onBreak && onBreak(b, []); continue; }
        const kick = RATIO.splitV * b.jolt; let M = 0, mx = 0, mz = 0;
        for (const p of P) { M += p.m; mx += p.m * p.u[0] * kick; mz += p.m * p.u[1] * kick; }
        mx /= M; mz /= M;
        const pieces = P.map(p => {
            const q = { ...ballOf(b.n, b.x + p.u[0] * (b.r - p.r), b.z + p.u[1] * (b.r - p.r)), r: p.r, m: p.m, col: b.col, brk: p.r >= 2 * dust, jolt: 0, piece: true, from: b.from || b };
            q.vx = vx0 + p.u[0] * kick - mx; q.vz = vz0 + p.u[1] * kick - mz; return q;
        });
        made.push(...pieces); onBreak && onBreak(b, pieces);
    }
    for (const q of made) B.push(q);
    return made;
}
const charge = (x, z, e = 1) => ({ x, z, e, t: 0, rho: 0, done: false, hit: new Set() });
function blastStep(B, c, h) {
    if (c.done) return c;
    const T = Math.sqrt(R / G); c.t += h;
    c.rho = RATIO.blastA * R * Math.pow(c.e, 0.2) * Math.pow(c.t / T, 0.4);
    const front = 0.4 * c.rho / c.t, cap = RATIO.blastMax * Math.sqrt(G * R);
    for (const b of B) {
        if (b.sunk || b.fixed || c.hit.has(b) || (b.from && c.hit.has(b.from))) continue;   // a piece of a ball the ring has passed is behind it
        const dx = b.x - c.x, dz = b.z - c.z, d = Math.sqrt(dx * dx + dz * dz);
        if (d > c.rho + b.r) continue;
        c.hit.add(b);
        const v = Math.min(cap, RATIO.blastFlow * front * R / b.r), u = d > 0 ? [dx / d, dz / d] : [1, 0];
        b.vx += v * u[0]; b.vz += v * u[1];
        if (b.brk) b.jolt = Math.max(b.jolt || 0, v);
    }
    if (c.rho > RATIO.blastEnd * R) c.done = true;
    return c;
}

/* ══ EVENTS: the same physics placed at its moments (4 Dec 2026, EVT, plans/evt-plan.md; Tom: "proceed", after PEB found the
   fixed tick hiding events, a slip ending within a tick, the cloth's pull between a contact and the tick's end). An option:
   `useEvents(true)` hands `simulate` to `simulateEvents`, which returns the same record; on by default since 5 Dec 2026 (Tom:
   "Flip it", after every challenge's reference shot was found again on both integrators); `useEvents(false)` for the tick.
   Between events every ball on the cloth moves in closed form (sliding, its slip shrinks at 3.5·MU_S along one direction,
   the 2/7 and 5/7 shares as the tick's; rolling, its speed falls at MU; at rest), and
   the next event is the least root ahead of: a slip ending, a ball stopping, two balls touching (h + v = 1, multiplied out, a
   quartic in t), a ball touching a rail or a facing (its centre's reach to the line, a quadratic, or to an end, a quartic), a
   jaw's nose and a pocket's hole (quartics). At an event the engine's own responses act (meet, han, the hole). A ball off the
   cloth has its moments too (29 Dec 2026, Tom: "yes, make the fix in both and find a new massé shot."; RLE run 3 found the
   air, stepped by the tick until then, in the order small steps lead to on 19 shots of 62): it falls at G in closed form, and
   its events are its landing, another ball met with the height in the distance (a quartic still), a cushion met while its foot
   is no higher than the nose, a hole met while it is low, its coming down past either height, and its leaving the table. On a slope the moments are
   kept and the way between them goes by pieces (A SLOPE, BY ITS LAW, below; the same day), and a fixed ball
   is met as any other and never moves (FXB). A ball on a rail, a TRAP or a crowd plays by the tick whole (eventsFit). Every tolerance is of the top (lengths in R, times in √(R/G)), so the scale test still holds. No
   trigonometry but the first contact's recorded cut, as in simulate. ══ */
let EVENTS = true;   // on by default since 5 Dec 2026 (Tom: "Flip it"); useEvents(false) for the fixed tick
function useEvents(on) { EVENTS = !!on; }
const eventsFit = B0 => !TRAP && B0.length <= CROWD_N && B0.every(b => !b.rail);
const pev = (c, x) => { let s = 0; for (let i = c.length - 1; i >= 0; i--) s = s * x + c[i]; return s; };
const pder = c => c.slice(1).map((v, i) => v * (i + 1));
function rootsIn(c, a, b, tu) {   // the real roots of the polynomial c (lowest power first) in [a, b], by its turning points and halving
    c = c.slice(); while (c.length > 1 && c[c.length - 1] === 0) c.pop();
    if (c.length <= 1) return [];
    if (c.length === 2) { const r = -c[0] / c[1]; return r >= a && r <= b ? [r] : []; }
    const pts = [a, ...rootsIn(pder(c), a, b, tu), b], out = [];
    for (let i = 0; i < pts.length - 1; i++) {
        let lo = pts[i], hi = pts[i + 1], flo = pev(c, lo); const fhi = pev(c, hi);
        if (flo === 0) { out.push(lo); continue; }
        if (flo * fhi > 0) continue;
        for (let k = 0; k < 200 && hi - lo > 1e-15 * Math.max(tu, Math.abs(hi)); k++) { const m = (lo + hi) / 2, fm = pev(c, m); if ((fm < 0) === (flo < 0)) { lo = m; flo = fm; } else hi = m; }
        out.push(hi);
    }
    return out;
}
/* ══ A SLOPE, BY ITS LAW (29 Dec 2026, Tom: "yes, start on the sloping table"; TLT, plans/tlt-plan.md). On a slope a sliding ball's slip and a
   rolling ball's going, q, obey one law: a steady pull A along the table, less a drag of one size K against q. The slip has A = G·σ and
   K = 3.5·MU_S, the going 5/7 of G·σ and MU. K|q| + A·q falls at the steady rate K² − |A|², so where the drag is the larger q is gone at
   (K|q| + A·q)/(K² − |A|²): a slip's end and a ball's stop are known, not stepped to. The way between bends, and where two bends touch is no
   polynomial's root, so it goes by pieces of steady pull, each as long as keeps it within RATIO.bend of a radius of the way, its end placed
   by four looks at the law (Runge and Kutta). With no slope nothing here is asked. ══ */
const sloped = () => SLOPE[0] !== 0 || SLOPE[1] !== 0;
const lawAt = (q, A, K) => { const l = Math.hypot(q[0], q[1]), a = Math.hypot(A[0], A[1]); if (l > 1e-9 * Math.sqrt(G * R)) return [A[0] - K * q[0] / l, A[1] - K * q[1] / l];   // how q changes
    const s = a > K ? 1 - K / a : 0; return [A[0] * s, A[1] * s]; };                                                      // all but gone: down the slope, or it stays
function lawOn(q, A, K, h) {   // q after h, and how far it has gone (lawAt four times, on plain numbers: FHP)
    const q0 = q[0], q1 = q[1], A0 = A[0], A1 = A[1], an = Math.hypot(A0, A1), few = 1e-9 * Math.sqrt(G * R), s = an > K ? 1 - K / an : 0, r0 = A0 * s, r1 = A1 * s;
    let l = Math.hypot(q0, q1), x, z; const a0 = l > few ? A0 - K * q0 / l : r0, a1 = l > few ? A1 - K * q1 / l : r1;
    x = q0 + a0 * h / 2; z = q1 + a1 * h / 2; l = Math.hypot(x, z); const b0 = l > few ? A0 - K * x / l : r0, b1 = l > few ? A1 - K * z / l : r1;
    x = q0 + b0 * h / 2; z = q1 + b1 * h / 2; l = Math.hypot(x, z); const c0 = l > few ? A0 - K * x / l : r0, c1 = l > few ? A1 - K * z / l : r1;
    x = q0 + c0 * h; z = q1 + c1 * h; l = Math.hypot(x, z); const d0 = l > few ? A0 - K * x / l : r0, d1 = l > few ? A1 - K * z / l : r1;
    return [q0 + h * (a0 + 2 * b0 + 2 * c0 + d0) / 6, q1 + h * (a1 + 2 * b1 + 2 * c1 + d1) / 6, q0 * h + h * h * (a0 + b0 + c0) / 6, q1 * h + h * h * (a1 + b1 + c1) / 6]; }
function pieceOf(q, A, K) {   // { T how long, last whether q is gone then, a the steady pull that goes as far }
    const l = Math.hypot(q[0], q[1]), a = Math.hypot(A[0], A[1]), along = A[0] * q[0] + A[1] * q[1], T = K > a ? (K * l + along) / (K * K - a * a) : Infinity, p = lawAt(q, A, K);
    if (l <= 1e-9 * Math.sqrt(G * R)) return { T: a > K ? Infinity : T, last: true, a: p };
    const x = Math.abs(q[0] * A[1] - q[1] * A[0]) / (l * l);   // how fast it turns
    if (x * l < 1e-12 * a) return along < 0 ? { T: l / (K + a), last: true, a: p } : { T, last: true, a: p };   // straight up, till it stops, or straight down
    const h = Math.min(Math.cbrt(12 * RATIO.bend * R / (K * x)), 0.5 / x, along < 0 ? 0.5 * l / a : Infinity);   // going up it may swing round: no longer than that would take
    if (h >= T || l * T < 1e-9 * R) return { T, last: true, a: [-q[0] / T, -q[1] / T] };
    const n = lawOn(q, A, K, h); return { T: h, last: false, a: [2 * (n[2] - q[0] * h) / (h * h), 2 * (n[3] - q[1] * h) / (h * h)] }; }
function slopeMotion(b) {   // motionOf on a slope: ph, the steady pull of this piece, how long it is, and the law (A, K) it is a piece of
    const g = [G * SLOPE[0], G * SLOPE[1]], u = slipOf(b), us = Math.hypot(u[0], u[1]), A = [5 / 7 * g[0], 5 / 7 * g[1]];
    if (us > EPS) { const p = pieceOf(u, g, 3.5 * MU_S); return { ph: 'slide', ax: A[0] + 2 / 7 * p.a[0], az: A[1] + 2 / 7 * p.a[1], T: p.T, last: p.last, A: g, K: 3.5 * MU_S }; }
    if (!(b.vx || b.vz) && Math.hypot(A[0], A[1]) <= MU) return { ph: 'still', ax: 0, az: 0, T: Infinity };
    const p = pieceOf([b.vx, b.vz], A, MU); return { ph: 'roll', ax: p.a[0], az: p.a[1], T: p.T, last: p.last, A, K: MU }; }
// how a ball on a slope goes, its piece not yet asked: a heap's balls have another (FHP)
const slopePhase = b => { if (b.sunk || b.fixed || airborne(b)) return motionOf(b); const u = slipOf(b); return { ph: Math.hypot(u[0], u[1]) > EPS ? 'slide' : !(b.vx || b.vz) && 5 / 7 * G * Math.hypot(SLOPE[0], SLOPE[1]) <= MU ? 'still' : 'roll', bare: true }; };
function advanceSloped(b, m, dt, end, met) {   // met: it has come to something, and stands where the steady pull has it, as the meeting was found
    if (dt === 0) return; const gone = end && m.last, slide = m.ph === 'slide', q = slide ? slipOf(b) : [b.vx, b.vz], n = lawOn(q, m.A, m.K, dt), v = [b.vx, b.vz];
    if (met || gone) { b.x += v[0] * dt + 0.5 * m.ax * dt * dt; b.z += v[1] * dt + 0.5 * m.az * dt * dt; }
    else if (slide) { b.x += v[0] * dt + 5 / 14 * m.A[0] * dt * dt + 2 / 7 * (n[2] - q[0] * dt); b.z += v[1] * dt + 5 / 14 * m.A[1] * dt * dt + 2 / 7 * (n[3] - q[1] * dt); }
    else { b.x += n[2]; b.z += n[3]; }
    const w = gone ? [0, 0] : [n[0], n[1]];
    if (slide) { b.vx += 5 / 7 * m.A[0] * dt + 2 / 7 * (w[0] - q[0]); b.vz += 5 / 7 * m.A[1] * dt + 2 / 7 * (w[1] - q[1]); b.wz = (w[0] - b.vx) / b.r; b.wx = (b.vz - w[1]) / b.r; }
    else { b.vx = w[0]; b.vz = w[1]; b.wz = -b.vx / b.r; b.wx = b.vz / b.r; }
}
const airborne = b => b.y > 0 || b.vy > 0, heightAt = (b, t) => airborne(b) ? b.y + b.vy * t - 0.5 * G * t * t : 0;
// when a ball in the air next comes down through the height lev (Infinity if it does not: below it and not rising past it)
function fallTo(b, lev) { const q = b.vy * b.vy + 2 * G * (b.y - lev); return b.y > lev || (b.vy > 0 && q > 0) ? (b.vy + Math.sqrt(q)) / G : Infinity; }
function motionOf(b) {   // x(t) = x + vx·t + ½·ax·t², valid for t ≤ T
    if (b.sunk) return { ph: 'none', ax: 0, az: 0, T: Infinity };
    if (b.fixed) return { ph: 'still', ax: 0, az: 0, T: Infinity };
    if (airborne(b)) return { ph: 'air', ax: 0, az: 0, T: fallTo(b, 0) };
    if (sloped()) return slopeMotion(b);
    const u = slipOf(b), us = Math.hypot(u[0], u[1]);
    if (us > EPS) return { ph: 'slide', ax: -MU_S * u[0] / us, az: -MU_S * u[1] / us, T: us / (3.5 * MU_S) };
    const s = Math.hypot(b.vx, b.vz);
    if (s > 0) return { ph: 'roll', ax: -MU * b.vx / s, az: -MU * b.vz / s, T: s / MU };
    return { ph: 'still', ax: 0, az: 0, T: Infinity };
}
function advanceBall(b, m, dt, end, met) {
    if (m.ph === 'air') {   // straight along the table, falling at G; its spin kept (nothing touches it); at its landing the slate gives back E_TABLE, or it stays down
        b.x += b.vx * dt; b.z += b.vz * dt; b.y = Math.max(0, heightAt(b, dt)); b.vy -= G * dt;
        if (end) { b.y = 0; b.vy = -b.vy * E_TABLE > BOUNCE ? -b.vy * E_TABLE : 0; }
        return;
    }
    if (b.wy && dt > 0 && m.ph !== 'none') { const d = MU_SP * dt / b.r; b.wy = Math.abs(b.wy) <= d ? 0 : b.wy - Math.sign(b.wy) * d; }
    if (!(m.ph === 'slide' || m.ph === 'roll') || dt === 0) return;
    if (m.A) { advanceSloped(b, m, dt, end, met); return; }
    b.x += b.vx * dt + 0.5 * m.ax * dt * dt; b.z += b.vz * dt + 0.5 * m.az * dt * dt;
    b.vx += m.ax * dt; b.vz += m.az * dt;
    if (m.ph === 'slide') { b.wx -= 2.5 * m.az * dt / b.r; b.wz += 2.5 * m.ax * dt / b.r; }
    if (end && m.ph === 'roll') { b.vx = 0; b.vz = 0; }
    if (m.ph === 'roll' || end) { b.wx = b.vz / b.r; b.wz = -b.vx / b.r; }
}
// ══ a direction, held (PSV, 9 Dec 2026; Tom: "Ok, let's move back to the pool engine.  That is shv in code."): a shot's aim
//    may be given as a pair [x, z] of any length, the direction held as two numbers and divided once, with no angle and no
//    trigonometric function, or as an angle (the writer's, as before), turned to a pair here by one cosine and one sine.
//    A pair given is divided by its length with a square root, which IEEE 754 rounds correctly in every engine. ══
const dirOf = a => { if (Array.isArray(a)) { const l = Math.sqrt(a[0] * a[0] + a[1] * a[1]); return l === 1 ? a : [a[0] / l, a[1] / l]; }
    return [Math.cos(a), Math.sin(a)]; };
// the quartic |P + Q·t + A·t²|² − ρ², lowest power first
const quart = (P, Q, A, rho) => [P[0] * P[0] + P[1] * P[1] - rho * rho, 2 * (P[0] * Q[0] + P[1] * Q[1]), Q[0] * Q[0] + Q[1] * Q[1] + 2 * (P[0] * A[0] + P[1] * A[1]),
    2 * (Q[0] * A[0] + Q[1] * A[1]), A[0] * A[0] + A[1] * A[1]];
const EV_MAX = 40000;   // a shot not at rest by then is played by the tick instead, which cannot stall (TBT; none of 4,500 breaks since run 3's rule)
/* ══ CONTACTS TAKEN TOGETHER, AND CONTACTS THAT LAST (29 Dec 2026, Tom: "yes, put both rules in the pool engine and games"; TBT runs 2 and 3,
   plans/tbt-plan.md, tried in runs/rle/relations.mjs first). Balls that touch at one moment were met one after another, in the order they
   are listed, and in a tight rack the list told which went in. Now the pairs of a moment that share a ball are taken at once (Smith and
   others 2012): the pushes, each along its own line, none pulling, that together stop them, then E_BALL as far again; and again while any
   closes. A pair by itself is `meet`'s, bit for bit as before. A meeting slower than PRESS gives nothing back: the two stay together, and
   have a steady push just large enough that they do not close, until they part of themselves (Moreau; Baraff 1994). Their path is no
   quartic's root, so while any pair is held the shot goes by short pieces (RATIO.piece). A sliding ball takes the whole of a push, a
   rolling one 5/7, one at rest does not stir under less than its drag. Balls in the air are not held.
   A cushion is a contact like the rest, one that does not move (Tom, the same day: "yes, work on the ball pressed against a cushion"; run 4): met slower
   than PRESS it gives nothing back, and the ball stays against it, with Han's friction along it, till it goes. ══ */
const lightOf = b => b.fixed ? 0 : (R / b.r) ** 3, pushed = (a, b) => a.fixed ? b.m * lightOf(b) : a.m * lightOf(a), NEAR0 = 1e-6, NEAR1 = 1e-3, PAST = 1.3;   // one over its mass, by its size, as `respond` has it; a closing under NEAR0 of PRESS is none
const nearTo = (a, b) => !a.sunk && !b.sunk && !airborne(a) && !airborne(b) && Math.hypot(b.x - a.x, b.z - a.z) < (a.r + b.r) * (1 + 1e-9), near2 = (a, b) => { const x = b.x - a.x, z = b.z - a.z, l = 1.001 * (a.r + b.r); return x * x + z * z < l * l; };   // touching, or sunk into each other however far: the hold puts them back
function touchingOf(B) { const P = []; for (let i = 0; i < B.length; i++) for (let j = i + 1; j < B.length; j++) if (near2(B[i], B[j]) && !(B[i].fixed && B[j].fixed) && nearTo(B[i], B[j])) P.push([i, j]); return P; }
const slowest = () => Math.max(EPS, (sloped() ? NEAR1 : NEAR0) * PRESS);   // closing slower than this is not met but held: one speed for both, or a ball between two would do neither
// the cushions a ball on the cloth is against: { i, a, n from the ball to it, rho how near it can come, p or c the line's or the point's place, id as simulateEvents asks of it }
function wallsOf(B, off = 1e-9) {   // off: how far from it, as a share of rho, still counts
    const W = []; for (let i = 0; i < B.length; i++) { const a = B[i]; if (a.sunk || a.fixed || airborne(a) || (Math.abs(a.x) < CUSH_BOX[0] - a.r * (1.001 + off) && Math.abs(a.z) < CUSH_BOX[1] - a.r * (1.001 + off))) continue;
        const add = (ex, ez, rho, id) => { const l = Math.hypot(ex, ez); if (l > 0 && l < rho * (1 + off)) W.push({ i, a, n: [ex / l, ez / l], rho, c: [a.x + ex, a.z + ez], id }); };
        RAIL_SEGS.forEach((g, k) => { const dx = g.q[0] - g.p[0], dz = g.q[1] - g.p[1], u = ((a.x - g.p[0]) * dx + (a.z - g.p[1]) * dz) / (dx * dx + dz * dz);
            if (g.whole || (u >= 0 && u <= 1)) { const d = (g.p[0] - a.x) * g.o[0] + (g.p[1] - a.z) * g.o[1]; if (d > 0 && d < a.r * (1 + off)) W.push({ i, a, n: g.o, rho: a.r, p: g.p, id: 3 * k }); }
            else { const e = u < 0 ? g.p : g.q; add(e[0] - a.x, e[1] - a.z, a.r, 3 * k + (u < 0 ? 1 : 2)); } });
        NOSES.forEach((g, k) => add(g.c[0] - a.x, g.c[1] - a.z, a.r + g.r, 1000 + k)); }
    return W;
}
// Han's contact as shares: [sh, ch], and how the ball's face slides on the nose, [sx, sy], when it is on the cloth (han)
function noseOf(b) { const sm = RATIO.cushH - 1, sr = CUSH_H / b.r - 1, sh = Math.abs(sr) > sm * 1.000001 ? Math.sign(sr) * sm : sr; return [sh, Math.sqrt(1 - sh * sh)]; }
// what the nose's friction does to a ball pushed level by P over its mass, no more than ends the slide: to its going, and to r·ω
function noseGrip(b, n, P) { const [sh, ch] = noseOf(b), t = [n[1], -n[0]], r = b.r, sx = (b.vx * n[0] + b.vz * n[1]) * sh + r * (b.wx * t[0] + b.wz * t[1]), sy = -(b.vx * t[0] + b.vz * t[1]) - r * b.wy * ch + r * (b.wx * n[0] + b.wz * n[1]) * sh, s0 = Math.hypot(sx, sy);
    if (!(s0 > EPS)) return null; const g = Math.min(1 / 3.5, MU_RAIL * P / ch / s0), px = g * sx, py = g * sy, X = -2.5 * py * sh, Y = -2.5 * px;
    return { end: s0 / (3.5 * MU_RAIL * P / ch), v: [-px * sh * n[0] + py * t[0], -px * sh * n[1] + py * t[1]], q: [X * n[0] + Y * t[0], 2.5 * py * ch, X * n[1] + Y * t[1]] }; }
// how two faces slide where they touch, n from a to b: across the line, upright, and both
function slideOf(a, b, n) { const s = (a.vx - b.vx) * n[1] - (a.vz - b.vz) * n[0] + a.r * a.wy + b.r * b.wy, sv = (a.vy - b.vy) + a.r * (a.wz * n[0] - a.wx * n[1]) + b.r * (b.wz * n[0] - b.wx * n[1]); return [s, sv, Math.hypot(s, sv)]; }
const gripStop = (a, b, s, sv, ss) => ss / ((3.5 * s * s + 2.5 * sv * sv) / (ss * ss) * (1 / massOf(a) + 1 / massOf(b))), gripShare = (a, b, s, sv, ss, J) => Math.min((muB ?? gripOf(ss)) * J, gripStop(a, b, s, sv, ss));   // what stops the slide, and what the grip gives: no more
function meetAll(B, P, log, wall) {   // P: the pairs [i, j] found closing at one moment; wall: a ball has come to a cushion at a crawl
    const closing = ([i, j]) => { const a = B[i], b = B[j], x = b.x - a.x, z = b.z - a.z; return -(x * (b.vx - a.vx) + z * (b.vz - a.vz)) / Math.hypot(x, z); };
    P = P.filter(([i, j]) => !B[i].sunk && !B[j].sunk);
    const slow = P.filter(p => !airborne(B[p[0]]) && !airborne(B[p[1]]) && closing(p) < PRESS), fast = P.filter(p => !slow.includes(p));
    // the fast ones that share a ball, one group after another; a slow one that shares a ball with a fast one goes with it
    for (const left = fast.slice(); left.length;) { const g = [left.pop()], on = new Set(g[0]);
        for (let more = true; more;) { more = false; for (const L of [left, slow]) for (let k = L.length - 1; k >= 0; k--) if (on.has(L[k][0]) || on.has(L[k][1])) { on.add(L[k][0]); on.add(L[k][1]); g.push(...L.splice(k, 1)); more = true; } }
        if (g.length === 1) meet(B[g[0][0]], B[g[0][1]], log, true); else settleMeet(B, g, E_BALL, log); }
    if (slow.length || wall) { const T = touchingOf(B), W = wallsOf(B); settleMeet(B, [...slow.filter(([i, j]) => !nearTo(B[i], B[j])), ...T], 0, log, W);
        if (sloped()) settleMeet(B, T, 0, null, W, true);   // the grips have some closing again by a hair: the pushes once more, bare, or a heap on a slope meets so without end
        partSunk([...T.map(([i, j]) => ({ a: B[i], b: B[j] })), ...W]); }
}
// room for the numbers a heap is worked out on, kept from one time to the next (FHP)
const ROOM = [new Float64Array(256), new Float64Array(256)]; let ROOM_I = new Int32Array(64);
const room = (k, n) => ROOM[k].length < n ? ROOM[k] = new Float64Array(2 * n) : ROOM[k], roomI = n => ROOM_I.length < n ? ROOM_I = new Int32Array(2 * n) : ROOM_I;
function settleMeet(B, P, e, log, W = [], bare) {   // bare: the pushes alone, no grip
    const C = P.map(([i, j]) => { const a = B[i], b = B[j], air = a.y > 0 || b.y > 0, x = b.x - a.x, y = air ? b.y - a.y : 0, z = b.z - a.z, d = Math.hypot(x, y, z), n = [x / d, y / d, z / d];
        return { i, j, a, b, air, d, n, cl: n[0] * (b.vx - a.vx) + (air ? n[1] * (b.vy - a.vy) : 0) + n[2] * (b.vz - a.vz), g: 0 }; }), D3 = new Map(), F = [];
    W = W.map(c => ({ ...c, cl: -(c.n[0] * c.a.vx + c.n[1] * c.a.vz), g: 0 })); for (const c of W) D3.set(c.i, [0, 0, 0]);
    for (const c of C) for (const i of [c.i, c.j]) D3.set(i, [0, 0, 0]);   // what the pushes change each ball's motion by
    {   // the pushes gone through again and again, on plain numbers (FHP): a pair's nx, ny, nz, closing, push, one over each mass, and a cushion's nx, nz, closing, push
        const om = sloped() ? PAST : 1, nc = C.length, nw = W.length, at = new Map(), D = room(0, 3 * D3.size), K = room(1, 7 * nc + 4 * nw), I = roomI(2 * nc + nw); let k = 0; for (const i of D3.keys()) at.set(i, 3 * k++); D.fill(0, 0, 3 * k);
        C.forEach((c, m) => { K[7 * m] = c.n[0]; K[7 * m + 1] = c.n[1]; K[7 * m + 2] = c.n[2]; K[7 * m + 3] = c.cl; K[7 * m + 4] = 0; K[7 * m + 5] = lightOf(c.a); K[7 * m + 6] = lightOf(c.b); I[2 * m] = at.get(c.i); I[2 * m + 1] = at.get(c.j); });
        const w0 = 7 * nc, i0 = 2 * nc; W.forEach((c, m) => { K[w0 + 4 * m] = c.n[0]; K[w0 + 4 * m + 1] = c.n[1]; K[w0 + 4 * m + 2] = c.cl; K[w0 + 4 * m + 3] = 0; I[i0 + m] = at.get(c.i); });
        for (let q = 0; q < 100000; q++) { let most = 0;
            for (let m = 0; m < nc; m++) { const o = 7 * m, A = I[2 * m], Z = I[2 * m + 1], n0 = K[o], n1 = K[o + 1], n2 = K[o + 2], la = K[o + 5], lb = K[o + 6], w = K[o + 3] + n0 * (D[Z] - D[A]) + n1 * (D[Z + 1] - D[A + 1]) + n2 * (D[Z + 2] - D[A + 2]), was = K[o + 4], h = was - om * w / (la + lb), g = h > 0 ? h : 0, x = g - was;
                K[o + 4] = g; if (x > most) most = x; else if (-x > most) most = -x; const xa = x * la, xb = x * lb; D[A] -= xa * n0; D[A + 1] -= xa * n1; D[A + 2] -= xa * n2; D[Z] += xb * n0; D[Z + 1] += xb * n1; D[Z + 2] += xb * n2; }
            for (let m = 0; m < nw; m++) { const o = w0 + 4 * m, A = I[i0 + m], n0 = K[o], n1 = K[o + 1], was = K[o + 3], h = was - om * (K[o + 2] - n0 * D[A] - n1 * D[A + 2]), g = h > 0 ? h : 0, x = g - was; K[o + 3] = g; if (x > most) most = x; else if (-x > most) most = -x; D[A] -= x * n0; D[A + 2] -= x * n1; }   // the push: over the ball's mass
            if (most < 1e-3 * EPS) break; }
        C.forEach((c, m) => { c.g = K[7 * m + 4]; }); W.forEach((c, m) => { c.g = K[w0 + 4 * m + 3]; }); for (const [i, k] of at) D3.set(i, [D[k], D[k + 1], D[k + 2]]); }
    if (!bare) for (const c of W) if (c.g > 0) c.f = noseGrip(c.a, c.n, c.g);
    if (!bare) for (const c of C) { if (!(c.g > 0)) continue; const { a, b, d } = c, l2 = Math.hypot(c.n[0], c.n[2]) || 1, n = [c.n[0] / l2, c.n[2] / l2], va = (1 + e) * c.g * lightOf(a);   // va: what this push gives a
        if (log) log(a, b, { v: a.r / d }, { v: b.r / d }, { n, tau: 0, hvC: (a.r + b.r) / d });
        if (a.brk) a.jolt = Math.max(a.jolt || 0, va); if (b.brk) b.jolt = Math.max(b.jolt || 0, (1 + e) * c.g * lightOf(b));
        if (c.air) continue; const [s, sv, ss] = slideOf(a, b, n); if (ss > EPS) { const J = gripShare(a, b, s, sv, ss, a.fixed ? (1 + e) * c.g * pushed(a, b) : a.m * va); F.push([a, b, n, J * s / ss, J * sv / ss]); } }
    for (const [i, v] of D3) { const b = B[i], y = v[1] * (1 + e); b.vx += v[0] * (1 + e); b.vz += v[2] * (1 + e); if (b.y > 0 || y > 0) b.vy += y; }
    for (const [a, b, n, Jt, Jv] of F) { a.vx -= Jt * n[1] / massOf(a); a.vz += Jt * n[0] / massOf(a); b.vx += Jt * n[1] / massOf(b); b.vz -= Jt * n[0] / massOf(b);
        for (const q of [a, b]) { const k = 2.5 / (massOf(q) * q.r); q.wy -= k * Jt; q.wx += k * Jv * n[1]; q.wz -= k * Jv * n[0]; } }
    for (const { a, f } of W) if (f) { a.vx += f.v[0]; a.vz += f.v[1]; a.wx += f.q[0] / a.r; a.wy += f.q[1] / a.r; a.wz += f.q[2] / a.r; }
}
// the held pairs of this moment and how each of their balls goes, { H, by, pair }, or null if none is; a ball all but at rest, or all but rolling, is made so
function holdOf(B, M, mem) {   // mem: on a slope, the pushes of the piece before, to begin from
    const len = v => Math.hypot(v[0], v[1]), C = [], on = new Map(), T1 = RATIO.piece * Math.sqrt(R / G);
    for (const [i, j] of touchingOf(B)) { const a = B[i], b = B[j], x = b.x - a.x, z = b.z - a.z, l = Math.hypot(x, z), n = [x / l, z / l], W = [b.vx - a.vx, b.vz - a.vz], cl = n[0] * W[0] + n[1] * W[1];
        if (Math.abs(cl) <= slowest()) C.push({ i, j, a, b, n, turn: Math.max(0, W[0] * W[0] + W[1] * W[1] - cl * cl) / l, f: 0 }); }
    const W = wallsOf(B).filter(c => { const a = c.a, cl = c.n[0] * a.vx + c.n[1] * a.vz; c.f = 0; c.turn = c.p ? 0 : Math.max(0, a.vx * a.vx + a.vz * a.vz - cl * cl) / Math.hypot(c.c[0] - a.x, c.c[1] - a.z); return Math.abs(cl) <= slowest(); });
    if (!C.length && !W.length) return null;
    for (const c of [...C, ...W]) for (const i of c.b ? [c.i, c.j] : [c.i]) { if (on.has(i)) continue; const b = B[i];
        // (on a slope the slip is taken out of the spin and the going left: taken from the going, a pair just met closed again by a hair, was met at the
        //  same moment, was given its slip back by the grip, and so without end; found by FXB run 1, in heaps with posts and in balls that touched none; nor, for the
        //  same reason, is a ball hardly going set to rest there: the piece it stops in does that)
        if (M[i].ph === 'slide') { const u = slipOf(b); if (len(u) < 3.5e-3 * MU_S * T1) { if (!sloped()) { b.vx -= u[0] / 3.5; b.vz -= u[1] / 3.5; } b.wx = b.vz / b.r; b.wz = -b.vx / b.r; M[i] = motionOf(b); if (M[i].ph === 'slide') { const s = Math.hypot(b.vx, b.vz), p = sloped() ? 5 / 7 * G : 0; M[i] = { ph: 'roll', ax: p * SLOPE[0] - MU * b.vx / s, az: p * SLOPE[1] - MU * b.vz / s, T: s / MU }; } } }
        if (M[i].ph === 'roll' && Math.hypot(b.vx, b.vz) < (sloped() ? EPS : 1e-3 * MU * T1)) { b.vx = b.vz = b.wx = b.wz = 0; M[i] = { ph: 'still', ax: 0, az: 0, T: Infinity }; }
        let a = [M[i].ax, M[i].az], d = a; if (sloped() && M[i].ph !== 'still') { const s = M[i].ph === 'slide', q = s ? slipOf(b) : [b.vx, b.vz], k = (s ? MU_S : MU) / len(q), p = s ? G : 5 / 7 * G;   // the pull now, not the piece's; d the cloth's part of it
            d = [-k * q[0], -k * q[1]]; a = [p * SLOPE[0] + d[0], p * SLOPE[1] + d[1]]; }
        on.set(i, { b, ph: M[i].ph, a, d, F: [0, 0], g: [0, 0], q: [0, 0, 0], k: 11 * on.size }); }   // F the pushes, g the grips, q what the grips do to r·ω; k its place in Q, below
    const goes = o => { if (o.b.fixed) return [0, 0]; const F = [o.F[0] + o.g[0], o.F[1] + o.g[1]]; if (o.ph === 'slide') return [o.a[0] + F[0], o.a[1] + F[1]];
        const r = [(5 * F[0] - 2 * o.q[2]) / 7, (5 * F[1] + 2 * o.q[0]) / 7]; if (o.ph === 'still' && sloped()) { r[0] += 5 / 7 * G * SLOPE[0]; r[1] += 5 / 7 * G * SLOPE[1]; } if (o.ph === 'roll') return [o.a[0] + r[0], o.a[1] + r[1]];
        const l = len(r); return l <= MU ? [0, 0] : [r[0] * (1 - MU / l), r[1] * (1 - MU / l)]; };
    // on a slope a push may have to climb to what the cloth can hold by the same hair a round: past 100 rounds less will do, a hundredth of a thousandth of G at
    // a thousand, which over a piece is 10⁻⁷ of a radius a second, and the piece's end (mendHeld) takes it out
    const sl = sloped();
    // on plain numbers (FHP): of a ball Q has the pushes on it, the grips, what they do to r·ω level, the cloth's and the slope's part, how it goes by them all (`goes`), and its kind, 0 fixed,
    // 1 sliding, 2 rolling, 3 at rest, two of each but the last; of a pair K has its line, its turn, its push and one over each mass, of a cushion the first four
    const nc = C.length, nw = W.length, Q = room(0, 11 * on.size), K = room(1, 6 * nc + 4 * nw), I = roomI(2 * nc + nw), w0 = 6 * nc, i0 = 2 * nc, s0 = sl ? 5 / 7 * G * SLOPE[0] : 0, s1 = sl ? 5 / 7 * G * SLOPE[1] : 0;
    C.forEach((c, m) => { const o = 6 * m; K[o] = c.n[0]; K[o + 1] = c.n[1]; K[o + 2] = c.turn; K[o + 4] = lightOf(c.a); K[o + 5] = lightOf(c.b); I[2 * m] = on.get(c.i).k; I[2 * m + 1] = on.get(c.j).k; });
    W.forEach((c, m) => { const o = w0 + 4 * m; K[o] = c.n[0]; K[o + 1] = c.n[1]; K[o + 2] = c.turn; I[i0 + m] = on.get(c.i).k; });
    const goQ = k => { const kd = Q[k + 10]; if (kd === 0) return; const F0 = Q[k] + Q[k + 2], F1 = Q[k + 1] + Q[k + 3]; if (kd === 1) { Q[k + 8] = Q[k + 6] + F0; Q[k + 9] = Q[k + 7] + F1; return; }
        const r0 = (5 * F0 - 2 * Q[k + 5]) / 7, r1 = (5 * F1 + 2 * Q[k + 4]) / 7; if (kd === 2) { Q[k + 8] = Q[k + 6] + r0; Q[k + 9] = Q[k + 7] + r1; return; }
        const t0 = r0 + s0, t1 = r1 + s1, l = Math.hypot(t0, t1); if (l <= MU) Q[k + 8] = Q[k + 9] = 0; else { Q[k + 8] = t0 * (1 - MU / l); Q[k + 9] = t1 * (1 - MU / l); } };
    const om = sl ? PAST : 1, settle = () => {
        for (const o of on.values()) { const k = o.k; Q[k] = o.F[0]; Q[k + 1] = o.F[1]; Q[k + 2] = o.g[0]; Q[k + 3] = o.g[1]; Q[k + 4] = o.q[0]; Q[k + 5] = o.q[2]; Q[k + 6] = o.a[0]; Q[k + 7] = o.a[1]; Q[k + 8] = Q[k + 9] = 0; Q[k + 10] = o.b.fixed ? 0 : o.ph === 'slide' ? 1 : o.ph === 'roll' ? 2 : 3; goQ(k); }
        for (let m = 0; m < nc; m++) K[6 * m + 3] = C[m].f; for (let m = 0; m < nw; m++) K[w0 + 4 * m + 3] = W[m].f;
        for (let q = 0; q < 20000; q++) { let most = 0;
            for (let m = 0; m < nc; m++) { const o = 6 * m, a = I[2 * m], z = I[2 * m + 1], n0 = K[o], n1 = K[o + 1], la = K[o + 4], lb = K[o + 5], was = K[o + 3], h = was - om * (n0 * (Q[z + 8] - Q[a + 8]) + n1 * (Q[z + 9] - Q[a + 9]) + K[o + 2]) / (la + lb), f = h > 0 ? h : 0, x = f - was;
                if (x === 0) continue; K[o + 3] = f; if (x > most) most = x; else if (-x > most) most = -x; const xa = x * la, xb = x * lb; Q[a] -= xa * n0; Q[a + 1] -= xa * n1; Q[z] += xb * n0; Q[z + 1] += xb * n1; goQ(a); goQ(z); }
            for (let m = 0; m < nw; m++) { const o = w0 + 4 * m, a = I[i0 + m], n0 = K[o], n1 = K[o + 1], was = K[o + 3], h = om === 1 ? was + n0 * Q[a + 8] + n1 * Q[a + 9] - K[o + 2] : was + om * (n0 * Q[a + 8] + n1 * Q[a + 9] - K[o + 2]), f = h > 0 ? h : 0, x = f - was;
                if (x === 0) continue; K[o + 3] = f; if (x > most) most = x; else if (-x > most) most = -x; Q[a] -= x * n0; Q[a + 1] -= x * n1; goQ(a); }
            if (most < (sl ? 1e-7 * Math.max(1, q * q / 1e4) : 1e-13) * G) break; }
        for (const o of on.values()) { o.F[0] = Q[o.k]; o.F[1] = Q[o.k + 1]; } for (let m = 0; m < nc; m++) C[m].f = K[6 * m + 3]; for (let m = 0; m < nw; m++) W[m].f = K[w0 + 4 * m + 3]; };
    const name = c => c.b ? c.i * B.length + c.j : -1 - c.i * 10000 - c.id;
    if (sl && mem) for (const c of [...C, ...W]) { const f = mem.get(name(c)); if (!f) continue; c.f = f; const o = on.get(c.i), s = c.b ? lightOf(c.a) : 1; for (const h of [0, 1]) { o.F[h] -= f * s * c.n[h]; if (c.b) on.get(c.j).F[h] += f * lightOf(c.b) * c.n[h]; } }
    settle();
    // each grip would stop its own faces' slip within the piece, and a ball gripped at three places is then turned past its stop, and back the next piece, without
    // end: on a slope a grip whose slip has turned round since the piece before is halved, and doubled again, up to whole, when it has not
    const eased = new Map(), ease = (c, s) => { if (!sl || !mem) return 1; const k = name(c), had = eased.get(k); if (had) return had.k; const was = mem.eased && mem.eased.get(k), t = was ? s.reduce((x, v, i) => x + v * was.s[i], 0) : 1;
        const now = { s, k: !was ? 1 : t < 0 ? was.k / 2 : Math.min(1, 2 * was.k) }; eased.set(k, now); return now.k; };
    let end = Infinity;   // how many pieces the first of the slides would last at its grip: a grip under 1 is sized to end it in this one
    for (let r = 0; r < 3 && (C.some(c => c.f > 0) || W.some(c => c.f > 0)); r++) {   // the faces' grip, by the pushes just found; then the pushes again
        end = Infinity; for (const o of on.values()) { o.g = [0, 0]; o.q = [0, 0, 0]; }
        for (const c of C) { if (!(c.f > 0)) continue; const { a, b, n } = c, [s, sv, ss] = slideOf(a, b, n); if (!(ss > EPS)) continue;
            const P1 = a.fixed ? c.f * pushed(a, b) * T1 : a.m * c.f * lightOf(a) * T1, k1 = ease(c, [s, sv]), J = k1 * gripShare(a, b, s, sv, ss, P1) / T1; end = k1 < 1 ? 0 : Math.min(end, gripStop(a, b, s, sv, ss) / ((muB ?? gripOf(ss)) * P1));
            const Jt = J * s / ss, Jv = J * sv / ss, oa = on.get(c.i), ob = on.get(c.j);
            oa.g[0] -= Jt * n[1] / massOf(a); oa.g[1] += Jt * n[0] / massOf(a); ob.g[0] += Jt * n[1] / massOf(b); ob.g[1] -= Jt * n[0] / massOf(b);
            for (const o of [oa, ob]) { const k = 2.5 / massOf(o.b); o.q[1] -= k * Jt; o.q[0] += k * Jv * n[1]; o.q[2] -= k * Jv * n[0]; } }
        for (const c of W) { if (!(c.f > 0)) continue; const w = noseGrip(c.a, c.n, c.f * T1), o = on.get(c.i); if (!w) continue; const k1 = ease(c, [...w.v, ...w.q]), k = k1 / T1; end = k1 < 1 ? 0 : Math.min(end, w.end); for (const h of [0, 1]) o.g[h] += w.v[h] * k; for (const h of [0, 1, 2]) o.q[h] += w.q[h] * k; }
        settle(); }
    if (sl && mem) { mem.clear(); mem.eased = eased; for (const c of [...C, ...W]) if (c.f > 0) mem.set(name(c), c.f); }
    const H = C.filter(c => c.f > 0), HW = W.filter(c => c.f > 0), by = new Map();
    for (const c of [...H, ...HW]) for (const i of c.b ? [c.i, c.j] : [c.i]) by.set(i, on.get(i));
    if (sloped()) for (const i of on.keys()) if (!by.has(i)) M[i] = motionOf(B[i]);   // touching but not pressed: the slope has it to itself
    if (!H.length && !HW.length) return null;
    for (const [i, o] of by) { const a = o.m = goes(o); M[i] = { ph: o.ph === 'still' && len(a) > 0 ? 'roll' : o.ph, ax: a[0], az: a[1], T: Infinity }; }
    return { end, H: [...H, ...HW], by, pair: new Set(H.map(c => c.i * B.length + c.j)), wall: new Set(HW.map(c => c.i * 10000 + c.id)) };
}
function advanceHeld(b, o, m, dt) {   // o: what holdOf found for it; m its motion then
    if (dt === 0) return; const u0 = slipOf(b), v0 = [b.vx, b.vz];
    b.x += b.vx * dt + 0.5 * m.ax * dt * dt; b.z += b.vz * dt + 0.5 * m.az * dt * dt; b.vx += m.ax * dt; b.vz += m.az * dt;
    const d = MU_SP * dt / b.r; b.wy = (Math.abs(b.wy) <= d ? 0 : b.wy - Math.sign(b.wy) * d) + o.q[1] * dt / b.r;
    if (m.ph === 'slide') { b.wx += (o.q[0] - 2.5 * o.d[1]) * dt / b.r; b.wz += (o.q[2] + 2.5 * o.d[0]) * dt / b.r; const u = slipOf(b);
        if (u[0] * u0[0] + u[1] * u0[1] > 0) return; b.vx -= u[0] / 3.5; b.vz -= u[1] / 3.5; m.ph = 'roll'; }   // the slip ended in the piece
    else if ((v0[0] || v0[1]) && b.vx * v0[0] + b.vz * v0[1] <= 0) b.vx = b.vz = 0;                               // it came to a stop in the piece
    b.wx = b.vz / b.r; b.wz = -b.vx / b.r;
}
function partSunk(H) {   // pairs put back to just touching, each ball by the other's share of the mass
    const om = sloped() ? PAST : 1, nh = H.length, at = new Map(), X = room(0, 4 * nh), K = room(1, 6 * nh), I = roomI(2 * nh), put = b => { let k = at.get(b); if (k === undefined) { at.set(b, k = 2 * at.size); X[k] = b.x; X[k + 1] = b.z; } return k; };   // places, on plain numbers (FHP)
    H.forEach(({ a, b, n, rho, p, c }, m) => { const o = 6 * m; I[2 * m] = put(a); if (b) { I[2 * m + 1] = put(b); K[o] = 0; K[o + 1] = a.r + b.r; K[o + 2] = lightOf(a) / (lightOf(a) + lightOf(b)); return; }
        K[o] = p ? 1 : 2; K[o + 1] = rho; K[o + 2] = (p || c)[0]; K[o + 3] = (p || c)[1]; K[o + 4] = n[0]; K[o + 5] = n[1]; });
    for (let q = 0; q < 500; q++) { let most = 0;
        for (let m = 0; m < nh; m++) { const s = 6 * m, a = I[2 * m], kd = K[s], rho = K[s + 1];
            if (kd > 0) { let m0 = K[s + 4], m1 = K[s + 5], l; const ex = K[s + 2] - X[a], ez = K[s + 3] - X[a + 1]; if (kd === 1) l = ex * m0 + ez * m1; else { l = Math.hypot(ex, ez); m0 = ex / l; m1 = ez / l; }
                const o = om * (rho - l); if (kd === 1 || l < rho || Math.abs(o) < 1e-3 * rho) { X[a] -= o * m0; X[a + 1] -= o * m1; most = Math.max(most, Math.abs(o) / rho); } continue; }
            const b = I[2 * m + 1], x = X[b] - X[a], z = X[b + 1] - X[a + 1], l = Math.hypot(x, z), o = om * (rho - l) / l, fa = K[s + 2]; most = Math.max(most, Math.abs(o));
            X[a] -= o * fa * x; X[a + 1] -= o * fa * z; X[b] += o * (1 - fa) * x; X[b + 1] += o * (1 - fa) * z; } if (most < 1e-14) break; }
    for (const [b, k] of at) { b.x = X[k]; b.z = X[k + 1]; }
}
function mendHeld(B, H, M) {   // a piece's end: the held put back to touching, and to neither closing nor parting
    partSunk(H);
    // on plain numbers (FHP): each ball's going in V; of a contact its line, its length squared, the first's share and the length (a cushion's: its line, and a length of 0)
    const om = sloped() ? PAST : 1, nh = H.length, at = new Map(), V = room(0, 4 * nh), K = room(1, 5 * nh), I = roomI(2 * nh), put = (i, b) => { let k = at.get(i); if (k === undefined) { at.set(i, k = 2 * at.size); V[k] = b.vx; V[k + 1] = b.vz; } return k; };
    H.forEach(({ i, j, a, b, n, p, c }, m) => { const o = 5 * m; I[2 * m] = put(i, a); if (!b) { let u = n; if (!p) { const ex = c[0] - a.x, ez = c[1] - a.z, l = Math.hypot(ex, ez); u = [ex / l, ez / l]; } K[o] = u[0]; K[o + 1] = u[1]; K[o + 4] = 0; return; }
        const x = b.x - a.x, z = b.z - a.z, l2 = x * x + z * z; I[2 * m + 1] = put(j, b); K[o] = x; K[o + 1] = z; K[o + 2] = l2; K[o + 3] = lightOf(a) / (lightOf(a) + lightOf(b)); K[o + 4] = Math.sqrt(l2); });
    for (let q = 0; q < 500; q++) { let most = 0;
        for (let m = 0; m < nh; m++) { const o = 5 * m, a = I[2 * m], x = K[o], z = K[o + 1], l = K[o + 4];
            if (l === 0) { const v = om * (V[a] * x + V[a + 1] * z); if (v > most) most = v; else if (-v > most) most = -v; V[a] -= v * x; V[a + 1] -= v * z; continue; }
            const b = I[2 * m + 1], c = om * (x * (V[b] - V[a]) + z * (V[b + 1] - V[a + 1])) / K[o + 2], fa = K[o + 3], w = Math.abs(c) * l; if (w > most) most = w;
            const ca = c * fa, cb = c * (1 - fa); V[a] += ca * x; V[a + 1] += ca * z; V[b] -= cb * x; V[b + 1] -= cb * z; }
        if (most < 1e-2 * EPS) break; }
    for (const { i, j, a, b } of H) for (const [k, p] of b ? [[i, a], [j, b]] : [[i, a]]) { const u = at.get(k); p.vx = V[u]; p.vz = V[u + 1]; if (M[k].ph !== 'slide') { p.wx = p.vz / p.r; p.wz = -p.vx / p.r; } }
}
function simulateEvents(B0, ang, power, w, vy) {
    const B = B0.map(b => ({ y: 0, vy: 0, wx: 0, wy: 0, wz: 0, ...b })), n = B.length, cue = B.find(b => b.cue && !b.sunk);
    if (!cue) return null;
    { const u = dirOf(ang); cue.vx = power * u[0]; cue.vz = power * u[1]; }
    [cue.wx, cue.wy, cue.wz] = w || [0, 0, 0]; cue.vy = vy || 0;
    const TU = Math.sqrt(R / G), TOL = 1e-12 * TU, tEnd = 60 * 45 * FRAME;
    const frames = [], heights = [], contacts = [], sunk = [], cushions = []; let first = null, rails = 0, t = 0, nextF = 0, events = 0;
    const snapAt = (M, tau) => { const f = new Float32Array(2 * n), y = new Float32Array(n);
        B.forEach((b, k) => { const m = M[k], mv = m.ph === 'slide' || m.ph === 'roll' || m.ph === 'air';
            f[2 * k] = b.sunk ? NaN : b.x + (mv ? b.vx * tau + 0.5 * m.ax * tau * tau : 0); f[2 * k + 1] = b.sunk ? NaN : b.z + (mv ? b.vz * tau + 0.5 * m.az * tau * tau : 0); y[k] = m.ph === 'air' ? Math.max(0, heightAt(b, tau)) : b.y; });
        frames.push(f); heights.push(y); };
    const log = (A, Bb, ia, ib, ra) => {   // as simulate's
        const ax = A.x - A.vx * ra.tau, az = A.z - A.vz * ra.tau;
        contacts.push({ t: t - ra.tau, x: ax + ra.n[0] * A.r, z: az + ra.n[1] * A.r, hv: ia.v + ib.v, hvC: ra.hvC, a: A.n, b: Bb.n, w: Math.hypot(A.vx - Bb.vx, A.vz - Bb.vz), share: shareOf(A, Bb, ra.n), A, Bb });
        if (!first && (A.cue || Bb.cue)) {
            const c = A.cue ? A : Bb, o = A.cue ? Bb : A, n_ = ra.n, sp = Math.hypot(c.vx, c.vz) || 1;
            const sinPhi = Math.min(1, Math.abs((c.vx * n_[1] - c.vz * n_[0]) / sp));
            first = { n: o.n, rails, overlap: 1 - sinPhi, get cut() { return Math.asin(sinPhi) / D; },   // the cut in degrees, the writer's: read only when asked (PSV)
                      slope: sinPhi / Math.sqrt(1 - sinPhi * sinPhi), ghost: [c.x - c.vx * ra.tau, c.z - c.vz * ra.tau] };   // the cut as a slope, across over along
        }
    };
    const fixLog = c0 => { for (let k = c0; k < contacts.length; k++) { const c = contacts[k]; if (!c.A) continue; c.va = [c.A.vx, c.A.vz]; c.vb = [c.Bb.vx, c.Bb.vz]; delete c.A; delete c.Bb; } };
    const onSink = (b, k) => sunk.push({ n: b.n, pocket: k, t });
    const onRail = b => { cushions.push({ n: b.n, t, w: Math.hypot(b.vx, b.vz) }); if (b.cue && !first) rails++; };
    const pushes = new Map(), stays = new Set();   // the balls staying against a cushion, as holdOf's wall names them: one that has not come a hundredth of its size away has met it once
    // when a pair already touching is next met: now if it closes faster than least, or when it comes back so, or when it has sunk by RATIO.sink more (of a way whose square, or itself, is unit)
    const least = -slowest(), later = (c, lim, unit, tm) => { if (c[1] < lim) return 0; const down = c => rootsIn(c, 0, tm, TU).find(r => pev(pder(c), r) < 0), from = d => [d, ...c.slice(1)], back = down(from(0));   // told from where it is: one sunk by a rounding never comes back to touching
        return back !== undefined && pev(pder(c), back) < lim ? back : down(from(RATIO.sink * unit)); };
    const over = new Map();   // the balls over a cup: which, and when each will have fallen far enough (A CUP)
    // how long a held heap's piece is on a slope (FHP run 2): the short one while a grip is ending its slide, which is sized to that piece, or a ball slips on the cloth, and never past half of what a slide has left; no end of its own while the heap stands; else as long as its pulls change
    // little, twice the last at most. last: the piece before, how long it was and each held ball's pull in it, if nothing was met
    let last = null; const short = RATIO.piece * TU, longer = K => {
        const O = [...K.by.values()]; if (O.every(({ b, m }) => !b.vx && !b.vz && !b.wx && !b.wz && !m[0] && !m[1])) return Infinity;
        if (!last || O.length !== last.a.size || K.end <= 2 || O.some(o => o.ph === 'slide')) return short;
        let da = 0; for (const [i, o] of K.by) { const p = last.a.get(i); if (!p) return short; da = Math.max(da, Math.hypot(o.m[0] - p[0], o.m[1] - p[1])); }
        let h = Math.min(2 * last.dt, RATIO.long * TU, short * K.end / 2, da > 0 ? Math.cbrt(6 * RATIO.bend * R * last.dt / da) : Infinity);   // the pull changes at da/dt; over h it puts a ball out by that times h³/6
        for (const { b, m } of O) { const v = b.vx * m[0] + b.vz * m[1]; if (v < 0) h = Math.min(h, (b.vx * b.vx + b.vz * b.vz) / -v); }   // it stops then
        return Math.max(h, short); };
    let since = null;
    while (t < tEnd && events < EV_MAX) {
        if (sloped()) for (const b of B) if (!b.sunk && !airborne(b) && Math.hypot(b.vx, b.vz) <= EPS && Math.hypot(...slipOf(b)) <= EPS) b.vx = b.vz = b.wx = b.wz = 0;   // a going that is none: a heap held to 10⁻¹⁴ is at rest
        const M = B.map(sloped() ? slopePhase : motionOf); let Tm = Infinity; if (!sloped()) for (const m of M) if (m.ph !== 'none') Tm = Math.min(Tm, m.T);
        const K = holdOf(B, M, pushes);
        if (sloped()) for (let i = 0; i < n; i++) { if (M[i].bare) M[i] = motionOf(B[i]); if (M[i].ph !== 'none') Tm = Math.min(Tm, M[i].T); }   // (after the hold, which may have ended a slip)
        if (K) { if (!over.size && M.every(m => m.ph === 'still' || m.ph === 'none')) break; Tm = sloped() ? longer(K) : short; for (const m of M) if (m.ph !== 'none') Tm = Math.min(Tm, m.T); }
        for (const o of over.values()) Tm = Math.min(Tm, Math.max(0, o.t - t));
        // a grip as slow as a heap's last creep is sized to end the slip in a piece, so it drags where it should hold, and a ball leaning on another went on at a
        // thousandth of R a second without end: on a slope a heap no ball of which has gone `rest` of R in `wait` of √(R/G), about a second, is at rest
        if (K && sloped()) { if (!since || B.some((b, i) => !b.sunk && Math.hypot(b.x - since.p[i][0], b.z - since.p[i][1]) > RATIO.rest * R)) since = { t, p: B.map(b => [b.x, b.z]) };
            else if (t - since.t > RATIO.wait * TU) { for (const b of B) if (!b.sunk) b.vx = b.vz = b.wx = b.wy = b.wz = 0; break; } }
        if (!isFinite(Tm)) { if (M.every(m => m.ph === 'still' || m.ph === 'none')) break; Tm = 10 * TU; }   // straight down a slope too steep for the drag there is no stop to come: on till it meets something (FHP run 2; the shot ended there)
        let tBest = Tm, found = [];
        const consider = (tt, e) => { if (tt < tBest - TOL) { tBest = tt; found = [e]; } else if (tt <= tBest + TOL) found.push(e); };
        for (const [i, o] of over) consider(Math.max(0, o.t - t), { k: 'drop', i, h: o.h });
        for (let i = 0; i < n; i++) {
            const b = B[i], m = M[i]; if (b.sunk) continue;
            const air = m.ph === 'air', mv = air || m.ph === 'slide' || m.ph === 'roll', Ab = [m.ax / 2, m.az / 2];
            const low = tt => !air || heightAt(b, tt) <= CUSH_H, deep = tt => !air || heightAt(b, tt) <= 0.3 * b.r;   // its foot under the cushion's nose; low enough to drop
            for (let j = i + 1; j < n; j++) {
                const c = B[j], mc = M[j]; if (c.sunk) continue;
                if (K && K.pair.has(i * n + j)) continue;
                if (!mv && !(mc.ph === 'slide' || mc.ph === 'roll' || mc.ph === 'air')) continue;
                // too far to meet by then, told first with nothing built: the sums of the sides are no less than the lengths asked below (FHP)
                const px = c.x - b.x, pz = c.z - b.z, tl = Math.min(tBest + TOL, Tm), far = b.r + c.r + (Math.abs(c.vx - b.vx) + Math.abs(c.vz - b.vz)) * tl + (Math.abs(mc.ax - m.ax) + Math.abs(mc.az - m.az)) * tl * tl + 1e-8 * R;
                if (px * px + pz * pz > far * far) continue;
                const P = [c.x - b.x, c.z - b.z], Q = [c.vx - b.vx, c.vz - b.vz], A2 = [(mc.ax - m.ax) / 2, (mc.az - m.az) / 2], rr = b.r + c.r, tm = Math.min(tBest + TOL, Tm);
                if (Math.hypot(P[0], P[1]) - rr > Math.hypot(Q[0], Q[1]) * tm + Math.hypot(A2[0], A2[1]) * tm * tm + 1e-9 * R) continue;
                const poly = quart(P, Q, A2, rr);
                if (air || mc.ph === 'air') { const y0 = c.y - b.y, y1 = c.vy - b.vy, y2 = (air ? G / 2 : 0) - (mc.ph === 'air' ? G / 2 : 0); poly[0] += y0 * y0; poly[1] += 2 * y0 * y1; poly[2] += y1 * y1 + 2 * y0 * y2; poly[3] += 2 * y1 * y2; poly[4] += y2 * y2; }   // the height in the distance
                // TOUCHING (29 Dec 2026, TBT): two balls grazing could close by rounding alone, 1e-19, a push too small to change either, and were
                // asked again at the same moment to the end of the events: a closing under NEAR0 of PRESS is none. One that comes back is
                // asked for then, and one that sinks slower than that, each time it has sunk by RATIO.sink more
                if (poly[0] <= 1e-12 * rr * rr) {
                    const r = later(poly, 2 * least * rr, 2 * rr * rr, tm);
                    if (r !== undefined) consider(r, { k: 'ball', i, j });
                    continue;
                }
                for (const r of rootsIn(poly, 0, tm, TU)) if (pev(pder(poly), r) < 0) { consider(r, { k: 'ball', i, j }); break; }
            }
            if (!mv) {   // set down over a cup and at rest: it falls
                for (let k = 0; k < HOLES.length; k++) if (HOLES[k].drop && !b.fixed && !over.has(i) && Math.hypot(b.x - HOLES[k].c[0], b.z - HOLES[k].c[1]) < HOLES[k].r) consider(0, { k: 'hole', i, h: k });
                continue; }
            const tm = Math.min(tBest + TOL, Tm), reach = Math.hypot(b.vx, b.vz) * tm + Math.hypot(Ab[0], Ab[1]) * tm * tm;
            const X = [b.x, b.z], V = [b.vx, b.vz];
            if (air) {   // down past the nose's height, or a hole's; and wholly past a cushion while over its nose
                for (const lev of [CUSH_H, 0.3 * b.r]) consider(fallTo(b, lev), { k: 'lev', i, lev });
                for (const c of CUSHIONS) { const out = V[0] * c[0] + V[1] * c[1]; if (out > 0) { const tt = Math.max(0, (c[2](b) + b.r) / out); if (heightAt(b, tt) > CUSH_H) consider(tt, { k: 'off', i }); } }
            }
            if (!(Math.abs(b.x) < CUSH_BOX[0] - b.r - reach && Math.abs(b.z) < CUSH_BOX[1] - b.r - reach)) {
                for (const c of CUSHIONS) {   // past any pocket: off the table at any height
                    const g = [c[2](b) + RATIO.gone * R, -(V[0] * c[0] + V[1] * c[1]), -(Ab[0] * c[0] + Ab[1] * c[1])];
                    if (g[0] <= 1e-12 * R) { if (g[1] < 0) consider(0, { k: 'off', i }); } else for (const r of rootsIn(g, 0, tm, TU)) if (pev(pder(g), r) < 0) { consider(r, { k: 'off', i }); break; }
                }
                for (let k = 0; k < RAIL_SEGS.length; k++) {   // a rail or a facing: its line within the segment, then its two ends
                    const sg = RAIL_SEGS[k], o = sg.o, dx = sg.q[0] - sg.p[0], dz = sg.q[1] - sg.p[1], L2 = dx * dx + dz * dz;
                    const g = [(sg.p[0] - X[0]) * o[0] + (sg.p[1] - X[1]) * o[1] - b.r, -(V[0] * o[0] + V[1] * o[1]), -(Ab[0] * o[0] + Ab[1] * o[1])];
                    const along = tt => { const x = X[0] + V[0] * tt + Ab[0] * tt * tt, z = X[1] + V[1] * tt + Ab[1] * tt * tt; return ((x - sg.p[0]) * dx + (z - sg.p[1]) * dz) / L2; };
                    const on0 = g[0] <= 1e-12 * R && g[0] > -b.r && (sg.whole || (along(0) >= 0 && along(0) <= 1));
                    if (K && K.wall.has(i * 10000 + 3 * k)) ;   // held against it
                    else if (on0 && !air) { const r = later(g, least, R, tm); if (r !== undefined && (sg.whole || (along(r) >= 0 && along(r) <= 1))) consider(r, { k: 'seg', i, s: k }); }
                    else if (g[0] <= 1e-12 * R) { if (g[1] < 0 && on0 && low(0)) consider(0, { k: 'seg', i, s: k }); }
                    else for (const r of rootsIn(g, 0, tm, TU)) if (pev(pder(g), r) < 0) { const a = along(r); if ((sg.whole || (a >= 0 && a <= 1)) && low(r)) consider(r, { k: 'seg', i, s: k }); break; }
                    if (sg.whole) continue;
                    for (const e of [sg.p, sg.q]) { if (K && K.wall.has(i * 10000 + 3 * k + (e === sg.p ? 1 : 2))) continue;
                        const P = [X[0] - e[0], X[1] - e[1]];
                        if (Math.hypot(P[0], P[1]) - b.r > reach + 1e-9 * R) continue;
                        const poly = quart(P, V, Ab, b.r);
                        if (!air && poly[0] <= 1e-12 * b.r * b.r) { const r = later(poly, 2 * least * b.r, 2 * b.r * b.r, tm); if (r !== undefined) consider(r, { k: 'pt', i, c: e, rr: 0, id: 3 * k + (e === sg.p ? 1 : 2) }); continue; }
                        if (poly[0] <= 1e-12 * b.r * b.r) { if (poly[1] < 0 && low(0)) consider(0, { k: 'pt', i, c: e, rr: 0, id: 3 * k + (e === sg.p ? 1 : 2) }); continue; }
                        for (const r of rootsIn(poly, 0, tm, TU)) if (pev(pder(poly), r) < 0) { if (low(r)) consider(r, { k: 'pt', i, c: e, rr: 0, id: 3 * k + (e === sg.p ? 1 : 2) }); break; }
                    }
                }
                for (let k = 0; k < NOSES.length; k++) { const ns = NOSES[k]; if (K && K.wall.has(i * 10000 + 1000 + k)) continue;
                    const P = [X[0] - ns.c[0], X[1] - ns.c[1]], rho = b.r + ns.r;
                    if (Math.hypot(P[0], P[1]) - rho > reach + 1e-9 * R) continue;
                    const poly = quart(P, V, Ab, rho);
                    if (!air && poly[0] <= 1e-12 * rho * rho) { const r = later(poly, 2 * least * rho, 2 * rho * rho, tm); if (r !== undefined) consider(r, { k: 'pt', i, c: ns.c, rr: ns.r, id: 1000 + k }); continue; }
                    if (poly[0] <= 1e-12 * rho * rho) { if (poly[1] < 0 && low(0)) consider(0, { k: 'pt', i, c: ns.c, rr: ns.r, id: 1000 + k }); continue; }
                    for (const r of rootsIn(poly, 0, tm, TU)) if (pev(pder(poly), r) < 0) { if (low(r)) consider(r, { k: 'pt', i, c: ns.c, rr: ns.r, id: 1000 + k }); break; }
                }
            }
            // the holes are asked of every moving ball, not only those near the cushions' box (Dec 5, LCK run 4: the corner
            // holes reach into the box, 0.10 of a hole's radius for a full ball and 0.47 for a half-size one, so a ball inside
            // the box could cross a hole's edge unasked; the tick asks the holes before its box test and never had the gap).
            // Each hole costs one distance against the reach, the quartic only for a hole within it.
            for (let k = 0; k < HOLES.length; k++) {
                const hl = HOLES[k], P = [X[0] - hl.c[0], X[1] - hl.c[1]];
                if (Math.hypot(P[0], P[1]) - hl.r > reach + 1e-9 * R) continue;
                const poly = quart(P, V, Ab, hl.r);
                if (hl.drop && !air) {   // a cup: coming over it, or leaving it
                    const o = over.get(i), on = o && o.h === k, edge = Math.abs(poly[0]) <= 1e-12 * hl.r * hl.r, k1 = on ? 'lip' : 'hole';
                    if (edge ? (on ? poly[1] > 0 && poly[0] >= 0 : poly[1] < 0) : (on ? poly[0] > 0 : poly[0] < 0)) { consider(0, { k: k1, i, h: k }); continue; }
                    for (const r of rootsIn(poly, 0, tm, TU)) { const s = pev(pder(poly), r); if (on ? s > 0 : s < 0) { consider(r, { k: k1, i, h: k }); break; } }
                    continue;
                }
                if (poly[0] < 0) { if (deep(0)) consider(0, { k: 'hole', i, h: k }); continue; }
                for (const r of rootsIn(poly, 0, tm, TU)) if (pev(pder(poly), r) < 0) { if (deep(r)) consider(r, { k: 'hole', i, h: k }); break; }
            }
        }
        const dt = Math.min(tBest, tEnd - t);
        while (nextF <= t + dt && frames.length < 2701) { snapAt(M, nextF - t); nextF += FRAME; }
        B.forEach((b, i) => K && K.by.has(i) ? advanceHeld(b, K.by.get(i), M[i], dt) : advanceBall(b, M[i], dt, M[i].ph !== 'none' && M[i].ph !== 'still' && Math.abs(M[i].T - dt) <= TOL, M[i].A && found.some(e => e.i === i || e.j === i)));
        if (K) mendHeld(B, K.H, M);
        t += dt; events++;
        last = K && sloped() && !found.length && dt > 0 ? { dt, a: new Map([...K.by].map(([i, o]) => [i, o.m])) } : null;
        if (!found.length) continue;   // a slip ended or a ball stopped
        for (const e of found) if (e.k === 'lev') {   // come down to the nose's height (or a hole's): over a cushion then, out to touching it and Han's impulse, as the tick does
            const b = B[e.i]; b.y = e.lev; if (e.lev !== CUSH_H) continue;
            for (const c of CUSH_ALL) { const hit = cushionHit(b, c); if (!hit) continue; b.x -= hit.n[0] * hit.gap; b.z -= hit.n[1] * hit.gap;
                if (b.vx * hit.n[0] + b.vz * hit.n[1] > 0) { han(b, hit.n); onRail(b); } }
        }
        for (const e of found) if (e.k === 'off') { const b = B[e.i]; if (b.sunk) continue; b.sunk = true; b.off = true; b.vx = b.vz = b.vy = b.wx = b.wy = b.wz = 0; onSink(b, -1); }
        for (const e of found) if (e.k === 'hole' && HOLES[e.h].drop && !airborne(B[e.i])) over.set(e.i, { h: e.h, t: t + fallOf(B[e.i], HOLES[e.h]) });
            else if (e.k === 'lip') { over.delete(e.i); lipOut(B[e.i], HOLES[e.h]); }
        for (const e of found) if (e.k === 'drop' ? over.delete(e.i) : e.k === 'hole' && !over.has(e.i)) { const b = B[e.i]; if (b.sunk) continue; b.sunk = true; b.vx = b.vz = b.wx = b.wy = b.wz = 0; onSink(b, HOLES[e.h].name); }
        const c0 = contacts.length;
        { const P = found.filter(e => e.k === 'ball').map(e => [e.i, e.j]); if (P.length) meetAll(B, P, log); }
        fixLog(c0);
        let crawl = false;
        for (const e of found) {
            if (e.k !== 'seg' && e.k !== 'pt') continue;
            const b = B[e.i]; if (b.sunk) continue;
            let nn;
            if (e.k === 'seg') nn = RAIL_SEGS[e.s].o; else { const ex = e.c[0] - b.x, ez = e.c[1] - b.z, d = Math.hypot(ex, ez); nn = [ex / d, ez / d]; }
            const cl = b.vx * nn[0] + b.vz * nn[1]; if (!(cl > 0)) continue;
            if (cl < PRESS && !airborne(b)) { const at = e.i * 10000 + (e.k === 'seg' ? 3 * e.s : e.id); crawl = true; if (!stays.has(at)) onRail(b); stays.add(at); continue; }   // at a crawl: it stays, a cushion met once
            han(b, nn); onRail(b);
        }
        if (crawl) meetAll(B, [], log, true);
        if (stays.size) { const W = new Set(wallsOf(B, 0.01).map(c => c.i * 10000 + c.id)); for (const at of stays) if (!W.has(at)) stays.delete(at); }
    }
    const Mf = B.map(motionOf);
    while (frames.length < 2 || (nextF <= t + TOL && frames.length < 2701)) { snapAt(Mf.map(() => ({ ph: 'still' })), 0); nextF += FRAME; }
    return { frames, heights, contacts, sunk, cushions, first, final: B, events, spent: events >= EV_MAX };
}
/* ══ A CROWD ON EVENTS (12 Dec 2026, FLY; Tom: "let's continue to improve the shv game engine", after EVD put EOS's dense fluid on
   exact events with a scheduler of the run's own). `simulateEvents` holds at most CROWD_N balls and asks every pair at every event,
   and it ends when nothing is slowing (no cloth: a gas), so a crowd on a frictionless table was the tick's alone, its contacts found
   late. `flyEvents(B, tEnd, opts)` plays such a crowd at its moments. With the cloth taking no part (MU, MU_S, MU_SP zero, no slope)
   every ball flies straight between events, so each next event is a root of a quadratic (two balls' h + v = 1; a centre reaching a
   rail) or of a line (a cell's edge). Each ball keeps its own time and a count of its events; a heap holds the predictions, each
   with the counts it was made at, and one whose counts have moved is passed over; the table is cut into cells at least the widest
   pair across, so a ball asks only its own cell and the eight round it. At a contact the engine's own meet(A, B, log, true), at a
   rail its own han(b, n): the contact law (restitution, the balls' grip, spin passed on) and Han's cushion are the shots'. On a
   table with no pockets (setTable({ pockets: 'none' })), its four whole rails; no ball in the air, on a rail or fixed; sunk balls
   left out. No trigonometry and no tolerance: the times are the roots. opts: `log` (meet's, the time added last), `wall(b, axis, t)`
   after a rail (axis 0 the x rails, 1 the z rails), `from`, `every` and `sample(t, at)` (at(i) ball i's place at t, [x, z]), called
   before any event past t; `cap`, the heap's first room. Returns { t, events, contacts }. Checked against EVD's own scheduler,
   bit for bit (runs/fly/check.mjs). ══ */
class EventHeap {   // (time, kind: 0 a pair, 1 a rail, 2 a cell's edge; i; j the partner, the axis or the edge; the counts when made)
    constructor(cap) { this.n = 0; this.make(cap); }
    make(cap) { const o = this.n ? this : null; this.cap = cap;
        const t = new Float64Array(cap), k = new Int8Array(cap), i = new Int32Array(cap), j = new Int32Array(cap), ci = new Int32Array(cap), cj = new Int32Array(cap);
        if (o) { t.set(o.t.subarray(0, o.n)); k.set(o.k.subarray(0, o.n)); i.set(o.i.subarray(0, o.n)); j.set(o.j.subarray(0, o.n)); ci.set(o.ci.subarray(0, o.n)); cj.set(o.cj.subarray(0, o.n)); }
        Object.assign(this, { t, k, i, j, ci, cj }); }
    sw(a, b) { for (const A of [this.t, this.k, this.i, this.j, this.ci, this.cj]) { const x = A[a]; A[a] = A[b]; A[b] = x; } }
    up(p) { while (p > 0) { const q = (p - 1) >> 1; if (this.t[q] <= this.t[p]) break; this.sw(p, q); p = q; } }
    down(p) { for (;;) { const l = 2 * p + 1, r = l + 1; let m = p; if (l < this.n && this.t[l] < this.t[m]) m = l; if (r < this.n && this.t[r] < this.t[m]) m = r; if (m === p) return; this.sw(p, m); p = m; } }
    push(t, k, i, j, ci, cj) { const p = this.n++; this.t[p] = t; this.k[p] = k; this.i[p] = i; this.j[p] = j; this.ci[p] = ci; this.cj[p] = cj; this.up(p); }
    pop() { const e = [this.t[0], this.k[0], this.i[0], this.j[0], this.ci[0], this.cj[0]]; this.n--; if (this.n > 0) { this.sw(0, this.n); this.down(0); } return e; }
    keep(valid) { let w = 0; for (let r = 0; r < this.n; r++) if (valid(this.k[r], this.i[r], this.j[r], this.ci[r], this.cj[r])) { for (const A of [this.t, this.k, this.i, this.j, this.ci, this.cj]) A[w] = A[r]; w++; }
        this.n = w; for (let p = (w >> 1) - 1; p >= 0; p--) this.down(p);
        if (this.n > this.cap / 2) this.make(2 * this.cap); }   // still half full of live predictions: more room
}
function flyEvents(B, tEnd, opts = {}) {
    if (MU || MU_S || MU_SP || SLOPE[0] || SLOPE[1] || TRAP || HOLES.length || !RAIL_SEGS.every(s => s.whole)) throw new Error('flyEvents: a table with no cloth, no slope and no pockets');
    if (B.some(b => !b.sunk && (b.y > 0 || b.vy || b.rail || b.fixed))) throw new Error('flyEvents: every ball on the table, none in the air, on a rail or fixed');
    const N = B.length, X0 = CUSH_BOX[0], Z0 = CUSH_BOX[1];
    let rmin = Infinity, rmax = 0; for (const b of B) if (!b.sunk) { rmin = Math.min(rmin, b.r); rmax = Math.max(rmax, b.r); }
    const roomX = 2 * X0 - 2 * rmin, roomZ = 2 * Z0 - 2 * rmin, wide = 2 * rmax, WX = roomX / 2, WZ = roomZ / 2;
    const KX = Math.max(1, Math.floor(roomX / wide)), KZ = Math.max(1, Math.floor(roomZ / wide)), csx = roomX / KX, csz = roomZ / KZ;
    const tb = new Float64Array(N), cnt = new Int32Array(N), cx = new Int32Array(N), cz = new Int32Array(N);
    const wx = B.map(b => (2 * X0 - 2 * b.r) / 2), wz = B.map(b => (2 * Z0 - 2 * b.r) / 2);   // where each centre meets a rail
    const cells = Array.from({ length: KX * KZ }, () => new Set());
    const cellX = x => Math.min(KX - 1, Math.max(0, Math.floor((x + WX) / csx))), cellZ = z => Math.min(KZ - 1, Math.max(0, Math.floor((z + WZ) / csz)));
    B.forEach((b, i) => { if (b.sunk) return; cx[i] = cellX(b.x); cz[i] = cellZ(b.z); cells[cx[i] * KZ + cz[i]].add(i); });
    const heap = new EventHeap(opts.cap || Math.max(4096, 256 * N));
    const to = (i, t) => { const b = B[i], d = t - tb[i]; if (d) { b.x += b.vx * d; b.z += b.vz * d; } tb[i] = t; };
    let now = 0, events = 0, contacts = 0;
    const predict = i => {
        const b = B[i], d = now - tb[i], x = b.x + b.vx * d, z = b.z + b.vz * d;
        for (let gx = cx[i] - 1; gx <= cx[i] + 1; gx++) for (let gz = cz[i] - 1; gz <= cz[i] + 1; gz++) {
            if (gx < 0 || gz < 0 || gx >= KX || gz >= KZ) continue;
            for (const j of cells[gx * KZ + gz]) { if (j === i) continue;
                const c = B[j], e = now - tb[j], rx = c.x + c.vx * e - x, rz = c.z + c.vz * e - z, ux = c.vx - b.vx, uz = c.vz - b.vz;
                const bb = rx * ux + rz * uz; if (bb >= 0) continue;   // drawing apart
                const sig = b.r + c.r, uu = ux * ux + uz * uz, d2 = rx * rx + rz * rz - sig * sig, disc = bb * bb - uu * d2; if (disc < 0) continue;
                const dt = d2 <= 0 ? 0 : Math.max(0, (-bb - Math.sqrt(disc)) / uu); heap.push(now + dt, 0, i, j, cnt[i], cnt[j]); } }
        let tw = Infinity, ax = -1;
        if (b.vx > 0) { const q = (wx[i] - x) / b.vx; if (q < tw) { tw = q; ax = 0; } } else if (b.vx < 0) { const q = (-wx[i] - x) / b.vx; if (q < tw) { tw = q; ax = 0; } }
        if (b.vz > 0) { const q = (wz[i] - z) / b.vz; if (q < tw) { tw = q; ax = 1; } } else if (b.vz < 0) { const q = (-wz[i] - z) / b.vz; if (q < tw) { tw = q; ax = 1; } }
        if (ax >= 0) heap.push(now + Math.max(0, tw), 1, i, ax, cnt[i], 0);
        let tc = Infinity, code = -1;   // the next cell: the nearer of its crossings ahead (axis·2 + direction)
        if (b.vx > 0 && cx[i] < KX - 1) { const q = (-WX + (cx[i] + 1) * csx - x) / b.vx; if (q < tc) { tc = q; code = 1; } }
        if (b.vx < 0 && cx[i] > 0) { const q = (-WX + cx[i] * csx - x) / b.vx; if (q < tc) { tc = q; code = 0; } }
        if (b.vz > 0 && cz[i] < KZ - 1) { const q = (-WZ + (cz[i] + 1) * csz - z) / b.vz; if (q < tc) { tc = q; code = 3; } }
        if (b.vz < 0 && cz[i] > 0) { const q = (-WZ + cz[i] * csz - z) / b.vz; if (q < tc) { tc = q; code = 2; } }
        if (code >= 0) heap.push(now + Math.max(0, tc), 2, i, code, cnt[i], 0);
    };
    for (let i = 0; i < N; i++) if (!B[i].sunk) predict(i);
    const at = i => { const b = B[i], d = ts - tb[i]; return [b.x + b.vx * d, b.z + b.vz * d]; };
    const valid = (k, i, j, ci, cj) => cnt[i] === ci && (k !== 0 || cnt[j] === cj);
    const log = opts.log ? (A, Bb, ia, ib, ra) => { contacts++; opts.log(A, Bb, ia, ib, ra, now); } : () => { contacts++; };
    let ts = opts.from || 0;
    while (heap.n) {
        if (heap.n > heap.cap - 64) heap.keep(valid);
        const [t, k, i, j, ci, cj] = heap.pop();
        if (opts.sample) while (ts <= t && ts < tEnd) { opts.sample(ts, at); ts += opts.every; }
        if (t >= tEnd) break;
        if (!valid(k, i, j, ci, cj)) continue;
        now = t; events++;
        if (k === 0) { to(i, t); to(j, t); meet(B[i], B[j], log, true); cnt[i]++; cnt[j]++; predict(i); predict(j); }
        else if (k === 1) { to(i, t); const b = B[i]; han(b, j === 0 ? [Math.sign(b.vx), 0] : [0, Math.sign(b.vz)]); if (opts.wall) opts.wall(b, j, t); cnt[i]++; predict(i); }
        else { cells[cx[i] * KZ + cz[i]].delete(i); if (j === 0) cx[i]--; else if (j === 1) cx[i]++; else if (j === 2) cz[i]--; else cz[i]++;
               cells[cx[i] * KZ + cz[i]].add(i); cnt[i]++; predict(i); }
    }
    if (opts.sample) while (ts < tEnd) { opts.sample(ts, at); ts += opts.every; }
    for (let q = 0; q < N; q++) if (!B[q].sunk) to(q, tEnd);
    return { t: tEnd, events, contacts };
}
// ══ the aim alone: how far the white goes straight before it meets a ball (h + v = 1, the ghost ball) or a cushion ══
function firstStop(balls, c, a) {   // (the balls passed in: games keeps a table a board)
    const u = dirOf(a); let t = Infinity, ball = null;
    for (const b of balls) {
        if (b === c || b.sunk) continue;
        const wx = b.x - c.x, wz = b.z - c.z, along = wx * u[0] + wz * u[1], perp2 = wx * wx + wz * wz - along * along, rr = c.r + b.r;
        if (along > 0 && perp2 < rr * rr) { const tt = along - Math.sqrt(rr * rr - perp2); if (tt < t) { t = Math.max(0, tt); ball = b; } }
    }
    for (const [k, lim] of [[0, LX / 2 - c.r], [1, LZ / 2 - c.r]]) if (u[k]) { const tt = ((u[k] > 0 ? lim : -lim) - (k ? c.z : c.x)) / u[k]; if (tt >= 0 && tt < t) { t = tt; ball = null; } }
    return { t, ball };
}

// ══ the whole shot, ahead of time: every frame, every contact, every pot, to rest ══
function simulate(B0, ang, power, w, vy) {   // w: the white's spin from the strike (none: pushed without spin); vy: its leap
    if (EVENTS && eventsFit(B0)) { const s = simulateEvents(B0, ang, power, w, vy); if (!s || !s.spent) return s; }
    const B = B0.map(b => ({ y: 0, vy: 0, wx: 0, wy: 0, wz: 0, ...b })), n = B.length, cue = B.find(b => b.cue && !b.sunk);
    if (!cue) return null;
    { const u = dirOf(ang); cue.vx = power * u[0]; cue.vz = power * u[1]; }
    [cue.wx, cue.wy, cue.wz] = w || [0, 0, 0]; cue.vy = vy || 0;
    const snap = () => { const f = new Float32Array(2 * n); B.forEach((b, k) => { f[2 * k] = b.sunk ? NaN : b.x; f[2 * k + 1] = b.sunk ? NaN : b.z; }); return f; };
    const snapY = () => { const f = new Float32Array(n); B.forEach((b, k) => { f[k] = b.y; }); return f; };
    const frames = [snap()], heights = [snapY()], contacts = [], sunk = []; let first = null, rails = 0, t = 0;
    const log = (A, Bb, ia, ib, ra) => {   // ra: A's response, with the line of centres (n) at the exact contact, τ before now
        const ax = A.x - A.vx * ra.tau, az = A.z - A.vz * ra.tau;
        contacts.push({ t: t - ra.tau, x: ax + ra.n[0] * A.r, z: az + ra.n[1] * A.r, hv: ia.v + ib.v, hvC: ra.hvC, a: A.n, b: Bb.n, w: Math.hypot(A.vx - Bb.vx, A.vz - Bb.vz), share: shareOf(A, Bb, ra.n), A, Bb });
        if (!first && (A.cue || Bb.cue)) {   // the first ball the cue ball meets, read from the cue ball
            const c = A.cue ? A : Bb, o = A.cue ? Bb : A, n_ = ra.n, sp = Math.hypot(c.vx, c.vz) || 1;
            const sinPhi = Math.min(1, Math.abs((c.vx * n_[1] - c.vz * n_[0]) / sp));
            first = { n: o.n, rails, overlap: 1 - sinPhi, get cut() { return Math.asin(sinPhi) / D; },   // the cut in degrees, the writer's: read only when asked (PSV)
                      slope: sinPhi / Math.sqrt(1 - sinPhi * sinPhi), ghost: [c.x - c.vx * ra.tau, c.z - c.vz * ra.tau] };   // the cut as a slope, across over along
        }
    };
    const onSink = (b, k) => sunk.push({ n: b.n, pocket: k, t }), cushions = [];
    const onRail = b => { cushions.push({ n: b.n, t, w: Math.hypot(b.vx, b.vz) }); if (b.cue && !first) rails++; };   // w: how hard, for the sound
    const moving = () => B.some(b => { if (b.sunk) return false; if (b.vx !== 0 || b.vz !== 0 || b.y > 0 || b.vy !== 0) return true; const u = slipOf(b); return Math.abs(u[0]) + Math.abs(u[1]) > EPS || pulled(b); });
    for (let f = 0; f < 60 * 45 && moving(); f++) {
        for (let s = 0; s < SUB; s++) {
            t += FRAME / SUB; own(B, FRAME / SUB, onSink, onRail); const c0 = contacts.length; pairs(B, log);
            for (let k = c0; k < contacts.length; k++) { const c = contacts[k];   // each ball's motion just after the contact (POL run 8)
                c.va = [c.A.vx, c.A.vz]; c.vb = [c.Bb.vx, c.Bb.vz]; delete c.A; delete c.Bb; }
        }
        frames.push(snap()); heights.push(snapY());
    }
    return { frames, heights, contacts, sunk, cushions, first, final: B };
}

// ══ how far ahead a player sees (POL runs 8–9): each contact costs about as many levels of aim as the run before it
//    spanned, so on an open table a 0.1° aim error passes half a pocket by the third contact. A ball's motion is in
//    sight while it is at most `k` contacts from the cue: each contact puts both balls one deeper than the deeper of
//    the two. Returns, per ball, the time its motion passes out of sight (Infinity if never).
//    With k = 0 only the white is in sight, up to the first ball it meets: the ghost ball, what a player at a real table sees.
function sightOf(s, k) {
    const depth = { 0: 0 }, cut = {};
    for (const c of s.contacts) {
        const nd = Math.max(depth[c.a] ?? 0, depth[c.b] ?? 0) + 1;
        for (const x of [c.a, c.b]) { depth[x] = nd; if (nd > k && cut[x] == null) cut[x] = c.t; }
    }
    return { cut: n => cut[n] ?? Infinity, inSight: c => Math.max(depth[c.a] ?? 0, depth[c.b] ?? 0) <= k };
}

// ══ layouts ══
function rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const free = (B, x, z, skip) => B.every(b => b === skip || b.sunk || Math.hypot(b.x - x, b.z - z) >= b.r + R + 0.01)
    && Math.abs(x) <= LX / 2 - R && Math.abs(z) <= LZ / 2 - R && HOLES.every(p => Math.hypot(p.c[0] - x, p.c[1] - z) > p.r + R * 0.2);
const LAYOUTS = {
    rack() {   // the white on the head spot, fifteen in five rows
        const B = [ballOf(0, ...HEAD)], order = [1, 9, 2, 10, 8, 3, 11, 4, 12, 5, 13, 6, 14, 7, 15], sp = 2 * R + 0.02; let k = 0;
        for (let row = 0; row < 5; row++) for (let j = 0; j <= row; j++) B.push(ballOf(order[k++], LX / 4 + row * sp * 0.866, (j - row / 2) * sp));
        return { B, ang: 0, power: 14 };
    },
    scatter(seed = 7) {
        const rnd = rng(seed), B = [ballOf(0, ...HEAD)];
        for (let n = 1; n <= 15; n++) for (let tries = 0; tries < 500; tries++) {
            const x = -LX / 2 + 1 + rnd() * (LX - 2), z = -LZ / 2 + 1 + rnd() * (LZ - 2);
            if (free(B, x, z)) { B.push(ballOf(n, x, z)); break; }
        }
        return { B, ang: 0, power: 10 };
    },
    line() {   // four in a row pointing at the corner pocket, straight in from the white; a few others about
        const u = [LX / 2, LZ / 2], l = Math.hypot(...u), nn = [u[0] / l, u[1] / l], sp = 2 * R + 0.04;
        const B = [ballOf(0, -5, -2.5)];
        for (let k = 0; k < 4; k++) B.push(ballOf(k + 1, k * sp * nn[0], k * sp * nn[1]));
        B.push(ballOf(5, 4, -3), ballOf(6, -2, -3.2), ballOf(8, 6, 1.2), ballOf(9, -6, 3), ballOf(11, 3, 3.6));
        return { B, ang: Math.atan2(2.5, 5), power: 12 };
    },
    jump() {   // the 2 by the corner pocket, the 1 straight in the way: raise the cue and jump it
        const T = [6, 2.6], P = [LX / 2, LZ / 2], l = Math.hypot(P[0] - T[0], P[1] - T[1]), nn = [(P[0] - T[0]) / l, (P[1] - T[1]) / l];
        const Gh = [T[0] - 2 * R * nn[0], T[1] - 2 * R * nn[1]], W = [-5, -2], a = Math.atan2(Gh[1] - W[1], Gh[0] - W[0]);
        const B = [ballOf(0, ...W), ballOf(1, W[0] + 3.2 * Math.cos(a), W[1] + 3.2 * Math.sin(a)), ballOf(2, ...T), ballOf(9, -2, 3.5), ballOf(5, 3, -3)];
        return { B, ang: a, power: 60, elev: 50 };
    },
    masse() {   // the 1 between the white and the 2: raise the cue high, strike to one side, and curve round it
        const B = [ballOf(0, -6, 0), ballOf(1, -2.5, 0), ballOf(2, 3, 1.5), ballOf(8, 6, -3)];
        return { B, ang: -0.18, power: 22, elev: 72, tip: { x: 0.35, y: 0 } };
    },
};

// ══ challenges (11 Oct, Tom: "yes", to a challenges mode): a puzzle each, needing one mechanic. Each fixes how far ahead
//    the preview sees, the situated horizon as the difficulty: the first are played in sight, the later past it, where
//    the preview stops at the contacts you could follow and the rest must be judged. A try is a shot; a missed try puts
//    the balls back where they were (the cue as you left it). Par is the tries a player reading the table should need,
//    set from how wide each one's window of aim is (the reference shot `sol`, found on this engine, and the aim around it
//    that also solves it). The balls cannot be moved, and the white must stay on the table unless a challenge says. ══
const potOf = (s, n) => s.sunk.find(p => p.n === n && p.pocket >= 0);
const whiteOut = s => { const p = s.sunk.find(p => p.n === 0); return p ? (p.pocket < 0 ? 'the white left the table' : 'the white went in') : null; };
const met = (s, a, b) => s.contacts.filter(c => (c.a === a && c.b === b) || (c.a === b && c.b === a));
const touched = (s, n) => s.contacts.some(c => c.a === n || c.b === n);
const restOf = (s, n) => s.final.find(b => b.n === n);
// a straight or cut shot set up: the object ball at T, its pocket P; the white L back from the ghost ball, coming in
// `cut` degrees off the pocket's line (signed: positive turns the white's line clockwise on the landscape table)
function cutSetup(T, P, cut, L) {
    const l = Math.hypot(P[0] - T[0], P[1] - T[1]), nn = [(P[0] - T[0]) / l, (P[1] - T[1]) / l];
    const Gh = [T[0] - 2 * R * nn[0], T[1] - 2 * R * nn[1]], c = Math.cos(cut * D), s = Math.sin(cut * D), u = [nn[0] * c - nn[1] * s, nn[0] * s + nn[1] * c];
    return { W: [Gh[0] - L * u[0], Gh[1] - L * u[1]], T, Gh, nn };
}
const HALF = cutSetup([5, -2.5], [LX / 2, -LZ / 2], -30, 7), THIN = cutSetup([6.6, 4.1], [LX / 2, LZ / 2], 55, 5);
const STUN = cutSetup([5, 2.2], [LX / 2, LZ / 2], 0, 5), DRAW = cutSetup([4, -2.4], [LX / 2, -LZ / 2], 0, 3), FOLLOW = cutSetup([-3.5, 1.2], [0, LZ / 2 + 0.2], 0, 4.5);
const along = (S, k) => [S.Gh[0] + k * S.nn[0], S.Gh[1] + k * S.nn[1]];
// the throw (CUE run 2's grip): the 2 five from the corner on its diagonal, the 1 frozen behind it on a line 13° off the
// pocket's (8° until 4 Dec: the jaws' facings, PEX 5, took a 2 that far off in without the grip); the white four back
// from the 1, 35° off that line. Played straight the 2 misses; the grip turns it in, and only a slow meeting grips
// enough (with the grip off the reference shot misses). The reference shot is −60.05° at power 16 since EVT run 3 (4 Dec):
// a window 0.33° wide on both integrators; the old one, −68° at 12, sat on a comb of the tick's rounding at the jaw and
// solved under the tick alone
const THROW = (() => { const P = [LX / 2, -LZ / 2], u = [Math.SQRT1_2, -Math.SQRT1_2], turn = (v, a) => [v[0] * Math.cos(a) - v[1] * Math.sin(a), v[0] * Math.sin(a) + v[1] * Math.cos(a)];
    const n = turn(u, 13 * D), T2 = [P[0] - 5 * u[0], P[1] - 5 * u[1]], T1 = [T2[0] - (2 * R + 0.002) * n[0], T2[1] - (2 * R + 0.002) * n[1]], w = turn(n, -35 * D);
    return { W: [T1[0] - 4 * w[0], T1[1] - 4 * w[1]], T1, T2 }; })();
// two rails: the 1 four from the top corner on its diagonal, the white coming in 30° off the pocket's line
const TWO = cutSetup([LX / 2 - 4 * Math.SQRT1_2, LZ / 2 - 4 * Math.SQRT1_2], [LX / 2, LZ / 2], -30, 4);
const railsAfter = s => { const c1 = s.contacts.find(c => c.a === 0 || c.b === 0); return c1 ? s.cushions.filter(c => c.n === 0 && c.t > c1.t).length : 0; };
const potted1 = s => whiteOut(s) || (!potOf(s, 1) && 'the 1 stayed up');
// the nexus (30 Dec 2026; Tom: "yes, add the share and the nexus shot"): the white one ball's width back from the ghost ball, the 1 where a shot
// straight along the table meets it with as much along the line of centres as across it (1 along, 1 across: no angle). Both halves are asked:
// the contact's share across between 2/5 and 3/5, and the stops alike to a fifth. The stops alone would do for a white that rolls, off the
// nexus, near a share of 0.3 across, since its roll carries it on; the share alone asks nothing of the cue. By the reference shot's tip and
// pace about 2° of aim solve it, and a white struck at the middle never does at any pace that stays off the cushions.
const NEXUS = (() => { const W = [-3, 0], g = [W[0] + 2 * R, 0], k = 2 * R * Math.SQRT1_2; return { W, T: [g[0] + k, g[1] + k] }; })();
function evenShot(s) {
    const w = whiteOut(s); if (w) return w;
    if (!s.first || s.first.n !== 1) return 'the white missed the 1';
    const b = met(s, 0, 1)[0].share[1]; if (b < 0.4) return 'too full a hit: the 1 took more than its half'; if (b > 0.6) return 'too thin a hit: the white kept more than its half';
    if (s.cushions.length || s.sunk.length) return 'an even hit, but a ball met a cushion: play it softer';
    const p = restOf(s, 0), q = restOf(s, 1), g = s.first.ghost, d = Math.hypot(p.x - g[0], p.z - g[1]), e = Math.hypot(q.x - NEXUS.T[0], q.z - NEXUS.T[1]);
    return d > 1.25 * e ? 'an even hit, but the white ran on too far: strike it lower' : e > 1.25 * d ? 'an even hit, but the white stopped short: strike it higher' : null;
}
const CHALLENGES = [   // in sight first (the preview shows the whole shot), then past it
    { id: 'half', name: '½-ball', see: 1, par: 1, text: 'pot the 1. The preview follows it: aim until its path meets the pocket (a ½-ball hit, the white covering half the 1, is a 30° cut).',
      B: () => [ballOf(0, ...HALF.W), ballOf(1, ...HALF.T), ballOf(8, -6, 3)], at: 1, power: 12,
      goal: potted1, sol: { a: -56.75, p: 12 } },
    { id: 'bank', name: 'bank', see: 1, par: 2, text: 'bank the 1: it must meet a cushion before it drops.',
      B: () => [ballOf(0, 3, -4.2), ballOf(1, 5, -1.5), ballOf(5, -6, 2.5)], at: 1, power: 12,
      goal: s => { const w = whiteOut(s); if (w) return w; const p = potOf(s, 1); if (!p) return 'the 1 stayed up';
          return s.cushions.some(c => c.n === 1 && c.t < p.t) ? null : 'the 1 went straight in, off no cushion'; }, sol: { a: 54.9, p: 12 } },
    { id: 'kick', name: 'kick', see: 1, par: 2, text: 'the 1 is hidden behind a wall: send the white off a cushion first, and pot the 1.',
      B: () => [ballOf(0, -6, -2.5), ballOf(1, 7.5, -3.6), ballOf(2, 1, -4.1), ballOf(3, 1, -3.15), ballOf(4, 1, -2.2)], at: 1, power: 12, mark: { avoid: [2, 3, 4] },
      goal: s => whiteOut(s) || (!s.first || s.first.n !== 1 ? `the white met the ${s.first ? s.first.n : 'no ball'} first` : !s.first.rails ? 'the white met the 1 before a cushion' : !potOf(s, 1) && 'the 1 stayed up'), sol: { a: 55.8, p: 18 } },
    { id: 'jump', name: 'jump', see: 1, par: 3, text: 'pot the 2 without touching the 1: raise the cue (cue ↑) and jump it.',
      B: () => LAYOUTS.jump().B, at: 2, power: 14, mark: { avoid: [1], target: [2] },
      goal: s => whiteOut(s) || (touched(s, 1) ? 'the 1 was touched' : !potOf(s, 2) && 'the 2 stayed up'), sol: { a: 22.2, p: 60, el: 50 } },
    { id: 'masse', name: 'massé', see: 1, par: 3, text: 'pot the 2 without touching the 1: raise the cue high, strike the white to one side (the round inset), and curve it round.',
      B: () => LAYOUTS.masse().B, at: 2, power: 14, mark: { avoid: [1], target: [2] },
      goal: s => whiteOut(s) || (touched(s, 1) ? 'the 1 was touched' : !potOf(s, 2) && 'the 2 stayed up'), sol: { a: 17.6, p: 23.5, el: 60, tip: [-0.2, 0] } },
    { id: 'thin', name: 'blind cut', see: 0, par: 3, text: 'pot the 1, a thin cut. You see only the white, to the ghost ball, as at a real table: judge the cut.',
      B: () => [ballOf(0, ...THIN.W), ballOf(1, ...THIN.T)], at: 1, power: 12,
      goal: potted1, sol: { a: 70, p: 16 } },
    { id: 'stun', name: 'stun', see: 0, par: 3, text: 'pot the 1 and stop the white dead in the ring, where it meets the 1 (strike below the middle, with pace).', zone: [...STUN.Gh, 0.6],
      B: () => [ballOf(0, ...STUN.W), ballOf(1, ...STUN.T)], at: 1, power: 12,
      goal: (s, c) => potted1(s) || inZone(s, c.zone), sol: { a: 29.25, p: 20, tip: [0, -0.5] } },
    { id: 'draw', name: 'draw', see: 0, par: 3, text: 'pot the 1 and draw the white back into the ring.', zone: [...along(DRAW, -2.4), 1],
      B: () => [ballOf(0, ...DRAW.W), ballOf(1, ...DRAW.T)], at: 1, power: 12,
      goal: (s, c) => potted1(s) || inZone(s, c.zone), sol: { a: -23.43, p: 23, tip: [0, -0.4] } },
    { id: 'follow', name: 'follow', see: 0, par: 3, text: 'pot the 1 and let the white follow it into the ring (not into the pocket).', zone: [...along(FOLLOW, 2.6), 0.7],
      B: () => [ballOf(0, ...FOLLOW.W), ballOf(1, ...FOLLOW.T)], at: 1, power: 6,
      goal: (s, c) => potted1(s) || inZone(s, c.zone), sol: { a: 49.19, p: 12, tip: [0, 0.2] } },
    { id: 'tworail', name: 'two rails', see: 0, par: 4, text: 'pot the 1 and bring the white off two cushions into the ring. You see the white only as far as the 1: judge its pace.', zone: [6, -3.5, 0.9],
      B: () => [ballOf(0, ...TWO.W), ballOf(1, ...TWO.T)], at: 1, power: 14,
      goal: (s, c) => { const p = potted1(s); if (p) return p; const n = railsAfter(s);
          return n < 2 ? `the white met ${n === 1 ? 'one cushion' : 'no cushion'} after the 1, not two` : inZone(s, c.zone); }, sol: { a: 16.85, p: 36.5 } },
    { id: 'cannon', name: 'cannon', see: 1, par: 3, text: 'a cannon: the white meets the 1, then the 2. The second contact is past what you can see.',
      B: () => [ballOf(0, -6, 1), ballOf(1, 0, -1.5), ballOf(2, 6, 2.8)], at: 1, power: 12, mark: { target: [2] },
      goal: s => { const w = whiteOut(s); if (w) return w; if (!s.first || s.first.n !== 1) return 'the white did not meet the 1 first';
          return met(s, 0, 2).some(c => c.t > met(s, 0, 1)[0].t) ? null : 'the white missed the 2'; }, sol: { a: -19.1, p: 30 } },
    { id: 'combo', name: 'combination', see: 1, par: 3, text: 'pot the 2 off the 1: the white meets the 1, the 1 meets the 2. The 2 is past what you can see.',
      B: () => [ballOf(0, -3, -0.5), ballOf(1, 5.2, 1.9), ballOf(2, 8.2, 3.7), ballOf(6, 6, -3)], at: 1, power: 12, mark: { target: [2] },
      goal: s => whiteOut(s) || (!s.first || s.first.n !== 1 ? 'the white did not meet the 1 first' : !potOf(s, 2) && 'the 2 stayed up'), sol: { a: 14.65, p: 12 } },
    { id: 'throw', name: 'throw', see: 1, par: 3, text: 'the 1 and the 2 are frozen together, and their line misses the corner. Throw the 2 in: the grip between them turns it toward the pocket, more the slower they meet, but it must still get there.',
      B: () => [ballOf(0, ...THROW.W), ballOf(1, ...THROW.T1), ballOf(2, ...THROW.T2)], at: 1, power: 28, mark: { target: [2] },
      goal: s => whiteOut(s) || (!s.first || s.first.n !== 1 ? 'the white did not meet the 1 first' : !potOf(s, 2) && 'the 2 stayed up'), sol: { a: -60.05, p: 16 } },
    { id: 'row', name: 'row of four', see: 3, par: 2, text: 'pot the 4, at the end of the row: four contacts deep, one past what you can see.',
      B: () => LAYOUTS.line().B, at: 1, off: -8, power: 12, mark: { target: [4] },
      goal: s => whiteOut(s) || (!potOf(s, 4) && 'the 4 stayed up'), sol: { a: 24, p: 16 } },
    { id: 'break', name: 'the break', see: 1, par: 4, text: 'break the rack: pot one or more and keep the white on the table. Past the first contact you are on your own.',
      B: () => LAYOUTS.rack().B, at: null, power: 14,
      goal: s => whiteOut(s) || (!s.sunk.some(p => p.n !== 0 && p.pocket >= 0) && 'none went in'), sol: { a: 1.4, p: 39 } },
    { id: 'nexus', name: 'the nexus', see: 1, par: 3, text: 'share the shot evenly: meet the 1 halfway between full and a graze, and let both balls stop as far from where they met, off no cushion. A rolling white runs on too far, so strike it below the middle.',
      B: () => [ballOf(0, ...NEXUS.W), ballOf(1, ...NEXUS.T)], at: 1, power: 10,
      goal: evenShot, sol: { a: -0.3, p: 10, tip: [0, -0.3] } },
];
function inZone(s, z) { const w = restOf(s, 0); return Math.hypot(w.x - z[0], w.z - z[1]) <= z[2] ? null : 'the white stopped outside the ring'; }
function respot(balls) {   // the white, if pocketed or off the table, back on the head spot (or the nearest free place behind it);
    //                      a ball off the table back on the foot spot (or the nearest free place behind it)
    for (const b of balls) if (b.off && !b.cue) {
        for (let k = 0; k < 40; k++) { const x = LX / 4 + k * 0.3; if (free(balls, x, 0, b)) { b.x = x; b.z = 0; break; } }
        b.sunk = false; b.off = false; b.y = 0;
    }
    const c = balls.find(b => b.cue); if (!c.sunk) return;
    for (let k = 0; k < 40; k++) { const x = HEAD[0] - k * 0.3; if (free(balls, x, 0, c)) { c.x = x; c.z = 0; break; } }
    c.sunk = false; c.off = false; c.y = 0; c.vx = c.vz = 0;
}
// ══ the strike: the cue's tip meets the white on h + v = 1, at a point on its face chosen in its own size: fx of its
//    half-width to the right, fy up, as seen from behind the cue (sin φ = √(fx² + fy²), φ between the cue's line and the
//    line of centres). A chalked tip grips while tan φ ≤ MU_TIP: the push goes along the cue, the white leaves on the
//    cue's line, and the off-centre push becomes spin, (point struck × push)/(2/5·R²). Past that the tip slides off the
//    edge of its grip (a miscue): the push leans from the line of centres toward the cue by MU_TIP, and the white turns.
//    A bare tip (MU 0) pushes along the line of centres alone: no spin, the white turns by φ (sin φ = fx at the equator).
//    The part of the push into the cloth is taken up by the table; the part upward (a low miscue) is left out. ══
// The cue may be raised by `el` (massé, jump): its line then points down into the white, and fx, fy are read on the
// white's face as seen along it. The downward part of the push presses the white into the slate, which throws it
// back up at E_TABLE of it (a small press is taken up by the cloth); the white's spin turns about a tilted axis, and
// the cloth's grip on it bends its path (massé).
// (PSV) The aim `a` an angle or a pair [x, z]; the rise `el` an angle or a pair [run, rise]. It returns the white's direction
// as a unit pair `u`, besides its speed: a shot that reads `u` passes no angle and calls no trigonometric function. `dir`
// (the direction as an angle) and `turn` (how far the white leaves the cue's line, as an angle) are kept for the callers
// that read them, worked out only when read.
function strikeOf(a, fx, fy, pw, mu = MU_TIP, el = 0) {   // (the chalk and the cue's rise passed in: a page's or a game's own)
    const f2 = fx * fx + fy * fy; if (f2 > 0.9) { const k = Math.sqrt(0.9 / f2); fx *= k; fy *= k; }
    const [ce, se] = el === 0 ? [1, 0] : dirOf(el), ca = Math.sqrt(1 - fx * fx - fy * fy), [ax, az] = dirOf(a);
    const c = [ce * ax, -se, ce * az], sv = [-az, 0, ax];
    const up = [sv[1] * c[2] - sv[2] * c[1], sv[2] * c[0] - sv[0] * c[2], sv[0] * c[1] - sv[1] * c[0]];   // up on the face, seen along the cue
    const n = [0, 1, 2].map(k => ca * c[k] - fx * sv[k] - fy * up[k]);          // from the tip to the white's middle
    const grip = Math.hypot(fx, fy) <= mu * ca + 1e-12;                          // tan φ ≤ mu
    let J;
    if (grip) J = c.map(x => pw * x);
    else {
        const cn = c[0] * n[0] + c[1] * n[1] + c[2] * n[2], t = [0, 1, 2].map(k => c[k] - cn * n[k]), tl = Math.hypot(...t) || 1;
        J = [0, 1, 2].map(k => pw * ca * (n[k] + mu * t[k] / tl));
    }
    const r = [0, 1, 2].map(k => R * (-ca * c[k] + fx * sv[k] + fy * up[k]));   // from the middle to the point struck
    const w = [r[1] * J[2] - r[2] * J[1], r[2] * J[0] - r[0] * J[2], r[0] * J[1] - r[1] * J[0]].map(x => 2.5 * x / (R * R));
    // squirt (PEX 3; Alciatore TP A-31): struck off the middle across, the white leaves off the cue's line, away from
    // the side struck, at the slope tan α = (5/2)·b·√(1 − b²) / (1 + m/m_e + (5/2)(1 − b²)), b the offset across
    // (fx), m/m_e the ball's mass over the cue's end mass: a slope from shares, no angle. Its spin is the strike's.
    let vx = J[0], vz = J[2];
    if (grip && fx) {
        const b2 = 1 - fx * fx, sq = -2.5 * fx * Math.sqrt(b2) / (1 + RATIO.mEnd + 2.5 * b2), k = 1 / Math.sqrt(1 + sq * sq);
        [vx, vz] = [(vx + sq * sv[0] * Math.hypot(vx, vz)) * k, (vz + sq * sv[2] * Math.hypot(vx, vz)) * k];
    }
    const vy0 = J[1] < 0 ? -J[1] * E_TABLE : J[1], vy = vy0 > BOUNCE ? vy0 : 0, speed = Math.hypot(vx, vz);
    const u = speed > 0 ? [vx / speed, vz / speed] : [ax, az];
    return { u, speed, w, vy, grip, get dir() { return Math.atan2(vz, vx); },
             get turn() { return Math.atan2(ax * vz - az * vx, ax * vx + az * vz); } };
}

// ══ the textbook results, run on this engine (smoke test step 11) ══
function spinChecks() {
    const out = {}, h = FRAME / SUB, ball = (n, x, z) => ballOf(n, x, z);
    const run = (B, until, max = 60 * 40 * SUB) => { for (let k = 0; k < max; k++) { own(B, h); pairs(B, null); if (until(B)) return k; } return -1; };
    const rolling = b => Math.hypot(...slipOf(b)) < 1e-9;
    // 1. struck 2/5 of its half-width above the middle (chalked), the white rolls at once: no slip
    const s1 = strikeOf([1, 0], 0, 0.4, 10, MU_TIP), w1 = ball(0, 0, 0); [w1.vx, w1.vz] = [s1.speed * s1.u[0], s1.speed * s1.u[1]]; [w1.wx, w1.wy, w1.wz] = s1.w;
    out.rollSlip = Math.hypot(...slipOf(w1));
    muB = 0;   // 2–4 are the textbook's, for balls without grip on each other
    // 2. a rolling white meets a ball full: it stops (all but (1 − e)/2), then its roll takes it on at 2/7 of the rest
    { const W = ball(0, 0, 0), O = ball(1, 3, 0); W.vx = 10; W.wz = -10 / R; const B = [W, O]; let vc = null, before = 10;
      run(B, b => { if (vc == null && b[1].vx !== 0) vc = before; before = b[0].vx; return vc != null && rolling(b[0]) && b[0].vx > 0; });
      out.follow = W.vx / vc;   // at the moment it rolls again (no drag while it slides), over its speed at contact
      out.followPred = (1 - E_BALL) / 2 + 2 / 7 * (1 - (1 - E_BALL) / 2); }
    // 3. a white sliding with no spin (a stun) meets a ball full: it stops dead
    { const W = ball(0, 0, 0), O = ball(1, 0.92, 0); W.vx = 10; const B = [W, O]; run(B, b => !b.some(x => x.vx || x.vz || !rolling(x)));
      out.stun = W.x - 0.02; }
    // 4. struck low (chalked), the white draws back after a full hit
    { const s = strikeOf([1, 0], 0, -0.45, 12, MU_TIP), W = ball(0, 0, 0), O = ball(1, 2, 0); W.vx = s.speed; W.wx = s.w[0]; W.wy = s.w[1]; W.wz = s.w[2];
      const B = [W, O]; run(B, b => O.vx !== 0 && !b.some(x => (x.vx || x.vz || !rolling(x)) && !x.sunk)); out.draw = W.x; }
    muB = null;
    // 5. right English straight into a cushion: it comes back to the shooter's right
    { const s = strikeOf([0, 1], 0.35, 0, 8, MU_TIP), W = ball(0, 4, 2); W.vx = s.speed * s.u[0]; W.vz = s.speed * s.u[1]; [W.wx, W.wy, W.wz] = s.w;
      const B = [W]; run(B, b => b[0].vz < 0 && b[0].z < 4); out.englishVx = W.vx; out.rightX = -1; }   // just off the rail   // aiming down the table (+z), the shooter's right is −x
    // 6. the strike: chalked inside the grip, the white stays on the cue's line; bare, it turns by sin φ = fx; a miscue turns part way
    out.grip = strikeOf([1, 0], 0.3, 0.2, 10, MU_TIP); out.bare = strikeOf([1, 0], 0.5, 0, 10, 0); out.miscue = strikeOf([1, 0], 0.7, 0, 10, MU_TIP);
    for (const k of ['grip', 'bare', 'miscue']) out[k] = { turn: out[k].turn / D, w: out[k].w, grip: out[k].grip };
    // 7. throw from a cut: a stun half-ball hit throws the struck ball a little toward the white's travel (cut less than 30°)
    { const W = ball(0, 0, 0), O = ball(1, 0.5 + 0.9 * Math.cos(30 * D), 0.9 * Math.sin(30 * D)); W.vx = 10; const B = [W, O];
      run(B, b => b[1].vx !== 0); out.cutThrow = 30 - Math.atan2(O.vz, O.vx) / D; }
    // 8. throw from side spin, and spin passed on: right English, full and stun; the struck ball goes a little left, spinning the other way
    { const W = ball(0, 0, 0), O = ball(1, 1.4, 0); W.vx = 10; W.wy = 12; const B = [W, O];
      run(B, b => b[1].vx !== 0); out.sideThrow = Math.atan2(O.vz, O.vx) / D; out.passed = O.wy; }   // shooting +x the shooter's left is −z
    // 9. massé: the cue raised 72°, struck right of the middle: the white's path bends
    { const s = strikeOf([1, 0], 0.35, 0, 22, MU_TIP, 72 * D), W = ball(0, -8, 0); W.vx = s.speed * s.u[0]; W.vz = s.speed * s.u[1]; [W.wx, W.wy, W.wz] = s.w;
      const d0 = Math.atan2(W.vz, W.vx); run([W], b => Math.hypot(b[0].vx, b[0].vz) < 0.3 * s.speed || Math.abs(b[0].z) > 4);
      out.masseBend = Math.atan2(Math.sin(Math.atan2(W.vz, W.vx) - d0), Math.cos(Math.atan2(W.vz, W.vx) - d0)) / D; }
    // 11. a rolling white meets a ball full: the struck ball leaves with a little backspin (the gear between them)
    { const W = ball(0, 0, 0), O = ball(1, 3, 0); W.vx = 10; W.wz = -10 / R; const B = [W, O]; run(B, b => b[1].vx !== 0); out.backspinPassed = O.wz; }
    // 12. jumped hard at the cushion, the white flies over it and off the table
    { const s = strikeOf([1, 0], 0, 0, 60, MU_TIP, 55 * D), sim = simulate([ball(0, 6, 0)], s.u, s.speed, s.w, s.vy); out.offTable = sim.sunk.some(p => p.n === 0 && p.pocket < 0); }
    // 13. with the balls' grip, a rolling white follows a full hit by less than the textbook 2/7 (some of its roll goes into the other ball)
    { const W = ball(0, 0, 0), O = ball(1, 3, 0); W.vx = 10; W.wz = -10 / R; const B = [W, O]; let vc = null, before = 10;
      run(B, b => { if (vc == null && b[1].vx !== 0) vc = before; before = b[0].vx; return vc != null && rolling(b[0]) && b[0].vx > 0; });
      out.followGrip = W.vx / vc; }
    // 10. jump: the cue raised 50° at full power over a ball 3.2 ahead; the white clears it and lands beyond
    { const s = strikeOf([1, 0], 0, 0, 60, MU_TIP, 50 * D), sim = simulate([ball(0, -6, 0), ball(1, -2.8, 0)], s.u, s.speed, s.w, s.vy);
      const land = sim.heights.findIndex((f, k) => k > 0 && f[0] === 0 && sim.frames[k][0] > -2.8 + 2 * R);   // down again past the ball
      out.jumpVy = s.vy; out.jumpLand = land; out.jumpPeak = Math.max(...sim.heights.map(f => f[0]));
      out.jumpCleared = land > 0 && !sim.contacts.some(c => (c.a === 0 || c.b === 0) && c.t < land / 60); }
    return out;
}

// ══ the scale test (PEX X1): the same shot at the top R·k (G kept), the balls set k times as far out, speeds ×√k, spins
//    ÷√k; every frame divided by k against the shot at the page's top, and the final state. Returns, per shot, whether the
//    two are equal bit for bit, and the largest difference as a share of a table length. ══
function scaleTest(k, shots, opts = {}) {
    const r0 = R, g0 = G, sk = Math.sqrt(k), out = [];
    for (const sh of shots) {
        const st = sh.st, a = simulate(sh.B.map(b => ({ ...b })), st.u, st.speed, st.w, st.vy);
        const f0 = FRAME; setTop(r0 * k, g0); if (opts.keepTick) FRAME = f0;   // the control: the tick left in its old amount
        const B1 = sh.B.map(b => ({ ...b, x: b.x * k, z: b.z * k, r: b.r * k }));
        const b1 = simulate(B1, st.u, st.speed * sk, st.w.map(x => x / sk), st.vy * sk);
        setTop(r0, g0);
        let same = a.frames.length === b1.frames.length, worst = 0;
        for (let f = 0; f < Math.min(a.frames.length, b1.frames.length); f++) for (let i = 0; i < a.frames[f].length; i++) {
            const x0 = a.frames[f][i], x1 = b1.frames[f][i] / k;
            if (Number.isNaN(x0) && Number.isNaN(x1)) continue;
            if (x0 !== x1) { same = false; worst = Math.max(worst, Number.isFinite(x1 - x0) ? Math.abs(x1 - x0) / LX : 1); }
        }
        for (let i = 0; i < a.final.length; i++) { const p = a.final[i], q = b1.final[i];
            if (p.sunk !== q.sunk || (!p.sunk && (p.x !== q.x / k || p.z !== q.z / k))) { same = false; if (!p.sunk && !q.sunk) worst = Math.max(worst, Math.abs(q.x / k - p.x) / LX, Math.abs(q.z / k - p.z) / LX); else worst = Math.max(worst, 1); } }
        out.push({ id: sh.id, same, worst, frames: a.frames.length });
    }
    return out;
}
// the challenges' reference shots, struck: the shots the scale test and the checks play. A reference shot is written in
// degrees (the writer's); turned to a pair here, once (PSV), and from there the shot holds no angle.
const pairOfDeg = deg => [Math.cos(deg * D), Math.sin(deg * D)];
const refShots = () => CHALLENGES.map(c => { const B = c.B(), o = c.sol, st = strikeOf(pairOfDeg(o.a), ...(o.tip || [0, 0]), o.p, MU_TIP, o.el ? pairOfDeg(o.el) : 0); return { id: c.id, B, st }; });
