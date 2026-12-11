# CAS run 1: Dohnanyi's cascade on the main belt, median against mean (plans/cas-plan.md, K1-K5).
# Data: JPL SBDB query API, class MBA, diameter defined (path given as the argument; not committed).
import json, sys, math
import numpy as np
d = json.load(open(sys.argv[1]))
D = np.array([float(r[1]) for r in d["data"] if r[1] is not None])
D = np.sort(D)[::-1]
print(f"bodies with a diameter: {len(D)}; largest {D[:4]}")
lo, hi = 10.0, 100.0
print(f"K1: fit range D {lo}-{hi} km (declared)")
sel = D[(D >= lo) & (D <= hi)]
# cumulative N(>D) at each body's D, least squares in ln-ln over the range
N = np.arange(1, len(D)+1)  # N(>=D_i) for D sorted descending
m = (D >= lo) & (D <= hi)
a = np.polyfit(np.log(D[m]), np.log(N[m]), 1)[0]
print(f"K2: cumulative slope d ln N(>D)/d ln D over {m.sum()} bodies = {a:.3f} (prediction in [-3.0, -2.0]; Dohnanyi -2.5)")
for l2, h2 in ((10, 30), (30, 100)):
    mm = (D >= l2) & (D <= h2); print(f"    sub-range {l2}-{h2} km: {np.polyfit(np.log(D[mm]), np.log(N[mm]), 1)[0]:.3f}")
b = -a/3
print(f"K3: b = -slope/3 = {b:.3f} (prediction < 1)")
big = D[D >= lo]; mass = big**3
rng = np.random.default_rng(1)
means, meds = [], []
for _ in range(10000):
    s = rng.choice(mass, size=len(mass), replace=True); means.append(s.mean()); meds.append(np.median(s))
means, meds = np.array(means), np.array(meds)
print(f"K4: bodies >= 10 km: {len(big)}; bootstrap sd/mean of the mean mass {means.std()/means.mean():.3f} (prediction > 0.5);"
      f" of the median mass {meds.std()/meds.mean():.4f} (prediction < 0.1)")
tot = (D**3).sum()
print(f"K5: share of summed D^3: largest {D[0]**3/tot:.3f} (prediction > 0.25), largest four {(D[:4]**3).sum()/tot:.3f} (prediction > 0.45)")
print(f"    sample mean mass (D^3) of bodies >= 10 km {mass.mean():.1f}, median {np.median(mass):.1f}, mean/median {mass.mean()/np.median(mass):.1f}")
