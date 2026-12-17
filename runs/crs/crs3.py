"""CRS run 3: the blind run on SD750. The routes of runs 1 and 2 (crs.py, crs2.py) unchanged; the noise from ten
independent bootstraps of 1,000. Plan: plans/crs-plan.md, run 3.  python -I runs/crs/crs3.py dataSummarySD750.csv"""
import sys, csv, math
import numpy as np
seen, E = set(), []
for r in csv.DictReader(open(sys.argv[1])):
    if r['id'] in seen: continue
    seen.add(r['id'])
    try: th, e = float(r['sd_theta']), float(r['sd_energy'])
    except ValueError: continue
    if th < 40: E.append(e)
E = np.array(E)
print(f'distinct events {len(seen)}, theta<40 with energy {len(E)}, median energy {np.median(E):.3f} (EeV)')
KS = (2, 4, 8, 16, 64)

# ---- frozen from crs2.py ----
def bisect(f, lo=1e-4, hi=30.0):
    flo = f(lo)
    for _ in range(100):
        mid = (lo + hi)/2; fm = f(mid)
        if (fm > 0) == (flo > 0): lo, flo = mid, fm
        else: hi = mid
    return (lo + hi)/2
def mle_m(m, L): return bisect(lambda a: (1/a - L/math.expm1(a*L)) - m)
def cells(a, L, K):
    x = L*np.arange(K + 1)/K; Z = -math.expm1(-a*L)
    ex = np.exp(-a*x); p = (ex[:-1] - ex[1:])/Z
    dZ = L*math.exp(-a*L)/Z
    dp = (-x[:-1]*ex[:-1] + x[1:]*ex[1:])/Z - p*dZ
    return p, dp
def grouped(n, L):
    K = len(n)
    if K == 2:   # run 1's closed form, the same root
        p = n[1]/n.sum(); return 2/L*math.log((1 - p)/p)
    return bisect(lambda a: (n*(lambda p, dp: dp/p)(*cells(a, L, K))).sum())
def I_full(a, L): return 1/a**2 - L*L*math.exp(a*L)/math.expm1(a*L)**2
def I_K(a, L, K): p, dp = cells(a, L, K); return (dp*dp/p).sum()
# -----------------------------

res = {}
for name, E1, E2 in (('W_low', 0.1, 0.2), ('W_high', 0.3, 3.0)):
    e = E[(E >= E1) & (E < E2)]; N = len(e); L = math.log(E2/E1)
    s64 = np.searchsorted(E1*(E2/E1)**(np.arange(1, 64)/64), e, side='right'); t = np.log(e/E1)
    am = mle_m(t.mean(), L)
    est = {K: grouped(np.bincount(s64 // (64//K), minlength=K), L) for K in KS}
    Bm, Bg = [], {K: [] for K in KS}
    for seed in range(10):
        rng = np.random.default_rng(seed); m, g = [], {K: [] for K in KS}
        for _ in range(10):
            R = rng.integers(0, N, (100, N))
            m += [mle_m(x, L) for x in t[R].mean(axis=1)]
            for K in KS:
                C = np.apply_along_axis(lambda r: np.bincount(r, minlength=K), 1, s64[R] // (64//K))
                g[K] += [grouped(c, L) for c in C]
        Bm.append(np.array(m)); [Bg[K].append(np.array(g[K])) for K in KS]
    print(f'\n{name} [{E1}, {E2}) EeV: N = {N}; likelihood gamma {am+1:.4f} +- {np.std(np.concatenate(Bm)):.4f}')
    out = {'N': N, 'gm': am + 1, 'sm': np.std(np.concatenate(Bm))}
    for K in KS:
        d = np.concatenate([b - a for a, b in zip(Bm, Bg[K])])
        rs = np.array([a.var()/b.var() for a, b in zip(Bm, Bg[K])]); r, se = rs.mean(), max(rs.std(ddof=1)/math.sqrt(10), 0.01)
        f = I_K(am, L, K)/I_full(am, L); sg = np.std(np.concatenate(Bg[K]))
        out[K] = dict(g=est[K] + 1, sg=sg, sd=d.std(), r=r, se=se, f=f)
        print(f'  K = {K:2d}: gamma {est[K]+1:.4f} +- {sg:.4f}  diff {est[K]-am:+.4f} ({abs(est[K]-am)/d.std():.2f} sd)'
              f'  ratio {r:.3f} (ten: {rs.min():.3f}-{rs.max():.3f}, se {se:.3f})  formula {f:.3f}  ({abs(r-f)/se:.1f} se)')
    res[name] = out

print('\n== reported: bits gamma in windows of a fifth of a decade, beside the published local index (unfolded)')
g0, g1, E01, w = 2.64, 3.34, 0.124, 0.43
loc = lambda x: g0 + (g1 - g0)*(x/E01)**(1/w)/(1 + (x/E01)**(1/w))
E1 = 0.1
while E1 < 10:
    E2 = E1*10**0.2; e = E[(E >= E1) & (E < E2)]
    if len(e) > 30:
        L = math.log(E2/E1); p = (e*e >= E1*E2).mean(); gb = 2/L*math.log((1 - p)/p) + 1
        sb = np.std([2/L*math.log((1 - q)/q) for q in (np.random.default_rng(1).binomial(len(e), p, 500)/len(e)) if 0 < q < 1])
        print(f'  [{E1:6.3f}, {E2:6.3f}) N {len(e):6d}  gamma_bit {gb:.2f} +- {sb:.2f}   published local {loc(math.sqrt(E1*E2)):.2f}')
    E1 = E2

lo, hi = res['W_low'], res['W_high']
print('\n== verdicts')
for n, r in res.items():
    print(f'  {n}: B1 {"holds" if abs(r[2]["g"] - r["gm"]) <= 2*r[2]["sd"] else "KILLED"}'
          f'   B4 {"holds" if all(abs(r[K]["r"] - r[K]["f"]) <= 3*r[K]["se"] for K in KS) else "KILLED " + str([K for K in KS if abs(r[K]["r"] - r[K]["f"]) > 3*r[K]["se"]])}')
print(f'  B2: |{hi["gm"]:.3f} - 3.31| = {abs(hi["gm"]-3.31):.3f} vs {3*hi["sm"]+0.15:.3f}: {"holds" if abs(hi["gm"]-3.31) <= 3*hi["sm"]+0.15 else "KILLED"}')
dd, sd = hi[2]['g'] - lo[2]['g'], math.hypot(hi[2]['sg'], lo[2]['sg'])
print(f'  B3: step {dd:+.3f} ({dd/sd:.1f} sd): {"holds" if dd > 2*sd else "KILLED"}')
