"""ABR run 3: a GeO2 native oxide (n_f = 1.60, no loss) on Nunley's Ge, d fitted per wavelength to the floor.
Usage: python3 -I runs/abr/abr3.py <ge_ellipsometry_data.dat> <dir with Nunley.yml>"""
import sys, numpy as np
from scipy.optimize import brentq
sys.path.insert(0, 'runs/abr')
from abr2 import load_ellips, load_nk, place_depth

NF = 1.60
def rho_film(N, th, d_nm, lam_nm):
    c0, s0 = np.cos(th), np.sin(th)
    def cos_in(n): 
        w = np.sqrt(n * n - s0 * s0 + 0j); return (w if w.imag >= 0 else -w) / n
    c1, c2 = cos_in(NF), cos_in(N)
    rp = lambda na, ca, nb, cb: (nb * ca - na * cb) / (nb * ca + na * cb)
    rs = lambda na, ca, nb, cb: (na * ca - nb * cb) / (na * ca + nb * cb)
    beta = 2 * np.pi * d_nm / lam_nm * NF * c1
    ph = np.exp(2j * beta)
    def tot(r):
        a, b = r(1.0, c0, NF, c1), r(NF, c1, N, c2)
        return (a + b * ph) / (1 + a * b * ph)
    return tot(rp) / tot(rs)

E = load_ellips(sys.argv[1]); T = load_nk(sys.argv[2] + '/Nunley.yml')
rows = []
for lam, b in E.items():
    N = T(lam)
    if N is None: continue
    kap = N.imag / N.real
    th = b[:, 1]; r = np.tan(np.radians(b[:, 2])) * np.exp(1j * np.radians(b[:, 3]))
    mc, mv, mval = place_depth(th, r)
    if not (0.01 <= kap <= 0.3 and mc is not None and 75 <= mc <= 79 and mval): continue
    floor = lambda d: place_depth(th, [rho_film(N, np.radians(x), d, lam) for x in th])[2]
    g = lambda d: (floor(d) or 0) - mval
    ds = np.linspace(0, 40, 401); vs = [g(x) for x in ds]
    d = None
    for i in range(len(ds) - 1):
        if vs[i] < 0 <= vs[i + 1]: d = brentq(g, ds[i], ds[i + 1]); break
    rows.append((lam, kap, mc, mval, d, N, th))
ds = np.array([x[4] for x in rows if x[4] is not None])
med = np.median(ds)
print(f"scored {len(rows)}, fitted d at {len(ds)}: median {med:.2f} nm, range {ds.min():.2f}-{ds.max():.2f}")
for x in rows[::15]: print(f"  {x[0]:.0f} nm kappa {x[1]:.4f}  d {x[4]:.2f}" if x[4] is not None else f"  {x[0]:.0f} no d")
c1 = np.mean(np.abs(ds / med - 1) <= 0.30) if len(ds) else 0
print(f"C1: within +-30% of median at {100*c1:.0f}% (need >=90, and d found at all {len(rows)}) -> "
      f"{'not killed' if c1 >= 0.9 and len(ds) == len(rows) else 'KILLED'}")
print(f"C2: median d {med:.2f} nm in [0.5, 5] -> {'not killed' if 0.5 <= med <= 5 else 'KILLED'}")
okp = okf = 0
for lam, kap, mc, mval, d, N, th in rows:
    pc, pv, pval = place_depth(th, [rho_film(N, np.radians(x), med, lam) for x in th])
    okp += pc is not None and abs(pc - mc) <= 0.5
    okf += pval is not None and abs(pval / mval - 1) <= 0.30
print(f"C3: with d = {med:.2f} nm, place within 0.5 deg at {100*okp/len(rows):.0f}%, floor within 30% at "
      f"{100*okf/len(rows):.0f}% -> {'not killed' if okp >= 0.9*len(rows) and okf >= 0.9*len(rows) else 'KILLED'}")
