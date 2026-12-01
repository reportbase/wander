# CPL run 1: is a completion pi, or only a limit? Predictions in plans/cpl-plan.md, committed before this script.
# Exact fractions; the tally (as WOS run 3) is taken only across each construction; comparisons and prints outside it.
# Run from the repository root: python3 runs/cpl/cpl.py
import math
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 60

TALLY = {}
for name in ['sin', 'cos', 'tan', 'atan', 'atan2', 'asin', 'acos', 'sqrt', 'log', 'exp', 'hypot', 'pow']:
    f = getattr(math, name)
    def wrap(*a, _f=f, _n=name):
        TALLY[_n] = TALLY.get(_n, 0) + 1
        return _f(*a)
    setattr(math, name, wrap)
def tally(): return sum(TALLY.values())
def mpf(q): return mp.mpf(q.numerator) / q.denominator
PI, LN2 = mp.pi, mp.log(2)
V, ZERO = {}, True

def shoelace(P):
    s = F(0)
    for (x1, y1), (x2, y2) in zip(P, P[1:] + P[:1]): s += x1 * y2 - x2 * y1
    return abs(s) / 2

# ---- P1: the circle and the ellipse, tangent looks at rational points ----
def ring(n):                  # rational points of the unit circle from half-slopes k/n, k = 0..n (a quarter), four facings
    q = [((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)) for t in (F(k, n) for k in range(n + 1))]
    q2 = [(-x, y) for x, y in reversed(q)][1:]
    q3 = [(-x, -y) for x, y in q][1:]
    q4 = [(x, -y) for x, y in reversed(q)][1:-1]
    return q + q2 + q3 + q4
def tangent_hull(P, a, b):    # tangent at (x0, y0) of x^2/a^2 + y^2/b^2 = 1: x*x0/a^2 + y*y0/b^2 = 1; consecutive ones crossed
    out = []
    for (x1, y1), (x2, y2) in zip(P, P[1:] + P[:1]):
        A1, B1, A2, B2 = x1 / (a * a), y1 / (b * b), x2 / (a * a), y2 / (b * b)
        det = A1 * B2 - A2 * B1
        out.append(((B2 - B1) / det, (A1 - A2) / det))
    return out
a, b = F(2), F(1)
ok1, rows1 = True, []
for n in [1, 2, 4, 8, 16, 32, 64]:
    t0 = tally()
    C = ring(n); E = [(a * x, b * y) for x, y in C]
    hc, he = shoelace(tangent_hull(C, F(1), F(1))), shoelace(tangent_hull(E, a, b))
    ie = shoelace(E)
    ZERO &= (tally() == t0)
    ratio_ok = (he == a * b * hc)
    above, below = mpf(he) - a * b * PI, a * b * PI - mpf(ie)
    ok1 &= ratio_ok and above > 0 and below > 0
    rows1.append((4 * n, ratio_ok, he.denominator, mp.nstr(above, 6), mp.nstr(below, 6)))
print('P1 ellipse a=2, b=1 (looks, hull = ab x circle hull exactly, hull denominator, hull - 2pi, 2pi - inscribed):')
for r in rows1: print('  ', r)
V['P1'] = ok1

# ---- P2: the parabola y = x^2 cut by y = 1 ----
def g(x): return x * x
ok2, rows2 = True, []
for k in range(0, 21):        # Archimedes: the inscribed polygon on 2^k pieces
    t0 = tally()
    xs = [F(-1) + F(2 * j, 2 ** k) for j in range(2 ** k + 1)]
    A = shoelace([(x, g(x)) for x in xs])
    ZERO &= (tally() == t0)
    want = F(4, 3) * (1 - F(1, 4 ** k))
    ok2 &= (A == want and A != F(4, 3))
    if k in (0, 1, 2, 3, 10, 20): rows2.append(('exhaustion', k, A == want, str(F(4, 3) - A)))
for n in [2, 4, 8, 16, 32, 64, 128, 256]:   # the tangent hull from n + 1 points evenly across [-1, 1]
    t0 = tally()
    xs = [F(-1) + F(2 * j, n) for j in range(n + 1)]
    P = [(F(-1), F(1))] + [((x1 + x2) / 2, x1 * x2) for x1, x2 in zip(xs, xs[1:])] + [(F(1), F(1))]
    H = shoelace(P)
    ZERO &= (tally() == t0)
    ex = H - F(4, 3)
    ok2 &= ex > 0
    rows2.append(('tangent hull', n, str(ex), 'x n^2 =', str(ex * n * n)))
t0 = tally()
S = F(2, 6) * ((1 - g(F(-1))) + 4 * (1 - g(F(0))) + (1 - g(F(1))))   # Simpson on three reads of 1 - x^2
ZERO &= (tally() == t0)
ok2 &= (S == F(4, 3))
print('P2 parabola:')
for r in rows2: print('  ', r)
print('   Simpson on three reads:', S)
V['P2'] = ok2

# ---- P3: the hyperbola xy = 1 from 1 to 2 ----
def pieces(a0, n):
    t0 = tally()
    h = a0 / n; xs = [a0 + j * h for j in range(n + 1)]
    T = sum(h * (1 / x1 + 1 / x2) / 2 for x1, x2 in zip(xs, xs[1:]))          # chords, above the curve
    M = sum(h / ((x1 + x2) / 2) for x1, x2 in zip(xs, xs[1:]))                # tangents at the midpoints, below it
    Sm = sum(h / 6 * (1 / x1 + 4 / ((x1 + x2) / 2) + 1 / x2) for x1, x2 in zip(xs, xs[1:]))
    return T, M, Sm, tally() - t0
ok3, rows3 = True, []
for n in [1, 2, 4, 8, 16, 32, 64, 128, 256]:
    T, M, Sm, dt = pieces(F(1), n)
    ZERO &= (dt == 0)
    same = all(pieces(F(a0), n)[:3] == (T, M, Sm) for a0 in (F(1, 3), F(7), F(1000)))
    gap = T - M
    ok3 &= same and mpf(T) > LN2 > mpf(M) and mpf(Sm) != LN2
    rows3.append((n, same, mp.nstr(mpf(T) - LN2, 5), mp.nstr(LN2 - mpf(M), 5), 'gap x n^2 =', mp.nstr(mpf(gap) * n * n, 8),
                  'Simpson - ln2 =', mp.nstr(mpf(Sm) - LN2, 4)))
print('P3 hyperbola (n, same at a = 1/3, 7, 1000, chords - ln2, ln2 - tangents, gap x n^2, Simpson - ln2):')
for r in rows3: print('  ', r)
V['P3'] = ok3

V['tallies zero'] = ZERO
V['P4'] = all(V.values())
print('verdicts:', {k: ('not killed' if v else 'KILLED') for k, v in V.items()}, '| tally', TALLY)
