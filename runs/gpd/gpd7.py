"""GPD run 7: the thinned lattice at depth (plans/gpd-plan.md, run 7).

Every primitive lattice point of the octant (a > b >= 1, gcd 1, norm <= X) with its mirror, 20-bit words from the
60-digit angle. T: the lattice thinned at random to the split primes' count and density profile in the norm (200
shells equal in ln norm), 20 draws; T_pred: the same without draws. L: the whole lattice. P: the split primes (no
inert), as run 6. Control: uniform angles, 20 draws. Run from runs/gpd/ (reads run 6's cached words).
"""
import sys, time, math, os
import numpy as np
from multiprocessing import Pool
from gpd6 import C, LS, hist, curve, iword, achunk, split, CACHE

XS = [10**5, 10**6, 10**7]
FLOOR = {10**5: 2048, 10**6: 16384, 10**7: 262144}
DRAWS = 20; SHELLS = 200

def out(*a):
    print(*a); sys.stdout.flush()

def i16(pairs):
    return np.array([iword(a, b, 16) for a, b in pairs], np.int64)

def whist(w, wt):
    return np.bincount(w, weights=wt, minlength=C) + np.bincount(C - 1 - w, weights=wt, minlength=C)

def winvar(h):
    """the variance across every offset of a window's sum of h, for each L"""
    cs = np.concatenate([[0.0], np.cumsum(np.concatenate([h, h]))]); idx = np.arange(C)
    return {L: float(np.var(cs[idx + L] - cs[idx])) for L in LS}

