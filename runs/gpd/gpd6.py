"""GPD run 6: deeper bits, a climb or a floor (plans/gpd-plan.md, run 6).

Split prime ideals of norm <= X with their mirrors (inert reported beside), 20-bit dial words (1,048,576 cells).
10^5 and 10^6: the integer dial itself. 10^7: the 60-digit angle, each checked against the integer dial's 16-bit word,
no angle within 1e-40 of an edge. Windows of L cells, L log-spaced 1..16384, moved over every offset. Control: uniform
angles in the same layout, 20 draws, its band its own (3 standard errors). Run from runs/gpd/.
"""
import sys, time, math, os
import numpy as np
import mpmath
from gmpy2 import mpz
from multiprocessing import Pool

M = 20; C = 1 << M
XS = [10**5, 10**6, 10**7]
LS = sorted({max(1, round(2 ** (k / 4))) for k in range(0, 57)})
CACHE = os.environ.get('GPD_CACHE', '/tmp/gpd-cache')
DRAWS = 20

def out(*a):
    print(*a); sys.stdout.flush()

def iword(a, b, m):
    a = mpz(a); b = mpz(b); w = 0
    for _ in range(m):
        if a == b: raise ValueError('edge')
        if b > a: w = 2*w + 1; a, b = 2*a*b, b*b - a*a
        else: w = 2*w; a, b = a*a - b*b, 2*a*b
    return w

def ichunk(args):
    pairs, m = args
    return np.array([iword(a, b, m) for a, b in pairs], np.int64)

def achunk(pairs):
    mpmath.mp.dps = 60; q = mpmath.pi / 2; ws = []; near = mpmath.mpf(10) ** -40
    for a, b in pairs:
        f = C * mpmath.atan2(b, a) / q; w = int(mpmath.floor(f))
        if f - w < near or w + 1 - f < near: raise ValueError(f'edge at {a},{b}')
        ws.append(w)
    return np.array(ws, np.int64)

def split(lst, n):
    return [lst[i:i+n] for i in range(0, len(lst), n)]

def hist(w, ni=0):
    h = (np.bincount(w, minlength=C) + np.bincount(C - 1 - w, minlength=C)).astype(float); h[0] += ni; return h

def curve(h):
    N = h.sum(); cs = np.concatenate([[0.0], np.cumsum(np.concatenate([h, h]))]); idx = np.arange(C); r = {}
    for L in LS:
        cnt = cs[idx + L] - cs[idx]
        r[L] = float(np.var(cnt) / (N * L / C))
    return r

def cross(r, level):
    Ls = sorted(r, reverse=True)
    for L0, L1 in zip(Ls, Ls[1:]):
        if r[L0] < level <= r[L1]:
            k0, k1 = math.log(C / L0), math.log(C / L1)
            return math.exp(k0 + (level - r[L0]) * (k1 - k0) / (r[L1] - r[L0]))
    return None

