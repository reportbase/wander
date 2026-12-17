"""After CRS run 2: why [3, 5) at K = 2 missed its formula; chi-square of 16 slots against the law, and the ratio on the sample itself (delta method). From K slots equal in the ratio (K = 2 to 64), against the likelihood; the variance ratio
against the grouped Fisher information worked out first. Plan: plans/crs-plan.md, run 2.
python -I runs/crs/crs2.py dataSummarySD1500.csv"""
import sys, csv, math
import numpy as np
seen, E = set(), []
for r in csv.DictReader(open(sys.argv[1])):
    if r['id'] in seen: continue
    seen.add(r['id'])
    try: th, e = float(r['sd_theta']), float(r['sd_energy'])
    except ValueError: continue
    if th < 60: E.append(e)
E = np.array(E)
KS = (2, 4, 8, 16, 64)

def bisect(f, lo=1e-4, hi=30.0):
    flo = f(lo)
    for _ in range(100):
        mid = (lo + hi)/2; fm = f(mid)
        if (fm > 0) == (flo > 0): lo, flo = mid, fm
        else: hi = mid
    return (lo + hi)/2
def mle(t, L):
    m = t.mean(); return bisect(lambda a: (1/a - L/math.expm1(a*L)) - m)
def cells(a, L, K):
    x = L*np.arange(K + 1)/K; Z = -math.expm1(-a*L)
    ex = np.exp(-a*x); p = (ex[:-1] - ex[1:])/Z
    dZ = L*math.exp(-a*L)/Z
    dp = (-x[:-1]*ex[:-1] + x[1:]*ex[1:])/Z - p*dZ
    return p, dp
def grouped(n, L):
    K = len(n); return bisect(lambda a: (n*(lambda p, dp: dp/p)(*cells(a, L, K))).sum())
def I_full(a, L): return 1/a**2 - L*L*math.exp(a*L)/math.expm1(a*L)**2
def I_K(a, L, K): p, dp = cells(a, L, K); return (dp*dp/p).sum()


for (E1, E2) in ((3, 5), (5, 13), (13, 46)):
    e = E[(E >= E1) & (E < E2)]; N = len(e); L = math.log(E2/E1); am = mle(np.log(e/E1), L)
    edges = E1*(E2/E1)**(np.arange(1, 16)/16); n = np.bincount(np.searchsorted(edges, e, side='right'), minlength=16)
    p, _ = cells(am, L, 16); x2 = ((n - N*p)**2/(N*p)).sum()
    # the bit's variance where the world is the sample itself: p(1-p)/N through the closed form, against the
    # likelihood's delta-method variance var(t)/N / (dm/da)^2
    t = np.log(e/E1); q = (e*e >= E1*E2).mean()
    vb = q*(1 - q)/N * (2/(L*q*(1 - q)))**2
    dm = -1/am**2 + L*L*math.exp(am*L)/math.expm1(am*L)**2
    vm = t.var()/N/dm**2
    print(f'[{E1}, {E2}): chi2(16 slots, 14 dof) {x2:.1f}; empirical ratio {vm/vb:.3f} (power law {I_K(am, L, 2)/I_full(am, L):.3f});'
          f' var(ln E/E1) {t.var():.4f} against the law\'s {1/am**2 - L*L*math.exp(am*L)/math.expm1(am*L)**2:.4f}')

# (3) the K = 2 ratio in [3, 5) over ten fresh bootstraps of 2,000, to see the ratio's own spread
e = E[(E >= 3) & (E < 5)]; N = len(e); L = math.log(5/3); t = np.log(e/3); hi = e*e >= 15
rs = []
for seed in range(10):
    R = np.random.default_rng(seed).integers(0, N, (2000, N))
    m = np.array([mle(t[r], L) for r in R]); q = hi[R].mean(axis=1); b = 2/L*np.log((1 - q)/q)
    rs.append(m.var()/b.var())
print(f'[3, 5) K = 2 ratio over ten bootstraps: {np.round(rs, 3).tolist()}; mean {np.mean(rs):.3f}, sd {np.std(rs, ddof=1):.3f}')
