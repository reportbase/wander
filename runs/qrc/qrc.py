"""QRC: uniform pure states, real against complex, and the read's heat (plans/qrc-plan.md). python3 runs/qrc/qrc.py"""
import numpy as np, sympy as sp
from scipy import stats
out=[]
def say(*a): line=' '.join(str(x) for x in a); print(line); out.append(line)

# ---- exact (sympy) ----
th, r, p = sp.symbols('theta r p', positive=True)
# R1: real qubit, theta uniform on (-pi/2, pi/2): zeta = tan(theta); density of zeta = (1/pi) dtheta/dzeta
z = sp.symbols('z', real=True)
dens_real = sp.simplify((1/sp.pi) * sp.diff(sp.atan(z), z))
say('R1 density of zeta (real):', dens_real)
# p = cos^2 theta, theta uniform on (0, pi/2) by symmetry: CDF P(p<=x) = P(cos^2 th <= x) = 1 - (2/pi) acos(sqrt x)
x = sp.symbols('x', positive=True)
cdf_p_real = 1 - (2/sp.pi)*sp.acos(sp.sqrt(x))
say('R1 density of p (real):', sp.simplify(sp.diff(cdf_p_real, x)), '  arcsine 1/(pi sqrt(p(1-p))):', sp.simplify(sp.diff(cdf_p_real, x) - 1/(sp.pi*sp.sqrt(x*(1-x)))) == 0)
# R2: complex qubit: Haar = uniform on Bloch sphere; |psi0|^2 = p uniform; |zeta|^2 = (1-p)/p
# P(|zeta| <= r) = P(p >= 1/(1+r^2)) = 1 - 1/(1+r^2) = r^2/(1+r^2)
cdf_c = r**2/(1+r**2)
dens_c_plane = sp.simplify(sp.diff(cdf_c, r) / (2*sp.pi*r))
say('R2 P(|zeta|<=r) complex:', cdf_c, '  density in the plane:', dens_c_plane, '  median r:', sp.solve(sp.Eq(cdf_c, sp.Rational(1,2)), r))
cdf_2dc = 1 - 1/sp.sqrt(1+r**2)
say('R2 2D Cauchy P(|zeta|<=r):', cdf_2dc, '  median r:', sp.solve(sp.Eq(cdf_2dc, sp.Rational(1,2)), r))
say('R2 laws differ:', sp.simplify(dens_c_plane - 1/(2*sp.pi*(1+r**2)**sp.Rational(3,2))) != 0)

# ---- sampled (R3, R4) ----
rng = np.random.default_rng(20261207)
qs = [0.1, 0.25, 0.5, 0.75, 0.9]
ok_all = True
for d in (2, 3, 5):
    for kind in ('real', 'complex'):
        n = 10**6
        g = rng.standard_normal((n, d)) if kind == 'real' else (rng.standard_normal((n, d)) + 1j*rng.standard_normal((n, d)))
        g /= np.linalg.norm(g, axis=1, keepdims=True)
        zeta = g[:, 1] / g[:, 0]
        pw = np.abs(g[:, 0])**2
        if kind == 'real':
            ex_z = stats.cauchy.ppf(qs)                       # zeta itself standard Cauchy
            sm_z = np.quantile(zeta.real, qs)
            ex_p = stats.beta(0.5, (d-1)/2).ppf(qs)
        else:
            a2 = np.abs(zeta)**2
            ex_z = np.array(qs)/(1-np.array(qs))             # P(|zeta|^2 <= x) = x/(1+x) -> quantile q/(1-q)
            sm_z = np.quantile(a2, qs)
            ex_p = stats.beta(1, d-1).ppf(qs)
        sm_p = np.quantile(pw, qs)
        # standard error of a quantile: sqrt(q(1-q)/n)/f(x_q), via a local density estimate
        def se(sample, q):
            lo, hi = np.quantile(sample, [q-0.002, q+0.002]); return np.sqrt(q*(1-q)/n) * (hi-lo)/0.004
        zs = max(abs(a-b)/se(zeta.real if kind=='real' else np.abs(zeta)**2, q) for a,b,q in zip(sm_z, ex_z, qs))
        ps = max(abs(a-b)/se(pw, q) for a,b,q in zip(sm_p, ex_p, qs))
        medabs = np.median(np.abs(zeta))
        ok = zs < 4 and ps < 4
        ok_all &= ok
        say(f'R3/R4 d={d} {kind:7s}: ratio quantiles worst {zs:.2f} SE, Born weight worst {ps:.2f} SE, median |zeta| {medabs:.4f}', 'ok' if ok else 'FAIL')
say('R3/R4 all within 4 SE:', ok_all)
open('runs/qrc/qrc-out.txt','w').write('\n'.join(out)+'\n')
