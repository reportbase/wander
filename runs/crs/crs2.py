"""CRS run 2: the index from K slots equal in the ratio (K = 2 to 64), against the likelihood; the variance ratio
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

rng = np.random.default_rng(20261217); verdict = []
for (E1, E2), g0 in {(3, 5): 3.29, (5, 13): 2.51, (13, 46): 3.05}.items():
    e = E[(E >= E1) & (E < E2)]; N = len(e); L = math.log(E2/E1)
    edges = E1*(E2/E1)**(np.arange(1, 64)/64)          # 63 numbers, one power each, once
    s64 = np.searchsorted(edges, e, side='right')          # comparisons only
    t = np.log(e/E1)                                        # the likelihood's logarithms
    am = mle(t, L)
    print(f'\n[{E1}, {E2}) EeV, N = {N}: likelihood gamma {am+1:.4f} (Auger {g0})')
    R = rng.integers(0, N, (2000, N))
    Bm = np.array([mle(t[r], L) for r in R])
    for K in KS:
        sk = s64 // (64//K); n = np.bincount(sk, minlength=K)
        ag = grouped(n, L)
        Bg = np.array([grouped(np.bincount(sk[r], minlength=K), L) for r in R])
        d = Bg - Bm; vr = Bm.var()/Bg.var(); f = I_K(am, L, K)/I_full(am, L)
        batch = [Bm[i:i+100].var()/Bg[i:i+100].var() for i in range(0, 2000, 100)]
        se = max(np.std(batch, ddof=1)/math.sqrt(20), 0.01)
        ok5 = abs(ag - am) <= 2*d.std(); ok6 = abs(vr - f) <= 3*se
        verdict.append(((E1, E2), K, ok5, ok6, vr))
        print(f'  K = {K:2d} ({int(math.log2(K))} bits): gamma {ag+1:.4f}  diff {ag-am:+.4f} ({abs(ag-am)/d.std():.2f} sd)'
              f'  ratio {vr:.3f}  formula {f:.3f}  se {se:.3f} ({abs(vr-f)/se:.1f} se)  per bit {vr/math.log2(K):.3f}')
    # reported: slots of equal count at the likelihood's quantiles
    for K in (2, 4, 8):
        q = np.arange(1, K)/K; Z = -math.expm1(-am*L); x = -np.log1p(-q*Z)/am
        n = np.bincount(np.searchsorted(E1*np.exp(x), e, side='right'), minlength=K)
        p, dp = (lambda xs: (np.diff(-np.exp(-am*xs))/Z, None))(np.concatenate(([0], x, [L])))
        xs = np.concatenate(([0], x, [L])); ex = np.exp(-am*xs); dZ = L*math.exp(-am*L)/Z
        dpp = (-xs[:-1]*ex[:-1] + xs[1:]*ex[1:])/Z - p*dZ
        print(f'  equal-count K = {K}: counts {n.tolist()}, information ratio {(dpp*dpp/p).sum()/I_full(am, L):.3f}')
print('\n== verdicts')
for w in sorted({v[0] for v in verdict}):
    vs = [v for v in verdict if v[0] == w]; r = {v[1]: v[4] for v in vs}
    print(f'  {w}: K5 {"holds" if all(v[2] for v in vs) else "KILLED"}  K6 {"holds" if all(v[3] for v in vs) else "KILLED " + str([v[1] for v in vs if not v[3]])}'
          f'  K7 {"holds" if r[4] > r[2] and r[8] > r[4] else "KILLED"}')
