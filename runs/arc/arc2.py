# ARC run 2 (roots kept as squared lengths, summed outside the tally; PSLQ at 300 digits, 10^12, checked at 600).
# ARC run 1: does length need a third completion? Predictions in plans/arc-plan.md, committed before this script.
# Constructions in exact fractions; a root of a non-square is counted (and then taken in mpmath); trig/log/exp calls
# of math are tallied. Comparisons and PSLQ are checks, outside the tallied sections. Run: python3 runs/arc/arc.py
import math
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 320

TALLY = {}
for name in ['sin', 'cos', 'tan', 'atan', 'atan2', 'asin', 'acos', 'sqrt', 'log', 'exp', 'hypot', 'pow']:
    f = getattr(math, name)
    def wrap(*a, _f=f, _n=name):
        TALLY[_n] = TALLY.get(_n, 0) + 1
        return _f(*a)
    setattr(math, name, wrap)
def calls(): return sum(TALLY.values())
ROOTS = [0]
def is_sq(n): return n >= 0 and math.isqrt(n) ** 2 == n
def root(q):                       # the length of a segment from its squared length, a fraction
    q = F(q)
    if is_sq(q.numerator) and is_sq(q.denominator):
        return F(math.isqrt(q.numerator), math.isqrt(q.denominator))
    ROOTS[0] += 1
    return ('root', q)              # kept as its squared length; evaluated outside the construction
def mpf(x):
    if isinstance(x, tuple): return mp.sqrt(mp.mpf(x[1].numerator) / x[1].denominator)
    return mp.mpf(x.numerator) / x.denominator if isinstance(x, F) else mp.mpf(x)
def total(parts): return sum((mpf(p) for p in parts), mp.mpf(0))
def check(rel, vec):                # a relation found is real only if it holds at 600 digits
    if rel is None: return None
    old = mp.mp.dps; mp.mp.dps = 620
    r = abs(sum(c * v() for c, v in zip(rel, vec))); mp.mp.dps = old
    return r
V = {}

def ring(n):
    q = [((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)) for t in (F(k, n) for k in range(n + 1))]
    return (q + [(-x, y) for x, y in reversed(q)][1:] + [(-x, -y) for x, y in q][1:]
            + [(x, -y) for x, y in reversed(q)][1:-1])
def tangent_hull(P, a, b):
    out = []
    for (x1, y1), (x2, y2) in zip(P, P[1:] + P[:1]):
        A1, B1, A2, B2 = x1 / (a * a), y1 / (b * b), x2 / (a * a), y2 / (b * b)
        det = A1 * B2 - A2 * B1
        out.append(((B2 - B1) / det, (A1 - A2) / det))
    return out
def perimeter(P):
    parts = [root((x2 - x1) ** 2 + (y2 - y1) ** 2) for (x1, y1), (x2, y2) in zip(P, P[1:] + P[:1])]
    exact = all(isinstance(r, F) for r in parts)
    return (sum(parts, F(0)) if exact else parts), exact

# ---- A1: the circle's tangent polygon ----
rows, ok1 = [], True
for n in [1, 2, 4, 8, 16, 32, 64]:
    c0, r0 = calls(), ROOTS[0]
    ts = [F(k, n) for k in range(n + 1)]
    side_sum = 4 * sum(2 * (t2 - t1) / (1 + t1 * t2) for t1, t2 in zip(ts, ts[1:]))   # tangent subtraction
    per, exact = perimeter(tangent_hull(ring(n), F(1), F(1)))                         # the same from the vertices
    dc, dr = calls() - c0, ROOTS[0] - r0
    ex = mpf(side_sum) - 2 * mp.pi
    ok1 &= exact and per == side_sum and dr == 0 and dc == 0 and ex > 0
    rows.append((4 * n, exact and per == side_sum, side_sum.denominator if n < 16 else '…', mp.nstr(ex, 6), dr, dc))
print('A1 circle (sides, vertices give the same rational, denominator, perimeter - 2pi, roots, calls):')
for r in rows: print('  ', r)
V['A1'] = ok1

# ---- A2: the parabola's chords ----
L = mp.sqrt(5) + mp.asinh(2) / 2
rows, ok2, prev = [], True, None
for n in [2, 4, 8, 16, 32, 64, 128, 256]:
    c0, r0 = calls(), ROOTS[0]
    xs = [F(-1) + F(2 * j, n) for j in range(n + 1)]
    parts = [root((x2 - x1) ** 2 * (1 + (x1 + x2) ** 2)) for x1, x2 in zip(xs, xs[1:])]
    dc, dr = calls() - c0, ROOTS[0] - r0
    s = total(parts)
    short = L - s
    ok2 &= dc == 0 and short > 0
    rows.append((n, dr, mp.nstr(short, 6), '' if prev is None else mp.nstr(prev / short, 4))); prev = short
