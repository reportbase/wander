"""RQF's bands (R1668), from the design alone: the count of split primes of Z[sqrt2] by residue (p = 1, 7 mod 8; no
word, no logarithm), then whole samples of that size drawn evenly in phi = log(x)/(2 log eps), one ideal in the lower
half [0, 1/2) with its conjugate at 1 - phi, laid out in 4,096 cells as the data will be."""
import math, numpy as np
X = 10**8
sieve = np.ones(X + 1, bool); sieve[:2] = False
for i in range(2, math.isqrt(X) + 1):
    if sieve[i]: sieve[i*i::i] = False
p = np.nonzero(sieve)[0]
C = 4096; KS = [16, 32, 64, 128, 256, 512, 1024]; eps = 1 + math.sqrt(2)
def var_ratios(h, N):
    cs = np.concatenate([[0], np.cumsum(np.concatenate([h, h]))])
    out = {}
    for K in KS:
        L = C // K; e = N / K
        cnt = cs[np.arange(C) + L] - cs[np.arange(C)]
        out[K] = float(np.mean((cnt - e)**2) / e)
    return out
rng = np.random.default_rng(20261217)
for Xs in (10**7, 10**8):
    n = int(np.isin(p[p <= Xs] % 8, (1, 7)).sum())
    print(f'X={Xs:.0e}: {n} split primes, so {2*n} prime ideals ({n} in the lower half)')
    ctl = {K: [] for K in KS}
    for _ in range(200):
        c = rng.integers(0, C // 2, n)
        h = np.bincount(np.r_[c, C - 1 - c], minlength=C).astype(float)
        for K, v in var_ratios(h, 2.0*n).items(): ctl[K].append(v)
    print('   Var/mean control 2.5%: ' + '  '.join(f'K={K} {np.quantile(ctl[K], .025):.3f}' for K in KS))
    if Xs == X:
        # the lower half's median of x over n even phi in [0, 1/2): x = eps^(2 phi), so the median is sqrt(eps)
        ph = rng.beta(n // 2, n + 1 - n // 2, 200000) * 0.5
        x = eps ** (2 * ph)
        print(f'   lower half, median of x: log-even value {math.sqrt(eps):.6f}; control 0.5% {np.quantile(x,.005):.6f}, 99.5% {np.quantile(x,.995):.6f}')
        print(f'   (even in x itself would give {(1 + eps)/2:.6f})')
