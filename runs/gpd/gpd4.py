"""GPD run 4: the lattice or the primes (plans/gpd-plan.md, run 4).

P: split prime ideals (no inert), words from run 2's cache (GPD_CACHE). L: every primitive lattice point, octant and
mirror. T: L thinned at random with probability c / ln(norm), c matching P's count. U: random angles.
12-bit dial words in exact integers; Var/mean on moving windows, K = 8..1024.
"""
import sys, time, math, os
import numpy as np
import mpmath
from multiprocessing import Pool
from gpd3 import word, dial_chunk, C, KS

CACHE = os.environ.get('GPD_CACHE', '/tmp/gpd-cache')

def out(*a):
    print(*a); sys.stdout.flush()

def ratio(w):
    h = (np.bincount(w, minlength=C) + np.bincount(C - 1 - w, minlength=C)).astype(float)
    N = h.sum(); cs = np.concatenate([[0.0], np.cumsum(np.concatenate([h, h]))]); idx = np.arange(C); r = {}
    for K in KS:
        L = C // K; cnt = cs[idx + L] - cs[idx]
        r[K] = float(np.var(cnt) / (N / K))
    return r

def words_of(A, B):
    pairs = list(zip(A.tolist(), B.tolist()))
    with Pool(4) as pool:
        return np.concatenate(pool.map(dial_chunk, [pairs[i:i+20000] for i in range(0, len(pairs), 20000)]))

def primitive_rows(X, a0=2):
    r = math.isqrt(X)
    for a in range(a0, r + 1):
        if a*a >= X: break
        bmax = min(a - 1, math.isqrt(X - a*a))
        b = np.arange(1, bmax + 1, dtype=np.int64)
        b = b[np.gcd(b, a) == 1]
        if len(b): yield a, b

