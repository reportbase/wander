# WOS run 3 (the tally only across constructions; comparisons and their prints outside). WOS: each way of synthesis written as reads, kept writes and counts, in exact fractions.
# Predictions in plans/wos-plan.md, committed before this script. Run from the repository root.
import math
from fractions import Fraction as F
import mpmath as mp

# Tally: every call to math's trig, sqrt, log, exp and pi inside the constructions is counted.
TALLY = {}
for name in ['sin', 'cos', 'tan', 'atan', 'atan2', 'asin', 'acos', 'sqrt', 'log', 'exp', 'hypot']:
    f = getattr(math, name)
    def wrap(*a, _f=f, _n=name):
        TALLY[_n] = TALLY.get(_n, 0) + 1
        return _f(*a)
    setattr(math, name, wrap)
def tally(): return sum(TALLY.values())
class checking:            # run 2: comparisons with pi are checks, not constructions; their calls are not tallied
    def __enter__(self): self.t = dict(TALLY)
    def __exit__(self, *e): TALLY.clear(); TALLY.update(self.t)

def compose(s, a):           # a read joined to a kept slope: tangent addition, on pairs (p : q) = p/q
    p, q = s
    return (p * a.denominator + a.numerator * q, q * a.denominator - a.numerator * p)
def read(P, X):              # a pivot P and a point X give a direction (dx : dy), the slope dy/dx
    return (X[0] - P[0], X[1] - P[1])
def cross(P, dP, Q, dQ):     # two kept reads from two pivots crossed: the point both point at
    det = dP[0] * dQ[1] - dP[1] * dQ[0]
    if det == 0: return None
    t = F((Q[0] - P[0]) * dQ[1] - (Q[1] - P[1]) * dQ[0], 1) / det
    return (P[0] + t * dP[0], P[1] + t * dP[1])

V = {}
# W1 a new trace
t0 = tally()
s = compose((F(0), F(1)), F(1, 2)); s = compose(s, F(1, 3))
w1 = F(s[0]) / s[1]
print('W1 1/2 then 1/3 composed:', w1, '| tally', tally() - t0); V['W1'] = (w1 == 1 and tally() == t0)

# W2 a new pivot
t0 = tally(); A, B, X = (F(0), F(0)), (F(1), F(0)), (F(3), F(7))
dA, dB = read(A, X), read(B, X)          # two kept reads (the step A->B a count of 1)
w2 = cross(A, dA, B, dB)
print('W2 point from two slopes:', w2, '| tally', tally() - t0); V['W2'] = (w2 == X and tally() == t0)

# W3 more pivots
t0 = tally()
U = [(0, 0), (3, 0), (3, 3), (2, 3), (2, 1), (1, 1), (1, 3), (0, 3)]
U = [(F(x), F(y)) for x, y in U]
E = [(U[i], U[(i + 1) % len(U)]) for i in range(len(U))]
pivots = [(F(-2), F(-2)), (F(5), F(-2)), (F(6, 5), F(8)), (F(9, 5), F(8))]
def inside(Pt):              # strictly inside (ray cast to +x, exact; boundary points are not inside)
    x, y = Pt; c = False
    for (a, b) in E:
        if (a[1] > y) != (b[1] > y):
            xi = a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
            if xi == x: return False
            if xi > x: c = not c
    for (a, b) in E:          # on an edge -> not inside
        if (b[0]-a[0])*(y-a[1]) == (b[1]-a[1])*(x-a[0]) and min(a[0],b[0]) <= x <= max(a[0],b[0]) and min(a[1],b[1]) <= y <= max(a[1],b[1]): return False
    return c
def seen(P, C):
    ts = {F(0), F(1)}
    d = (C[0] - P[0], C[1] - P[1])
    for (a, b) in E:
        e = (b[0] - a[0], b[1] - a[1]); det = d[0] * e[1] - d[1] * e[0]
        if det == 0: continue
        t = ((a[0] - P[0]) * e[1] - (a[1] - P[1]) * e[0]) / det
        u = ((a[0] - P[0]) * d[1] - (a[1] - P[1]) * d[0]) / det
        if 0 <= t <= 1 and 0 <= u <= 1: ts.add(t)
    ts = sorted(ts)
    for t1, t2 in zip(ts, ts[1:]):
        m = (t1 + t2) / 2
        if inside((P[0] + m * d[0], P[1] + m * d[1])): return False
    return True
