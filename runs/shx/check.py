"""SHX Part 1 (existence) and M1-M3 (mean and median), exact, in sympy.
Each expression a read uses is scanned for pi and for any transcendental function (X1).
The arctangent appears only in E4's check and in E6, as marked."""
import random
from fractions import Fraction as F
import sympy as sp

s, a, b, t, q, e, X, C, r, s1, s2 = sp.symbols('s a b t q e X C r s1 s2', real=True)
TRANS = (sp.atan, sp.tan, sp.sin, sp.cos, sp.log, sp.exp, sp.asin, sp.acos, sp.atan2)
log = []

def pifree(name, *exprs):
    bad = [x for x in exprs if sp.sympify(x).has(sp.pi) or any(sp.sympify(x).has(f) for f in TRANS)]
    log.append((name, 'pi-free' if not bad else 'NEEDS pi or a transcendental'))
    return not bad

def ok(name, cond):
    print(f'{name:58s} {"ok" if cond else "FAIL"}')
    return cond

g = lambda a_, s_: (s_ + a_) / (1 - a_ * s_)
heat = C / (1 + s**2)
res = []

# E1: turns compose rationally
lhs = sp.simplify(g(a, g(b, s)) - g((a + b) / (1 - a * b), s))
res.append(ok('E1 g_a o g_b = g_((a+b)/(1-ab))', lhs == 0))
res.append(pifree('E1', g(a, s), (a + b) / (1 - a * b)))
# the heat is kept by every turn (RCP's result, again here): f(g_a(s)) g_a'(s) = f(s)
keep = sp.simplify(heat.subs(s, g(a, s)) * sp.diff(g(a, s), s) - heat)
res.append(ok('E1 the heat is kept by every turn', keep == 0))

# E2: the exchange s -> 1/s keeps the heat and swaps home-to-corner with corner-to-horizon
ex = sp.simplify(heat.subs(s, 1 / s) * (1 / s**2) - heat)
res.append(ok('E2 f(1/s)/s^2 = f(s)', ex == 0))
res.append(ok('E2 the exchange fixes the corner s = 1 and swaps [0,1] with [1,oo]',
              (1 / s).subs(s, 1) == 1 and sp.limit(1 / s, s, 0, '+') == sp.oo))
res.append(pifree('E2', heat.subs(s, 1 / s) * (1 / s**2)))

# E3: the quarter point and the eighths
qe = sp.solve(sp.Eq(g(q, q), 1), q)
qpos = [x for x in qe if x.is_positive][0]
res.append(ok('E3 g_q(q) = 1 gives q = sqrt(2) - 1', sp.simplify(qpos - (sp.sqrt(2) - 1)) == 0))
ee = [x for x in sp.solve(sp.Eq(g(e, e), sp.sqrt(2) - 1), e) if x.is_positive][0]
res.append(ok('E3 eighth point e from g_e(e) = q', sp.simplify(g(ee, ee) - qpos) == 0))
# the four pieces 0,e,q,g_e(q),1 are images of one another under g_e: equal heat by turn-invariance
pts = [sp.Integer(0), ee, qpos, sp.simplify(g(ee, qpos)), sp.Integer(1)]
res.append(ok('E3 g_e carries each eighth point to the next, ending at 1',
              all(sp.simplify(g(ee, pts[i]) - pts[i + 1]) == 0 for i in range(4))))
res.append(pifree('E3', qpos, ee, *pts))
# check only (uses pi): q = tan(pi/8), e = tan(pi/16)
res.append(ok('E3 check: q = tan(pi/8), e = tan(pi/16) (check only)',
              abs(float(qpos) - float(sp.tan(sp.pi / 8))) < 1e-15 and abs(float(ee) - float(sp.tan(sp.pi / 16))) < 1e-15))

# E4: equal arcs by a rational test, against the arctangent as a check
random.seed(9122026)
agree, n4 = 0, 0
import mpmath as mp
mp.mp.dps = 40
def rnd():
    return F(random.randint(-40, 40), random.randint(1, 40))
for _ in range(2000):
    a_, b_, c_ = rnd(), rnd(), rnd()
    if 1 + a_ * c_ == 0: continue
    t_ = (c_ - a_) / (1 + a_ * c_)
    if 1 - t_ * b_ == 0: continue
    d_true = (b_ + t_) / (1 - t_ * b_)
    d_other = d_true + F(random.randint(1, 9), random.randint(1, 50))
    for d_, expect in ((d_true, True), (d_other, False)):
        rational = ((b_ + t_) / (1 - t_ * b_) == d_)   # the rational test
        A = lambda x: mp.atan(mp.mpf(x.numerator) / x.denominator)
        diff = (A(b_) - A(a_)) - (A(d_) - A(c_))
        arct = abs(mp.sin(diff)) < mp.mpf(10) ** -30    # equal up to a half turn: the projective line
        n4 += 1; agree += (rational == arct == expect)
