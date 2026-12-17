"""RQF run 1: Z[sqrt2] on the dial (plans/rqf-plan.md).

alpha = a + b sqrt2 is held as the pair (a, b); x = |alpha/alpha'| = alpha^2/|N(alpha)| for alpha > 0. Every test is
the sign of c + d sqrt2 for integers c, d: their common sign, or the sign of the larger of c^2 and 2 d^2. x >= eps^k
is the sign of alpha - eps^k |alpha'|, a pair of integers. The bit is
x >= eps; the handover squares alpha and, if x reaches eps^2, multiplies by sqrt2 - 1. No sqrt2, no logarithm, no pi.
"""
import sys, time, math
import numpy as np
from gmpy2 import mpz
from multiprocessing import Pool
import mpmath

XMAX = 10**8
M = 12; C = 1 << M
KS = [16, 32, 64, 128, 256, 512, 1024]
EPS = {0: (1, 0), 1: (1, 1), 2: (3, 2)}
def out(*a): print(*a); sys.stdout.flush()

def sgn(c, d):
    if c >= 0 and d >= 0: return 1 if (c or d) else 0
    if c <= 0 and d <= 0: return -1
    cc, dd = c*c, 2*d*d
    if cc > dd: return 1 if c > 0 else -1
    if dd > cc: return 1 if d > 0 else -1
    return 0

def cmp_x(a, b, k):
    """sign of x - eps^k, x = |alpha/alpha'|, alpha = a + b sqrt2 > 0: the sign of alpha - eps^k |alpha'|,
    with |alpha'| = s (a - b sqrt2), s its sign; eps^k (a - b sqrt2) is an integer pair"""
    s = sgn(a, -b)
    c, d = (a, -b) if k == 0 else (a - 2*b, a - b) if k == 1 else (3*a - 4*b, 2*a - 3*b)
    return sgn(a - s*c, b - s*d)

def word(a, b):
    a = mpz(a); b = mpz(b); w = 0
    assert sgn(a, b) > 0 and cmp_x(a, b, 0) >= 0 and cmp_x(a, b, 2) < 0
    for _ in range(M):
        t = cmp_x(a, b, 1)
        if t == 0: raise ValueError('edge')
        w = 2*w + (t > 0)
        a, b = a*a + 2*b*b, 2*a*b
        t2 = cmp_x(a, b, 2)
        if t2 == 0: raise ValueError('edge')
        if t2 > 0: a, b = -a + 2*b, a - b          # times (sqrt2 - 1)
    return w, max(a.bit_length(), b.bit_length())

def chunk(pts):
    r = np.empty(len(pts), np.int64); mb = 0
    for i, (a, b) in enumerate(pts):
        r[i], bl = word(a, b); mb = max(mb, bl)
    return r, mb

def var_ratios(h, N):
    cs = np.concatenate([[0], np.cumsum(np.concatenate([h, h]))])
    r = {}
    for K in KS:
        L = C // K; e = N / K
        cnt = cs[np.arange(C) + L] - cs[np.arange(C)]
        r[K] = float(np.mean((cnt - e)**2) / e)
    return r

def in_lower(a, b):
    a = mpz(a); b = mpz(b)
    return sgn(a, b) > 0 and cmp_x(a, b, 0) >= 0 and cmp_x(a, b, 1) < 0

