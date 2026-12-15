"""WRI model: the write's information (plans/wri-plan.md). Written with the plan, before any data are read for it.

1. Bits a write carries. A write keeps one of K slots of the stage, the half-Cauchy's equal-heat slots about the pivot
   (edges s_j = tan(j pi / 2K), j = 1..K-1). Its capacity is log2 K; what it carries for paint of law P is the entropy
   of the fills, H_K = log2 K - D_K, D_K = sum p_j log2(K p_j), the relative entropy of the fills against the stage's even
   1/K: the contrast of the two heats, coarse-grained to K slots. As K grows along a nested chain (K, 2K, 4K, ...) D_K
   rises to D_inf, the relative entropy of the paint's law against the stage's (data processing). Laws as FDD and TIX:
   T (the turn, the stage itself), d1 to d4 (F(d, d)). Exact, mpmath at 30 digits.
2. Bits a sum keeps. n faced one-bit writes (each a fair bit, a face +1 or -1), summed: the sum S carries H(Binomial(n,
   1/2)) bits of the parts' n; about (1/2) log2(pi e n / 2). Grouped: g groups kept apart, each summed over n/g parts,
   keep g H(Bin(n/g, 1/2)) bits: from n (every face kept) to H(Bin(n)) (one sum, faces cancelled). Exact.
3. The estimator's spread for part 2 on data: B blocks of a sum of n fair independent bits, plug-in entropy with the
   Miller-Madow correction, 2,000 simulated datasets a case, bands 0.5th to 99.5th percentile; B = floor(2,080,000 / n).
"""
import numpy as np, mpmath as mp, math, os, time
T0 = time.time(); OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
mp.mp.dps = 30
def cdf(arm):
    if arm == "T": return lambda s: 2 / mp.pi * mp.atan(s)
    k = mp.mpf(int(arm[1])) / 2; return lambda s: mp.betainc(k, k, 0, s / (1 + s), regularized=True)
def DK(arm, K):
    F = cdf(arm); e = [mp.mpf(0)] + [F(mp.tan(j * mp.pi / (2 * K))) for j in range(1, K)] + [mp.mpf(1)]
    p = [e[i + 1] - e[i] for i in range(K)]
    return float(mp.fsum(x * mp.log(K * x, 2) for x in p if x > 0))
def Dinf(arm):
    if arm == "T": return 0.0
    k = mp.mpf(int(arm[1])) / 2; B = mp.beta(k, k)
    f = lambda y: mp.exp(k * y - 2 * k * mp.log(1 + mp.exp(y))) / B      # law of y = ln s
    g = lambda y: 1 / (mp.pi * mp.cosh(y))                                # the stage's
    return float(mp.quad(lambda y: f(y) * mp.log(f(y) / g(y), 2), [-mp.inf, -20, 0, 20, mp.inf]))
say("WRI model: the write's information; seed 20261225")
KS = [2, 3, 4, 5, 8, 16, 64, 256]
say("\n1. Bits a write carries, H_K = log2 K - D_K; D_K (bits) by arm and K, and D_inf")
say("   K:      " + "  ".join(f"{K:>9d}" for K in KS) + "      D_inf")
for arm in ["T", "d1", "d2", "d3", "d4"]:
    d = [DK(arm, K) for K in KS]
    say(f"   {arm:3s} D_K: " + "  ".join(f"{x:9.3g}" for x in d) + f"   {Dinf(arm):9.5g}")
    say(f"   {arm:3s} H_K: " + "  ".join(f"{math.log2(K) - x:9.5f}" for K, x in zip(KS, d)))
say("   (K = 2^m are FDD's D_m; D_1 = 0 for every arm by the exchange)")

say("\n2. Bits a sum keeps: n fair faced bits; one sum H(Bin(n, 1/2)), its share of n, and (1/2) log2(pi e n/2)")
def Hbin(n):
    k = np.arange(n + 1); lp = np.array([math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) for i in k]) - n * math.log(2)
    p = np.exp(lp); return float(-np.sum(p * lp) / math.log(2))
for n in [1, 2, 4, 16, 64, 256, 1024, 2 ** 20]:
    h = Hbin(n) if n <= 2 ** 14 else 0.5 * math.log2(math.pi * math.e * n / 2)
    say(f"   n = {n:>8d}: H(S) = {h:8.4f} bits, {h / n:.3g} of the parts' {n}; (1/2)log2(pi e n/2) = {0.5 * math.log2(math.pi * math.e * n / 2):8.4f}")
say("   grouped, n = 1024 parts in g groups kept apart, each summed: g H(Bin(1024/g)) bits")
say("   " + ", ".join(f"g = {g}: {g * Hbin(1024 // g):.1f}" for g in [1, 4, 16, 64, 256, 1024]))

say("\n3. Plug-in (Miller-Madow) entropy of B blocks' sums, n fair independent bits; 2,000 datasets; bands")
rng = np.random.default_rng(20261225)
def mm(c, B):
    c = c[c > 0]; p = c / B; return float(-np.sum(p * np.log2(p)) + (len(c) - 1) / (2 * B * math.log(2)))
for n in [1, 2, 4, 16, 64, 256, 1024]:
    B = 2_080_000 // n; v = []
    for _ in range(2000):
        S = rng.binomial(n, 0.5, B); v.append(mm(np.bincount(S, minlength=n + 1).astype(float), B))
    v = np.array(v); h = Hbin(n)
    say(f"   n = {n:5d}, B = {B:7d}: exact {h:.4f}; estimate median {np.median(v):.4f}, band {np.percentile(v, 0.5):.4f}-{np.percentile(v, 99.5):.4f}")
say(f"\n[{time.time() - T0:.0f} s]")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.txt"), "w").write("\n".join(OUT) + "\n")
