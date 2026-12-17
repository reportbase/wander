"""XTL run 1: the tail of the shower-depth distribution, Lambda_eta, by the likelihood (the tail's mean) and by one bit
an event at a pivot moved to the tail's median. Plan: plans/xtl-plan.md.  python -I runs/xtl/xtl.py dataSummarySD1500.csv"""
import sys, csv, math
import numpy as np
from scipy.stats import chi2
rows = {}
for r in csv.DictReader(open(sys.argv[1])):
    if r['fd_hdXmaxEye'] != '1' or r['fd_xmax'] in ('', 'nan') or r['id'] in rows: continue
    rows[r['id']] = (float(r['fd_calEnergy']), float(r['fd_xmax']), float(r['fd_dxmax']))
A = np.array(list(rows.values()))
def binsel(lo, hi): return A[(A[:, 0] >= lo) & (A[:, 0] < hi)]

def x0_of(x, eta): return np.quantile(x, 1 - eta)
def lik(t): return t.mean()
def bit(t):
    lo, hi = 0.0, 500.0
    for _ in range(40):                      # one comparison an event a step: beyond the pivot or not
        mid = (lo + hi)/2
        if (t > mid).sum()*2 > len(t): lo = mid
        else: hi = mid
    return (lo + hi)/2/math.log(2)
def both(x, eta=0.2):
    X0 = x0_of(x, eta); t = x[x > X0] - X0; return lik(t), bit(t), X0, t

B = binsel(1.0, 3.162); x = B[:, 1]; N = len(x)
Lm, Lb, X0, t = both(x)
print(f'events with an Xmax eye, one row each: {len(A)}; in [1, 3.162) EeV: {N}; median fd_dxmax {np.median(B[:, 2]):.1f} g/cm2')
print(f'X0 (eta 0.2) {X0:.1f} g/cm2; tail events {len(t)}; tail median {np.median(t):.1f}')
print(f'likelihood Lambda {Lm:.2f}   bit Lambda {Lb:.2f}   Auger 55.8 +- 2.3 +- 1.6')

M, Bb, rs = [], [], []
for seed in range(10):
    rng = np.random.default_rng(seed); m, b = [], []
    for _ in range(1000):
        lm, lb, _, _ = both(x[rng.integers(0, N, N)]); m.append(lm); b.append(lb)
    m, b = np.array(m), np.array(b); M.append(m); Bb.append(b); rs.append(m.var()/b.var())
M, Bb = np.concatenate(M), np.concatenate(Bb); d = Bb - M
r, se = np.mean(rs), max(np.std(rs, ddof=1)/math.sqrt(10), 0.01)
sm, sb = M.std(), Bb.std()
print(f'bootstrap: likelihood +- {sm:.2f}, bit +- {sb:.2f}; difference {Lb-Lm:+.2f} (sd {d.std():.2f}, {abs(Lb-Lm)/d.std():.2f} sd)')
print(f'variance ratio {r:.3f} (ten {min(rs):.3f}-{max(rs):.3f}, se {se:.3f}) against 0.480 ({abs(r-0.480)/se:.1f} se)')

m = np.median(t); edges = np.arange(9)*m/2
obs = np.array([((t >= edges[i]) & (t < edges[i+1])).sum() for i in range(8)] + [(t >= edges[8]).sum()])
cdf = 1 - np.exp(-edges/Lm); p = np.append(np.diff(cdf), 1 - cdf[-1]); exp = p*len(t)
c2 = ((obs - exp)**2/exp).sum(); pv = chi2.sf(c2, 8)
print(f'tail counts {obs.tolist()}\n expected  {np.round(exp, 1).tolist()}\n chi2 {c2:.2f}, p {pv:.3f}')

print('\n== reported')
for eta in (0.1, 0.3):
    a, b, X, tt = both(x, eta); print(f'  eta {eta}: X0 {X:.1f}, tail {len(tt)}, likelihood {a:.2f}, bit {b:.2f}')
for lo, hi in ((1.0, 1.778), (1.778, 3.162)):
    a, b, X, tt = both(binsel(lo, hi)[:, 1]); print(f'  [{lo}, {hi}) EeV: N {len(binsel(lo, hi))}, tail {len(tt)}, likelihood {a:.2f}, bit {b:.2f}')
c = 1.594*Lm; q = (t > c).mean(); print(f'  best single cut at 1.594 Lambda ({c:.1f}): share beyond {q:.3f} -> Lambda {-c/math.log(q):.2f}')

print('\n== verdicts')
print(f'  X1: {"holds" if abs(Lb-Lm) <= 2*d.std() else "KILLED"}')
print(f'  X2: {"holds" if abs(r-0.480) <= 3*se else "KILLED"}')
print(f'  X3: |{Lm:.2f} - 55.8| = {abs(Lm-55.8):.2f} vs {3*sm+6:.2f}: {"holds" if abs(Lm-55.8) <= 3*sm+6 else "KILLED"}')
print(f'  X4: {"holds" if pv > 0.01 else "KILLED"}')
