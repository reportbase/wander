# DSV's bands (R1668): whole galaxies of the data's sizes simulated from the stated model,
# subsampled exactly as the data will be. Reads only the epoch errors (design_epochs.tsv).
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
SIG = {'Car': 6.6, 'For': 11.7, 'Scl': 9.2, 'Sex': 7.9}   # scale only (Walker et al. 2009)
NMEM = {'Car': 746, 'For': 2279, 'Scl': 1349, 'Sex': 397}  # stars with Mmb >= 0.95
errs = {}
for l in open(sys.argv[1]):
    if l[0] == '#' or not l.strip(): continue
    r = l.rstrip('\n').split('\t'); g = r[0].strip()[:3]
    if g in SIG: errs.setdefault(g, []).append(float(r[2]))
rng = np.random.default_rng(20261217)
GAL, DRAWS = 100, 400
def galaxy(g, f, b):
    n = NMEM[g]; e = rng.choice(errs[g], n)
    v = rng.normal(0, SIG[g], n) + rng.normal(0, e)
    if b:   # binaries: a share b of members carry an orbital offset, Cauchy, scale 3 km/s
        k = rng.random(n) < b; v[k] += 3.0 * rng.standard_cauchy(k.sum())
    if f:   # foreground: a share f of the in-window sample, even across the window
        m = int(round(f * n / (1 - f)))
        v = np.r_[v, rng.uniform(-WINDOW, WINDOW, m)]; e = np.r_[e, rng.choice(errs[g], m)]
    keep = np.abs(v) <= WINDOW
    return v[keep], e[keep]
def run(g, f, b):
    R, Bm, Br = [], [], []
    for _ in range(GAL):
        v, e = galaxy(g, f, b)
        idx = np.array([rng.choice(len(v), N_SUB, replace=False) for _ in range(DRAWS)])
        V, E = v[idx], e[idx]
        rm, bm = score(ml(V, E), SIG[g]); rr, br = score(read(V, E), SIG[g])
        R.append(rr / rm); Bm.append(bm); Br.append(br)
    q = lambda x: np.quantile(x, [0.025, 0.5, 0.975]).round(3).tolist()
    return q(R), q(Bm), q(Br)
for (f, b, name) in [(0, 0, 'honest'), (0, 0.1, 'binaries 0.1'), (0.05, 0.1, 'fg 0.05 + bin'), (0.10, 0.1, 'fg 0.10 + bin'), (0.20, 0.1, 'fg 0.20 + bin')]:
    for g in SIG:
        R, Bm, Br = run(g, f, b)
        print(f"{name:14s} {g}: R=read/ml RMSE [2.5,50,97.5]% {R}  ml bias {Bm}  read bias {Br}", flush=True)
