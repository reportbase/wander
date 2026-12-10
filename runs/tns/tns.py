"""TNS: a tensor paint read and summed, against scalar paints (plans/tns-plan.md). G = c = 1, signature -+++."""
import os
import sympy as sp

out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)

a, D, x, r, b, z, M, Z1, Z2 = sp.symbols('a D x r b z M Z1 Z2', positive=True)
rho = 1/(sp.Rational(4, 3)*sp.pi*a**3)*M      # uniform ball of mass M, radius a

# The read with distance weight: along a ray from the point, int rho r dr over the chord = rho (r2^2 - r1^2)/2
# = rho * 2 D cos(th) sqrt(a^2 - D^2 sin^2 th); summed over directions with x = sin(th): dOmega = 2 pi x dx / cos(th).
pot = sp.simplify(2*sp.pi*sp.integrate(rho*2*D*sp.sqrt(a**2 - D**2*x**2)*x, (x, 0, a/D)))
X1a = sp.simplify(pot - M/D) == 0
say('X1 the summed read of T_00 (weighted by distance) =', pot, '| = M/D:', X1a)

eta = sp.diag(-1, 1, 1, 1)
hbar = sp.zeros(4, 4); hbar[0, 0] = 4*pot.subs(D, r)            # tensor paint: T_00 = rho, the rest 0
trace = sum(eta[i, i]*hbar[i, i] for i in range(4))             # eta^{mu nu} = eta for diagonal -+++
h = sp.simplify(hbar - eta*trace/2)
gamma_t = sp.simplify(h[3, 3]/h[0, 0])
X1 = X1a and sp.simplify(h[0, 0] - 2*M/r) == 0 and all(sp.simplify(h[i, i] - 2*M/r) == 0 for i in (1, 2, 3)) and gamma_t == 1
say('X1 h_00 =', h[0, 0], ', h_ii =', [h[i, i] for i in (1, 2, 3)], '| gamma =', gamma_t, '| holds:', X1)

def deflection(h00, hzz):
    """half the integral along z of d/db (h_00 + h_zz), at r = sqrt(b^2 + z^2); returns its magnitude."""
    f = (h00 + hzz).subs(r, sp.sqrt(b**2 + z**2))
    return sp.simplify(-sp.Rational(1, 2)*sp.integrate(sp.diff(f, b), (z, -sp.oo, sp.oo)))
al_t = deflection(h[0, 0], h[3, 3])
X2 = sp.simplify(al_t - 4*M/b) == 0 and not al_t.has(sp.pi)
say('X2 tensor paint: deflection =', al_t, '| = 4M/b, no pi:', X2)

al_n = deflection(2*M/r, 0)                         # mass only, into g_00 (Newtonian limit): gamma = 0
al_N = deflection(2*M/r, -2*M/r)                    # Nordstrom: h = -2M/r eta, so h_00 = +2M/r, h_zz = -2M/r: gamma = -1
X3 = sp.simplify(al_n - 2*M/b) == 0 and al_N == 0
say('X3 scalar paints: Newtonian limit (gamma 0) deflection =', al_n, '; Nordstrom (gamma -1) =', al_N, '| holds:', X3)

# X4: Cassini, gamma - 1 = (2.1 +/- 2.3) e-5 (Bertotti, Iess and Tortora 2003)
c_mean, c_sig = 2.1e-5, 2.3e-5
zs = {g: (g - 1 - c_mean)/c_sig for g in (1, 0, -1)}
X4a = abs(zs[1]) < 1
say('X4 Cassini: gamma = 1 at', f'{zs[1]:+.2f}', 'sigma; gamma = 0 at', f'{zs[0]:+.0f}', 'sigma; gamma = -1 at', f'{zs[-1]:+.0f}', 'sigma')
# Shapiro delay, one way: (1/2) int (h_00 + h_zz) dz from -Z1 to Z2, gamma general
g = sp.symbols('gamma')
oneway = sp.Rational(1, 2)*sp.integrate((2*M + 2*g*M)/sp.sqrt(b**2 + z**2), (z, -Z1, Z2))
lead = sp.limit(sp.simplify(oneway - (1 + g)*M*sp.log(4*Z1*Z2/b**2)), Z1, sp.oo)
lead = sp.limit(lead, Z2, sp.oo)
X4b = sp.simplify(lead) == 0
say('X4 Shapiro one way =', sp.simplify(oneway), '| minus (1+gamma) M ln(4 Z1 Z2/b^2) -> ', sp.simplify(lead), 'as Z1, Z2 -> oo:', X4b,
    '| round trip twice that, (1+gamma) 2M ln(4 r1 r2/b^2)')
X4 = X4a and X4b
say('X4 holds:', X4)
say('KX killed:', not (X1 and X2 and X3 and X4))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tns.txt'), 'w').write('\n'.join(out) + '\n')
