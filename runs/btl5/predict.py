"""BTL run 5 plan: the predictions, calibrated on synthetic draws of the turn's weight alone (s = tan(pi U / 2), U
uniform: the half-Cauchy, median 1), before any data. Output quoted in plans/btl5-plan.md.

The race matched on both halves of the cycle: K in the read and memory in the write. The geared slot reader reads one of
K slots a cycle (BIT's lay, the Cauchy's edges tan(j pi / 2K), no transcendental call) and moves the pivot by the slot's
mean log-ratio Q_j times a geared gain:
    ln H += min(gamma0 * 2^g, 1) * Q_j,
the gear moved by run 3's non-overlapping m-match trigger on the side of the corner the slot lies (j >= K/2 above).
It is the geared filter of run 4 with its read cut to K slots: the filter's residual ln x - L replaced by its slot's
mean. The steps exp(min(gamma0 2^g, 1) Q_j) are laid once, (G + 1) x K of them; a cycle is one division, a bisection
and one multiplication. gamma0 tuned to steady RMS 0.200 at each K. Readers of runs 3 and 4 taken by import or by name.
"""
import ast, math, os, sys, bisect, importlib.util
import numpy as np
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
SEED = 20261218
spec = importlib.util.spec_from_file_location("btl4predict", os.path.join(HERE, "..", "btl4", "predict.py"))
P4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(P4)
G = P4.G
PI, LN10, SIG, TAU, SEG, JUMPS, GCAP = P4.PI, P4.LN10, P4.SIG, P4.TAU, P4.SEG, P4.JUMPS, P4.GCAP
D0 = {4: 0.03636}; G0F = {4: 0.026005}          # run 3's gearshift and run 4's geared filter, as frozen
KS = (2, 4, 16, 128)
M = 4

mp.mp.dps = 25
def qtable(K):
    """Q_j = E[Y | slot j], Y = ln s, density 1/(pi cosh y): the slot's mean log-ratio, in ln, no gain."""
    fY = lambda y: 1 / (mp.pi * mp.cosh(y)); FY = lambda y: 2 / mp.pi * mp.atan(mp.e ** y)
    ed = [-mp.inf] + [mp.log(mp.tan(j * mp.pi / (2 * K))) for j in range(1, K)] + [mp.inf]
    q = []
    for a, b in zip(ed, ed[1:]):
        p = FY(b) - FY(a)
        q.append(float(mp.quad(lambda y: y * fY(y), [a, 0, b] if a < 0 < b else [a, b]) / p))
    return q

def gslot_make(K, g0):
    edges, _ = G["lay"](K)
    Q = qtable(K)
    gains = [min(g0 * 2 ** j, 1.0) for j in range(GCAP + 1)]
    mult = [[math.exp(gn * qj) for qj in Q] for gn in gains]       # laid once
    side = [1 if j >= K // 2 else -1 for j in range(K)]
    return edges, mult, side

def gslot_run(R, xs, H0, m=M):
    edges, mult, side = R; H = H0; g = 0; c = 0; prev = 0; hold = np.empty(len(xs)); bis = bisect.bisect_right
    for i, x in enumerate(xs):
        j = bis(edges, x / H); b = side[j]
        if b == prev:
            c += 1
            if c == m:
                if g < GCAP: g += 1
                c = 0
        else:
            if g > 0: g -= 1
            c = 0
        prev = b
        H *= mult[g][j]; hold[i] = H
    return hold

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

if __name__ == "__main__":
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    halfcauchy = G["halfcauchy"]
    say("BTL run 5 calibration: a gear in the write and K slots in the read, on synthetic half-Cauchy draws")
    say(f"tau = {TAU:.4f}; m = {M}, cap {GCAP}; references: gearshift delta0 {D0[M]}, geared filter gamma0 {G0F[M]}; seed {SEED}")
    G0 = {}
    for K in KS:
        def rms(g0, n=400000, seed=1):
            rng = np.random.default_rng(seed); xs = halfcauchy(rng, n).tolist()
            e = np.log(gslot_run(gslot_make(K, g0), xs, 1.0))[2000:]; return float(np.sqrt(np.mean(e ** 2))), e
        lo, hi = 0.002, 0.2
        for _ in range(22):
            mid = (lo + hi) / 2
            r = np.mean([rms(mid, seed=s)[0] for s in (1, 2, 3)])
            lo, hi = (mid, hi) if r < SIG else (lo, mid)
        G0[K] = (lo + hi) / 2
        r, e = rms(G0[K], n=2000000, seed=7)
        Q = qtable(K)
        say(f"geared slots K = {K}: gamma0 = {G0[K]:.6f}; outermost Q {Q[-1]:.4f} (ln(2K/pi) + 1 = "
            f"{math.log(2 * K / PI) + 1:.4f}), innermost {Q[K // 2]:.5f}; stationary RMS {r:.4f}, 99th pct |e| "
            f"{np.quantile(np.abs(e), 0.99):.4f}")
    RS = {K: gslot_make(K, G0[K]) for K in KS}
    N = (len(JUMPS) + 1) * SEG
    dec = np.concatenate([[0.0], np.cumsum(JUMPS)]); lv = np.repeat(dec * LN10, SEG)
    acc = {}; rng = np.random.default_rng(SEED)
    for rep in range(R):
        s = halfcauchy(rng, N); x = np.exp(lv) * s; xs = x.tolist(); lx = np.log(x).tolist(); tgt = lv
        E = {"gear m=4": np.log(G["gear_run"](None, xs, 1.0, D0[M], M)[0]) - tgt,
             "log filter": G["logf_run"](lx, 0.0) - tgt,
             "gfilter m=4": P4.gfilt_run(lx, 0.0, G0F[M], M) - tgt}
        for K in KS: E[f"gslots K={K}"] = np.log(gslot_run(RS[K], xs, 1.0)) - tgt
        for k, e in E.items(): acc.setdefault(k, []).append(G["scores"](e))
    say("")
    say(f"the jump schedule (run 1's: {JUMPS[:6]} x 6, {SEG} apart), {R} synthetic replicates; mean ± the replicates' "
        "standard deviation")
    say("reader            steady RMS      99th |e|        first hit 1, 5, 10 dec          settle 1, 5, 10 dec          peak overshoot 1, 5, 10 dec")
    for k, v in acc.items():
        A = np.array([[r[0], r[1], r[2][1], r[2][5], r[2][10], r[3][1], r[3][5], r[3][10], r[4][1], r[4][5], r[4][10]] for r in v])
        mu, sd = A.mean(0), A.std(0)
        f = lambda i, p=1: f"{mu[i]:.{p}f}±{sd[i]:.{p}f}"
        say(f"{k:16s}  {f(0, 4)}  {f(1, 4)}  {f(2)} {f(3)} {f(4)}  {f(5)} {f(6)} {f(7)}  {f(8, 2)} {f(9, 2)} {f(10, 2)}")
    open(os.path.join(HERE, "predict.txt"), "w").write("\n".join(out) + "\n")
