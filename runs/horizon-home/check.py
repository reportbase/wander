"""Home taken out to the horizon meets it, and the reads close.  `plans/horizon-home.md`.
Exact: pairs (a, b) in Z[zeta], doubled, zeta^(4K) = 1 its minimal polynomial the 4K-th cyclotomic, so the edges' pairs are
held exactly at every K (their trigonometric names are the writer's; none is used).  The weight's shares in floats, by
the writer's arctangent, which is no part of a read.   Run: python3 -I runs/horizon-home/check.py [Kmax]
"""
import math, random, sys
from fractions import Fraction as F
from sympy import cyclotomic_poly, Poly, symbols

def compose(s, t): return (s + t) / (1 - s * t)                    # the turn's composition of ratios

class Field:
    """Z[zeta], elements as integer coefficient lists of degree < deg(phi); phi is monic"""
    def __init__(s, n):
        x = symbols('x'); s.phi = [int(c) for c in reversed(Poly(cyclotomic_poly(n, x), x).all_coeffs())]; s.d = len(s.phi) - 1; s.n = n
    def red(s, p):
        p = p[:] + [0] * max(0, s.d - len(p))
        for i in range(len(p) - 1, s.d - 1, -1):
            c = p[i]
            if c:
                for k in range(s.d + 1): p[i - s.d + k] -= c * s.phi[k]
        return p[:s.d]
    def zpow(s, j): p = [0] * (j % s.n + 1); p[j % s.n] = 1; return s.red(p)
    def mul(s, a, b):
        p = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            if x:
                for k, y in enumerate(b):
                    if y: p[i + k] += x * y
        return s.red(p)
    def add(s, a, b, k=1): return [x + k * y for x, y in zip(a, b)]

def pairs(K):
    """the edge pairs doubled, (2c_j, 2s_j), with zeta the step's pair as one root: 2c_j = z^j + z^-j, 2s_j = (z^j - z^-j)/i, i = z^K"""
    Fd = Field(4 * K); n = 4 * K; P = {}; iinv = Fd.zpow(3 * K)
    for j in range(n):
        zj, zm = Fd.zpow(j), Fd.zpow(n - j); P[j] = (Fd.add(zj, zm), Fd.mul(Fd.add(zj, zm, -1), iinv))
    return Fd, P

def at(K):
    Fd, P = pairs(K); n = 4 * K; z = [0] * Fd.d; two = Fd.red([2]); neg = lambda a: [-x for x in a]; dbl = lambda a: [2 * x for x in a]
    home = P[0] == (two, z); horizon = P[K][0] == z and P[K][1] == two          # e_0 = 0, e_K at the horizon
    def prod(p, q): return (Fd.add(Fd.mul(p[0], q[0]), Fd.mul(p[1], q[1]), -1), Fd.add(Fd.mul(p[0], q[1]), Fd.mul(p[1], q[0])))
    steps = all(prod(P[j], P[1]) == tuple(dbl(x) for x in P[(j + 1) % n]) for j in range(n))   # steps add, one at a time (doubled pairs: 4 = 2 x 2)
    turnK = all((neg(P[j][1]), P[j][0]) == P[(j + K) % n] for j in range(n))     # (a, b) -> (-b, a): edge j to j + K
    twice = all((neg(P[j][0]), neg(P[j][1])) == P[(j + 2 * K) % n] for j in range(n))
    first = min(j for j in range(1, n) if P[j][1] == z)                          # first return of the ratio 0
    return home, horizon, steps, turnK, twice, first

def shares(K, r):
    """each place's share of the Cauchy weight, home taken to t, as t goes out; the arctangent the writer's"""
    edges = [math.tan(j * math.pi / (2 * K)) for j in range(K)] + [math.inf]
    W = lambda x: .5 if x == math.inf else (-.5 if x == -math.inf else math.atan(x) / math.pi)
    worst = 0.
    for t in [10 ** r.uniform(-3, 3) for _ in range(200)] + [1e12]:
        im = [-1 / t if e == math.inf else compose(e, t) for e in edges]
        # the composed places run on from t, past the horizon and round to -1/t; shares taken round the ring
        for a, b in zip(im, im[1:]):
            sh = (W(b) - W(a)) % 1; worst = max(worst, abs(sh - 1 / (2 * K)))
    return worst

def main(Kmax=32):
    Ks = list(range(2, Kmax + 1)) + [k for k in (48, 64) if k > Kmax]
    r = random.Random(41); ok = True
    for _ in range(10000):
        a, b, c, d = (F(r.randint(-50, 50), r.randint(1, 50)) for _ in range(4))
        if a == 0 or c == 0 or a * c == b * d: continue
        s, t = b / a, d / c; ok &= (a * d + b * c) / (a * c - b * d) == compose(s, t)
    print(f'1. In fractions: the pair product\'s ratio is the turn\'s composition, 10,000 pairs: {ok}')
    print(f'\n2. Exact, K = 2 to {Kmax}, 48 and 64 (home 0, horizon at K, steps add, the turn to the horizon, twice, first return)')
    bad = []
    for K in Ks:
        res = at(K); good = all(res[:5]) and res[5] == 2 * K
        if not good or K in (2, 3, 4, 8, 16, 32, 64): print(f'   K = {K:2d}: {res[0]}, {res[1]}, {res[2]}, {res[3]}, {res[4]}, first return after {res[5]} steps')
        if not good: bad.append(K)
    print(f'   every K: {not bad}' + (f' (fails at {bad})' if bad else ''))
    w = max(shares(K, random.Random(K)) for K in Ks)
    print(f'\n3. The weight: half the ring is K places, each 1/(2K) of the whole round; home taken out to t, worst share off {w:.1e}')

if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 32)
