# PRH run 1: Mercury's perihelion and the read sum's first nonlinear order. Plan: plans/prh-plan.md.
# Units G = c = 1 for P1-P4; SI for P5. Exact arithmetic (sympy) for P1-P4.
import sympy as sp
r, rp, R, M = sp.symbols('r rp R M', positive=True)
k = sp.symbols('k', real=True)   # real, not positive: P3's answer is negative (run 1's first output, prh_first.txt, had k positive and found no k)
pi = sp.pi

def S_radial(f_of_rp, rmin):
    """The read sum S[P](r) = ∫ P(x')/|x-x'| dV for a radial paint P(r') on r' > rmin, at r > rmin (shell by shell)."""
    inner = sp.integrate(4*pi*rp**2*f_of_rp, (rp, rmin, r)) / r
    outer = sp.integrate(4*pi*rp*f_of_rp, (rp, r, sp.oo))
    return sp.simplify(inner + outer)

out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)

say('PRH run 1')
# ---- P1
U = M/r
gradU2 = sp.diff(U, r)**2            # |∇U|^2 = M^2/r^4
S1 = S_radial(gradU2.subs(r, rp), R)
target = 4*pi*M**2/(R*r) - 2*pi*M**2/r**2
P1 = sp.simplify(S1 - target) == 0
say('P1  S[|grad U|^2](r>R) =', sp.expand(S1), '| expected 4 pi M^2/(R r) - 2 pi M^2/r^2 :', P1)

def beta_of(g00):
    """beta from g00 = -1 + 2U - 2 beta U^2: the coefficient of M^2/r^2 (R-dependent 1/r pieces are mass renormalization)."""
    e = sp.expand(g00)
    c2 = e.coeff(r, -2)
    return sp.simplify(-c2/(2*M**2))

# ---- P2, P3: the field's energy as mass paint, g00 = -1 + 2 S[rho + k*eps], eps = -|grad U|^2/(8 pi)
eps = -gradU2/(8*pi)
Seps = S_radial(eps.subs(r, rp), R)
g00_k = -1 + 2*(M/r) + 2*k*Seps
bk = beta_of(g00_k)
say('P3  mass paint rho + k*eps: beta(k) =', bk, '| expected -k/4 :', sp.simplify(bk + k/4) == 0)
b1 = bk.subs(k, 1)
say('P2  k = 1 (Newtonian field energy as mass): beta =', b1, '| expected -1/4 :', b1 == sp.Rational(-1, 4))
fac = sp.simplify((2 + 2*1 - b1)/3)
say('    perihelion factor (2 + 2 gamma - beta)/3 with gamma = 1:', fac, '| expected 17/12 :', fac == sp.Rational(17, 12))
kneed = sp.solve(sp.Eq(bk, 1), k)
say('    k needed for beta = 1:', kneed, '| expected [-4] :', kneed == [-4])

# ---- P4: the relaxed Einstein equations in harmonic gauge, static, to O(M^2)
# gothic metric G^{ab} = sqrt(-g) g^{ab} = eta^{ab} - h^{ab}; box h^{ab} = -16 pi tau^{ab};
# static: lap h^{ab} = -16 pi tau^{ab}  =>  h^{ab} = 4 S[tau^{ab}].
# tau^{ab} = (-g)(T^{ab} + t_LL^{ab} + t_H^{ab}); outside the source T = 0. At O(M^2) the quadratic pieces need
# only the first-order gothic metric, h^{00} = 4U, others 0 (TNS), and g = eta in their coefficients.
t, x, y, z = sp.symbols('t x y z', real=True)
X = [t, x, y, z]
rr = sp.sqrt(x**2 + y**2 + z**2)
eta = sp.diag(-1, 1, 1, 1)
h1 = sp.zeros(4); h1[0, 0] = 4*M/rr
Gup = eta - h1                       # gothic g^{ab} to first order
gup = eta; gdn = eta                  # metric in coefficients, zeroth order
d = lambda A, mu: sp.diff(A, X[mu])
R4 = range(4)
def tLL(a, b):
    """(-g) t_LL^{ab} times 16 pi (Landau-Lifshitz; Poisson and Will 2014 eq. 6.5), quadratic order."""
    s = 0
    for l in R4:
        for m in R4:
            s += d(Gup[a, b], l)*d(Gup[l, m], m) - d(Gup[a, l], l)*d(Gup[b, m], m)
            for rho in R4:
                for n in R4:
                    s += sp.Rational(1, 2)*gup[a, b]*gdn[l, m]*d(Gup[l, n], rho)*d(Gup[m, rho], n)
                    s -= gup[a, l]*gdn[m, n]*d(Gup[b, n], rho)*d(Gup[m, rho], l)
                    s -= gup[b, l]*gdn[m, n]*d(Gup[a, n], rho)*d(Gup[m, rho], l)
                    s += gdn[l, m]*gup[n, rho]*d(Gup[a, l], n)*d(Gup[b, m], rho)
    for l in R4:
        for m in R4:
            for n in R4:
                for rho in R4:
                    for sg in R4:
                        for ta in R4:
                            c = (2*gup[a, l]*gup[b, m] - gup[a, b]*gup[l, m])*(2*gdn[n, rho]*gdn[sg, ta] - gdn[rho, sg]*gdn[n, ta])
                            if c != 0:
                                s += sp.Rational(1, 8)*c*d(Gup[n, ta], l)*d(Gup[rho, sg], m)
    return sp.simplify(s)
