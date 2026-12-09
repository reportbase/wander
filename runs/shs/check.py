"""SHS Part 1 (existence) and N1-N3, exact. Each expression the vantage uses is scanned for pi and transcendentals (Y1).
The arctangent and mpmath appear only as marked checks and in S5."""
import random
import sympy as sp
import mpmath as mp
mp.mp.dps = 40
TRANS = (sp.atan, sp.tan, sp.sin, sp.cos, sp.log, sp.exp, sp.asin, sp.acos, sp.atan2)
log, res = [], []
def pifree(name, *xs):
    bad = [x for x in xs if sp.sympify(x).has(sp.pi) or any(sp.sympify(x).has(f) for f in TRANS)]
    log.append((name, 'pi-free' if not bad else 'NEEDS pi or a transcendental')); return not bad
def ok(name, c):
    print(f'{name:66s} {"ok" if c else "FAIL"}'); res.append(bool(c)); return c

def qmul(p, q):
    w1, v1 = p; w2, v2 = q
    return (w1 * w2 - v1.dot(v2), w1 * v2 + w2 * v1 + v1.cross(v2))
def cross_mat(g):
    return sp.Matrix([[0, -g[2], g[1]], [g[2], 0, -g[0]], [-g[1], g[0], 0]])
def M(q):
    w, g = q
    return (w**2 - g.dot(g)) * sp.eye(3) + 2 * g * g.T + 2 * w * cross_mat(g)

# S1: composition
a1, a2, a3, b1, b2, b3, w1, w2 = sp.symbols('a1 a2 a3 b1 b2 b3 w1 w2', real=True)
g1, g2 = sp.Matrix([a1, a2, a3]), sp.Matrix([b1, b2, b3])
q1, q2 = (w1, g1), (w2, g2)
q12 = qmul(q1, q2)
d = sp.expand(M(q12) - M(q1) * M(q2))
ok('S1 M(q1 q2) = M(q1) M(q2), as polynomials (no scale even needed)', d == sp.zeros(3))
n1 = sp.expand(M(q1).T * M(q1) - (w1**2 + g1.dot(g1))**2 * sp.eye(3))
ok('S1 M(w, g) is the turn scaled by w^2 + |g|^2: M^T M = (w^2+|g|^2)^2 I', n1 == sp.zeros(3))
g12 = (q12[1] / q12[0]).subs({w1: 1, w2: 1})
ok('S1 Gibbs vectors: g12 = (g1 + g2 + g1 x g2)/(1 - g1.g2)',
   sp.simplify(g12 - (g1 + g2 + g1.cross(g2)) / (1 - g1.dot(g2))) == sp.zeros(3, 1))
pifree('S1', *M(q12), *g12)

# S2: the heat kept by every turn, at random rational turns and points
s1, s2 = sp.symbols('s1 s2', real=True)
f = lambda u, v: (1 + u**2 + v**2) ** sp.Rational(-3, 2)
random.seed(20261209)
R = lambda: sp.Rational(random.randint(-30, 30), random.randint(1, 20))
good = 0; n2 = 0
for _ in range(200):
    g = sp.Matrix([R(), R(), R()])
    m = M((sp.Integer(1), g))
    x = m * sp.Matrix([s1, s2, 1])
    T1, T2 = x[0] / x[2], x[1] / x[2]
    J = sp.Matrix([T1, T2]).jacobian([s1, s2]).det()
    pt = {s1: R(), s2: R()}
    if x[2].subs(pt) == 0: continue
    lhs = (f(T1, T2) * sp.Abs(J)).subs(pt); rhs = f(*pt.values())
    n2 += 1; good += sp.simplify(lhs**2 - rhs**2) == 0 and sp.sign(lhs) == sp.sign(rhs)
ok(f'S2 f(T(s)) |det DT| = f(s) at {n2} rational turns and points', good == n2)
pifree('S2', T1, T2, J)

# S3: caps
r, rho = sp.symbols('r rho', positive=True)
radial = sp.integrate(rho * (1 + rho**2) ** sp.Rational(-3, 2), (rho, 0, r))
share = sp.simplify(radial / sp.limit(radial, r, sp.oo))
ok('S3 share inside slope r of the look = 1 - 1/sqrt(1 + r^2)', sp.simplify(share - (1 - 1 / sp.sqrt(1 + r**2))) == 0)
med = [x for x in sp.solve(sp.Eq(share, sp.Rational(1, 2)), r) if x.is_positive]
ok('S3/N1 the median cap: r = sqrt(3)', med == [sp.sqrt(3)])
pifree('S3', share, med[0])

# S4: comparison of areas by the Van Oosterom-Strackee pair (N : D), held, not divided
def vos(a, b, c):
    na, nb, nc = sp.sqrt(a.dot(a)), sp.sqrt(b.dot(b)), sp.sqrt(c.dot(c))
    N = sp.Matrix.hstack(a, b, c).det()
    D = na * nb * nc + a.dot(b) * nc + a.dot(c) * nb + b.dot(c) * na
    return N, D
