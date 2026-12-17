"""GPD run 2: the Gaussian primes' angle variance against Rudnick and Waxman's Conjecture 1.2 (plans/gpd-plan.md).

Every prime ideal of Z[i] of norm <= X (split a + bi, a, b >= 1, a != b; inert p = 3 mod 4 with p^2 <= X at angle 0;
1 + i left out, on the corner). Each split ideal in the first octant gets a 12-bit dial word in exact integers (the read
b >= a, the handover squaring a + bi); its mirror is 4095 - w. Windows of 4096/K cells moved over all 4096 offsets.
"""
import sys, time, math
import numpy as np
import gmpy2
from gmpy2 import mpz
from multiprocessing import Pool
import mpmath

XMAX = 10**8
M = 12; C = 1 << M
KS = [8, 16, 32, 64, 128, 256, 512, 1024]
XS = [10**6, 10**7, 10**8]

def out(*a):
    print(*a); sys.stdout.flush()

def dial_chunk(pairs):
    res = np.empty(len(pairs), np.int64)
    for i, (a, b) in enumerate(pairs):
        a = mpz(a); b = mpz(b); w = 0
        for _ in range(M):
            if a == b: raise ValueError('edge')
            if b > a: w = 2*w + 1; a, b = 2*a*b, b*b - a*a
            else: w = 2*w; a, b = a*a - b*b, 2*a*b
        res[i] = w
    return res

def var_ratios(h, N):
    """moving-window and fixed-partition Var/mean for each K, from the 4096-cell histogram"""
    cs = np.concatenate([[0], np.cumsum(np.concatenate([h, h]))])
    r = {}
    for K in KS:
        L = C // K; e = N / K
        cnt = cs[np.arange(C) + L] - cs[np.arange(C)]
        mv = float(np.mean((cnt - e)**2) / e)
        fx = float(np.mean((cnt[::L] - e)**2) / e)
        r[K] = (mv, fx)
    return r

if __name__ == '__main__':
    t0 = time.time()
    sieve = np.ones(XMAX + 1, bool); sieve[:2] = False
    for i in range(2, int(XMAX**0.5) + 1):
        if sieve[i]: sieve[i*i::i] = False
    A, B = [], []
    r = int(XMAX**0.5)
    for a in range(2, r + 1):
        bmax = min(a - 1, int(math.isqrt(XMAX - a*a))) if a*a < XMAX else 0
        if bmax < 1: continue
        b = np.arange(1, bmax + 1, dtype=np.int64)
        n = a*a + b*b
        k = sieve[n]
        A.append(np.full(int(k.sum()), a, np.int64)); B.append(b[k])
    A = np.concatenate(A); B = np.concatenate(B); NORM = A*A + B*B
    out(f'split ideals in the first octant, norm <= {XMAX}: {len(A)} (so {2*len(A)} in the quadrant); {time.time()-t0:.1f} s')
    ps = np.nonzero(sieve[:r + 1])[0]
    inert = ps[ps % 4 == 3]

    t0 = time.time()
    pairs = list(zip(A.tolist(), B.tolist()))
    chunks = [pairs[i:i + 20000] for i in range(0, len(pairs), 20000)]
    with Pool(4) as pool:
        W = np.concatenate(pool.map(dial_chunk, chunks))
    out(f'the dial, 12 bits, exact: {time.time()-t0:.1f} s; no edge met')

    t0 = time.time(); mpmath.mp.dps = 50; q = mpmath.pi / 2; bad = 0
    sel = np.nonzero(NORM <= 10**7)[0]
    for i in sel:
        if int(mpmath.floor(C * mpmath.atan2(int(B[i]), int(A[i])) / q)) != W[i]: bad += 1
    out(f'H6 check, X <= 1e7: {len(sel)} words against mpmath at 50 digits: {bad} differ; {time.time()-t0:.1f} s')

    rng = np.random.default_rng(1)
    res, ctl = {}, {}
    out('\nVar/mean, moving window (fixed partition in brackets); control (random) after the bar')
    out('X        N          ' + ' '.join(f'K={K:<14}' for K in KS))
    for X in XS:
        s = NORM <= X
        w = W[s]
        ni = int(np.count_nonzero(inert.astype(np.int64)**2 <= X))
        h = np.bincount(w, minlength=C) + np.bincount(C - 1 - w, minlength=C)
        h[0] += ni
        N = int(h.sum())
        res[X] = (N, var_ratios(h, N))
        u = rng.uniform(0, 0.5, len(w)); cw = np.floor(C * u).astype(np.int64)
        hc = np.bincount(cw, minlength=C) + np.bincount(C - 1 - cw, minlength=C); hc[0] += ni
        ctl[X] = var_ratios(hc, N)
        out(f'{X:<8.0e} {N:<10} ' + ' '.join(f'{res[X][1][K][0]:.3f} ({res[X][1][K][1]:.3f})  ' for K in KS))
        out(f'{"":8} {"control":<10} ' + ' '.join(f'{ctl[X][K][0]:.3f} ({ctl[X][K][1]:.3f})  ' for K in KS))

    out('\nRW leading form, min(1, 2 ln K / ln N) and min(1, 2 ln K / ln X); B fitted as (2 ln K + B)/ln X (moving window)')
    for X in XS:
        N = res[X][0]
        out(f'X={X:.0e} N={N} sqrt(N)={math.sqrt(N):.0f}')
        for K in KS:
            mv = res[X][1][K][0]
            out(f'   K={K:<5} measured {mv:.3f}  RW(lnN) {min(1, 2*math.log(K)/math.log(N)):.3f}  '
                f'RW(lnX) {min(1, 2*math.log(K)/math.log(X)):.3f}  B {mv*math.log(X) - 2*math.log(K):+.2f}')

    out('\nVERDICTS')
    X = 10**8
    ks = KS[:6]; y = [res[X][1][K][0] for K in ks]; lk = [math.log(K) for K in ks]
    slope = float(np.polyfit(lk, y, 1)[0])
    rises = y[-1] > y[0]
    out(f'H1: slope in ln K over K=8..256 at 1e8 = {slope:.4f} (RW 2/lnX {2/math.log(X):.4f}, 2/lnN {2/math.log(res[X][0]):.4f}); '
        f'rises {rises}: {"held" if 0.08 <= slope <= 0.15 and rises else "KILLED"}')
    mx = max(res[X][1][K][0] for K in KS)
    out(f'H2: max Var/mean over K=8..1024 at 1e8 = {mx:.3f} < 0.8: {"held" if mx < 0.8 else "KILLED"}')
    v = res[X][1][256][0]
    out(f'H3: K=256 at 1e8 = {v:.3f} in [0.30, 0.50]: {"held" if 0.30 <= v <= 0.50 else "KILLED"}')
    g7 = 2*math.log(256)/math.log(1e7) - res[10**7][1][256][0]; g8 = 2*math.log(256)/math.log(1e8) - v
    out(f'H4: gap at K=256, 1e7 {g7:.3f}, 1e8 {g8:.3f}: {"held" if g8 < g7 else "KILLED"}')
    cv = [ctl[X][K][0] for X in XS for K in KS]
    out(f'H5: control range {min(cv):.3f} to {max(cv):.3f} in [0.85, 1.15]: {"held" if min(cv) >= 0.85 and max(cv) <= 1.15 else "KILLED"}')
    out(f'H6: {bad} words differ, no edge: {"held" if bad == 0 else "KILLED"}')
