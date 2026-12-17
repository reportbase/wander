"""CRS run 1: the cosmic-ray spectrum's index by the likelihood (the mean of ln E) and by one bit an event (above the
window's geometric middle or not). Plan: plans/crs-plan.md.  python -I runs/crs/crs.py dataSummarySD1500.csv"""
import sys, csv, math
import numpy as np
rows = csv.DictReader(open(sys.argv[1])); seen, E = set(), []
for r in rows:
    if r['id'] in seen: continue
    seen.add(r['id'])
    try: th, e = float(r['sd_theta']), float(r['sd_energy'])
    except ValueError: continue
    if th < 60: E.append(e)
E = np.array(E); print(f'events theta<60: {len(E)}, at 3 EeV and above: {(E >= 3).sum()}')

def mle(t, L):  # truncated exponential rate; mean(t) = 1/a - L/(e^{aL}-1), decreasing in a
    m = t.mean(); f = lambda a: (1/a - L/math.expm1(a*L)) - m
    lo, hi = 1e-6, 50.0
    for _ in range(200):
        mid = (lo + hi)/2
        if f(mid) > 0: lo = mid
        else: hi = mid
    return (lo + hi)/2
def bit(e, E1, E2):  # comparisons only; one log at the end, on the count
    L = math.log(E2/E1); p = (e*e >= E1*E2).mean()
    return 2/L*math.log((1 - p)/p)
def ratio_formula(a, L):
    p = 1/(1 + math.exp(a*L/2)); vb = 4/(L*L*p*(1 - p)); I = 1/a**2 - L*L*math.exp(a*L)/math.expm1(a*L)**2
    return (1/I)/vb

rng = np.random.default_rng(20261217); pub = {(3, 5): 3.29, (5, 13): 2.51, (13, 46): 3.05}; res = {}
for (E1, E2), g0 in pub.items():
    e = E[(E >= E1) & (E < E2)]; N = len(e); L = math.log(E2/E1)
    am, ab = mle(np.log(e/E1), L), bit(e, E1, E2)
    B = np.empty((2000, 2))
    for i in range(2000):
        s = e[rng.integers(0, N, N)]; B[i] = mle(np.log(s/E1), L), bit(s, E1, E2)
    sm, sb, sd = B[:, 0].std(), B[:, 1].std(), (B[:, 1] - B[:, 0]).std()
    vr, vf = B[:, 0].var()/B[:, 1].var(), ratio_formula(am, L)
    res[(E1, E2)] = dict(N=N, gm=am + 1, gb=ab + 1, sm=sm, sb=sb, sd=sd, vr=vr, vf=vf, g0=g0)
    print(f'\n[{E1}, {E2}) EeV: N = {N}, share above sqrt(E1E2) {(e*e >= E1*E2).mean():.4f}')
    print(f'  likelihood gamma {am+1:.3f} +- {sm:.3f}   bits gamma {ab+1:.3f} +- {sb:.3f}   Auger {g0}')
    print(f'  difference {ab-am:+.3f} (sd {sd:.3f}, {abs(ab-am)/sd:.2f} sd)   variance ratio {vr:.3f}, formula {vf:.3f}')
    print(f'  C3 band: |{am+1:.3f} - {g0}| = {abs(am+1-g0):.3f} vs {3*sm+0.15:.3f}')

print('\n== reported: bits gamma in octaves (untruncated past the last full octave)')
E1 = 3.0
while E1 < 96:
    E2 = 2*E1; e = E[(E >= E1) & (E < E2)]
    if len(e) > 20:
        ab = bit(e, E1, E2); bs = [bit(e[rng.integers(0, len(e), len(e))], E1, E2) for _ in range(500)]
        print(f'  [{E1:5.1f}, {E2:5.1f}) N {len(e):5d}  gamma_bit {ab+1:.2f} +- {np.std(bs):.2f}   likelihood {mle(np.log(e/E1), math.log(2))+1:.2f}')
    E1 = E2
e = E[E >= 46]; p = (e >= 92).mean()
print(f'  W4 [46, inf): N {len(e)}, share above 92 {p:.3f} -> gamma_bit {(-math.log2(p) + 1) if p > 0 else float("inf"):.2f};  Hill {1/np.log(e/46).mean() + 1:.2f}')
e = E[(E >= 3) & (E < 46)]; L = math.log(46/3)
print(f'  one law over [3, 46): likelihood {mle(np.log(e/3), L)+1:.3f}, bits {bit(e, 3, 46)+1:.3f}')

print('\n== verdicts')
for k, r in res.items():
    print(f'  {k}: C1 {"holds" if abs(r["gb"]-r["gm"]) <= 2*r["sd"] else "KILLED"}   C2 {"holds" if abs(r["vr"]-r["vf"]) <= 0.10 else "KILLED"}   C3 {"holds" if abs(r["gm"]-r["g0"]) <= 3*r["sm"]+0.15 else "KILLED"}')
a, b, c = res[(3, 5)], res[(5, 13)], res[(13, 46)]
d1, s1 = a['gb'] - b['gb'], math.hypot(a['sb'], b['sb']); d2, s2 = c['gb'] - b['gb'], math.hypot(c['sb'], b['sb'])
print(f'  C4: ankle {d1:+.3f} ({d1/s1:.1f} sd), second break {d2:+.3f} ({d2/s2:.1f} sd): {"holds" if d1 > 2*s1 and d2 > 2*s2 else "KILLED"}')