def same(p, q):  # equal as a held pair up to a positive scale
    (N1, D1), (N2, D2) = p, q
    cross = sp.nsimplify(sp.expand(N1 * D2 - N2 * D1))
    if cross != 0 and abs(sp.N(cross, 60)) > sp.Float('1e-50'): return False
    return (sp.sign(sp.N(N1, 30)) == sp.sign(sp.N(N2, 30))) and (sp.sign(sp.N(D1, 30)) == sp.sign(sp.N(D2, 30)))
def lhuilier(a, b, c):  # check only: an independent formula, with angles
    A = lambda u, v: mp.acos(max(-1, min(1, float(u.dot(v)) / mp.sqrt(float(u.dot(u)) * float(v.dot(v))))))
    x, y, z = A(b, c), A(a, c), A(a, b); s = (x + y + z) / 2
    t = mp.tan(s / 2) * mp.tan((s - x) / 2) * mp.tan((s - y) / 2) * mp.tan((s - z) / 2)
    return 4 * mp.atan(mp.sqrt(max(t, 0)))
random.seed(7)
eq_ok = ne_ok = chk_ok = 0; n4 = 0
Rv = lambda: sp.Matrix([R(), R(), sp.Rational(random.randint(1, 30), random.randint(1, 20))])  # in the look's hemisphere
for _ in range(500):
    a, b, c = Rv(), Rv(), Rv()
    if sp.Matrix.hstack(a, b, c).det() == 0: continue
    g = sp.Matrix([R() / 4, R() / 4, R() / 4]); m = M((sp.Integer(1), g))
    p = vos(a, b, c); q = vos(m * a, m * b, m * c)
    c2 = c + sp.Matrix([sp.Rational(1, random.randint(2, 9)), 0, 0]); p2 = vos(a, b, c2)
    n4 += 1
    eq_ok += same(p, q)
    E1 = 2 * mp.atan2(abs(float(p[0])), float(p[1])); E2 = 2 * mp.atan2(abs(float(p2[0])), float(p2[1]))
    ne_ok += (not same(p, p2)) == (abs(E1 - E2) > 1e-12)
    chk_ok += abs(E1 - lhuilier(a, b, c)) < 1e-9
ok(f'S4 a triangle and its image under a rational turn: equal held pairs ({n4})', eq_ok == n4)
ok(f'S4 perturbed copies: pairs differ exactly when the excess differs ({n4})', ne_ok == n4)
ok(f'S4 check only: 2 atan2(N, D) = L\'Huilier\'s excess ({n4})', chk_ok == n4)
A_, B_, C_ = sp.symbols('A_ B_ C_')
pifree('S4', *vos(sp.Matrix([a1, a2, a3]), sp.Matrix([b1, b2, b3]), sp.Matrix([1, 2, 3])))

# S5: the share as a number of the hemisphere
E = sp.Symbol('E', positive=True)
lune = sp.integrate(sp.integrate(sp.sin(sp.Symbol('al')), (sp.Symbol('al'), 0, sp.pi / 2)), (sp.Symbol('ph'), 0, sp.Symbol('phi')))
share5 = lune / (2 * sp.pi)
ok('S5 a lune of dihedral phi: share phi/(2 pi) of the hemisphere', sp.simplify(share5 - sp.Symbol('phi') / (2 * sp.pi)) == 0)
s5 = pifree('S5', share5, 2 * sp.atan(sp.Symbol('N') / sp.Symbol('D')) / (2 * sp.pi))

# N1-N3
R_ = sp.symbols('R_', positive=True)
mean_part = sp.integrate(rho * rho * (1 + rho**2) ** sp.Rational(-3, 2), (rho, 0, R_))
ok('N2 int_0^R r . r (1+r^2)^(-3/2) dr is unbounded', sp.limit(mean_part, R_, sp.oo) == sp.oo)
ok('N2 it grows as ln R (difference from asinh(R) - 1 + ... bounded)', sp.limit(mean_part - sp.log(R_), R_, sp.oo).is_finite)
al = sp.Symbol('al')
mean_angle = sp.integrate(al * sp.sin(al), (al, 0, sp.pi / 2))
ok('N3 DHV mean polar angle over the hemisphere = 1 radian', sp.simplify(mean_angle - 1) == 0)
print(f'     tan(1) = {float(sp.tan(1)):.6f}, sqrt(3) = {float(sp.sqrt(3)):.6f}, ratio {float(sp.tan(1)/sp.sqrt(3)):.4f}')
ok('N3 tan(1) != sqrt(3): the mean angle and the median part', abs(float(sp.tan(1)) - float(sp.sqrt(3))) > 0.1)
mean_cos = sp.integrate(sp.cos(al) * sp.sin(al), (al, 0, sp.pi / 2))
ok('N3 DHV mean of cos(alpha) = 1/2, whose slope sqrt(3) is the median', mean_cos == sp.Rational(1, 2) and sp.sqrt(1 - mean_cos**2) / mean_cos == sp.sqrt(3))
print()
for n_, v_ in log: print(f'  {n_:4s} {v_}')
y1 = all(v == 'pi-free' for n_, v in log if n_ in ('S1', 'S2', 'S3', 'S4')) and not s5
print('\nY1:', 'not killed' if y1 and all(res) else 'KILLED')
print('ALL OK' if all(res) else 'SOME FAILED')