mp.mp.dps = 300
rel2 = mp.pslq([L, 1, mp.sqrt(5), mp.log(2 + mp.sqrt(5))], maxcoeff=10 ** 6, maxsteps=10 ** 6)
mp.mp.dps = 320
print('A2 parabola chords (n, roots, L - sum, ratio of shortfalls):')
for r in rows: print('  ', r)
print('   PSLQ on [L, 1, sqrt5, ln(2+sqrt5)]:', rel2)
ok2 &= rel2 is not None and (rel2 == [2, 0, -2, -1] or rel2 == [-2, 0, 2, 1])
V['A2'] = ok2

# ---- A3: the ellipse's tangent polygon ----
a, b = F(2), F(1)
P = 4 * 2 * mp.ellipe(mp.mpf(3) / 4)
rows, ok3, prev = [], True, None
for n in [1, 2, 4, 8, 16, 32, 64]:
    c0, r0 = calls(), ROOTS[0]
    C = ring(n); E = [(a * x, b * y) for x, y in C]
    per, exact = perimeter(tangent_hull(E, a, b))
    dc, dr = calls() - c0, ROOTS[0] - r0
    ex = (mpf(per) if exact else total(per)) - P
    ok3 &= dc == 0 and ex > 0
    rows.append((4 * n, dr, mp.nstr(ex, 6), '' if prev is None else mp.nstr(prev / ex, 4))); prev = ex
mp.mp.dps = 300
s3 = mp.sqrt(3); l3 = mp.log(2 + s3)
rel3 = mp.pslq([P, 1, mp.pi, mp.pi ** 2, s3, mp.pi * s3, mp.log(2), mp.log(3), l3, s3 * l3],
               maxcoeff=10 ** 12, maxsteps=10 ** 6)
print('A3 ellipse tangent polygon (sides, roots, perimeter - P, ratio of excesses); P =', mp.nstr(P, 12))
for r in rows: print('  ', r)
print('   PSLQ on [P, 1, pi, pi^2, sqrt3, pi sqrt3, ln2, ln3, ln(2+sqrt3), sqrt3 ln(2+sqrt3)]:', rel3)
res3 = check(rel3, [lambda: 8 * mp.ellipe(mp.mpf(3) / 4), lambda: 1, lambda: mp.pi, lambda: mp.pi ** 2,
    lambda: mp.sqrt(3), lambda: mp.pi * mp.sqrt(3), lambda: mp.log(2), lambda: mp.log(3), lambda: mp.log(2 + mp.sqrt(3)),
    lambda: mp.sqrt(3) * mp.log(2 + mp.sqrt(3))])
print('   residual at 600 digits:', None if res3 is None else mp.nstr(res3, 5))
ok3 &= rel3 is None or res3 > mp.mpf(10) ** -580
V['A3'] = ok3

# ---- A4: the hyperbola's chords ----
mp.mp.dps = 320
Lam = mp.quad(lambda x: mp.sqrt(1 + x ** -4), [1, mp.mpf(3) / 2, 2])
rows, ok4, prev = [], True, None
for n in [1, 2, 4, 8, 16, 32, 64, 128, 256]:
    c0, r0 = calls(), ROOTS[0]
    xs = [F(1) + F(j, n) for j in range(n + 1)]
    parts = [root((x2 - x1) ** 2 + (1 / x2 - 1 / x1) ** 2) for x1, x2 in zip(xs, xs[1:])]
    dc, dr = calls() - c0, ROOTS[0] - r0
    s = total(parts)
    short = Lam - s
    ok4 &= dc == 0 and short > 0
    rows.append((n, dr, mp.nstr(short, 6), '' if prev is None else mp.nstr(prev / short, 4))); prev = short
mp.mp.dps = 300
s2, s5, s17 = mp.sqrt(2), mp.sqrt(5), mp.sqrt(17)
rel4 = mp.pslq([Lam, 1, s2, s5, s17, mp.log(2), mp.log(1 + s2), mp.log(1 + s5), mp.log(4 + s17), mp.pi],
               maxcoeff=10 ** 12, maxsteps=10 ** 6)
print('A4 hyperbola chords (n, roots, Lambda - sum, ratio of shortfalls); Lambda =', mp.nstr(Lam, 12))
for r in rows: print('  ', r)
print('   PSLQ on [Lambda, 1, sqrt2, sqrt5, sqrt17, ln2, ln(1+sqrt2), ln(1+sqrt5), ln(4+sqrt17), pi]:', rel4)
res4 = check(rel4, [lambda: mp.quad(lambda x: mp.sqrt(1 + x ** -4), [1, mp.mpf(3) / 2, 2]), lambda: 1,
    lambda: mp.sqrt(2), lambda: mp.sqrt(5), lambda: mp.sqrt(17), lambda: mp.log(2), lambda: mp.log(1 + mp.sqrt(2)),
    lambda: mp.log(1 + mp.sqrt(5)), lambda: mp.log(4 + mp.sqrt(17)), lambda: mp.pi])
print('   residual at 600 digits:', None if res4 is None else mp.nstr(res4, 5))
ok4 &= rel4 is None or res4 > mp.mpf(10) ** -580
V['A4'] = ok4

V['A5'] = all(V.values())
print('verdicts:', {k: ('not killed' if v else 'KILLED') for k, v in V.items()})
