"""GPD run 8: the sieve (plans/gpd-plan.md, run 8).

The primitive lattice points of run 7 with their cached 20-bit words. S_z keeps a point when its norm has no prime
factor <= z other than the norm itself (so a prime norm is never removed by its own factor, and z = sqrt X leaves
exactly the split primes). Survivors are thinned at random to the split primes' count and profile in the norm (200
shells equal in ln norm), 20 draws. Run from runs/gpd/ (reads run 7's lattice20.npy).
"""
import sys, math, os
import numpy as np
from gpd6 import C, LS, hist, curve, CACHE

XS = [10**5, 10**6, 10**7]
FLOOR = {10**5: 2048, 10**6: 16384, 10**7: 262144}
T7 = {10**5: 0.954, 10**6: 0.961, 10**7: 0.969}
ZS = [2, 10, 100, 1000]
DRAWS = 20; SHELLS = 200

def out(*a):
    print(*a); sys.stdout.flush()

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
    W = np.load(os.path.join(CACHE, 'lattice20.npy')); assert len(W) == len(A)
    smallp = np.nonzero(sieve[:math.isqrt(XMAX) + 1])[0]
    del sieve

    def survivors(nrm, z):
        keep = np.ones(len(nrm), bool)
        for p in smallp[smallp <= z]:
            keep &= ~((nrm % p == 0) & (nrm != p))
        return keep

    R = {}; w1 = True
    for X in XS:
        s = NORM <= X; w = W[s]; nrm = NORM[s]; isp = PR[s]; n = 2 * int(isp.sum())
        edges = np.linspace(math.log(5), math.log(X) + 1e-9, SHELLS + 1)
        sh = np.clip(np.searchsorted(edges, np.log(nrm), side='right') - 1, 0, SHELLS - 1)
        pri = np.bincount(sh, weights=isp, minlength=SHELLS)
        P = curve(hist(w[isp]))
        ct = {L: [] for L in LS}
        for d in range(DRAWS):
            u = np.floor(C * np.random.default_rng(600 + d).uniform(0, 0.5, n // 2)).astype(np.int64)
            c = curve(hist(u))
            for L in LS: ct[L].append(c[L])
        cm = {L: float(np.mean(v)) for L, v in ct.items()}
        se = {L: float(np.std(v, ddof=1) / math.sqrt(DRAWS)) for L, v in ct.items()}
        zr = math.isqrt(X); S, info = {}, {}
        for z in ZS + [zr]:
            sv = survivors(nrm, z)
            lat = np.bincount(sh, weights=sv, minlength=SHELLS)
            qs = np.where(lat > 0, pri / np.maximum(lat, 1), 0.0); q = qs[sh] * sv
            info[z] = (float(sv.mean()), float(q[sv].mean()), float(qs.max()))
            if z == zr:
                exact = bool(np.array_equal(sv, isp)) and float(qs[lat > 0].min()) == 1.0
                Sz = curve(hist(w[sv]))
                dmax = max(abs(Sz[L] - P[L]) for L in LS)
                w1 = w1 and exact and dmax <= 1e-9
                out(f'X={X:.0e}: z = sqrt X = {zr}: survivors are the split primes: {exact}; largest |S - P| {dmax:.1e}')
                S[z] = Sz
                continue
            acc = {L: [] for L in LS}
            for d in range(DRAWS):
                keep = np.random.default_rng(800 + 10*d + ZS.index(z)).random(len(w)) < q
                r = curve(hist(w[keep]))
                for L in LS: acc[L].append(r[L])
            S[z] = {L: float(np.mean(v)) for L, v in acc.items()}
        R[X] = dict(P=P, S=S, ct=cm, se=se, info=info, zr=zr)
        out(f'X={X:.0e}: ' + '; '.join(f'z={z}: survivors {info[z][0]:.3f} of the lattice, mean keep {info[z][1]:.3f}'
                                       for z in ZS))

    out('\nOver the control, against K: P the primes, S_z the sieved lattice thinned to the primes')
    out('K          ' + ''.join(f'| X={X:.0e}: P      ' + '  '.join(f'S{z:<5d}' for z in ZS) + '  ' for X in XS))
    for L in sorted(LS, reverse=True):
        row = f'{C//L:<10d} '
        for X in XS:
            r = R[X]; c = r['ct'][L]
            row += f'|        {r["P"][L]/c:.3f}  ' + '  '.join(f'{r["S"][z][L]/c:.3f} ' for z in ZS) + '  '
        out(row)

    out('\nAT THE FLOOR POINTS (G_z = (T - S_z)/(T - P), T run 7\'s thinned lattice)')
    w2, w3, w4 = True, True, True
    for X in XS:
        r = R[X]; L = C // FLOOR[X]; c = r['ct'][L]; p = r['P'][L] / c; t = T7[X]
        sv = [r['S'][z][L] / c for z in ZS]; g = [(t - v) / (t - p) for v in sv]
        out(f'X={X:.0e} K={FLOOR[X]}: P {p:.3f}, T {t:.3f}; ' +
            '; '.join(f'S_{z} {v:.3f} (G {gg:.2f})' for z, v, gg in zip(ZS, sv, g)))
        w2 = w2 and all(b - a <= 0.01 for a, b in zip(sv, sv[1:]))
        w3 = w3 and abs(sv[-1] - p) <= 0.03
        w4 = w4 and g[1] >= 0.5

    out('\nVERDICTS')
    out(f'W1: {"held" if w1 else "KILLED"}')
    out(f'W2: S_z falls with z at every floor point: {"held" if w2 else "KILLED"}')
    out(f'W3: S_1000 within 0.03 of P at every floor point: {"held" if w3 else "KILLED"}')
    out(f'W4: G_10 >= 0.5 at every floor point: {"held" if w4 else "KILLED"}')
    worst = max(abs(R[X]['ct'][L] - 1) / R[X]['se'][L] for X in XS for L in LS)
    out(f'W5: largest |ctl - 1| in its own standard errors {worst:.2f} (<= 4): {"held" if worst <= 4 else "KILLED"}')
