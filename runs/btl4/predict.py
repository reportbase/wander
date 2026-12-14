"""BTL run 4 plan: the predictions, calibrated on synthetic draws of the turn's weight alone (s = tan(pi U / 2), U
uniform: the half-Cauchy, median 1), before any data. Output quoted in plans/btl4-plan.md.

The fairer race The Unit Rule's section 10, item 5, asks for: run 3's gearshift against
  - memoryless reads given the gear's state as levels (run 2's log tables at K = 64 and 128; the gear's state, g, c and
    the last bit, is 72 states at m = 4, about 6.2 bits), and
  - the log filter given a gear of its own: the same non-overlapping m-match trigger on the sign of (ln x - L), the gain
    gamma0 * 2^g, capped at 1; gamma0 tuned so its steady RMS is 0.200 as the others'.
And across gaps: frames dropped, each reader holding everything (hold, gear, counter, last bit) through a dropped frame.
The readers of runs 2 and 3 are taken from their scripts by name, unchanged.
"""
import ast, math, os, sys, bisect
import numpy as np
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
SEED = 20261216
G = dict(math=math, np=np, mp=mp, bisect=bisect)
def take(path, names, consts=()):
    body = ast.parse(open(os.path.join(HERE, "..", path)).read()).body
    keep = [n for n in body if (isinstance(n, ast.FunctionDef) and n.name in names) or
            (isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id in consts)]
    exec(compile(ast.Module(body=keep, type_ignores=[]), path, "exec"), G)
take("btl3/predict.py", ("table", "gear_run", "logf_run", "halfcauchy", "scores"),
     ("PI", "LN10", "SIG", "DELTA1", "TAU", "SEG", "JUMPS", "G"))
GEAR_TABLE = G["table"]
take("bit/bit.py", ("lay",))
mp.mp.dps = 25                                  # run 2's precision
take("btl2/btl2.py", ("table",), ("fY", "FY"))            # replaces table() with run 2's slot table; the gear's kept above
SLOT_TABLE = G["table"]; G["table"] = GEAR_TABLE
PI, LN10, SIG, TAU, SEG, JUMPS, GCAP = (G[k] for k in ("PI", "LN10", "SIG", "TAU", "SEG", "JUMPS", "G"))
G["TAU"] = TAU
D0 = {3: 0.02865, 4: 0.03636}                   # run 3's frozen steps

def slots_make(K):
    edges, _ = G["lay"](K)
    steps = SLOT_TABLE(K, "log")
    return edges, [math.exp(v) for v in steps]

def slots_run(R, xs, H0, keep=None):
    edges, mult = R; H = H0; hold = np.empty(len(xs)); bis = bisect.bisect_right
    for i, x in enumerate(xs):
        if keep is None or keep[i]: H *= mult[bis(edges, x / H)]
        hold[i] = H
    return hold

def gear_gap(xs, H0, d0, m, keep):
    """run 3's gearshift, every register held through a dropped frame."""
    up, dn = GEAR_TABLE(d0); H = H0; g = 0; c = 0; prev = 0; hold = np.empty(len(xs))
    for i, x in enumerate(xs):
        if keep[i]:
            b = 1 if x > H else -1
            if b == prev:
                c += 1
                if c == m:
                    if g < GCAP: g += 1
                    c = 0
            else:
                if g > 0: g -= 1
                c = 0
            prev = b
            H = H * up[g] if b > 0 else H * dn[g]
        hold[i] = H
    return hold

def gfilt_run(lx, L0, g0, m, keep=None):
    """the log filter with a gear on its gain: gain min(g0 * 2^g, 1), the gear moved by the m-match trigger on the
    sign of (ln x - L), as the gearshift's on its bit."""
    gains = [min(g0 * 2 ** j, 1.0) for j in range(GCAP + 1)]
    L = L0; g = 0; c = 0; prev = 0; hold = np.empty(len(lx))
    for i, v in enumerate(lx):
        if keep is None or keep[i]:
            r = v - L; b = 1 if r > 0 else -1
            if b == prev:
                c += 1
                if c == m:
                    if g < GCAP: g += 1
                    c = 0
            else:
                if g > 0: g -= 1
                c = 0
            prev = b
            L += gains[g] * r
        hold[i] = L
    return hold

def logf_gap(lx, L0, keep):
    g = 1 / TAU; L = L0; hold = np.empty(len(lx))
    for i, v in enumerate(lx):
        if keep[i]: L += g * (v - L)
        hold[i] = L
    return hold

def masks(rng, N):
    """half: each frame dropped with probability 1/2; bursts: kept runs of geometric length (mean 800) between dropped
    runs of 200 frames, a fifth dropped."""
    half = rng.random(N) >= 0.5
    burst = np.ones(N, dtype=bool); i = int(rng.integers(0, 1000))
    while i < N:
        burst[i: i + 200] = False; i += 200 + int(rng.geometric(1 / 800))
    return {"half": half, "bursts": burst}

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

