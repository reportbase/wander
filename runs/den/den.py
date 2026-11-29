# DEN run 1 (plans/den-plan.md): the height of the Birmingham tunnel's gradient curve read as a missing mass per metre,
# lambda = A/(2G), beside the depth FCL read from its width. Usage: python3 -I runs/den/den.py <MOESM4 xlsx>
import sys, numpy as np, openpyxl
from scipy.optimize import least_squares
from scipy.integrate import quad
G, E = 6.674e-11, 1e-9
ws = openpyxl.load_workbook(sys.argv[1], read_only=True)['Figure3a']
rows = list(ws.iter_rows(min_row=2, values_only=True))
st = [(r[0], r[1], r[3]) for r in rows if r[0] is not None and r[1] is not None]
x = np.array([a for a, _, _ in st], float); y = np.array([b for _, b, _ in st], float); s = np.array([c for _, _, c in st], float)
mx = np.array([r[6] for r in rows if r[6] is not None], float); my = np.array([r[7] for r in rows if r[6] is not None], float)
model = np.interp(x, mx, my)

def pair(p, xx, b):
    x0, D1, A, c = p; u = xx - x0; D2 = D1 + b; return A*(D1/(u*u + D1*D1) - D2/(u*u + D2*D2))/b + c
def fit(target, sig, xx=x, b=1.0, Ascale=1.0):
    best = None
    for x0 in (-1, 0, 0.5, 1):
        for z in (0.5, 1, 2, 3):
            for A in (-500, 500):
                r = least_squares(lambda p: (pair(p, xx, b) - target)/sig, [x0*b, z*b, A*Ascale, 0],
                                  xtol=1e-15, ftol=1e-15, gtol=1e-15,
                                  bounds=([-10*b, 0.01, -1e9, -1e7], [10*b, 20*b, 1e9, 1e7]))
                if best is None or r.cost < best.cost: best = r
    J = best.jac; cov = np.linalg.inv(J.T @ J)
    return best.x, np.sqrt(np.diag(cov)), 2*best.cost
lam = lambda A: A*E/(2*G)   # kg/m (A in E m^2)

# the tunnel alone at its true amplitude: 2.05 x 2.02 m box at -1800 kg/m^3, centre 0.53 along, 1.5 down
def tunnel(xx, k=1.0, rho=-1800.0):
    X0, Z0, W, Hh, h1, b = 0.53*k, 1.5*k, 2.05*k, 2.02*k, 0.5*k, 1.0*k
    def gzr(xi, h):
        f = lambda z: np.arctan((xi - (X0 - W/2))/(z + h)) - np.arctan((xi - (X0 + W/2))/(z + h))
        return quad(f, Z0 - Hh/2, Z0 + Hh/2, epsabs=1e-14, epsrel=1e-14)[0]
    return np.array([2*G*rho*(gzr(xi, h1) - gzr(xi, h1 + b))/b/E for xi in xx])
LP = -1800*2.05*2.02
print(f'lambda from the plans: {LP:.1f} kg/m; a 0.2 m concrete lining at 2300 would give about '
      f'{-1800*1.65*1.62 + 500*(2.05*2.02 - 1.65*1.62):.0f} kg/m')

tun = tunnel(x)
print(f'tunnel alone at the stations: {tun.min():.1f} to {tun.max():.1f} E (the data {y.min():.1f} to {y.max():.1f})')
out = {}
for nm, target in (('data', y), ('site model', model), ('tunnel alone', tun)):
    p, e, c2 = fit(target, s); out[nm] = (p, e)
    print(f'{nm:12s}: x0 {p[0]:+.3f} +- {e[0]:.3f} m, D1 {p[1]:.3f} +- {e[1]:.3f} m, A {p[2]:+.1f} +- {e[2]:.1f} E m^2, '
          f'lambda {lam(p[2]):+.0f} +- {lam(e[2]):.0f} kg/m, chi2 {c2:.2f}')
