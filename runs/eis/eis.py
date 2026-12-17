"""EIS run 1: the Eisenstein primes on the dial (plans/eis-plan.md).

Z[omega], omega = (-1 + i sqrt3)/2. a + b omega sits at (a - b/2, b sqrt3/2). One ideal is one point of the sector
0 <= b < a (arg in [0, pi/3)). The read: b against a - b (the middle line a = 2b, arg pi/6). The handover: square,
(a + b w)^2 = (a^2 - b^2) + (2ab - b^2) w, then, if the read said upper, turn back by the unit -w:
-w (c + d w) = d + (d - c) w. Integers only: no sqrt3, no root, no pi.
"""
import sys, time, math
import numpy as np
from gmpy2 import mpz
from multiprocessing import Pool
import mpmath

XMAX = 10**8
M = 12; C = 1 << M
KS = [16, 32, 64, 128, 256, 512, 1024]

def out(*a):
    print(*a); sys.stdout.flush()

def word(a, b):
    a = mpz(a); b = mpz(b); w = 0
    for _ in range(M):
        u = a - b
        if b == u: raise ValueError('edge')
        hi = b > u
        w = 2*w + hi
        a, b = a*a - b*b, 2*a*b - b*b
        if hi: a, b = b, b - a
        # stay in the sector: 0 <= b < a
        if not (0 <= b < a): raise ValueError('left the sector')
    return w, max(a.bit_length(), b.bit_length())

def chunk(pairs):
    res = np.empty(len(pairs), np.int64); mb = 0
    for i, (a, b) in enumerate(pairs):
        res[i], bl = word(a, b); mb = max(mb, bl)
    return res, mb

def var_ratios(h, N):
    cs = np.concatenate([[0], np.cumsum(np.concatenate([h, h]))])
    r = {}
    for K in KS:
        L = C // K; e = N / K
        cnt = cs[np.arange(C) + L] - cs[np.arange(C)]
        r[K] = float(np.mean((cnt - e)**2) / e)
    return r

