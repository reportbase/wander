"""PFL: the plain and the faced laws, and where a measurement's states fall (plans/pfl-plan.md).
Exact: sympy for the derivations (symbolic integrals, rational points); mpmath at 40 digits for shares and medians.
A sampled cross-check at the end is reported, not counted."""
import random
import sympy as sp
from mpmath import mp, mpf, quad, findroot, sqrt as msqrt, gamma as mgamma, pi as mpi, inf as minf
mp.dps = 40
random.seed(20261207)

Q = sp.Symbol('Q', positive=True)            # Q = 1 + s^2, so h^2 = 1/Q
s, r, u, R, A, y, d, G, M, lam, a, z = sp.symbols('s r u R A y d G M lam a z', positive=True)
xx = sp.Symbol('x', real=True)

def c(n): return sp.gamma(sp.Rational(n + 1, 2)) / sp.pi**sp.Rational(n + 1, 2)      # plain law's constant
def f(n): return sp.gamma(sp.Rational(n, 2) + 1) / sp.pi**sp.Rational(n, 2)          # faced law's constant
def area(m): return 2 * sp.pi**sp.Rational(m, 2) / sp.gamma(sp.Rational(m, 2))       # |S^(m-1)| in R^m
def zero(e): return sp.simplify(e) == 0
verdict = {}
def judge(key, ok):
    verdict[key] = verdict.get(key, True) and bool(ok)

print("P1  real amplitudes with n + 1 outcomes against the plain law on n directions")
for n in range(1, 6):
    # ratios t = psi_rest/psi_0 of a Gaussian vector (even over rays): integrate out psi_0's size
    p_real = 2 * (2 * sp.pi)**sp.Rational(-(n + 1), 2) * sp.integrate(u**n * sp.exp(-u**2 * Q / 2), (u, 0, sp.oo))
    ok1 = zero(p_real - c(n) * Q**sp.Rational(-(n + 1), 2))
    # the plain law from the hemisphere's area element: map x -> (x, 1)/sqrt(1 + |x|^2), Gram determinant
    xs = sp.symbols(f'x1:{n + 1}', real=True)
    q = 1 + sum(t**2 for t in xs)
    U = sp.Matrix(list(xs) + [1]) / sp.sqrt(q)
    J = U.jacobian(xs)
    ok2 = True
    for _ in range(20):
        pt = {t: sp.Rational(random.randint(-12, 12), random.randint(1, 9)) for t in xs}
        Jp = J.subs(pt)
        Gm = (Jp.T * Jp).applyfunc(sp.expand)
        qq = q.subs(pt)
        ok2 = ok2 and all(e.is_Rational for e in Gm) and Gm.det() == qq**(-(n + 1))
    ok3 = zero(2 / area(n + 1) - c(n))       # the area element over the hemisphere's area: the plain constant
    tot = sp.simplify(area(n) * sp.integrate(r**(n - 1) * (1 + r**2)**sp.Rational(-(n + 1), 2), (r, 0, sp.oo)))
    ok4 = zero(tot - area(n + 1) / 2)
    print(f"  n={n}: ratios' law = c_n h^(n+1) {ok1}; Gram det = h^(2n+2) at 20 rational points {ok2}; "
          f"c_n = 2/|S^n| {ok3}; hemisphere total {ok4}")
    judge('P1', ok1 and ok2 and ok3 and ok4)

print("P2  complex amplitudes with k + 1 outcomes against the faced law on 2k directions")
for k in range(1, 5):
    p_cplx = (1 / sp.pi)**(k + 1) * 2 * sp.pi * sp.integrate(u**(2 * k + 1) * sp.exp(-u**2 * Q), (u, 0, sp.oo))
    ok1 = zero(p_cplx - sp.factorial(k) / sp.pi**k * Q**(-(k + 1)))
    ok2 = zero(sp.factorial(k) / sp.pi**k - f(2 * k))
    print(f"  k={k}: ratios' law = (k!/pi^k)(1 + |zeta|^2)^-(k+1) {ok1}; = f_2k h^(2k+2) {ok2}")
    judge('P2', ok1 and ok2)
for n in range(1, 9):
    # the faced law: the plain area element h^(n+1) times the facing's cosine h; its total is the unit ball's volume
    tot = sp.simplify(area(n) * sp.integrate(r**(n - 1) * (1 + r**2)**sp.Rational(-(n + 2), 2), (r, 0, sp.oo)))
    ok = zero(tot - 1 / f(n))
    judge('P2', ok)
    print(f"  n={n}: total of h^(n+2) over the screen = pi^(n/2)/Gamma(n/2+1) (so f_n = 1/that) {ok}")
print("  k=1: QRC's 1/(pi(1+|zeta|^2)^2) and FCL S4's 1/(pi(1+r^2)^2):", zero(f(2) - 1 / sp.pi))

