"""GPD run 3: the weighted count, the inert primes and error bars (plans/gpd-plan.md, run 3).

Same words as run 2 (12-bit dial words in exact integers for every split prime ideal of norm <= 1e8, first octant,
mirror 4095 - w). Powers of split ideals get the dial word of (a + bi)^r, turned into the first quadrant by a unit.
Five counts on moving windows: (a) plain, all prime ideals; (b) plain, no inert; (c) psi^prime, weight log Norm;
(d) psi with powers; (e) plain on the shell X/2 < Norm <= X. 200 control draws in the layout of (b).
"""
import sys, time, math, os
import numpy as np
from gmpy2 import mpz
from multiprocessing import Pool

XMAX = 10**8
M = 12; C = 1 << M
KS = [8, 16, 32, 64, 128, 256, 512, 1024]
XS = [10**7, 10**8]
CACHE = os.environ.get('GPD_CACHE', '/tmp/gpd-cache')

def out(*a):
    print(*a); sys.stdout.flush()

def word(a, b):
    a = mpz(a); b = mpz(b); w = 0
    for _ in range(M):
        if a == b: raise ValueError('edge')
        if b > a: w = 2*w + 1; a, b = 2*a*b, b*b - a*a
        else: w = 2*w; a, b = a*a - b*b, 2*a*b
    return w

def dial_chunk(pairs):
    return np.array([word(a, b) for a, b in pairs], np.int64)

def to_quadrant(x, y):
    """multiply by a unit so that x > 0, y >= 0 (the ideal's generator in the first quadrant)"""
    for _ in range(4):
        if x > 0 and y >= 0: return x, y
        x, y = -y, x
    raise ValueError

def ratios(h, norm):
    """Var over the moving windows divided by norm(K), for each K"""
    cs = np.concatenate([[0.0], np.cumsum(np.concatenate([h, h]))])
    idx = np.arange(C); r = {}
    for K in KS:
        L = C // K
        cnt = cs[idx + L] - cs[idx]
        r[K] = float(np.var(cnt) / norm(K))
    return r