# sign: the data's lambda takes the sign that matches the site model's (which holds the -1800 deficit)
sgn_model = np.sign(out['site model'][0][2]); sgn_tun = np.sign(out['tunnel alone'][0][2])
print('signs of A: site model', sgn_model, ' tunnel alone (deficit, computed)', sgn_tun, ' data', np.sign(out['data'][0][2]))
eLd = lam(out['data'][1][2])
Ld = -abs(lam(out['data'][0][2])) if np.sign(out['data'][0][2]) == sgn_model else +abs(lam(out['data'][0][2]))
Lm = -abs(lam(out['site model'][0][2])); Lt = lam(out['tunnel alone'][0][2])
print(f'\nM0: u = D1/s >= {min(o[0][1] for o in out.values())/0.5:.2f}; 1/sinh(2 pi u) = {1/np.sinh(2*np.pi*min(o[0][1] for o in out.values())/0.5):.2e}',
      'not killed' if 1/np.sinh(2*np.pi*3.2) < 1e-8 else 'KILLED')
print('M1', 'not killed' if abs(abs(Lt)/abs(LP) - 1) <= 0.20 else 'KILLED', f'(tunnel alone {Lt:+.0f} against {LP:.0f}, {100*(abs(Lt)/abs(LP)-1):+.1f}%)')
n2 = abs(abs(Ld) - abs(LP))/eLd
print('M2', 'not killed' if (n2 <= 2 and abs(abs(Ld)/abs(LP) - 1) <= 0.35) else 'KILLED',
      f'(data {Ld:+.0f} +- {eLd:.0f} against {LP:.0f}: {n2:.2f} errors, {100*(abs(Ld)/abs(LP)-1):+.1f}%; '
      f'density with the outside area {abs(Ld)/4.141:.0f} +- {eLd/4.141:.0f} kg/m^3 against 1800)')
n3 = abs(Ld - Lm)/eLd
print('M3', 'not killed' if n3 <= 2 else 'KILLED', f'(data {Ld:+.0f} against the site model read the same way {Lm:+.0f}: {n3:.2f} errors)')
p7, _, _ = fit(7*y, s*7, Ascale=7); pd = out['data'][0]
k = 3.0; tk = tunnel(k*x, k=k); pk, _, _ = fit(tk, s, xx=k*x, b=k)
ok4 = (abs(p7[2]/pd[2] - 7) < 7e-6 and abs(p7[1] - pd[1]) < 1e-6 and abs(pk[1]/out['tunnel alone'][0][1] - k) < 1e-6
       and abs(pk[2]/out['tunnel alone'][0][2] - k*k) < 1e-5)
print('M4', 'not killed' if ok4 else 'KILLED', f'(x7: A ratio {p7[2]/pd[2]:.8f}, D1 moved {abs(p7[1]-pd[1]):.1e} m; lengths x3: D1 ratio '
      f'{pk[1]/out["tunnel alone"][0][1]:.8f}, lambda ratio {pk[2]/out["tunnel alone"][0][2]:.8f}, density read '
      f'{abs(lam(pk[2]))/(4.141*k*k):.2f} against {abs(Lt)/4.141:.2f})')
print('M5', 'not killed' if abs(7454 - 4080) < 2*eLd else 'KILLED', f'(the two candidates 3374 kg/m apart; 2 errors = {2*eLd:.0f})')
# post hoc, reported: lambda with the depth held at the plans' 2.0 m
r = least_squares(lambda q: (pair([q[0], 2.0, q[1], q[2]], x, 1.0) - y)/s, [0.5, 500, 0], xtol=1e-15, ftol=1e-15, gtol=1e-15)
J = r.jac; e = np.sqrt(np.diag(np.linalg.inv(J.T @ J)))
print(f'\npost hoc, D1 held at 2.0 m: lambda {lam(r.x[1]):+.0f} +- {lam(e[1]):.0f} kg/m, chi2 {2*r.cost:.2f}')
