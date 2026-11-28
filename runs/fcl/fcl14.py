# FCL run 14 (plans/fcl-plan.md): run 13's two fits put on curves with no noise: the authors' own site model (Source Data
# Fig. 3a's "data model" column) and the tunnel alone (a 2.05 m x 2.02 m rectangle, centre 0.53 m along and 1.5 m down,
# sensors 0.5 m and 1.5 m up). Usage: python3 -I runs/fcl/fcl14.py <MOESM4 xlsx>
import sys, numpy as np, openpyxl
from scipy.optimize import least_squares
from scipy.integrate import quad
ws = openpyxl.load_workbook(sys.argv[1], read_only=True)['Figure3a']
rows = list(ws.iter_rows(min_row=2, values_only=True))
st = [(r[0], r[1], r[3]) for r in rows if r[0] is not None and r[1] is not None]
x = np.array([a for a, _, _ in st], float); y = np.array([b for _, b, _ in st], float); s = np.array([c for _, _, c in st], float)
mx = np.array([r[6] for r in rows if r[6] is not None], float); my = np.array([r[7] for r in rows if r[6] is not None], float)
model = np.interp(x, mx, my)
print(f'model column: {len(mx)} points, {mx.min()} to {mx.max()} m; at the stations {model.min():.1f} to {model.max():.1f} E')

def line(p, xx):
    x0, z, A, c = p; u = xx - x0; return A*(u*u - z*z)/(u*u + z*z)**2 + c
def pair(p, xx, b=1.0):
    x0, D1, A, c = p; u = xx - x0; D2 = D1 + b; return A*(D1/(u*u + D1*D1) - D2/(u*u + D2*D2))/b + c
starts = [[x0, z, A, 0] for x0 in (-1, 0, 0.5, 1) for z in (0.5, 1, 2, 3) for A in (-500, 500)]
def fit(f, target, sig):
    best = None
    for p0 in starts:
        # the depth held positive: a negative D1 is the same curve with the two sensors swapped (run 13's fault)
        r = least_squares(lambda p: (f(p, x) - target)/sig, p0, xtol=1e-14, ftol=1e-14, gtol=1e-14,
                          bounds=([-10, 0.01, -1e7, -1e5], [10, 20, 1e7, 1e5]))
        if best is None or r.cost < best.cost: best = r
    p = best.x.copy(); return p, 2*best.cost

# the tunnel alone: g_z at height h from an endless rectangle of unit density, the line-source form integrated
X0, Z0, W, Hh = 0.53, 1.5, 2.05, 2.02
def gz(xx, h):
    def over_depth(z):   # integral over the width of D/(u^2 + D^2), D = z + h: atan((x - xa)/D) - atan((x - xb)/D)
        D = z + h; return np.arctan((xx - (X0 - W/2))/D) - np.arctan((xx - (X0 + W/2))/D)
    return quad(over_depth, Z0 - Hh/2, Z0 + Hh/2, epsabs=1e-13, epsrel=1e-13)[0]
tun = np.array([gz(xi, 0.5) - gz(xi, 1.5) for xi in x])
tun = tun/np.abs(tun).max()*150   # scaled to the paper's signal; no fit result depends on the amplitude

out = {}
for nm, target in (('data', y), ('site model', model), ('tunnel alone', tun)):
    for fn, f in (('point line', line), ('sensor pair', pair)):
        p, c2 = fit(f, target, s)
        out[nm, fn] = p
        print(f'{nm:12s} {fn:11s}: x0 {p[0]:+.4f} m, depth {p[1]:.4f} m, chi2 (on the data errors) {c2:.3f}')
d, sm, tu = out['data', 'sensor pair'][1], out['site model', 'sensor pair'][1], out['tunnel alone', 'sensor pair'][1]
print('K1', 'not killed' if abs(sm/d - 1) <= 0.10 else 'KILLED', f'(site model D1 {sm:.3f} against the data {d:.3f}, {100*(sm/d-1):+.1f}%)')
print('K2', 'not killed' if abs(tu/2.0 - 1) <= 0.10 else 'KILLED', f'(tunnel alone D1 {tu:.3f} against 2.0, {100*(tu/2-1):+.1f}%)')
print('K3', 'not killed' if abs(sm/tu - 1) > 0.10 else 'KILLED', f'(site model over tunnel alone {sm/tu:.3f})')