def tH(a, b):
    """(-g) t_H^{ab} times 16 pi (harmonic-gauge term; Poisson and Will 2014 eq. 6.53)."""
    s = 0
    for m in R4:
        for n in R4:
            s += d(h1[a, n], m)*d(h1[b, m], n) - h1[m, n]*sp.diff(h1[a, b], X[m], X[n])
    return sp.simplify(s)
pt = {x: r, y: 0, z: 0}               # spherical symmetry: evaluate on the x axis
tau00 = sp.simplify(((tLL(0, 0) + tH(0, 0))/(16*pi)).subs(pt))
tautr = sp.simplify((sum(tLL(i, i) + tH(i, i) for i in (1, 2, 3))/(16*pi)).subs(pt))
say('P4  tau^00 (outside, O(M^2)) =', tau00, '=', sp.simplify(tau00/gradU2), '* |grad U|^2')
say('    trace tau^kk (outside, O(M^2)) =', tautr, '=', sp.simplify(tautr/gradU2), '* |grad U|^2')
h00 = 4*M/r + 4*S_radial(tau00.subs(r, rp), R)
hkk = 4*S_radial(tautr.subs(r, rp), R)
# convert: -g = -det(Gothic); g^{00} = G^{00}/sqrt(-g); static diagonal => g_00 = 1/g^{00}
eps_ = sp.symbols('eps_')
h00e = h00.subs(M, eps_*M); hkke = hkk.subs(M, eps_*M)
G00 = -1 - h00e
detG = G00*(1 - hkke)                 # det(diag(G00, delta - h^{ij})) to O(M^2); h^{ij} traceless part enters at higher order
g00 = sp.series(1/(G00/sp.sqrt(-detG)), eps_, 0, 3).removeO().subs(eps_, 1)
b4 = beta_of(g00)
say('    g_00 =', sp.expand(g00).coeff(r, -2)*r**-2, '+ (1/r terms incl. renormalized mass) - 1')
say('    beta =', b4, '| expected 1 :', b4 == 1)
# cross-check: Schwarzschild in harmonic coordinates, g00 = -(r - M)/(r + M)
bh = beta_of(sp.series(-(r - M)/(r + M), M, 0, 3).removeO())
say('    check, Schwarzschild in harmonic coordinates: beta =', bh)


# ---- P5: Mercury (SI). Values read after the plan:
# JPL approximate positions (Standish), Table 1, 1800-2050: a = 0.38709927 au, e = 0.20563593.
# JPL planetary physical parameters: sidereal orbital period 0.2408467 yr (Julian years, 365.25 d).
# Will 2014, Living Rev. Rel. 17, 4, sec. 4.2: "beta-1=(-4.1+-7.8)x10^-5" (Mercury, Cassini gamma adopted);
# Table 4: beta-1 perihelion shift limit 8x10^-5.
from fractions import Fraction
import math
GM = 1.32712440018e20; c = 299792458.0; au = 149597870700.0
a = 0.38709927*au; e = 0.20563593; P_days = 0.2408467*365.25
p = a*(1 - e**2)
dw_orbit = 6*math.pi*GM/(c**2*p)               # rad per orbit at beta = gamma = 1 (6 pi: the orbit's declared full turn)
orbits = 36525.0/P_days
arcsec = 180*3600/math.pi
gr = dw_orbit*orbits*arcsec
say('P5  Mercury, beta = gamma = 1: %.4f arcsec/century | expected 42.98 +- 0.05: %s' % (gr, abs(gr - 42.98) <= 0.05))
for name, beta in (('P2, beta = -1/4', -0.25),):
    say('    %s: %.2f arcsec/century (factor %.4f)' % (name, gr*(2 + 2 - beta)/3, (4 - beta)/3))
m, s_ = -4.1e-5, 7.8e-5
say('    Will 2014: beta-1 = (-4.1 +- 7.8)e-5; beta = 1 at %.2f sigma: within: %s' % ((0 - m)/s_, abs(0 - m) <= s_))
say('    beta = -1/4 at %.0f sigma; against Table 4 limit 8e-5: %.0f limits' % (abs(-1.25 - m)/s_, 1.25/8e-5))
open('runs/prh/prh.txt', 'w').write('\n'.join(out) + '\n')