if __name__ == '__main__':
    t0 = time.time()
    sieve = np.ones(XMAX + 1, bool); sieve[:2] = False
    for i in range(2, int(XMAX**0.5) + 1):
        if sieve[i]: sieve[i*i::i] = False
    A, B = [], []
    amax = math.isqrt(4 * XMAX // 3) + 2
    for a in range(2, amax + 1):
        b = np.arange(1, a, dtype=np.int64)
        n = a*a - a*b + b*b
        k = (n <= XMAX) & (2*b < a)          # the lower half; the upper half is its mirror
        k[k] = sieve[n[k]]
        if k.any():
            A.append(np.full(int(k.sum()), a, np.int64)); B.append(b[k])
    A = np.concatenate(A); B = np.concatenate(B); NORM = A*A - A*B + B*B
    out(f'split ideals in the lower half-sector, norm <= {XMAX}: {len(A)} (so {2*len(A)} in the sector); '
        f'primes p = 1 mod 3 to X: {int(np.count_nonzero(sieve[1::3][: (XMAX - 1)//3 + 1]))}; {time.time()-t0:.1f} s')
    ps = np.nonzero(sieve[:math.isqrt(XMAX) + 1])[0]
    inert = ps[ps % 3 == 2]                   # norm q^2, at arg 0

    t0 = time.time()
    pairs = list(zip(A.tolist(), B.tolist()))
    with Pool(4) as pool:
        got = pool.map(chunk, [pairs[i:i + 20000] for i in range(0, len(pairs), 20000)])
    W = np.concatenate([g[0] for g in got]); maxbits = max(g[1] for g in got)
    out(f'the dial, 12 bits, exact: {time.time()-t0:.1f} s; no edge met; largest integer at the last read {maxbits} bits')

    # the mirror (a, a - b): its word must be 4095 - w; checked by dialling it directly to norm 1e6
    sel = np.nonzero(NORM <= 10**6)[0]
    mbad = sum(word(int(A[i]), int(A[i] - B[i]))[0] != C - 1 - W[i] for i in sel)
    out(f'the exchange: {len(sel)} mirrors dialled directly to 1e6, {mbad} differ from 4095 - w')
    Aall = np.r_[A, A]; Ball = np.r_[B, A - B]; Wall = np.r_[W, C - 1 - W]; Nall = np.r_[NORM, NORM]

    t0 = time.time(); mpmath.mp.dps = 50; q = mpmath.pi / 3; s3 = mpmath.sqrt(3); bad = 0
    sel = np.nonzero(Nall <= 10**7)[0]
    for i in sel:
        a, b = int(Aall[i]), int(Ball[i])
        if int(mpmath.floor(C * mpmath.atan2(b * s3 / 2, a - mpmath.mpf(b) / 2) / q)) != Wall[i]: bad += 1
    out(f'E1: {len(sel)} words to 1e7 against the angle at 50 digits: {bad} differ; {time.time()-t0:.1f} s')
    flt = np.floor(C * np.arctan2(Ball * math.sqrt(3) / 2, Aall - Ball / 2) / (math.pi / 3)).astype(np.int64)
    out(f'float64 angle: {int(np.count_nonzero(flt != Wall))} of {len(Wall)} words differ from the dial')

    out('\nTHE BYTES (first 8 bits, 256 slots)')
    devs = []
    for Xs in (10**5, 10**6, 10**7):
        s = Nall <= Xs; byte = Wall[s] >> 4
        c = np.bincount(byte, minlength=256); n = int(s.sum()); e = n / 256
        dev = float(np.max(np.abs(c - e)) / e); devs.append(dev)
        chi = float(((c - e)**2 / e).sum())
        out(f'X={Xs:>9}: N={n:>7}  max |dev|/e {dev:.4f}  (Poisson sd/e {1/math.sqrt(e):.4f})  chi2 {chi:.1f} on 255')
    out(f'E2: {devs[0]:.4f} > {devs[1]:.4f} > {devs[2]:.4f}: {"held" if devs[0] > devs[1] > devs[2] else "KILLED"}')
    s7 = Nall <= 10**7
    for k in range(1, 8):
        out(f'   bit {k+1}: share of ones {float(((Wall[s7] >> (M - 1 - k)) & 1).mean()):.5f}')

    out('\nTHE STAGE IN THE LATTICE\'S OWN RATIO, s = b/(a - b)')
    S = Ball / (Aall - Ball)
    q1 = float(np.quantile(S, 0.25)); med = float(np.quantile(S, 0.5)); q3 = float(np.quantile(S, 0.75))
    N8 = len(S); rng = np.random.default_rng(20261217)
    th = rng.beta(N8 // 4, N8 + 1 - N8 // 4, 200) * (math.pi / 3)        # the lower quartile of N8 even directions
    t = np.tan(th); sq = 2*t / (math.sqrt(3) - t)
    out(f'N {N8}: lower quartile {q1:.5f} (heat 1/(1+s+s^2): {(math.sqrt(3)-1)/2:.5f}; plain Cauchy: {math.sqrt(2)-1:.5f}); '
        f'median {med:.5f}; upper quartile {q3:.5f} (heat {math.sqrt(3)+1:.5f})')
    out(f'   control: the quartile of {N8} even directions, 200 samples: 2.5% {np.quantile(sq,.025):.5f}, 97.5% {np.quantile(sq,.975):.5f}')
    e3 = abs(q1 - (math.sqrt(3)-1)/2) <= 0.003 and abs(q1 - (math.sqrt(2)-1)) > 0.003
    out(f'E3: {"held" if e3 else "KILLED"}')
    # the heat checked as a law: the share below the heat's equal-heat edges for K = 8 (edges at arg j pi/24)
    edges = [2*math.tan(j*math.pi/24) / (math.sqrt(3) - math.tan(j*math.pi/24)) for j in range(1, 8)]
    out('   shares below the heat\'s eighths: ' + ' '.join(f'{float((S < x).mean()):.4f}' for x in edges))

    out('\nTHE VARIANCE (moving windows of 4096/K cells; split and inert ideals); control 200 samples')
    E4 = True
    for Xs in (10**7, 10**8):
        s = Nall <= Xs; ni = int(np.count_nonzero(inert.astype(np.int64)**2 <= Xs))
        h = np.bincount(Wall[s], minlength=C).astype(float); h[0] += ni; N = float(h.sum())
        vr = var_ratios(h, N)
        half = int(s.sum()) // 2; ctl = {K: [] for K in KS}
        for _ in range(200):
            c = rng.integers(0, C // 2, half)
            hc = np.bincount(np.r_[c, C - 1 - c], minlength=C).astype(float); hc[0] += ni
            for K, v in var_ratios(hc, N).items(): ctl[K].append(v)
        out(f'X={Xs:.0e} N={int(N)} (inert {ni})')
        for K in KS:
            lo, hi = np.quantile(ctl[K], [0.025, 0.975]); rw = min(1, 2*math.log(K)/math.log(Xs))
            ok = vr[K] < lo; E4 &= ok
            out(f'   K={K:5d}  Var/mean {vr[K]:.3f}   control [{lo:.3f}, {hi:.3f}]  {"below" if ok else "NOT below"}   RW min(1, 2lnK/lnX) {rw:.3f}')
        if Xs == 10**8: v256 = vr[256]
    out(f'E4: {"held" if E4 else "KILLED"}')
    out(f'E5: K=256, X=1e8: {v256:.3f} against the Gaussian 0.361, |diff| {abs(v256-0.361):.3f}: {"held" if abs(v256-0.361) <= 0.10 else "KILLED"}')
