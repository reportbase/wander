"""MBM run 2, seen after: do the wind's step sizes cluster in spells? Correlation of |step| at lags 1, 6, 36 acts by cadence.
Run: python3 -I runs/mbm/spells.py <path to jena_climate_2009_2016.csv.zip> | diff - runs/mbm/spells.txt"""
import sys, io, zipfile, numpy as np
lines = zipfile.ZipFile(sys.argv[1]).read('jena_climate_2009_2016.csv').decode().splitlines()
iwd = [h.strip('"') for h in lines[0].split(',')].index('wd (deg)')
U = (np.array([float(l.split(',')[iwd]) for l in lines[1:]]) / 360) % 1
step = lambda u: (np.diff(u) + 0.5) % 1 - 0.5
rng = np.random.default_rng(2)
for c in (1, 2, 4, 8):
    a = np.abs(step(U[::c])); r = [np.corrcoef(a[:-L], a[L:])[0, 1] for L in (1, 6, 36)]
    print(f"cadence {c}: corr of step sizes at lags 1, 6, 36 acts: " + " ".join(f"{x:+.3f}" for x in r))
s = np.abs(step(U)); sp = rng.permutation(s); print("shuffled, lag 1:", round(np.corrcoef(sp[:-1], sp[1:])[0, 1], 4))
