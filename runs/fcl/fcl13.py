# FCL run 13 (plans/fcl-plan.md): the depth rule on a measured gravity gradient, Stray et al. 2022's tunnel (Nature 602,
# 590; Source Data Fig. 3, sheet Figure3a, CC BY 4.0, not committed). Usage: python3 -I runs/fcl/fcl13.py <MOESM4 xlsx>
import sys, numpy as np, openpyxl
from scipy.optimize import least_squares
ws = openpyxl.load_workbook(sys.argv[1], read_only=True)['Figure3a']
rows = [r for r in ws.iter_rows(min_row=2, values_only=True) if r[0] is not None and r[1] is not None]
x = np.array([r[0] for r in rows], float); y = np.array([r[1] for r in rows], float)
s_stat = np.array([r[2] for r in rows], float); s_tot = np.array([r[3] for r in rows], float)
print(f'stations {len(x)}, x {x.min()} to {x.max()}, gradient {y.min():.1f} to {y.max():.1f} E')
for xi, yi, a, b in zip(x, y, s_stat, s_tot): print(f'  {xi:+.2f}  {yi:8.2f}  ±{a:.2f} (total ±{b:.2f})')

def line(p, xx):      # J1: a line at depth z below a point gradiometer: (u² − z²)/(u² + z²)²
    x0, z, A, c = p; u = xx - x0; return A*(u*u - z*z)/(u*u + z*z)**2 + c
def pair(p, xx, b=1.0):   # J1′: (g(lower) − g(upper))/b for a line, D₁ to the lower sensor, D₂ = D₁ + b
    x0, D1, A, c = p; u = xx - x0; D2 = D1 + b; return A*(D1/(u*u + D1*D1) - D2/(u*u + D2*D2))/b + c

def fit(f, s, p0s):
    best = None
    for p0 in p0s:
        r = least_squares(lambda p: (f(p, x) - y)/s, p0)
        if best is None or r.cost < best.cost: best = r
    J = best.jac; cov = np.linalg.inv(J.T @ J); dof = len(x) - 4
    return best.x, np.sqrt(np.diag(cov)), 2*best.cost, dof

starts = [[x0, z, A, 0] for x0 in (-1, 0, 0.5, 1) for z in (1, 2, 3) for A in (-500, 500)]
out = []
# the statistical errors are 0 at x = 0 (the values are referenced to that station), so only the total errors are used
for nm, s in (('total', s_tot),):
    for mn, f in (('J1 point line', line), ("J1' sensor pair", pair)):
        p, e, c2, dof = fit(f, s, starts)
        p[1] = abs(p[1])
        crossings = (p[0] - p[1], p[0] + p[1]) if f is line else (p[0] - np.sqrt(p[1]*(p[1]+1)), p[0] + np.sqrt(p[1]*(p[1]+1)))
        out.append((nm, mn, p, e, c2, dof, crossings))
        print(f'{nm:11s} {mn:16s}: x0 {p[0]:+.3f} ± {e[0]:.3f}, depth {p[1]:.3f} ± {e[1]:.3f} m, A {p[2]:.1f}, c {p[3]:+.1f};'
              f' chi2 {c2:.1f} on {dof} ({c2/dof:.2f}); zero crossings {crossings[0]:+.2f}, {crossings[1]:+.2f}')
# J3: values × 7
p7 = least_squares(lambda p: (line(p, x) - 7*y)/(7*s_tot), out[0][2]).x
print('J3: depth moves by', abs(abs(p7[1]) - out[0][2][1]))
# scoring, on the total errors (the stated errors, as the plan said)
_, _, p, e, c2, dof, cr = out[0]
print('J1', 'not killed' if (min(abs(p[1]-1.89), abs(p[1]-2.09)) <= 2*e[1] or 1.89 <= p[1] <= 2.09) and abs(p[1]/1.99 - 1) <= 0.25 else 'KILLED', f'(z {p[1]:.3f} ± {e[1]:.3f})')
print('J2', 'not killed' if c2/dof <= 2 else 'KILLED', f'({c2/dof:.2f})')
print('J3', 'not killed' if abs(abs(p7[1]) - p[1]) < 1e-6 else 'KILLED')
print('J4', 'not killed' if x.min() < cr[0] and cr[1] < x.max() else 'KILLED', f'(crossings {cr[0]:+.2f}, {cr[1]:+.2f}; stations {x.min()} to {x.max()})')
_, _, q, eq, c2q, dofq, crq = out[1]
ok = abs(q[1] - 2.0) <= 2*eq[1] and abs(q[1]/2.0 - 1) <= 0.25 and abs(q[0] - 0.53) <= 2*eq[0]
print("J1'", 'not killed' if ok else 'KILLED', f'(D1 {q[1]:.3f} ± {eq[1]:.3f} against 2.0; x0 {q[0]:+.3f} ± {eq[0]:.3f} against +0.53; chi2/dof {c2q/dofq:.2f})')
# post hoc (after J3's kill): the same fit on 7× the values, started at 7× the amplitude, tolerances at 1e-15
p0 = out[0][2].copy(); p0[2] *= 7; p0[3] *= 7
f1 = least_squares(lambda p: (line(p, x) - y)/s_tot, out[0][2], xtol=1e-15, ftol=1e-15, gtol=1e-15).x
f7 = least_squares(lambda p: (line(p, x) - 7*y)/(7*s_tot), p0, xtol=1e-15, ftol=1e-15, gtol=1e-15).x
print('post hoc J3, tight tolerances: depth moves by', abs(abs(f7[1]) - abs(f1[1])))