if __name__ == '__main__':
    t0 = time.time()
    sieve = np.ones(XMAX + 1, bool); sieve[:2] = False
    for i in range(2, math.isqrt(XMAX) + 1):
        if sieve[i]: sieve[i*i::i] = False
    eps = 1 + math.sqrt(2); r2 = math.sqrt(2)
    amax = int(1.3 * math.sqrt(XMAX)) + 2; bmax = int(0.95 * math.sqrt(XMAX)) + 2
    A, B = [], []
    a = np.arange(-amax, amax + 1, dtype=np.int64)
    for b in range(-bmax, bmax + 1):
        al = a + b * r2
        n = np.abs(a*a - 2*b*b)
        k = (al > 0) & (n >= 3) & (n <= XMAX)   # the ramified sqrt2 (n = 2) left out, as the plan says
        k[k] = sieve[n[k]]
        x = np.where(k, al*al / np.maximum(n, 1), 0)
        k &= (x > 1 - 1e-9) & (x < eps + 1e-9)
        A.append(a[k]); B.append(np.full(int(k.sum()), b, np.int64))
    A = np.concatenate(A); B = np.concatenate(B)
    keep = np.array([in_lower(int(x), int(y)) for x, y in zip(A, B)])
    A, B = A[keep], B[keep]; P = np.abs(A*A - 2*B*B)
    primes = np.nonzero(sieve)[0]
    for Xs in (10**7, 10**8):
        nr = int(np.isin(primes[primes <= Xs] % 8, (1, 7)).sum()); s = P <= Xs
        out(f'R2 X={Xs:.0e}: {int(s.sum())} ideals in the lower half, {len(np.unique(P[s]))} distinct p, {nr} split primes: '
            f'{"equal" if int(s.sum()) == nr == len(np.unique(P[s])) else "DIFFER"}')
    R2 = len(A) == int(np.isin(primes % 8, (1, 7)).sum()) == len(np.unique(P))
    out(f'points: {time.time()-t0:.1f} s')

    t0 = time.time()
    pts = list(zip(A.tolist(), B.tolist()))
    with Pool(4) as pool:
        got = pool.map(chunk, [pts[i:i + 20000] for i in range(0, len(pts), 20000)])
    W = np.concatenate([g[0] for g in got]); mb = max(g[1] for g in got)
    out(f'the dial, 12 bits: {time.time()-t0:.1f} s; no edge met; largest integer at the last read {mb} bits')

    sel = np.nonzero(P <= 10**6)[0]; mbad = 0
    for i in sel:
        a, b = int(A[i]), int(B[i])
        c, d = a, -b                           # the conjugate a - b sqrt2
        c, d = c + 2*d, c + d                  # times eps: x moves into [eps, eps^2)
        if sgn(c, d) < 0: c, d = -c, -d
        if word(c, d)[0] != C - 1 - W[i]: mbad += 1
    out(f'conjugates dialled to 1e6: {len(sel)}, {mbad} not 4095 - w')

    mpmath.mp.dps = 50; s2 = mpmath.sqrt(2); le = 2 * mpmath.log(1 + s2); bad = 0; t0 = time.time()
    sel = np.nonzero(P <= 10**7)[0]
    for i in sel:
        a, b = int(A[i]), int(B[i])
        al = a + b*s2; ac = a - b*s2
        if int(mpmath.floor(C * mpmath.log(al / abs(ac)) / le)) != W[i]: bad += 1
    al = A + B*r2; ac = np.abs(A - B*r2)
    flt = np.floor(C * np.log(al / ac) / (2*math.log(eps))).astype(np.int64)
    out(f'R1: {len(sel)} words to 1e7 against 50-digit logarithms: {bad} differ ({time.time()-t0:.1f} s); float64 on all {len(W)}: {int((flt != W).sum())} differ')
    R1 = bad == 0 and mbad == 0

    Wall = np.r_[W, C - 1 - W]; Pall = np.r_[P, P]
    devs = []
    for Xs in (10**5, 10**6, 10**7):
        s = Pall <= Xs; c = np.bincount(Wall[s] >> 4, minlength=256); n = int(s.sum()); e = n / 256
        devs.append(float(np.max(np.abs(c - e)) / e))
        z = (c - e) / math.sqrt(e); j = int(np.argmax(np.abs(z)))
        out(f'bytes X={Xs:.0e} N={n}: max |dev|/e {devs[-1]:.4f} (Poisson sd/e {1/math.sqrt(e):.4f}), at slot {j} (z {z[j]:.2f})')
    R3 = devs[0] > devs[1] > devs[2]

    x = (A + B*r2)**2 / P
    med = float(np.median(x)); q1, q3 = np.quantile(x, [.25, .75])
    out(f'R4: lower half, median of x {med:.6f} (sqrt eps 1.553774; even in x 1.707107); quartiles {q1:.6f}, {q3:.6f} '
        f'(eps^1/4 {eps**.25:.6f}, eps^3/4 {eps**.75:.6f})')
    R4 = 1.552734 <= med <= 1.554814

    ctl = {10**7: [0.368, 0.510, 0.661, 0.741, 0.825, 0.862, 0.898], 10**8: [0.375, 0.529, 0.639, 0.728, 0.825, 0.886, 0.922]}
    R5 = True
    for Xs in (10**7, 10**8):
        s = Pall <= Xs; h = np.bincount(Wall[s], minlength=C).astype(float)
        vr = var_ratios(h, float(h.sum()))
        out(f'R5 X={Xs:.0e}: ' + '  '.join(f'K={K} {vr[K]:.3f}' + ('' if vr[K] < c else '(NOT below)') for K, c in zip(KS, ctl[Xs])))
        R5 &= all(vr[K] < c for K, c in zip(KS, ctl[Xs]))
    out('\n' + '  '.join(f'{k}: {"held" if v else "KILLED"}' for k, v in (('R1', R1), ('R2', R2), ('R3', R3), ('R4', R4), ('R5', R5))))
