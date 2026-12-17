"""CLS's bands (R1668), from the design alone: the count of each class's primes by residue (no word, no angle), then
whole samples of those sizes drawn evenly in angle, laid out as the data will be (a quadrant point and its mirror in
a half turn of 4,096 cells), every statistic computed as on the data."""
import math, numpy as np
X = 10**8
sieve = np.ones(X + 1, bool); sieve[:2] = False
for i in range(2, math.isqrt(X) + 1):
    if sieve[i]: sieve[i*i::i] = False
p = np.nonzero(sieve)[0]
C = 4096; KS = [16, 32, 64, 128, 256, 512, 1024]
def var_ratios(h, N):
    cs = np.concatenate([[0], np.cumsum(np.concatenate([h, h]))])
    out = {}
    for K in KS:
        L = C // K; e = N / K
        cnt = cs[np.arange(C) + L] - cs[np.arange(C)]
        out[K] = float(np.mean((cnt - e)**2) / e)
    return out
rng = np.random.default_rng(20261217)
for name, res in (('principal (p = 1, 9 mod 20)', (1, 9)), ('non-principal (p = 3, 7 mod 20)', (3, 7))):
    print(name)
    for Xs in (10**7, 10**8):
        n = int(np.isin(p[p <= Xs] % 20, res).sum())
        print(f'  X={Xs:.0e}: {n} primes, so {n} quadrant points and {2*n} ideals in the half turn')
        ctl = {K: [] for K in KS}
        for _ in range(200):
            c = rng.integers(0, C // 2, n)
            h = np.bincount(np.r_[c, C - 1 - c], minlength=C).astype(float)
            for K, v in var_ratios(h, 2.0*n).items(): ctl[K].append(v)
        print('   Var/mean control 2.5%: ' + '  '.join(f'K={K} {np.quantile(ctl[K], .025):.3f}' for K in KS))
        if Xs == X:
            # quartile and median of s = v/u over n even angles in (0, pi/2): order statistics of the uniform
            for q, nm in ((0.25, 'lower quartile'), (0.5, 'median')):
                th = rng.beta(int(q*n), n + 1 - int(q*n), 200000) * (math.pi / 2)
                s = np.tan(th) / math.sqrt(5)
                print(f'   {nm} of s: heat value {math.tan(q*math.pi/2)/math.sqrt(5):.6f}; '
                      f'control 0.5% {np.quantile(s,.005):.6f}, 99.5% {np.quantile(s,.995):.6f}')
            sh = rng.binomial(n, 0.5, 200000) / n
            print(f'   share with u^2 > 5 v^2: control 0.5% {np.quantile(sh,.005):.5f}, 99.5% {np.quantile(sh,.995):.5f}')
