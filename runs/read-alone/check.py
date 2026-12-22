"""The read by itself: densest at its centre, and any place can be the centre.

Exact mathematics, no data. Every way of composing shares that recombines a and b linearly, starts from home and can
be repeated and undone is s (+) t = (s + t + A s t)/(1 - G s t), and the weight it leaves unchanged is
1/(1 + A s + G s^2). The checks: (1) that, in symbols; (2) what a peak at the centre asks of A and G; (3) the even
weight on the chord (Bayes-Laplace), which is A = 2, G = 1: two buckets, the total a + b kept; (4) every place, made
the centre, has the peak; (5) K slots of equal weight carried each to the next and the last to the first; (6) what one
K leaves free."""
from fractions import Fraction as F
from math import tan, pi, atan, cos, exp
import sympy as sp

s, t, x, A, G = sp.symbols('s t x A G', real=True)
law = (s + t + A*s*t)/(1 - G*s*t)
w = lambda u: 1/(1 + A*u + G*u**2)

print('1. the family')
r = sp.symbols('r')
L = lambda p, q: (p + q + A*p*q)/(1 - G*p*q)
print('   composing is associative:', sp.simplify(L(L(s, t), r) - L(s, L(t, r))) == 0)
print('   home moves to t         :', law.subs(s, 0) == t)
print('   the weight is unchanged :', sp.simplify(sp.diff(law, s)*w(law) - w(s)) == 0)

print('2. densest at the centre, home, with a side either way')
d1 = sp.simplify(sp.diff(w(s), s).subs(s, 0)); d2 = sp.simplify(sp.diff(w(s), s, 2).subs(s, 0).subs(A, 0))
print('   slope of the density at home  :', d1, ' so a peak needs A = 0')
print('   its bend there, with A = 0    :', d2, ' so a peak needs G > 0')
print('   what is left                  :', w(s).subs(A, 0), ', the Cauchy with its thumb at 1/sqrt(G)')
print('   G = 0 flat (adding), G < 0 least at the centre (a boost)')

print('3. two buckets: b gains what a loses, a + b kept')
bl = law.subs({A: 2, G: 1})
print('   the law                       :', bl)
chord = sp.simplify(bl/(1 + bl) - s/(1 + s) - t/(1 + t))
print('   it adds shares of the chord   :', chord == 0)
print('   nexus with nexus              : the far end, its bottom is', sp.denom(bl).subs({s: 1, t: 1}))
print('   the only share it leaves alone:', sp.solve(sp.Eq(sp.together(bl - s).as_numer_denom()[0], 0), s))
wb = w(s).subs({A: 2, G: 1})
print('   its density at -1/2, 0, 1/2   :', [wb.subs(s, v) for v in (sp.Rational(-1, 2), 0, sp.Rational(1, 2))], ' no peak')
c = sp.simplify(w(x/(1 - x)).subs({A: 0, G: 1})*sp.diff(x/(1 - x), x))
print('   on the chord the Cauchy is    :', [c.subs(x, v) for v in (0, sp.Rational(1, 2), 1)], 'at the ends and the nexus; the buckets are',
      sp.simplify(w(x/(1 - x)).subs({A: 2, G: 1})*sp.diff(x/(1 - x), x)), 'everywhere')

print('4. any place made the centre has the peak')
vals = sorted({F(p, q) for p in range(-12, 13) for q in range(1, 8)})
wrong = n = 0
for c0 in vals:                 # a place; the share u of another place seen from it, and the density per unit of u
    for v in vals:
        if 1 + c0*v == 0: continue
        u = (v - c0)/(1 + c0*v)
        dvdu = (1 + v*v)/(1 + u*u)       # to be compared with the exact rate of v = (u + c0)/(1 - c0 u)
        rate = (1 + c0*c0)/(1 - c0*u)**2 if 1 - c0*u != 0 else None
        if rate is None: continue
        n += 1
        dens = rate/(1 + v*v)            # the density per unit of u
        if rate != dvdu or dens != 1/(1 + u*u) or dens > 1 or (dens == 1) != (v == c0): wrong += 1
print('   places seen from', len(vals), 'centres:', n, 'pairs, wrong', wrong)

print('5. K slots of equal weight, each turned into the next, the last into the first')
def step_error(edges, back):
    """the linear map fixed by the first three steps, tried on the rest, the join included; the largest miss, as an angle"""
    K = len(edges); e = edges + [back(edges[0]), back(edges[1])]
    rows = [[e[j], 1, -e[j]*e[j+1], -e[j+1]] for j in range(3)]
    M = sp.Matrix(rows).nullspace(iszerofunc=lambda z: abs(z) < 1e-12)[0]
    p, q, a, b = [float(z) for z in M]
    miss = 0
    for j in range(K + 1):
        top, bot = p*e[j] + q, a*e[j] + b
        got = atan(top/bot) if bot else pi/2
        d = abs(got - atan(e[j+1])) % pi
        miss = max(miss, min(d, pi - d))
    return miss
import statistics
nd = statistics.NormalDist()
for K in (5, 8, 16):
    # both sides of the centre, one slot centred on home, once round the whole ring of shares
    q = [(j + 0.5)/K for j in range(K)]
    cau = [tan(pi*(p - .5)) for p in q]
    bell = [nd.inv_cdf(p) for p in q]
    print('   K =', K, ' Cauchy misses by %.1e' % step_error(cau, lambda z: z), '; a bell curve by %.3f' % step_error(bell, lambda z: z))

print('6. one K fixes the edges, not what lies between them')
K = 8; eps = .3
g = lambda th: (1 + eps*cos(2*K*th))/pi      # per unit turn; peaked at home, the same after a slot
N = 20000
def share(a, b): return sum(g(a + (b - a)*(i + .5)/N) for i in range(N))*(b - a)/N
print('   a second density, its 8 slots  :', sorted({round(share(-pi/2 + pi*j/8, -pi/2 + pi*(j + 1)/8), 9) for j in range(8)}))
print('   the same density in 5 slots    :', [round(share(-pi/2 + pi*j/5, -pi/2 + pi*(j + 1)/5), 4) for j in range(5)], ' not even')