print("P3  the half-slope: an even Bloch sphere is the faced plane")
# Bloch height of a normalized state with ratio zeta, |zeta| = s: |psi0|^2 - |psi1|^2 = (1 - s^2)/(1 + s^2)
zh = (1 - s**2) / (1 + s**2)
ok1 = zero(zh - (1 / (1 + s**2) - s**2 / (1 + s**2)))
# Archimedes: the sphere's area element in (height, azimuth) is dz dphi exactly
ph = sp.Symbol('phi', real=True)
X = sp.Matrix([sp.sqrt(1 - z**2) * sp.cos(ph), sp.sqrt(1 - z**2) * sp.sin(ph), z])
Jz = X.jacobian([z, ph])
ok2 = zero((Jz.T * Jz).det() - 1)
dens_s = sp.simplify(sp.Rational(1, 2) * sp.Abs(sp.diff(zh, s)))
ok3 = zero(dens_s - 2 * s / (1 + s**2)**2)
ok4 = zero(sp.integrate(2 * u / (1 + u**2)**2, (u, 0, s)) - s**2 / (1 + s**2))
print(f"  Bloch height (1-s^2)/(1+s^2) = h^2 - v^2 {ok1}; Archimedes, area element dz dphi {ok2}; "
      f"density of s from an even height = 2 s h^4 {ok3}; share within s = v^2 {ok4}")
judge('P3', ok1 and ok2 and ok3 and ok4)

print("P4  Student's t: plain with one degree of freedom, faced with two; marginals")
def tdens(nu, n, sig):
    nu = sp.Integer(nu)
    return (sp.gamma((nu + n) / 2) / (sp.gamma(nu / 2) * (nu * sp.pi)**sp.Rational(n, 2) * sig**n)
            * (1 + (Q - 1) / (nu * sig**2))**(-(nu + n) / 2))
for n in range(1, 7):
    ok1 = zero(tdens(1, n, 1) - c(n) * Q**sp.Rational(-(n + 1), 2))
    ok2 = zero(tdens(2, n, 1 / sp.sqrt(2)) - f(n) * Q**sp.Rational(-(n + 2), 2))
    ok3 = ok4 = True
    if n >= 2:   # integrate out one direction: A^2 = 1 + |x'|^2
        mp_ = sp.integrate((A**2 + y**2)**sp.Rational(-(n + 1), 2), (y, -sp.oo, sp.oo))
        ok3 = zero(c(n) * mp_ - c(n - 1) * A**(-n))
        mf_ = sp.integrate((A**2 + y**2)**sp.Rational(-(n + 2), 2), (y, -sp.oo, sp.oo))
        ok4 = zero(f(n) * mf_ - f(n - 1) * A**(-(n + 1)))
    # the faced law's one coordinate, from the n-dim law directly (mpmath): share with |x_1| <= 1/sqrt(3)
    fn = mpf(sp.N(f(n), 50))
    if n == 1:
        one = lambda x1: fn * (1 + x1**2)**(-mpf(3) / 2)
    else:
        Sn1 = mpf(sp.N(area(n - 1), 50))
        one = lambda x1, n=n, fn=fn, Sn1=Sn1: fn * Sn1 * quad(lambda p: p**(n - 2) * (1 + x1**2 + p**2)**(-mpf(n + 2) / 2),
                                                          [0, 1, minf])
    m3 = 1 / msqrt(3)
    share = 2 * quad(one, [0, m3])
    ok5 = abs(share - mpf(1) / 2) < mpf(10)**-30
    print(f"  n={n}: plain = t_1 {ok1}; faced = t_2 at scale 1/sqrt2 {ok2}; plain marginal plain {ok3}; "
          f"faced marginal faced {ok4}; faced one coordinate, share within 1/sqrt3 = {mp.nstr(share, 32)} {ok5}")
    judge('P4', ok1 and ok2 and ok3 and ok4 and ok5)

print("P5  Born's weight h^2 as a density")
line = sp.integrate(1 / (1 + s**2), (s, -sp.oo, sp.oo))
plane = sp.simplify(sp.integrate(2 * sp.pi * u / (1 + u**2), (u, 0, R)))
ok1, ok2 = zero(line - sp.pi), zero(plane - sp.pi * sp.log(1 + R**2))
eq = [(lab, n) for n in range(1, 7) for lab, p in (('plain', n + 1), ('faced', n + 2)) if p == 2]
print(f"  over the line: {line} {ok1}; over the plane within R: {plane} {ok2}, no finite whole: "
      f"{sp.limit(plane, R, sp.oo)}; laws with the weight's form h^2: {eq}")
judge('P5', ok1 and ok2 and eq == [('plain', 1)])

print("P6  where the exchange lives (shares within s and within 1/s; 20 rational s)")
S20 = [mpf(p) / q for p, q in [(1, 9), (1, 5), (1, 3), (1, 2), (2, 3), (3, 4), (4, 5), (1, 1), (5, 4), (3, 2), (2, 1),
                               (5, 2), (3, 1), (4, 1), (5, 1), (7, 1), (9, 1), (11, 3), (13, 5), (17, 10)]]
def share(kind, n, sv):
    k = n + 1 if kind == 'plain' else n + 2
    C = mpf(sp.N((c(n) if kind == 'plain' else f(n)) * area(n), 50))
    return C * quad(lambda t: t**(n - 1) * (1 + t * t)**(-mpf(k) / 2), [0, sv])