if __name__ == '__main__':
    XMAX = 10**8   # enumerate as run 5 did, so the order matches its cached words
    sieve = np.ones(XMAX + 1, bool); sieve[:2] = False
    for i in range(2, int(XMAX**0.5) + 1):
        if sieve[i]: sieve[i*i::i] = False
    A, B = [], []
    for a in range(2, math.isqrt(XMAX) + 1):
        if a*a >= XMAX: break
        bmax = min(a - 1, math.isqrt(XMAX - a*a))
        b = np.arange(1, bmax + 1, dtype=np.int64); k = sieve[a*a + b*b]
        A.append(np.full(int(k.sum()), a, np.int64)); B.append(b[k])
    A = np.concatenate(A); B = np.concatenate(B); NORM = A*A + B*B
    ps = np.nonzero(sieve[:math.isqrt(XMAX) + 1])[0]; inert = ps[ps % 4 == 3].astype(np.int64)
    del sieve
    W14 = np.load(os.path.join(CACHE, 'words14.npy')); assert len(W14) == len(A)

    s6, s7 = NORM <= 10**6, NORM <= 10**7
    pairs6 = list(zip(A[s6].tolist(), B[s6].tolist())); pairs7 = list(zip(A[s7].tolist(), B[s7].tolist()))
    cf = os.path.join(CACHE, 'words20.npz')
    t0 = time.time()
    if os.path.exists(cf):
        z = np.load(cf); W6, W7, I16 = z['W6'], z['W7'], z['I16']; out('words from the cache')
    else:
        with Pool(4) as pool:
            W6 = np.concatenate(pool.map(ichunk, [(c, M) for c in split(pairs6, 500)], chunksize=1))
            out(f'{len(W6)} integer 20-bit words to 1e6: {time.time()-t0:.0f} s; no edge met'); t1 = time.time()
            W7 = np.concatenate(pool.map(achunk, split(pairs7, 5000), chunksize=1))
            out(f'{len(W7)} angle 20-bit words to 1e7: {time.time()-t1:.0f} s; none within 1e-40 of an edge'); t1 = time.time()
            I16 = np.concatenate(pool.map(ichunk, [(c, 16) for c in split(pairs7, 5000)], chunksize=1))
            out(f'{len(I16)} integer 16-bit words to 1e7: {time.time()-t1:.0f} s')
        np.savez(cf, W6=W6, W7=W7, I16=I16)
    d14 = int(np.count_nonzero((W6 >> 6) != W14[s6]))
    d16 = int(np.count_nonzero((W7 >> 4) != I16))
    d67 = int(np.count_nonzero(W7[:len(W6)] != W6))
    out(f'T1: integer words to 1e6 cut to 14 bits against run 5: {d14} differ; angle words to 1e7 cut to 16 bits against '
        f'the integer dial: {d16} differ; angle against integer 20-bit words to 1e6: {d67} differ')

    P, Pi, CT, SD, M_ = {}, {}, {}, {}, {}
    for X in XS:
        sel = NORM[s7] <= X; w = W7[sel] if X > 10**6 else W6[NORM[s6] <= X]
        ni = int((inert*inert <= X).sum()); n = 2 * len(w)
        P[X] = curve(hist(w)); Pi[X] = curve(hist(w, ni))
        cv = {L: [] for L in LS}
        for sd in range(DRAWS):
            u = np.floor(C * np.random.default_rng(600 + sd).uniform(0, 0.5, len(w))).astype(np.int64)
            rr = curve(hist(u))
            for L in LS: cv[L].append(rr[L])
        CT[X] = {L: float(np.mean(v)) for L, v in cv.items()}
        SD[X] = {L: float(np.std(v, ddof=1) / math.sqrt(DRAWS)) for L, v in cv.items()}
        M_[X] = {L: n * L / C for L in LS}
        out(f'X={X:.0e}: {n} split ideals with mirrors, {ni} inert (left out of the main count)')

    out('\nP/ctl against K (no inert; m the window\'s mean count; with inert beside)')
    out('K          ' + ''.join(f'| X={X:.0e}: P/ctl  ctl    m        incl.inert ' for X in XS))
    for L in sorted(LS, reverse=True):
        out(f'{C//L:<10d} ' + ''.join(f'|         {P[X][L]/CT[X][L]:.3f}  {CT[X][L]:.3f}  {M_[X][L]:<8.3g} {Pi[X][L]/CT[X][L]:.3f}      ' for X in XS))

    out('\nCROSSINGS of P/ctl (no inert)')
    for X in XS:
        rat = {L: P[X][L] / CT[X][L] for L in LS}; parts = []
        for lv in (0.85, 0.9, 0.95):
            k = cross(rat, lv)
            parts.append(f'{lv}: ' + (f'K {k:.0f} (K/sqrtX {k/math.sqrt(X):.1f}, m {2*np.count_nonzero(NORM[s7] <= X)/k:.3g})' if k else 'not reached'))
        out(f'X={X:.0e}: ' + '; '.join(parts))

    out('\nVERDICTS')
    out(f'T1: {"held" if d14 == 0 and d16 == 0 and d67 == 0 else "KILLED"}')
    worst = max(abs(CT[X][L] - 1) / SD[X][L] for X in XS for L in LS)
    out(f'T2: largest |ctl - 1| in its own standard errors: {worst:.2f} (<= 3): {"held" if worst <= 3 else "KILLED"}')
    v, m = P[10**5][1], M_[10**5][1]
    out(f'T3: 1e5, K={C}: Var/mean {v:.5f}, 1 - m {1-m:.5f}, differ {abs(v-(1-m)):.5f}: {"held" if abs(v-(1-m)) <= 0.002 else "KILLED"}')
    L4 = C // 262144; r4 = P[10**7][L4] / CT[10**7][L4]
    out(f'T4: 1e7, K=262144 (m {M_[10**7][L4]:.2f}): P/ctl {r4:.3f} in [0.88, 1.05]: {"held" if 0.88 <= r4 <= 1.05 else "KILLED"}')
    out(f'T5: the same in [0.72, 0.86]: {"held" if 0.72 <= r4 <= 0.86 else "KILLED"}')
    L6 = C // 16384; ref = {10**5: 0.800, 10**6: 0.802, 10**7: 0.842}
    r6 = {X: P[X][L6] / CT[X][L6] for X in XS}
    out(f'T6: K=16384: ' + ' '.join(f'{r6[X]:.3f} (run 5 {ref[X]})' for X in XS) +
        f': {"held" if all(abs(r6[X]-ref[X]) <= 0.03 for X in XS) else "KILLED"}')
