"""DGT model: where a word's bits go, digit by digit (plans/dgt-plan.md). Written with the plan, before any data are read.

A write of K = 2^m slots is a word of m binary digits: digit j splits each of the 2^(j-1) slots of depth j-1 (the stage's
equal-heat slots, edges tan(i pi / 2^(j+1))) into its two halves. By the chain rule the bits digit j carries are
1 - dD_j, dD_j = D_(2^j) - D_(2^(j-1)) (FDD's D_m differenced), and dD_j is a sum over the parent slots:
c_(j,p) = P(p) * (1 - h(q_p)), P(p) the paint's share in parent p, q_p the share of it in p's lower half, h the binary
entropy in bits. This model gives, for the laws T (the stage) and d1..d4 (F(d, d), FDD), exact c_(j,p) (mpmath, 30
digits) and where in the sweep the loss of each digit lies: E_j, the share of dD_j in the two end parents (touching home
and the horizon); C_j, the share in the two parents touching the corner; the mirror ratio of the home end to the horizon
end. Then the estimator's spread at the data's sizes: 200 simulated datasets a law, plug-in shares from counts.
"""
import numpy as np, mpmath as mp, math, os, time
T0 = time.time(); OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
mp.mp.dps = 30
def cdf(arm):
    if arm == "T": return lambda s: 2 / mp.pi * mp.atan(s)
    k = mp.mpf(int(arm[1])) / 2; return lambda s: mp.betainc(k, k, 0, s / (1 + s), regularized=True)
def hb(q):
    return 0.0 if q <= 0 or q >= 1 else float(-(q * mp.log(q, 2) + (1 - q) * mp.log(1 - q, 2)))
M = 8
def contribs(F):
    """F(s) for s an edge (inf allowed); returns {j: array c_(j,p)} for j = 1..M"""
    out = {}
    for j in range(1, M + 1):
        n = 2 ** (j - 1); K = 2 * n
        e = [mp.mpf(0)] + [F(mp.tan(i * mp.pi / (2 * K))) for i in range(1, K)] + [mp.mpf(1)]
        c = []
        for p in range(n):
            lo, mid, hi = e[2 * p], e[2 * p + 1], e[2 * p + 2]; P = hi - lo
            c.append(float(P * (1 - hb((mid - lo) / P))) if P > 0 else 0.0)
        out[j] = np.array(c)
    return out
def shares(c):
    n = len(c); d = c.sum()
    if n < 4 or d <= 0: return d, float("nan"), float("nan"), float("nan")
    E = (c[0] + c[-1]) / d; C = (c[n // 2 - 1] + c[n // 2]) / d
    return d, E, C, (c[0] / c[-1] if c[-1] > 0 else float("nan"))
say("DGT model: where a word's bits go, digit by digit; seed 20261227")
say("\n1. Exact, from the laws. dD_j (bits a digit misses), E_j (share in the two end slots), C_j (share in the two corner")
say("   slots), R_j (home end over horizon end; 1 by the exchange); j = 3..8 (shares need four parents)")
MODEL = {}
for arm in ["T", "d1", "d2", "d3", "d4"]:
    cs = contribs(cdf(arm)); MODEL[arm] = cs
    say(f"   {arm}: dD_j j=1..8: " + ", ".join(f"{cs[j].sum():.3g}" for j in range(1, M + 1)))
    if arm == "T": continue
    for j in range(3, M + 1):
        d, E, C, R = shares(cs[j])
        say(f"      j = {j}: dD = {d:.5f}   E = {E:.4f}   C = {C:.4f}   R = {R:.6f}")
say("\n2. The estimator's spread at the data's sizes: 200 datasets a law; dD_j, E_j, C_j from counts (plug-in, with")
say("   Miller-Madow per parent), median and 0.5th-99.5th percentile band; j where the law's dD_j >= 3e-3")
rng = np.random.default_rng(20261227)
SIZES = {"d1": 2080768, "d2": 1040384, "d3": 693589, "d4": 520192}
def draw(arm, N):
    if arm == "T": return np.abs(rng.standard_cauchy(N))
    d = int(arm[1]); return rng.chisquare(d, N) / rng.chisquare(d, N)
def est(s):
    out = {}
    for j in range(1, M + 1):
        n = 2 ** (j - 1); K = 2 * n
        ed = np.tan(np.arange(1, K) * np.pi / (2 * K))
        if K % 2 == 0: ed[K // 2 - 1] = 1.0
        cnt = np.bincount(np.searchsorted(ed, s, side="right"), minlength=K).astype(float); N = cnt.sum()
        a, b = cnt[0::2], cnt[1::2]; P = (a + b) / N; c = np.zeros(n)
        for p in range(n):
            t = a[p] + b[p]
            if t == 0: continue
            q = a[p] / t; h = hb(q) + (1 / (2 * t * math.log(2)) if 0 < q < 1 else 0.0)   # Miller-Madow, two cells
            c[p] = P[p] * (1 - h)
        out[j] = c
    return out
for arm, N in SIZES.items():
    js = [j for j in range(3, M + 1) if MODEL[arm][j].sum() >= 3e-3]
    if not js: say(f"   {arm} (N = {N}): no digit with dD_j >= 3e-3 at j >= 3"); continue
    acc = {j: [] for j in js}
    for _ in range(200):
        c = est(draw(arm, N))
        for j in js: acc[j].append(shares(c[j])[:3])
    for j in js:
        v = np.array(acc[j]); q = lambda k: (np.median(v[:, k]), np.percentile(v[:, k], 0.5), np.percentile(v[:, k], 99.5))
        d, E, C = q(0), q(1), q(2)
        say(f"   {arm} (N = {N}) j = {j}: dD {d[0]:.5f} [{d[1]:.5f}, {d[2]:.5f}]  E {E[0]:.4f} [{E[1]:.4f}, {E[2]:.4f}]"
            f"  C {C[0]:.4f} [{C[1]:.4f}, {C[2]:.4f}]")
say(f"\n[{time.time() - T0:.0f} s]")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.txt"), "w").write("\n".join(OUT) + "\n")
