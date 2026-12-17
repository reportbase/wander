"""CLS run 1: class number 2, the dial on Z[sqrt(-5)] (plans/cls-plan.md).

Every element u + v sqrt(-5) sits at (u, v sqrt5). Principal prime ideals: (a, b), a^2 + 5b^2 = p. Non-principal: met
through a = (2, 1 + sqrt(-5)), the generator of a*p being (2x + y) + y sqrt(-5), norm 2p. The dial on the half turn
[0, pi): the bit is u < 0; the handover squares, (u^2 - 5v^2, 2uv), and turns back by -1 when v < 0. Integers only.
"""
import sys, time, math
import numpy as np
from gmpy2 import mpz
from multiprocessing import Pool
import mpmath

XMAX = 10**8
M = 12; C = 1 << M
KS = [16, 32, 64, 128, 256, 512, 1024]
def out(*a): print(*a); sys.stdout.flush()

def word(u, v):
    u = mpz(u); v = mpz(v); w = 0
    for _ in range(M):
        if u == 0 or v == 0: raise ValueError('edge')
        w = 2*w + (u < 0)
        u, v = u*u - 5*v*v, 2*u*v
        if v < 0: u, v = -u, -v
    return w

def chunk(pts): return np.array([word(u, v) for u, v in pts], np.int64)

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
    sieve = np.ones(2*XMAX + 2, bool); sieve[:2] = False
    for i in range(2, math.isqrt(2*XMAX + 1) + 1):
        if sieve[i]: sieve[i*i::i] = False
    P = {}
    # principal: a^2 + 5 b^2 = p <= X
    U, V = [], []
    for b in range(1, math.isqrt(XMAX // 5) + 1):
        a = np.arange(1, math.isqrt(max(XMAX - 5*b*b, 0)) + 1, dtype=np.int64)
        n = a*a + 5*b*b; k = sieve[n]
        U.append(a[k]); V.append(np.full(int(k.sum()), b, np.int64))
    P['principal'] = (np.concatenate(U), np.concatenate(V))
    # non-principal: (u^2 + 5 v^2)/2 = p <= X, u = v mod 2
    U, V = [], []
    for v in range(1, math.isqrt(2*XMAX // 5) + 1):
        u = np.arange(1 + ((v + 1) % 2 == 0 and 0 or 0), math.isqrt(max(2*XMAX - 5*v*v, 0)) + 1, dtype=np.int64)
        u = u[(u - v) % 2 == 0]
        n = (u*u + 5*v*v) // 2; k = (n >= 2) & sieve[n]
        U.append(u[k]); V.append(np.full(int(k.sum()), v, np.int64))
    P['non-principal'] = (np.concatenate(U), np.concatenate(V))
    primes = np.nonzero(sieve[:XMAX + 1])[0]
    out(f'points found: {time.time()-t0:.1f} s')

    res = {}
    for cls, (u, v) in P.items():
        out(f'\n=== {cls}')
        norm = u*u + 5*v*v; p = norm if cls == 'principal' else norm // 2
        resid = (1, 9) if cls == 'principal' else (3, 7)
        for Xs in (10**7, 10**8):
            nr = int(np.isin(primes[primes <= Xs] % 20, resid).sum()); npnt = int((p <= Xs).sum())
            out(f'C2 X={Xs:.0e}: {npnt} quadrant points, {nr} primes by residue, {len(np.unique(p[p <= Xs]))} distinct p: '
                f'{"equal" if npnt == nr == len(np.unique(p[p <= Xs])) else "DIFFER"}')
        res.setdefault('C2', []).append(len(u) == int(np.isin(primes % 20, resid).sum()))
        t0 = time.time()
        pts = list(zip(u.tolist(), v.tolist()))
        with Pool(4) as pool:
            W = np.concatenate(pool.map(chunk, [pts[i:i + 20000] for i in range(0, len(pts), 20000)]))
        out(f'the dial, 12 bits: {time.time()-t0:.1f} s; no edge met')
        sel = np.nonzero(p <= 10**6)[0]
        mbad = sum(word(-int(u[i]), int(v[i])) != C - 1 - W[i] for i in sel)
        out(f'mirrors dialled to 1e6: {len(sel)}, {mbad} not 4095 - w')
        mpmath.mp.dps = 50; s5 = mpmath.sqrt(5); bad = 0; t0 = time.time()
        sel = np.nonzero(p <= 10**7)[0]
        for i in sel:
            if int(mpmath.floor(C * mpmath.atan2(int(v[i]) * s5, int(u[i])) / mpmath.pi)) != W[i]: bad += 1
        flt = np.floor(C * np.arctan2(v * math.sqrt(5), u.astype(float)) / math.pi).astype(np.int64)
        out(f'C1: {len(sel)} words to 1e7 against 50 digits: {bad} differ ({time.time()-t0:.1f} s); float64 on all {len(W)}: {int((flt != W).sum())} differ')
        res.setdefault('C1', []).append(bad == 0 and mbad == 0)
        if cls == 'non-principal':
            uu = [mpz(x) for x in u.tolist()]; vv = [mpz(x) for x in v.tolist()]
            okc = all((a*a - 5*b*b) % 2 == 0 and ((a*a - 5*b*b)//2)**2 + 5*(a*b)**2 == ((a*a + 5*b*b)//2)**2 for a, b in zip(uu, vv))
            out(f'C3: every non-principal point squared is twice an element of norm p^2: {okc}')
            res['C3'] = okc
            t = v / ((u - v) / 2)     # x = (u - v)/2, y = v
            x = (u - v) // 2; tt = v[x != 0] / x[x != 0]
            out(f'   the form\'s own ratio t = y/x (x != 0): quartiles {np.quantile(tt, [.25, .5, .75]).round(5).tolist()}')
        out('bytes (the quadrant\'s 2,048 cells in 256 slots):')
        devs = []
        for Xs in (10**5, 10**6, 10**7):
            s = p <= Xs; c = np.bincount(W[s] >> 3, minlength=256); n = int(s.sum()); e = n / 256
            devs.append(float(np.max(np.abs(c - e)) / e))
            out(f'   X={Xs:.0e} N={n}: max |dev|/e {devs[-1]:.4f} (Poisson sd/e {1/math.sqrt(e):.4f})')
        res.setdefault('C4', []).append(devs[0] > devs[1] > devs[2])
        S = v / u
        q1, med = float(np.quantile(S, .25)), float(np.quantile(S, .5)); sh = float((u*u > 5*v*v).mean())
        out(f'C5: s lower quartile {q1:.6f} (heat 0.185242), median {med:.6f} (1/sqrt5 0.447214), share u^2 > 5v^2 {sh:.5f}')
        bands = {'principal': ((0.184473, 0.186007), (0.445710, 0.448740), (0.49892, 0.50107)),
                 'non-principal': ((0.184476, 0.186010), (0.445717, 0.448710), (0.49893, 0.50108))}[cls]
        res.setdefault('C5', []).append(all(lo <= x <= hi for x, (lo, hi) in zip((q1, med, sh), bands)))
        ctl = {'principal': {10**7: [0.339, 0.508, 0.704, 0.756, 0.826, 0.848, 0.895], 10**8: [0.386, 0.490, 0.642, 0.724, 0.791, 0.869, 0.906]},
               'non-principal': {10**7: [0.378, 0.505, 0.642, 0.734, 0.813, 0.879, 0.892], 10**8: [0.350, 0.515, 0.664, 0.759, 0.804, 0.840, 0.895]}}[cls]
        ok6 = True
        for Xs in (10**7, 10**8):
            s = p <= Xs; h = np.bincount(np.r_[W[s], C - 1 - W[s]], minlength=C).astype(float)
            vr = var_ratios(h, float(h.sum()))
            out(f'C6 X={Xs:.0e}: ' + '  '.join(f'K={K} {vr[K]:.3f}' + ('' if vr[K] < c else '(NOT below)') for K, c in zip(KS, ctl[Xs])))
            ok6 &= all(vr[K] < c for K, c in zip(KS, ctl[Xs]))
            res.setdefault('hist', {})[(cls, Xs)] = h
        res.setdefault('C6', []).append(ok6)
    for Xs in (10**7, 10**8):
        h = res['hist'][('principal', Xs)] + res['hist'][('non-principal', Xs)]
        vr = var_ratios(h, float(h.sum()))
        out(f'union X={Xs:.0e}: ' + '  '.join(f'K={K} {vr[K]:.3f}' for K in KS))
    out('\n' + '  '.join(f'{k}: {"held" if (all(v) if isinstance(v, list) else v) else "KILLED"}' for k, v in res.items() if k != 'hist'))
