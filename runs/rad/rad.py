"""RAD: step 2 of essay 38 §7 in exact arithmetic (plans/rad-plan.md).
Every facing's Lambert-weighted read at one place, summed over facings."""
import os, itertools
import sympy as sp
import mpmath as mp
import numpy as np
from scipy.optimize import minimize

out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)

th, ph, r, s = sp.symbols('theta phi r s', positive=True)

# S1 on the axis (u = z): sum over facings n of max(0, n.u) = hemisphere of cos
S1a = sp.integrate(sp.integrate(sp.cos(th)*sp.sin(th), (th, 0, sp.pi/2)), (ph, 0, 2*sp.pi))
say('S1 axis: integral =', S1a, '| equals pi:', sp.simplify(S1a - sp.pi) == 0)
# S1 off the axis, a second route: u = (sin b, 0, cos b); for each phi, n.u = R cos(theta - delta);
# theta-integral done in closed form over the positive part, phi numerically at 40 digits.
mp.mp.dps = 40
def S1_off(b):
    b = mp.mpf(b)
    def inner(p):
        A = mp.cos(p)*mp.sin(b); B = mp.cos(b)      # n.u = A sin(t) + B cos(t)
        R = mp.sqrt(A*A + B*B); d = mp.atan2(A, B)  # = R cos(t - d)
        F = lambda t: A*(t/2 - mp.sin(2*t)/4) + B*(mp.sin(t)**2/2)   # antiderivative of (A sin t + B cos t) sin t
        tot = mp.mpf(0)
        for k in (-1, 0, 1):   # the positive part repeats every 2 pi; the first run missed the wrapped copy
            lo = max(mp.mpf(0), d - mp.pi/2 + 2*k*mp.pi); hi = min(mp.pi, d + mp.pi/2 + 2*k*mp.pi)
            if hi > lo: tot += F(hi) - F(lo)
        return tot
    return mp.quad(inner, [0, mp.pi/2, mp.pi, 3*mp.pi/2, 2*mp.pi])
offs = []
for b in ['0.3', '1.0', '1.4', '2.5']:
    v = S1_off(b); offs.append(abs(v - mp.pi))
    say(f'S1 u at {b} rad from the axis: {mp.nstr(v, 30)}  |.-pi| = {mp.nstr(abs(v - mp.pi), 3)}')
S1 = sp.simplify(S1a - sp.pi) == 0 and max(offs) < mp.mpf('1e-30')
say('S1 holds:', S1)

# S2: summed over facings, a direction's weight is pi (S1), so a disc's weight is pi x its solid angle;
# share of the sky T = (1 - cos a)/2, cos a = s/sqrt(1+s^2), s = d/a.
ca = s/sp.sqrt(1 + s**2)
solid = 2*sp.pi*(1 - ca)
T = sp.simplify(sp.pi*solid/(sp.pi*4*sp.pi))
S2 = sp.simplify(T - (1 - ca)/2) == 0
say('S2 take share T(s) =', T, '| = (1 - cos a)/2:', S2)
# S3: falloff
lim_T = sp.limit(T*s**2, s, sp.oo); E = 1/(1 + s**2); lim_E = sp.limit(E*s**2, s, sp.oo)
S3 = lim_T == sp.Rational(1, 4) and lim_E == 1
say('S3 s^2 T -> ', lim_T, ', s^2 E ->', lim_E, '| holds:', S3)
# S4: corner gone
sumE = sp.simplify(E + E.subs(s, 1/s)); sumT = sp.simplify(T + T.subs(s, 1/s))
T1 = sp.nsimplify(sp.simplify(T.subs(s, 1)))
notconst = sp.simplify(sp.diff(sumT, s)) != 0 and abs(float(sumT.subs(s, 2)) - float(sumT.subs(s, 1))) > 1e-6
S4 = sumE == 1 and notconst and sp.simplify(T1 - (1 - 1/sp.sqrt(2))/2) == 0
say('S4 E(s)+E(1/s) =', sumE, '| T(s)+T(1/s) =', sumT, '; at s=1:', sp.N(sumT.subs(s, 1), 8), ', s=2:', sp.N(sumT.subs(s, 2), 8),
    '| T(1) =', T1, '=', sp.N(T1, 8), '| holds:', S4)
# S5: the stereographic chart; facing n = (2x, 2y, 1 - r^2)/(1 + r^2), dOmega = 4 dx dy/(1 + r^2)^2.
w = (1 - r**2)/(1 + r**2)                       # n.u for u = z, rational
dens = 4/(1 + r**2)**2
integrand = sp.simplify(w*dens*r)               # per dr dphi
rad_part = sp.integrate(integrand, (r, 0, 1))
S5 = integrand.is_rational_function(r) and rad_part == sp.Rational(1, 2) and sp.simplify(rad_part*2*sp.pi - sp.pi) == 0
say('S5 integrand per dr dphi =', integrand, '(rational:', integrand.is_rational_function(r), ') | radial part =', rad_part,
    '| times the full turn 2pi =', rad_part*2*sp.pi, '| holds:', S5)

# S6: finite sets of facings
phi_g = (1 + 5**0.5)/2
octa = [v for v in itertools.product([-1, 0, 1], repeat=3) if sum(abs(c) for c in v) == 1]
ico = []
for a, b in [(1, phi_g)]:
    for s1 in (1, -1):
        for s2 in (1, -1):
            ico += [(0, s1*a, s2*b), (s1*a, s2*b, 0), (s2*b, 0, s1*a)]
dode = [v for v in itertools.product([-1, 1], repeat=3)]
for s1 in (1, -1):
    for s2 in (1, -1):
        dode += [(0, s1/phi_g, s2*phi_g), (s1/phi_g, s2*phi_g, 0), (s2*phi_g, 0, s1/phi_g)]
def unit(vs): V = np.array(vs, float); return V/np.linalg.norm(V, axis=1)[:, None]
sets = [('octahedron, 6', unit(octa)), ('icosahedron, 12', unit(ico)), ('dodecahedron, 20', unit(dode))]
rng = np.random.default_rng(1)
G = rng.normal(size=(400000, 3)); G /= np.linalg.norm(G, axis=1)[:, None]
ratios = []
for name, N in sets:
    f = lambda u: np.maximum(0, N @ (u/np.linalg.norm(u))).sum()
    vals = np.maximum(0, G @ N.T).sum(1)
    lo_u = G[vals.argmin()]; hi_u = G[vals.argmax()]
    lo = minimize(f, lo_u, method='Nelder-Mead', options={'xatol': 1e-12, 'fatol': 1e-14, 'maxiter': 20000}).fun
    hi = -minimize(lambda u: -f(u), hi_u, method='Nelder-Mead', options={'xatol': 1e-12, 'fatol': 1e-14, 'maxiter': 20000}).fun
    lo = min(lo, vals.min()); hi = max(hi, vals.max())
    ratios.append(hi/lo)
    say(f'S6 {name} facings (count {len(N)}): sum ranges {lo:.10f} to {hi:.10f}, ratio {hi/lo:.10f}; mean over u {vals.mean():.6f} (whole sphere: N/4 = {len(N)/4})')
S6 = all(q > 1 + 1e-9 for q in ratios) and ratios[0] > ratios[1] > ratios[2] and abs(ratios[0] - 3**0.5) < 1e-8
say('S6 octahedron ratio - sqrt3 =', f'{ratios[0] - 3**0.5:.2e}', '| holds:', S6)
say('KR killed:', not (S1 and S2 and S3 and S4 and S5 and S6))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rad.txt'), 'w').write('\n'.join(out) + '\n')
