"""BTL run 3 plan: the predictions, calibrated on synthetic draws of the turn's weight alone (s = tan(pi U / 2), U
uniform: the half-Cauchy, median 1), before any data. Output quoted in plans/btl3-plan.md.

The gearshift: a 1-bit loop with a write-side gear g and match counter c. On each bit b (+1 if x > H):
  b == previous bit: c += 1; if c == m: g = min(g + 1, G), c = 0
  b != previous bit: g = max(g - 1, 0), c = 0
then H *= alpha0 ** (b * 2**g), the lattice count k += b * 2**g. P = 2, cap G = 8. alpha0 = exp(delta0) once; the table
alpha0 ** (2**g) by squaring (one multiplication each), its inverses by one division each, at layout.
"""
import math, sys
import numpy as np

SEED = 20261215
PI = math.pi; LN10 = math.log(10.0)
SIG = 0.2
DELTA1 = 4 * SIG ** 2 / PI                # run 1's fixed step, steady RMS 0.200
TAU = PI / (2 * DELTA1)                   # 30.8425, the log filter's
SEG = 3000
JUMPS = [sg * size for _ in range(6) for size in (1, 5, 10) for sg in (+1, -1)]
G = 8

def table(d0):
    up = [math.exp(d0)]
    for _ in range(G): up.append(up[-1] * up[-1])
    return up, [1.0 / u for u in up]

def gear_run(lx_minus_tgt_unused, xs, H0, d0, m, want_gears=False):
    up, dn = table(d0)
    H = H0; g = 0; c = 0; prev = 0; k = 0
    hold = np.empty(len(xs)); gears = np.empty(len(xs), dtype=np.int8) if want_gears else None
    for i, x in enumerate(xs):
        b = 1 if x > H else -1
        if b == prev:
            c += 1
            if c == m:
                if g < G: g += 1
                c = 0
        else:
            if g > 0: g -= 1
            c = 0
        prev = b
        if b > 0: H *= up[g]; k += 1 << g
        else: H *= dn[g]; k -= 1 << g
        hold[i] = H
        if want_gears: gears[i] = g
    return hold, gears, k

def onebit_run(xs, H0, d):
    a = math.exp(d); H = H0; hold = np.empty(len(xs))
    for i, x in enumerate(xs):
        H = H * a if x > H else H / a; hold[i] = H
    return hold

def logf_run(lx, L0):
    g = 1 / TAU; L = L0; hold = np.empty(len(lx))
    for i, v in enumerate(lx):
        L += g * (v - L); hold[i] = L
    return hold

def halfcauchy(rng, n): return np.tan(PI / 2 * rng.random(n))

# ---------------------------------------------------------------- 1. delta0 for steady RMS 0.200, stationary
def steady_rms(d0, m, n=400000, seed=1):
    rng = np.random.default_rng(seed); xs = halfcauchy(rng, n).tolist()
    hold, gears, _ = gear_run(None, xs, 1.0, d0, m, want_gears=True)
    e = np.log(hold[2000:])
    return float(np.sqrt(np.mean(e ** 2))), gears[2000:], e

def tune(m):
    lo, hi = 0.01, 0.06
    for _ in range(22):
        mid = (lo + hi) / 2
        r = np.mean([steady_rms(mid, m, seed=s)[0] for s in (1, 2, 3)])
        lo, hi = (mid, hi) if r < SIG else (lo, mid)
    return (lo + hi) / 2

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

say("BTL run 3 calibration: the gearshift on synthetic half-Cauchy draws (the turn's weight alone)")
say(f"P = 2, cap G = {G}; matched to the log filter's steady RMS {SIG} (tau = {TAU:.4f}); seed {SEED}")
D0 = {}
for m in (3, 4):
    D0[m] = tune(m)
    r, gears, e = steady_rms(D0[m], m, n=2000000, seed=7)
    rho = 1 / (2 ** m - 1)
    frac = [float(np.mean(gears == j)) for j in range(4)]
    say(f"m = {m}: delta0 = {D0[m]:.5f} (one bit's {DELTA1:.5f}); stationary check RMS {r:.4f}; gears 0,1,2,3: "
        + ", ".join(f"{f:.4f}" for f in frac) + f" (coin-flip geometric {1 - rho:.4f}, {(1 - rho) * rho:.4f}, "
        f"{(1 - rho) * rho ** 2:.4f}, {(1 - rho) * rho ** 3:.5f}); max gear {int(gears.max())}; "
        f"99th pct |e| {np.quantile(np.abs(e), 0.99):.4f}")