if __name__ == '__main__':
    XMAX = 10**8
    t0 = time.time()
    sieve = np.ones(XMAX + 1, bool); sieve[:2] = False
    for i in range(2, int(XMAX**0.5) + 1):
        if sieve[i]: sieve[i*i::i] = False
    PA, PB = [], []
    for a in range(2, math.isqrt(XMAX) + 1):
        if a*a >= XMAX: break
        bmax = min(a - 1, math.isqrt(XMAX - a*a))
        b = np.arange(1, bmax + 1, dtype=np.int64); k = sieve[a*a + b*b]
        PA.append(np.full(int(k.sum()), a, np.int64)); PB.append(b[k])
    PA = np.concatenate(PA); PB = np.concatenate(PB); PN = PA*PA + PB*PB
    PW = np.load(os.path.join(CACHE, 'words12.npy')); assert len(PW) == len(PA)
    del sieve
    out(f'P: {len(PA)} octant split ideals to 1e8, words from the cache; {time.time()-t0:.1f} s')

    # L at 1e7
    X7 = 10**7
    t0 = time.time()
    LA, LB = [], []
    for a, b in primitive_rows(X7):
        LA.append(np.full(len(b), a, np.int64)); LB.append(b)
    LA = np.concatenate(LA); LB = np.concatenate(LB); LN = LA*LA + LB*LB
    LW = words_of(LA, LB)
    out(f'L: {len(LA)} primitive octant points to 1e7, words in {time.time()-t0:.1f} s')
    t0 = time.time(); mpmath.mp.dps = 50; q = mpmath.pi / 2; bad = 0
    for a, b, w in zip(LA.tolist(), LB.tolist(), LW.tolist()):
        if int(mpmath.floor(C * mpmath.atan2(b, a) / q)) != w: bad += 1
    out(f'M5 check: {len(LA)} words against the 50-digit angle: {bad} differ; {time.time()-t0:.1f} s')

    nP7 = int((PN <= X7).sum())
    inv = 1.0 / np.log(LN.astype(float)); c7 = nP7 / inv.sum(); pk7 = np.minimum(1.0, c7 * inv)
    out(f'T at 1e7: c = {c7:.4f} (q mean {pk7.mean():.4f}); P count {nP7}')

    res = {}
    res[('P', X7)] = ratio(PW[PN <= X7]); res[('P', XMAX)] = ratio(PW)
    res[('L', X7)] = ratio(LW)
    t0 = time.time()
    Tv = {K: [] for K in KS}; Uv7 = {K: [] for K in KS}; Uv8 = {K: [] for K in KS}
    for sd in range(200):
        g = np.random.default_rng(1000 + sd)
        rr = ratio(LW[g.random(len(LW)) < pk7])
        u7 = ratio(np.floor(C * g.uniform(0, 0.5, nP7)).astype(np.int64))
        u8 = ratio(np.floor(C * g.uniform(0, 0.5, len(PW))).astype(np.int64))
        for K in KS: Tv[K].append(rr[K]); Uv7[K].append(u7[K]); Uv8[K].append(u8[K])
    band = lambda v: (float(np.mean(v)), float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5)))
    T7 = {K: band(Tv[K]) for K in KS}; U7 = {K: band(Uv7[K]) for K in KS}; U8 = {K: band(Uv8[K]) for K in KS}
    out(f'200 draws of T and U: {time.time()-t0:.1f} s')

    # T at 1e8: one draw, words for the points kept
    t0 = time.time()
    s_inv = 0.0
    for a, b in primitive_rows(XMAX):
        s_inv += float((1.0 / np.log((a*a + b*b).astype(float))).sum())
    c8 = len(PW) / s_inv
    g = np.random.default_rng(7); TA, TB = [], []
    nL8 = 0
    for a, b in primitive_rows(XMAX):
        n = (a*a + b*b).astype(float); nL8 += len(b)
        k = g.random(len(b)) < np.minimum(1.0, c8 / np.log(n))
        if k.any(): TA.append(np.full(int(k.sum()), a, np.int64)); TB.append(b[k])
    TA = np.concatenate(TA); TB = np.concatenate(TB)
    out(f'T at 1e8: c = {c8:.4f}; {len(TA)} kept of {nL8} primitive octant points (P {len(PW)}); {time.time()-t0:.1f} s')
    t0 = time.time(); TW8 = words_of(TA, TB); res[('T', XMAX)] = ratio(TW8)
    out(f'  its words: {time.time()-t0:.1f} s')

    q7 = nP7 / len(LA)
    out('\nVar/mean (moving windows)')
    out('K      | X=1e7: P      L      T mean [2.5%, 97.5%]     (1-q)+qL  U mean [95%]          | X=1e8: P      T(1 draw)  U mean [95%]')
    for K in KS:
        out(f'{K:<6} | {res[("P",X7)][K]:.3f}  {res[("L",X7)][K]:.4f} {T7[K][0]:.3f} [{T7[K][1]:.3f}, {T7[K][2]:.3f}]   '
            f'{(1-q7)+q7*res[("L",X7)][K]:.3f}     {U7[K][0]:.3f} [{U7[K][1]:.3f}, {U7[K][2]:.3f}] | '
            f'{res[("P",XMAX)][K]:.3f}  {res[("T",XMAX)][K]:.3f}      {U8[K][0]:.3f} [{U8[K][1]:.3f}, {U8[K][2]:.3f}]')

    out('\nVERDICTS')
    K2 = KS[1:]
    m1a = [T7[K][0] for K in K2]
    m1b = [(res[('T', XMAX)][K], U8[K][1]*T7[K][0]/U7[K][0], U8[K][2]*T7[K][0]/U7[K][0]) for K in K2]
    ok1 = all(0.75 <= v <= 1.05 for v in m1a) and all(lo <= v <= hi for v, lo, hi in m1b)
    out(f'M1: T means at 1e7 {min(m1a):.3f} to {max(m1a):.3f} in [0.75, 1.05]; T at 1e8 inside the scaled U band at every K: '
        f'{all(lo <= v <= hi for v, lo, hi in m1b)}: {"held" if ok1 else "KILLED"}')
    m2a = all(res[('P', X7)][K] < T7[K][1] for K in K2)
    m2b = all(res[('P', XMAX)][K] < 0.75 * res[('T', XMAX)][K] for K in KS[3:])
    out(f'M2: P below T\'s 2.5% at 1e7 for every K=16..1024: {m2a}; P < 0.75 T at 1e8 for K=64..1024: {m2b} '
        f'(largest P/T at 1e8: {max(res[("P",XMAX)][K]/res[("T",XMAX)][K] for K in KS[3:]):.3f}): {"held" if m2a and m2b else "KILLED"}')
    m3 = all(res[('L', X7)][K] < res[('P', X7)][K] for K in KS[1:6])
    out(f'M3: L below P at 1e7 for K=16..256: {"held" if m3 else "KILLED"}')
    g4 = res[('L', X7)][256] / res[('L', X7)][16]; gp = res[('P', X7)][256] / res[('P', X7)][16]
    out(f'M4: L(256)/L(16) = {g4:.2f} (P {gp:.2f}) > 4: {"held" if g4 > 4 else "KILLED"}')
    out(f'M5: {bad} words differ, no edge: {"held" if bad == 0 else "KILLED"}')
