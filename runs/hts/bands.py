# HTS: bands and theory values, computed before any lattice point is counted (R1668).
# 1. The control for Var/mean over K equal-heat slots: whole samples of n independent draws from the
#    limit law, counted in its own K equal slots (the law's shape drops out: equal slots of any law).
# 2. The exchange height's predicted quartiles of ln s / ln N, from the area of {a, b >= 1, ab <= N}
#    alone (no lattice point counted): A(t) = area with b/a <= t.
import numpy as np
from math import log, sqrt
rng = np.random.default_rng(20261218)
out = []
out.append("Var/mean control: 2.5% and 97.5% points over 2,000 whole samples")
for K in (16, 64, 256, 1024):
    for n in (10**6, 10**7):
        v = []
        for _ in range(2000):
            c = rng.multinomial(n, np.full(K, 1.0 / K))
            v.append(c.var(ddof=1) / c.mean())
        lo, hi = np.quantile(v, [0.025, 0.975])
        out.append(f"  K={K:5d} n={n:9d}  {lo:.4f}  {hi:.4f}")
def area(t, N):
    # a >= 1, b >= 1, ab <= N, b <= t a ; t >= 1/N
    a0 = 1.0 / t                    # where t a = 1
    a1 = sqrt(N / t)                # where t a = N / a
    lo = max(a0, 1.0)
    A = 0.0
    if a1 > lo:
        A += (t * (a1**2 - lo**2) / 2) - (a1 - lo)
    a2 = N * 1.0                    # where N / a = 1
    s = max(a1, 1.0)
    if a2 > s:
        A += N * log(a2 / s) - (a2 - s)
    return A
out.append("Exchange height: quartiles of ln s / ln N from the area")
for N in (10**4, 10**5, 10**6, 10**7):
    tot = N * log(N) - N + 1      # area of {a, b >= 1, ab <= N}
    def q(p):
        lo, hi = -log(N), log(N)
        for _ in range(200):
            m = (lo + hi) / 2
            if area(np.exp(m), N) / tot < p: lo = m
            else: hi = m
        return lo / log(N)
    out.append(f"  N={N:9d}  q1={q(.25):+.4f}  median={q(.5):+.4f}  q3={q(.75):+.4f}")
open("bands.txt", "w").write("\n".join(out) + "\n")
print("\n".join(out))