if __name__ == "__main__":
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    halfcauchy = G["halfcauchy"]
    say("BTL run 4 calibration: the fairer race, on synthetic half-Cauchy draws (the turn's weight alone)")
    say(f"tau = {TAU:.4f}; gear delta0 {D0}; cap {GCAP}; seed {SEED}")

    # 1. the geared filter's gamma0 for steady RMS 0.200
    def gf_rms(g0, m, n=400000, seed=1):
        rng = np.random.default_rng(seed); lx = np.log(halfcauchy(rng, n)).tolist()
        e = gfilt_run(lx, 0.0, g0, m)[2000:]; return float(np.sqrt(np.mean(e ** 2))), e
    G0 = {}
    for m in (3, 4):
        lo, hi = 0.002, 1 / TAU
        for _ in range(22):
            mid = (lo + hi) / 2
            r = np.mean([gf_rms(mid, m, seed=s)[0] for s in (1, 2, 3)])
            lo, hi = (mid, hi) if r < SIG else (lo, mid)
        G0[m] = (lo + hi) / 2
        r, e = gf_rms(G0[m], m, n=2000000, seed=7)
        say(f"geared filter m = {m}: gamma0 = {G0[m]:.6f} (1/tau = {1 / TAU:.6f}, tau0 = {1 / G0[m]:.2f}); stationary RMS "
            f"{r:.4f}, 99th pct |e| {np.quantile(np.abs(e), 0.99):.4f}")
    SL = {K: slots_make(K) for K in (16, 64, 128)}
    for K, (edges, mult) in SL.items():
        say(f"log K = {K}: outermost ln-step {math.log(mult[-1]):.4f}, innermost "
            f"{math.log(mult[K // 2]):.5f}")

    # 2. the jump schedule
    N = (len(JUMPS) + 1) * SEG
    dec = np.concatenate([[0.0], np.cumsum(JUMPS)]); lv = np.repeat(dec * LN10, SEG)
    acc = {}; rng = np.random.default_rng(SEED)
    for rep in range(R):
        s = halfcauchy(rng, N); x = np.exp(lv) * s; xs = x.tolist(); lx = np.log(x).tolist(); tgt = lv
        E = {"gear m=3": np.log(G["gear_run"](None, xs, 1.0, D0[3], 3)[0]) - tgt,
             "gear m=4": np.log(G["gear_run"](None, xs, 1.0, D0[4], 4)[0]) - tgt,
             "log K=16": np.log(slots_run(SL[16], xs, 1.0)) - tgt,
             "log K=64": np.log(slots_run(SL[64], xs, 1.0)) - tgt,
             "log K=128": np.log(slots_run(SL[128], xs, 1.0)) - tgt,
             "log filter": G["logf_run"](lx, 0.0) - tgt,
             "gfilter m=3": gfilt_run(lx, 0.0, G0[3], 3) - tgt,
             "gfilter m=4": gfilt_run(lx, 0.0, G0[4], 4) - tgt}
        mk = masks(rng, N)
        for nm, kp in mk.items():
            E[f"gear m=4 {nm}"] = np.log(gear_gap(xs, 1.0, D0[4], 4, kp)) - tgt
            E[f"log filter {nm}"] = logf_gap(lx, 0.0, kp) - tgt
            E[f"gfilter m=4 {nm}"] = gfilt_run(lx, 0.0, G0[4], 4, kp) - tgt
            E[f"log K=128 {nm}"] = np.log(slots_run(SL[128], xs, 1.0, kp)) - tgt
        for k, e in E.items(): acc.setdefault(k, []).append(G["scores"](e))
    say("")
    say(f"the jump schedule (run 1's: {JUMPS[:6]} x 6, {SEG} apart), {R} synthetic replicates; mean ± the replicates' "
        "standard deviation; gaps scored per frame, the dropped frames included")
    say("reader              steady RMS      99th |e|        first hit 1, 5, 10 dec          settle 1, 5, 10 dec          peak overshoot 1, 5, 10 dec")
    for k, v in acc.items():
        A = np.array([[r[0], r[1], r[2][1], r[2][5], r[2][10], r[3][1], r[3][5], r[3][10], r[4][1], r[4][5], r[4][10]] for r in v])
        mu, sd = A.mean(0), A.std(0)
        f = lambda i, p=1: f"{mu[i]:.{p}f}±{sd[i]:.{p}f}"
        say(f"{k:18s}  {f(0, 4)}  {f(1, 4)}  {f(2)} {f(3)} {f(4)}  {f(5)} {f(6)} {f(7)}  {f(8, 2)} {f(9, 2)} {f(10, 2)}")
    open(os.path.join(HERE, "predict.txt"), "w").write("\n".join(out) + "\n")
