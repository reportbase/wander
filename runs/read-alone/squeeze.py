# The squeeze completes the stage, and an uneven one is the play's (*Reads and Writes* section 3, C3.23, C3.24, R1873;
# 26 Dec 2026, Tom: "just see something that is needed to complete the stage."). Mathematics; needs mpmath and sympy.
#   python3 -I runs/read-alone/squeeze.py | diff - runs/read-alone/squeeze.txt
# The invented gravity that goes with it is runs/ivg/ivg.py.
from fractions import Fraction as F
import math, random
import sympy as sp
from mpmath import mp, mpf, tan, pi, sqrt, nstr
random.seed(26); mp.dps = 40

print('1. The step next to home at K = 8, taken again and again on a line: s to (s + t)/(1 - c s t), c the strength of the squeeze.')
t = tan(pi / 16)
for c in ('1', '0.25', '0.01', '0.0001', '0', '-0.25', '-1'):
    c = mpf(c); s, n, at = mpf(0), 0, None
    while n < 20000 and at is None:
        d = 1 - c * s * t; n += 1
        if d < mpf(10) ** -30: at = n                       # at the horizon with this step, or past it
        else: s = (s + t) / d
    print(f'   c = {nstr(c, 4):7s}', f'at the horizon by step {at}' if at else f'never: after 20,000 steps at {nstr(s, 6)}' + (f', short of {nstr(1 / sqrt(-c), 4)}' if c < 0 else ', still going'))

bad = 0
for _ in range(3000):                                       # c = r^2 is the full squeeze with the line counted in 1/r
    r, s, u = F(random.randint(1, 30), random.randint(1, 30)), F(random.randint(-30, 30), random.randint(1, 30)), F(random.randint(1, 30), random.randint(1, 30))
    if r * r * s * u != 1: bad += r * ((s + u) / (1 - r * r * s * u)) != (r * s + r * u) / (1 - (r * s) * (r * u))
print(f'2. c = r^2 is the stage\'s own step with the line counted in lengths of 1/r: wrong in {bad} of 3,000, in fractions.')

p, q, r, w, u, v = sp.symbols('p q r w u v', nonzero=True)
M, A = sp.Matrix([[p, q], [r, w]]), sp.Matrix([[0, u], [v, 0]])
print('3. A step whose K-th power takes home to what lies across and that back to home goes with that power; so', sp.solve(list(M * A - A * M), [w, r], dict=True),
      '\n   that is, s to (s + t)/(1 - c s t) with t = q/p and c = -(v/u); c is over 0, since at 0 and under it no power takes home to the horizon (1).')

print('4. Half of the K places lie within one scale of home, the edge between the halves:', ', '.join(f'K = {K}: {nstr(tan(pi / 2 * mpf(K // 2) / K), 12)}' for K in (2, 4, 8, 32)))

def road(c, N):
    """two things let go together: the gap and its opening, for two starts that give all the others; c(x) is what is there. By the two rules of IVG"""
    d = math.pi / N; g = [((1.0, 0.0), (0.0, 1.0))]
    for k in range(N):
        (b, a), G = g[-1], c((k + .5) * d) * d
        b = [b[i] + a[i] * d / 2 for i in (0, 1)]; a = [a[i] - G * b[i] for i in (0, 1)]
        g.append((tuple(b[i] + a[i] * d / 2 for i in (0, 1)), tuple(a)))
    return g

def hides(e):                                               # comes home after pi from everywhere, by f = x + e sin 4x
    def c(x):
        f1, f2, f3 = 1 + 4 * e * math.cos(4 * x), -16 * e * math.sin(4 * x), -64 * e * math.cos(4 * x)
        return f1 * f1 + (f3 / f1 - 1.5 * (f2 / f1) ** 2) / 2
    return c

print('5. A road that brings every two home after a length pi. The gap half way on from each place, and what its opening is there:')
X = lambda p, q: p[0] * q[1] - p[1] * q[0]
for name, e in (('even', 0), ('uneven', .05)):
    N = 4000; g = road(hides(e), N); h = N // 2; c = [hides(e)(k * math.pi / N) for k in range(N)]
    home = max(abs(g[-1][0][i] + g[0][0][i]) for i in (0, 1)); gap = [X(g[k][0], g[k + h][0]) for k in range(h)]; op = [X(g[k][0], g[k + h][1]) for k in range(h)]
    print(f'   {name:6s} what is there from {min(c):.3f} to {max(c):.3f}; home missed by {home:.0e}; the gap half way on from {min(gap):.4f} to {max(gap):.4f}; its opening at most {max(map(abs, op)):.4f}')