rng = np.random.default_rng(7); e1 = np.log(onebit_run(halfcauchy(rng, 2000000).tolist(), 1.0, DELTA1)[2000:])
rng = np.random.default_rng(7); el = logf_run(np.log(halfcauchy(rng, 2000000)).tolist(), 0.0)[2000:]
say(f"one bit: stationary RMS {np.sqrt(np.mean(e1 ** 2)):.4f}, 99th pct |e| {np.quantile(np.abs(e1), 0.99):.4f}; "
    f"log filter: RMS {np.sqrt(np.mean(el ** 2)):.4f}, 99th pct |e| {np.quantile(np.abs(el), 0.99):.4f}")

# ---------------------------------------------------------------- 2. the jump schedule, R replicates
def scores(e):
    """steady RMS (1000-3000 after each jump), 99th pct |e| there; per size: median first hit |e| < sigma, median
    settle (first n with the RMS of e over [n, n + 200) <= 1.5 sigma), median peak overshoot (max of sign(J) e)."""
    st = []; hit = {1: [], 5: [], 10: []}; sett = {1: [], 5: [], 10: []}; ov = {1: [], 5: [], 10: []}
    for j, J in enumerate(JUMPS):
        a = (j + 1) * SEG; seg = e[a: a + SEG]; st.append(seg[1000:3000])
        h = np.nonzero(np.abs(seg) < SIG)[0]; hit[abs(J)].append(h[0] + 1 if len(h) else SEG + 1)
        cs = np.concatenate([[0.0], np.cumsum(seg ** 2)]); w = (cs[200:] - cs[:-200]) / 200
        s = np.nonzero(w <= (1.5 * SIG) ** 2)[0]; sett[abs(J)].append(s[0] + 1 if len(s) else SEG + 1)
        ov[abs(J)].append(max(0.0, float(np.max(np.sign(J) * seg[:1000]))))
    st = np.concatenate(st)
    return (float(np.sqrt(np.mean(st ** 2))), float(np.quantile(np.abs(st), 0.99)),
            {d: float(np.median(v)) for d, v in hit.items()}, {d: float(np.median(v)) for d, v in sett.items()},
            {d: float(np.median(v)) for d, v in ov.items()})

R = int(sys.argv[1]) if len(sys.argv) > 1 else 20
N = (len(JUMPS) + 1) * SEG
dec = np.concatenate([[0.0], np.cumsum(JUMPS)]); lv = np.repeat(dec * LN10, SEG)
acc = {}
rng = np.random.default_rng(SEED)
for rep in range(R):
    s = halfcauchy(rng, N); x = np.exp(lv) * s; xs = x.tolist(); tgt = lv
    E = {"one bit": np.log(onebit_run(xs, 1.0, DELTA1)) - tgt,
         "gear m=3": np.log(gear_run(None, xs, 1.0, D0[3], 3)[0]) - tgt,
         "gear m=4": np.log(gear_run(None, xs, 1.0, D0[4], 4)[0]) - tgt,
         "log filter": logf_run(np.log(x).tolist(), 0.0) - tgt}
    for k, e in E.items(): acc.setdefault(k, []).append(scores(e))
say("")
say(f"the jump schedule (run 1's: {JUMPS[:6]} x 6, {SEG} apart), {R} synthetic replicates; mean over replicates "
    "(spread: the replicates' standard deviation)")
say("reader      steady RMS      99th |e|        first hit 1, 5, 10 dec        settle 1, 5, 10 dec          peak overshoot 1, 5, 10 dec")
for k, v in acc.items():
    A = np.array([[r[0], r[1], r[2][1], r[2][5], r[2][10], r[3][1], r[3][5], r[3][10], r[4][1], r[4][5], r[4][10]] for r in v])
    mu, sd = A.mean(0), A.std(0)
    f = lambda i, p=1: f"{mu[i]:.{p}f}±{sd[i]:.{p}f}"
    say(f"{k:10s}  {f(0, 4)}  {f(1, 4)}  {f(2)} {f(3)} {f(4)}  {f(5)} {f(6)} {f(7)}  {f(8, 2)} {f(9, 2)} {f(10, 2)}")
open(__file__.replace("predict.py", "predict.txt"), "w").write("\n".join(out) + "\n")