placed, ok3 = 0, True
for C in U:
    who = [P for P in pivots if seen(P, C)]
    pt = cross(who[0], read(who[0], C), who[1], read(who[1], C)) if len(who) >= 2 else None
    print(f'W3 corner {tuple(map(str, C))}: seen by {len(who)} pivots, placed {tuple(map(str, pt)) if pt else None}')
    placed += (pt == C)
one = [sum(not seen(P, C) for C in U) for P in pivots]
print('W3 corners hidden from each single pivot:', one, '| tally', tally() - t0)
V['W3'] = placed == len(U) and all(h >= 1 for h in one) and tally() == t0

# W4 silhouettes
t0 = tally()
hull = [(F(0), F(0)), (F(3), F(0)), (F(3), F(3)), (F(0), F(3))]
lines = [(hull[i], read(hull[i], hull[(i + 1) % 4])) for i in range(4)]   # each look: a point and a slope
back = [cross(*lines[i - 1], *lines[i]) for i in range(4)]
print('W4a hull from 4 looks:', [tuple(map(str, p)) for p in back]); w4a = sorted(back) == sorted(hull)
def area(poly):
    return abs(sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly)))) / 2
with checking(): mp.mp.dps = 40
prev = None; ok4b = True
for n in (4, 8, 16, 32, 64, 128, 256):
    k = n // 4; pts = []
    for j in range(k):            # rational points of one facing, then the other three by quarter turns (x, y) -> (-y, x)
        t = F(j, k); pts.append(((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)))
    allp = []
    for q in range(4):
        for (x, y) in pts:
            for _ in range(q): x, y = -y, x
            allp.append((x, y))
    tang = [(p, (-p[1], p[0])) for p in allp]                       # tangent at p: through p, direction (-y, x)
    poly = [cross(*tang[i], *tang[(i + 1) % n]) for i in range(n)]
    A = area(poly)
    with checking():
        gap = mp.mpf(A.numerator) / A.denominator - mp.pi
        print(f'W4b n={n:>3}: hull area {float(A):.10f} (rational, denominator {len(str(A.denominator))} digits), minus pi {mp.nstr(gap, 6)}')
    ok4b &= gap > 0 and (prev is None or A < prev); prev = A
V['W4'] = w4a and ok4b and tally() == t0
print('W4 tally', tally() - t0)

# W5 a count of steps
t0 = tally(); breadth, stride = F(3), F(7, 10)
n = 0
while (n + 1) * stride <= breadth: n += 1           # strides counted
rem = (breadth - n * stride) / stride               # the rest read as a share of a stride
print(f'W5 {n} strides and {rem} of one -> {n * stride + rem * stride} | tally', tally() - t0)
V['W5'] = n == 4 and rem == F(2, 7) and n * stride + rem * stride == 3 and tally() == t0

# W6 facings joined
t0 = tally(); ok6a = True
for t in (F(0), F(1, 3), F(2, 5), F(-7, 2)):
    s = (t.numerator, t.denominator)
    for _ in range(4): s = compose(s, F(1))           # the quarter turn on half-slopes, t (+) 1
    back = F(s[0], s[1]) if s[1] else None
    print(f'W6a {t} after four quarter turns: {back}'); ok6a &= back == t
ok6b = True
for a in (F(1, 2), F(1, 3), F(2, 3), F(3, 4), F(1, 5), F(1)):
    s = (0, 1); ret = None
    for k in range(1, 201):
        s = compose(s, a)
        if s[0] == 0: ret = k; break
    print(f'W6b half-slope {a}: returns to 0 at count {ret}')
    if a != 1: ok6b &= ret is None
for m in (2, 10, 100, 1000):
    s = (0, 1); N = 0
    while s[1] > 0: s = compose(s, F(1, m)); N += 1   # reads of slope 1/m until the horizon is passed
    r = F(2 * N, m)
    with checking():
        g = mp.mpf(r.numerator) / r.denominator - mp.pi
        print(f'W6b m={m:>4}: passes the horizon at N={N}, 2N/m = {r} = {float(r):.6f}, minus pi {mp.nstr(g, 6)}')
    ok6b &= g > 0
V['W6'] = ok6a and ok6b and tally() == t0
print('W6 tally', tally() - t0)

V['W7'] = all(V[k] for k in ('W1', 'W2', 'W3', 'W4', 'W5', 'W6'))
print('\nTALLY over all constructions:', TALLY or 'none')
print('VERDICTS:', {k: ('not killed' if v else 'KILLED') for k, v in V.items()})