if __name__ == '__main__':
    t0 = time.time()
    sieve = np.ones(XMAX + 1, bool); sieve[:2] = False
    for i in range(2, int(XMAX**0.5) + 1):
        if sieve[i]: sieve[i*i::i] = False
    r = int(XMAX**0.5)
    A, B = [], []
    for a in range(2, r + 1):
        if a*a >= XMAX: break
        bmax = min(a - 1, math.isqrt(XMAX - a*a))
        b = np.arange(1, bmax + 1, dtype=np.int64); k = sieve[a*a + b*b]
        A.append(np.full(int(k.sum()), a, np.int64)); B.append(b[k])
    A = np.concatenate(A); B = np.concatenate(B); NORM = A*A + B*B
    os.makedirs(CACHE, exist_ok=True)
    cf = os.path.join(CACHE, 'words12.npy')
    if os.path.exists(cf) and len(np.load(cf)) == len(A):
        W = np.load(cf); out(f'words from the cache {cf}')
    else:
        pairs = list(zip(A.tolist(), B.tolist()))
        with Pool(4) as pool:
            W = np.concatenate(pool.map(dial_chunk, [pairs[i:i+20000] for i in range(0, len(pairs), 20000)]))
        np.save(cf, W)
    out(f'{len(A)} split ideals in the octant, words ready: {time.time()-t0:.1f} s')

    ps = np.nonzero(sieve[:r + 1])[0]
    inert = ps[ps % 4 == 3].astype(np.int64)

    # powers of split ideals (octant generators; mirrors by 4095 - w)
    t0 = time.time()
    pw_w, pw_n, pw_wt = [], [], []
    for i in np.nonzero(NORM <= math.isqrt(XMAX))[0]:
        a, b, p = int(A[i]), int(B[i]), int(NORM[i])
        x, y = a, b; e = 1; pe = p
        while pe * p <= XMAX:
            x, y = x*a - y*b, x*b + y*a; e += 1; pe *= p
            qx, qy = to_quadrant(x, y)
            w = word(qx, qy)
            pw_w.append(w); pw_n.append(pe); pw_wt.append(math.log(p))
    pw_w = np.array(pw_w, np.int64); pw_n = np.array(pw_n, np.int64); pw_wt = np.array(pw_wt)
    ip_n, ip_wt = [], []
    for p in inert.tolist():
        pe = p*p*p*p
        while pe <= XMAX:
            ip_n.append(pe); ip_wt.append(2*math.log(p)); pe *= p*p
    ip_n = np.array(ip_n, np.int64); ip_wt = np.array(ip_wt)
    out(f'powers: {len(pw_w)} of split octant ideals (so {2*len(pw_w)} with mirrors), {len(ip_n)} of inert; {time.time()-t0:.1f} s')

    def hist(w, wt=None):
        h = np.bincount(w, weights=wt, minlength=C) + np.bincount(C - 1 - w, weights=wt, minlength=C)
        return h.astype(float)

    res = {}
    for X in XS:
        s = NORM <= X; w = W[s]; nrm = NORM[s].astype(float)
        ni_m = inert*inert <= X; ni = int(ni_m.sum()); iw = 2*np.log(inert[ni_m].astype(float))
        hb = hist(w); Nb = hb.sum()
        ha = hb.copy(); ha[0] += ni; Na = ha.sum()
        hc = hist(w, np.log(nrm)); hc[0] += iw.sum()
        ps_ = pw_n <= X; ips = ip_n <= X
        hd = hc + hist(pw_w[ps_], pw_wt[ps_]); hd[0] += ip_wt[ips].sum()
        sh = (NORM > X // 2) & s; he = hist(W[sh]); nis = int(((inert*inert > X // 2) & ni_m).sum()); he[0] += nis; Ne = he.sum()
        res[X] = dict(
            a=ratios(ha, lambda K: Na / K), b=ratios(hb, lambda K: Nb / K),
            c=ratios(hc, lambda K: X / K * math.log(X)), d=ratios(hd, lambda K: X / K * math.log(X)),
            e=ratios(he, lambda K: Ne / K), Na=Na, Nb=Nb, Ne=Ne, ni=ni, psi=hd.sum() / X, psip=hc.sum() / X,
            nb_oct=int(s.sum()))

    t0 = time.time(); ctl = {}
    for X in XS:
        n = res[X]['nb_oct']; vals = {K: [] for K in KS}
        for sd in range(200):
            u = np.random.default_rng(1 + sd).uniform(0, 0.5, n)
            hcw = hist(np.floor(C * u).astype(np.int64)); N = hcw.sum()
            rr = ratios(hcw, lambda K: N / K)
            for K in KS: vals[K].append(rr[K])
        ctl[X] = {K: (float(np.mean(v)), float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5)), float(np.std(v) / np.mean(v))) for K, v in vals.items()}
    out(f'control, 200 draws at each X: {time.time()-t0:.1f} s')

    for X in XS:
        R = res[X]; lx = math.log(X)
        out(f'\nX = {X:.0e}: prime ideals {int(R["Na"])} (inert {R["ni"]}); psi(X)/X {R["psi"]:.4f}, psi^prime(X)/X {R["psip"]:.4f}; shell N {int(R["Ne"])}')
        out('K      (a)plain  (b)no-inert  +-     (c)psi^pr (d)psi   (e)shell  RW 2lnK/lnX  RW(shell)  control mean [2.5%, 97.5%]')
        for K in KS:
            cm, lo, hi, rs = ctl[X][K]
            out(f'{K:<6} {R["a"][K]:.3f}     {R["b"][K]:.3f}       {rs*R["b"][K]:.3f}  {R["c"][K]:.3f}     {R["d"][K]:.3f}    '
                f'{R["e"][K]:.3f}     {min(1, 2*math.log(K)/lx):.3f}        {min(1, 2*math.log(K)/math.log(R["Ne"])):.3f}      '
                f'{cm:.3f} [{lo:.3f}, {hi:.3f}]')
        out('B in (2 ln K + B)/ln X:  (b) ' + ' '.join(f'{R["b"][K]*lx - 2*math.log(K):+.2f}' for K in KS))
        out('                         (d) ' + ' '.join(f'{R["d"][K]*lx - 2*math.log(K):+.2f}' for K in KS))
        out('(c) / ((a) (lnX-1)/lnX):     ' + ' '.join(f'{R["c"][K]/(R["a"][K]*(lx-1)/lx):.3f}' for K in KS))

    out('\nVERDICTS')
    R = res[10**8]; lx = math.log(10**8)
    j1 = [R['c'][K] / (R['a'][K] * (lx - 1) / lx) for K in KS[3:]]
    out(f'J1: (c)/((a)(lnX-1)/lnX), K=64..1024: {" ".join(f"{v:.3f}" for v in j1)} within 0.9-1.1: '
        f'{"held" if all(0.9 <= v <= 1.1 for v in j1) else "KILLED"}')
    out(f'J2: (d) at K=256 = {R["d"][256]:.3f} < 0.50: {"held" if R["d"][256] < 0.5 else "KILLED"}')
    j3 = max(abs(R['d'][K] - R['c'][K]) for K in KS)
    out(f'J3: max |(d)-(c)| = {j3:.4f} < 0.05: {"held" if j3 < 0.05 else "KILLED"}')
    j4 = [res[X]['a'][K] - res[X]['b'][K] for X in XS for K in KS[1:]]
    out(f'J4: (a)-(b), K=16..1024, both X: {min(j4):.3f} to {max(j4):.3f} in [0.03, 0.10]: {"held" if min(j4) >= 0.03 and max(j4) <= 0.10 else "KILLED"}')
    j5 = [ctl[X][K][0] for X in XS for K in KS[1:]]
    out(f'J5: control means, K=16..1024, both X: {min(j5):.3f} to {max(j5):.3f} in [0.9, 1.1]: {"held" if min(j5) >= 0.9 and max(j5) <= 1.1 else "KILLED"}')
    j6 = [(res[X]['b'][K], ctl[X][K][1]) for X in XS for K in KS[1:]]
    out(f'J6: (b) below the control 2.5% point at every K=16..1024, both X: {"held" if all(v < lo for v, lo in j6) else "KILLED"} '
        f'(largest (b)/2.5%-point {max(v/lo for v, lo in j6):.3f})')
