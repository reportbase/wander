"""CUB's bands (R1668), from the design alone: the count of degree-1 prime ideals of Z[cbrt2] by residue (p = 2 mod 3
gives one; p = 1 mod 3 gives three when 2 is a cube mod p, 2^((p-1)/3) = 1, and none otherwise; 2 and 3 ramified, left
out). No generator, no word, no angle. Whole samples of that size are drawn evenly on the torus of places (U, Phi) in
[0, 1)^2, with the one constraint the arithmetic forces: the three ideals over a fully split p multiply to p times a
unit, so their U sum to an integer k and their Phi to k*a (mod 1), a = arg sigma2(eps)/pi. Laid out as the data will be:
1,024 cells a coordinate, moving windows on each coordinate's circle, fixed cells on the strip in two dimensions."""
import math, cmath, numpy as np
X = 10**8
sieve = np.ones(X + 1, bool); sieve[:2] = False
for i in range(2, math.isqrt(X) + 1):
    if sieve[i]: sieve[i*i::i] = False
p = np.nonzero(sieve)[0]; p = p[p >= 5]
cube = np.array([q % 3 == 1 and pow(2, (q - 1) // 3, q) == 1 for q in p.tolist()])
inert = (p % 3 == 1) & ~cube
T = 2 ** (1 / 3); w = cmath.exp(2j * math.pi / 3)
eps = 1 + T + T*T
A = (cmath.phase(1 + T*w + T*T*w*w) % math.pi) / math.pi      # the unit's step in Phi, used by the control only
C = 1024; KS = [16, 32, 64, 128, 256]; GR = [4, 8, 16, 32]

def counts(Xs):
    s = p <= Xs
    return int((s & (p % 3 == 2)).sum()), int((s & cube).sum())

def draw(rng, n1, n3):
    u = rng.random(n1); f = rng.random(n1)
    u1, u2 = rng.random(n3), rng.random(n3); f1, f2 = rng.random(n3), rng.random(n3)
    k = np.ceil(u1 + u2); u3 = k - u1 - u2; f3 = (k * A - f1 - f2) % 1.0
    return np.r_[u, u1, u2, u3], np.r_[f, f1, f2, f3]

def var1(cells, N):
    h = np.bincount(cells, minlength=C).astype(float)
    cs = np.concatenate([[0], np.cumsum(np.r_[h, h])]); out = []
    for K in KS:
        L = C // K; e = N / K
        cnt = cs[np.arange(C) + L] - cs[np.arange(C)]
        out.append(float(np.mean((cnt - e)**2) / e))
    return out

def var2(cu, cf, N):
    out = []
    for g in GR:
        h = np.bincount((cu * g // C) * g + cf * g // C, minlength=g*g).astype(float); e = N / (g*g)
        out.append(float(np.mean((h - e)**2) / e))
    return out

if __name__ == '__main__':
    rng = np.random.default_rng(20261217)
    for Xs in (10**5, 10**6, 10**7, 10**8):
        n1, n3 = counts(Xs)
        print(f'X={Xs:.0e}: {n1} primes p = 2 mod 3 (one ideal each), {n3} fully split (three each), '
              f'{int(((p <= Xs) & inert).sum())} inert: {n1 + 3*n3} degree-1 prime ideals')
    print(f'the unit eps = 1 + cbrt2 + cbrt4 = {eps:.9f}; its step in Phi, a = {A:.9f}')
    for Xs in (10**7, 10**8):
        n1, n3 = counts(Xs); N = n1 + 3*n3
        cu, cf, c2 = [], [], []
        for _ in range(200):
            u, f = draw(rng, n1, n3)
            iu = (u * C).astype(np.int64); jf = (f * C).astype(np.int64)
            cu.append(var1(iu, N)); cf.append(var1(jf, N)); c2.append(var2(iu, jf, N))
        q = lambda a: np.quantile(np.array(a), .025, axis=0)
        print(f'X={Xs:.0e} Var/mean control 2.5%:')
        print('   U   ' + '  '.join(f'K={K} {v:.3f}' for K, v in zip(KS, q(cu))))
        print('   Phi ' + '  '.join(f'K={K} {v:.3f}' for K, v in zip(KS, q(cf))))
        print('   2D  ' + '  '.join(f'K={g*g} {v:.3f}' for g, v in zip(GR, q(c2))))
    n1, n3 = counts(X); r, s, cr = [], [], []
    for _ in range(1000):
        u, f = draw(rng, n1, n3)
        r.append(float(np.median(eps ** (1.5 * u))))
        s.append(math.tan(math.pi * float(np.quantile(f, .25))))
        cr.append(float(np.corrcoef(u, f)[0, 1]))
    b = lambda a: f'{np.quantile(a, .005):.6f} to {np.quantile(a, .995):.6f}'
    print(f'X=1e+08, 1,000 samples, 99% bands:')
    print(f'   median of r = |sigma1|/|sigma2|: even in log r {eps**0.75:.6f}; band {b(r)}  (even in r itself {(1 + eps**1.5)/2:.6f})')
    print(f'   slope at Phi\'s lower quartile, tan(pi q1): the corner 1; band {b(s)}')
    print(f'   correlation of U and Phi: 0; band {b(cr)}')