passing, med = [], {}
for kind in ('plain', 'faced'):
    for n in range(1, 7):
        dev = max(abs(share(kind, n, sv) + share(kind, n, 1 / sv) - 1) for sv in S20)
        m = findroot(lambda t: share(kind, n, t) - mpf(1) / 2, mpf(1.5))
        med[(kind, n)] = m
        if kind == 'faced':
            vn = max(abs(share(kind, n, sv) - (sv * sv / (1 + sv * sv))**(mpf(n) / 2)) for sv in S20)
            mex = 1 / msqrt(mpf(2)**(mpf(2) / n) - 1)
            extra = f"; share - v^n {mp.nstr(vn, 3)}; median - 1/sqrt(2^(2/n) - 1) {mp.nstr(m - mex, 3)}"
            judge('P6', vn < mpf(10)**-30)
        else:
            extra = ""
        if dev < mpf(10)**-30: passing.append((kind, n))
        print(f"  {kind} n={n}: max |share(s) + share(1/s) - 1| = {mp.nstr(dev, 3)}; median {mp.nstr(m, 12)}{extra}")
        judge('P6', dev < mpf(10)**-30 or dev > mpf(10)**-3)
judge('P6', passing == [('plain', 1), ('faced', 2)])
judge('P6', abs(med[('plain', 1)] - 1) < mpf(10)**-30 and abs(med[('faced', 2)] - 1) < mpf(10)**-30)
judge('P6', all(abs(m - 1) > mpf(10)**-3 for key, m in med.items() if key not in passing))
print(f"  laws keeping the exchange: {passing}")
print(f"  three outcomes: real (plain n=2) median {mp.nstr(med[('plain', 2)], 15)} (sqrt3 {mp.nstr(msqrt(3), 15)}); "
      f"complex (faced n=4) median {mp.nstr(med[('faced', 4)], 15)} (1/sqrt(sqrt2 - 1) "
      f"{mp.nstr(1 / msqrt(msqrt(2) - 1), 15)})")

print("P7  the other plays' members")
rho = sp.Symbol('rho', positive=True)
gz = G * M * d / (d**2 + rho**2)**sp.Rational(3, 2)                 # Newton, vertical part, point mass at depth d
ok1 = zero(gz.subs(rho, s * d) - G * M / d**2 * (1 + s**2)**sp.Rational(-3, 2))
ok2 = zero(sp.integrate(2 * sp.pi * rho * gz, (rho, 0, sp.oo)) - 2 * sp.pi * G * M)
gl = sp.integrate(G * lam * d / (d**2 + xx**2 + y**2)**sp.Rational(3, 2), (y, -sp.oo, sp.oo))   # a line of mass
ok3 = zero(gl - 2 * G * lam * d / (d**2 + xx**2))
ok4 = zero((2 * G * lam * d / (d**2 + xx**2)).subs(xx, s * d) - 2 * G * lam / d / (1 + s**2))
# a disc of radius a at distance d on its axis, through a face: the faced share within slope a/d; ISX's 1/(1 + s^2)
fs = sp.integrate(2 * sp.pi * f(2) * u / (1 + u**2)**2, (u, 0, a / d))
ok5 = zero(fs - 1 / (1 + (d / a)**2))
print(f"  point mass over a plane (GM/d^2) h^3 {ok1}, total 2 pi GM {ok2}; line mass {ok3}, (2 G lam/d) h^2 {ok4}; "
      f"disc through a face = 1/(1 + (d/a)^2) {ok5}; FCL S4 is the faced law at n = 2 (P2's constant) "
      f"{zero(f(2) - 1 / sp.pi)}")
judge('P7', ok1 and ok2 and ok3 and ok4 and ok5)

print("Reported, not counted: sampled cross-check (10^6 each, seeded)")
import numpy as np
from scipy.stats import ks_2samp
rng = np.random.default_rng(20261207); N = 1_000_000
p = rng.standard_normal((6 * N, 3)); p /= np.linalg.norm(p, axis=1, keepdims=True); p = p[p[:, 2] > 0]
p = p[rng.random(len(p)) < p[:, 2]][:N]; r_face = np.hypot(p[:, 0], p[:, 1]) / p[:, 2]
w = rng.standard_normal((N, 4)); zeta = (w[:, 2] + 1j * w[:, 3]) / (w[:, 0] + 1j * w[:, 1])
print(f"  faced directions vs Haar qubits, two-sample KS on s: {ks_2samp(r_face, np.abs(zeta)).statistic:.5f}; "
      f"medians {np.median(r_face):.4f} {np.median(np.abs(zeta)):.4f}; median |Re zeta| {np.median(np.abs(zeta.real)):.4f} "
      f"(1/sqrt3 = {3**-0.5:.4f})")

print()
for key in ['P1', 'P2', 'P3', 'P4', 'P5', 'P6', 'P7']:
    print(f"{key}: {'not killed' if verdict.get(key) else 'KILLED'}")