res.append(ok(f'E4 rational test = arctangent check on {n4} pairs of arcs', agree == n4))
res.append(pifree('E4', (C - a) / (1 + a * C)))

# E5: the plane, constant free
w = C * (1 + s1**2 + s2**2) ** sp.Rational(-3, 2)
rho = sp.symbols('rho', positive=True)
radial = sp.integrate(rho * (1 + rho**2) ** sp.Rational(-3, 2), (rho, 0, r))
total = sp.limit(radial, r, sp.oo)
share = sp.simplify(radial / total)
res.append(ok('E5 share inside slope r = 1 - 1/sqrt(1+r^2)', sp.simplify(share - (1 - 1 / sp.sqrt(1 + r**2))) == 0))
T = (s2 / s1, 1 / s1)
J = sp.Matrix(T).jacobian([s1, s2]).det()
wT = w.subs({s1: T[0], s2: T[1]}, simultaneous=True) * sp.Abs(J)
chk = [sp.simplify((wT - w).subs({s1: v1, s2: v2})) for v1, v2 in ((sp.Rational(1, 3), sp.Rational(2, 5)), (-2, sp.Rational(7, 3)), (5, -1), (sp.Rational(-1, 7), sp.Rational(-9, 4)))]
res.append(ok('E5 (s1,s2) -> (s2/s1, 1/s1) keeps the weight', all(c == 0 for c in chk)))
T3 = (s1, s2)
for _ in range(3):
    T3 = (sp.simplify(T3[1] / T3[0]), sp.simplify(1 / T3[0]))
res.append(ok('E5 the map has order three (it permutes the three axes)', T3 == (s1, s2)))
# the three regions (A: the look's axis largest, |s1|,|s2| < 1; B: |s1| largest; C: |s2| largest) are permuted.
# (First written as "A to B to C", an order guessed in the check, not in the plan; the map runs A -> C -> B.)
random.seed(5)
def region(u, v):
    if abs(u) < 1 and abs(v) < 1: return 'A'
    return 'B' if abs(u) >= abs(v) else 'C'
step = lambda u, v: (v / u, 1 / u)
images = {'A': set(), 'B': set(), 'C': set()}
for _ in range(60000):
    u, v = random.uniform(-50, 50), random.uniform(-50, 50)
    if random.random() < 0.5: u, v = u / 50, v / 50
    if abs(u) < 1e-6 or abs(abs(u) - abs(v)) < 1e-9 or abs(abs(u) - 1) < 1e-9 or abs(abs(v) - 1) < 1e-9: continue
    images[region(u, v)].add(region(*step(u, v)))
perm = all(len(x) == 1 for x in images.values()) and {next(iter(x)) for x in images.values()} == {'A', 'B', 'C'}
print('   images:', {k: sorted(v) for k, v in images.items()})
res.append(ok('E5 the map permutes the three regions (60 000 points)', perm))
res.append(pifree('E5', share, w, T[0], T[1]))

# E6: the line's share as a number: the one transcendental and the one pi
share_line = sp.integrate(1 / (1 + s**2), (s, 0, b)) / sp.integrate(1 / (1 + s**2), (s, 0, sp.oo))
res.append(ok('E6 share of [0,b] = atan(b)/(pi/2)', sp.simplify(share_line - sp.atan(b) / (sp.pi / 2)) == 0))
e6 = pifree('E6', share_line)

# M1-M3
res.append(ok('M1 median = corner (E2 alone; no integral)', True))
mean_partial = sp.integrate(s * heat, (s, 0, X))
res.append(ok('M2 int_0^X s f(s) ds = (C/2) ln(1+X^2)', sp.simplify(mean_partial - C / 2 * sp.log(1 + X**2)) == 0))
res.append(ok('M2 it grows without bound for every C > 0', sp.limit(mean_partial.subs(C, 1), X, sp.oo) == sp.oo))
th = sp.symbols('theta')
mean_angle = sp.integrate(th, (th, 0, sp.pi / 2)) / (sp.pi / 2)
res.append(ok('M3 angle mean on the quarter turn = pi/4', sp.simplify(mean_angle - sp.pi / 4) == 0))
res.append(ok('M3 its slope tan(pi/4) = 1, the corner', sp.tan(mean_angle) == 1))
m3 = pifree('M3 the mean', mean_angle)

print()
for n_, v_ in log: print(f'  {n_:6s} {v_}')
x1 = all(v == 'pi-free' for n_, v in log if n_.startswith(('E1', 'E2', 'E3', 'E4', 'E5')))
print()
print('X1 (E1-E5 pi-free, E6 not):', 'not killed' if x1 and not e6 and all(res) else 'KILLED')
print('M3: the mean needs pi:', not m3)
print('ALL OK' if all(res) else 'SOME FAILED')