if __name__ == '__main__':
    XMAX = 10**7
    sieve = np.ones(XMAX + 1, bool); sieve[:2] = False
    for i in range(2, int(XMAX**0.5) + 1):
        if sieve[i]: sieve[i*i::i] = False
    A, B = [], []
    for a in range(2, math.isqrt(XMAX) + 1):
        if a*a >= XMAX: break
        bmax = min(a - 1, math.isqrt(XMAX - a*a))
        b = np.arange(1, bmax + 1, dtype=np.int64); k = np.gcd(b, a) == 1
        A.append(np.full(int(k.sum()), a, np.int64)); B.append(b[k])
    A = np.concatenate(A); B = np.concatenate(B); NORM = A*A + B*B; PR = sieve[NORM]
    del sieve
    out(f'{len(A)} primitive octant points to 1e7, {int(PR.sum())} of them split primes')

    cf = os.path.join(CACHE, 'lattice20.npy'); t0 = time.time()
    pairs = list(zip(A.tolist(), B.tolist()))
    if os.path.exists(cf) and len(np.load(cf)) == len(A):
        W = np.load(cf); out('lattice words from the cache')
    else:
        with Pool(4) as pool:
            W = np.concatenate(pool.map(achunk, split(pairs, 5000), chunksize=1))
        np.save(cf, W)
    out(f'lattice 20-bit words: {time.time()-t0:.0f} s; none within 1e-40 of an edge')

    z = np.load(os.path.join(CACHE, 'words20.npz')); W6r, W7r = z['W6'], z['W7']
    wp = W[PR]; np_ = NORM[PR]
    d7 = int(np.count_nonzero(wp != W7r)); d6 = int(np.count_nonzero(wp[np_ <= 10**6] != W6r))
    rs = np.random.default_rng(7).choice(len(A), 50000, replace=False)
    t0 = time.time()
    with Pool(4) as pool:
        I = np.concatenate(pool.map(i16, split([pairs[i] for i in rs], 1000), chunksize=1))
    d16 = int(np.count_nonzero((W[rs] >> 4) != I))
    out(f'V1: at the prime points against run 6: {d7} differ to 1e7, {d6} to 1e6 (the integer dial); 50,000 random '
        f'lattice points against the integer dial at 16 bits: {d16} differ ({time.time()-t0:.0f} s)')

    R = {}
    for X in XS:
        s = NORM <= X; w = W[s]; nrm = NORM[s]; isp = PR[s]
        edges = np.linspace(math.log(5), math.log(X) + 1e-9, SHELLS + 1)
        sh = np.clip(np.searchsorted(edges, np.log(nrm), side='right') - 1, 0, SHELLS - 1)
        lat = np.bincount(sh, minlength=SHELLS); pri = np.bincount(sh, weights=isp, minlength=SHELLS)
        qs = np.where(lat > 0, pri / np.maximum(lat, 1), 0.0); q = qs[sh]
        n = 2 * int(isp.sum())
        Pc, Lc = curve(hist(w[isp])), curve(hist(w))
        hq, hqq = whist(w, q), whist(w, q * (1 - q)); vq = winvar(hq)
        Tp = {L: (hqq.sum() * L / C + vq[L]) / (hq.sum() * L / C) for L in LS}
        Td, Cd = {L: [] for L in LS}, {L: [] for L in LS}
        for d in range(DRAWS):
            keep = np.random.default_rng(700 + d).random(len(w)) < q
            r = curve(hist(w[keep]))
            u = np.floor(C * np.random.default_rng(600 + d).uniform(0, 0.5, n // 2)).astype(np.int64)
            c = curve(hist(u))
            for L in LS: Td[L].append(r[L]); Cd[L].append(c[L])
        R[X] = dict(P=Pc, L=Lc, Tp=Tp, T={L: float(np.mean(v)) for L, v in Td.items()},
                    Tlo={L: float(np.percentile(v, 2.5)) for L, v in Td.items()},
                    ct={L: float(np.mean(v)) for L, v in Cd.items()},
                    se={L: float(np.std(v, ddof=1) / math.sqrt(DRAWS)) for L, v in Cd.items()},
                    qm=float(q.mean()), qe=float((q*q).sum() / q.sum()),
                    draw=float(hqq.sum()) / float(hq.sum()), n=n, nl=2 * len(w))
        out(f'X={X:.0e}: {2*len(w)} lattice points with mirrors, {n} primes; mean q {q.mean():.4f}, effective q '
            f'(sum q^2/sum q) {R[X]["qe"]:.4f}')

    out('\nOver the control, against K: P the primes, T the thinned lattice (mean of 20), T_pred, L the whole lattice')
    out('K          ' + ''.join(f'| X={X:.0e}: P      T      Tpred  L        m     ' for X in XS))
    for L in sorted(LS, reverse=True):
        row = f'{C//L:<10d} '
        for X in XS:
            r = R[X]; c = r['ct'][L]
            row += f'|        {r["P"][L]/c:.3f}  {r["T"][L]/c:.3f}  {r["Tp"][L]/c:.3f}  {r["L"][L]/c:<8.4g} {r["n"]*L/C:<6.3g}'
        out(row)

    out('\nAT THE FLOOR POINTS')
    v3, v4n, v5 = True, 0, []
    for X in XS:
        r = R[X]; L = C // FLOOR[X]; c = r['ct'][L]; p, t = r['P'][L] / c, r['T'][L] / c
        drawpart = r['draw']; latpart = r['Tp'][L] - drawpart
        out(f'X={X:.0e} K={FLOOR[X]}: P/ctl {p:.3f}, T/ctl {t:.3f} (2.5% {r["Tlo"][L]/c:.3f}), T_pred/ctl {r["Tp"][L]/c:.3f} '
            f'= draws {drawpart:.3f} + lattice {latpart:.3f} (before /ctl); L/ctl {r["L"][L]/c:.4f}; T - P {t-p:+.3f}; '
            f'(1 - T/ctl) ln X {(1-t)*math.log(X):.2f}')
        v3 = v3 and abs(t - p) <= 0.02; v4n += (t - p) > 0.04; v5.append((1 - t) * math.log(X))

    out('\nVERDICTS')
    out(f'V1: {"held" if d7 == 0 and d6 == 0 and d16 == 0 else "KILLED"}')
    dv = max(abs(R[X]['T'][L] - R[X]['Tp'][L]) for X in XS for L in LS)
    out(f'V2: largest |mean T - T_pred| {dv:.4f} (<= 0.005): {"held" if dv <= 0.005 else "KILLED"}')
    out(f'V3: T within 0.02 of P at all three: {"held" if v3 else "KILLED"}')
    out(f'V4: P more than 0.04 below T at {v4n} of 3 (>= 2): {"held" if v4n >= 2 else "KILLED"}')
    out(f'V5: (1 - T/ctl) ln X = {" ".join(f"{v:.2f}" for v in v5)} in [2.0, 3.5]: {"held" if all(2.0 <= v <= 3.5 for v in v5) else "KILLED"}')
    worst = max(abs(R[X]['ct'][L] - 1) / R[X]['se'][L] for X in XS for L in LS)
    out(f'V6: largest |ctl - 1| in its own standard errors {worst:.2f} (<= 4): {"held" if worst <= 4 else "KILLED"}')
