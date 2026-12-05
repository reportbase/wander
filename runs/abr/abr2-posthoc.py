"""ABR run 2, post hoc: the measured floor against the prediction put through the same three-angle processing."""
import sys, numpy as np
sys.path.insert(0, 'runs/abr')
from abr2 import load_ellips, load_nk, rho, place_depth
E = load_ellips(sys.argv[1]); T = load_nk(sys.argv[2] + '/Nunley.yml')
q = []
for lam, b in E.items():
    N = T(lam)
    if N is None: continue
    kap = N.imag / N.real
    th = b[:, 1]; r = np.tan(np.radians(b[:, 2])) * np.exp(1j * np.radians(b[:, 3]))
    mc, mv, mval = place_depth(th, r)
    pc, pv, pval = place_depth(th, [rho(N, np.radians(x)) for x in th])
    if 0.01 <= kap <= 0.3 and mc is not None and 75 <= mc <= 79 and mval and pval:
        q.append((lam, mval / pval))
r = np.array([x[1] for x in q])
print(f"n={len(r)}: measured/predicted floor (same processing) median {np.median(r):.2f}, range {r.min():.2f}-{r.max():.2f}")
for lam, x in q[::15]: print(f"  {lam:.0f} nm  {x:.2f}")
