"""PTB: reading a perturbation from one pivot, two, and more (plans/ptb-plan.md). Run from the repo root:
python3 runs/ptb/ptb.py > runs/ptb/ptb-run1.txt"""
import itertools, sys, time
from fractions import Fraction as Fr
import mpmath as mp

mp.mp.dps = 50
out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); sys.stdout.flush()

# ---------------- star-shaped: Q1, Q2, Q3 ----------------
def f_of(th, extra=False):
    v = mp.mpf('0.3') * mp.cos(2 * th) + mp.mpf('0.2') * mp.sin(3 * th) + mp.mpf('0.1') * mp.cos(5 * th)
    if extra:
        v += mp.mpf('0.05') * mp.cos(10 * th)
    return v

def point(th, a0, tau, extra=False):
    r = mp.e ** (a0 + tau * f_of(th, extra))
    return (r * mp.cos(th), r * mp.sin(th)), r

def unit(v):
    n = mp.sqrt(v[0] ** 2 + v[1] ** 2); return (v[0] / n, v[1] / n)

def cross(a, b): return a[0] * b[1] - a[1] * b[0]

K = 64
ths = [2 * mp.pi * k / K for k in range(K)]
A0 = mp.log(3)

say('Q1 (one pivot cannot read its shortfall)')
base = [unit(point(t, A0, 0)[0]) for t in ths]
worst = mp.mpf(0)
for a0 in (A0, mp.log(300)):
    for tau in (0, 1, 2):
        rd = [unit(point(t, a0, tau)[0]) for t in ths]
        worst = max(worst, max(max(abs(p[0] - q[0]), abs(p[1] - q[1])) for p, q in zip(rd, base)))
say('  (a) readings from P1, worst difference over a0 in {ln3, ln300}, tau in {0,1,2}:', mp.nstr(worst, 5))
reach1 = [point(t, A0, 1)[1] for t in ths]
reach7 = [point(t, A0 + mp.log(7), 1)[1] for t in ths]
rd7 = [unit(point(t, A0 + mp.log(7), 1)[0]) for t in ths]
rd1 = [unit(point(t, A0, 1)[0]) for t in ths]
say('  (b) reaches tau=0 vs tau=1 differ by up to', mp.nstr(max(abs(point(t, A0, 0)[1] - r) for t, r in zip(ths, reach1)), 5),
    '; shape x7: reach ratio worst |r7/r - 7| =', mp.nstr(max(abs(a / b - 7) for a, b in zip(reach7, reach1)), 5),
    '; readings moved', mp.nstr(max(max(abs(p[0] - q[0]), abs(p[1] - q[1])) for p, q in zip(rd7, rd1)), 5))

def silhouette(tau, V):
    # extreme directions (as angles, the writer's measure for the comparison) of X(theta) - V over theta
    def ang(t):
        # a turn from the pivot's direction to the centre (run 2): the cut stays behind the pivot
        p = point(t, A0, tau)[0]; c0 = mp.atan2(-V[1], -V[0])
        return mp.atan2(mp.sin(mp.atan2(p[1] - V[1], p[0] - V[0]) - c0), mp.cos(mp.atan2(p[1] - V[1], p[0] - V[0]) - c0))
    N = 2000
    vals = [(ang(2 * mp.pi * i / N), 2 * mp.pi * i / N) for i in range(N)]
    lo = min(vals); hi = max(vals)
    res = []
    for sign, (_, t0) in ((-1, lo), (1, hi)):
        a, c = t0 - 2 * mp.pi / N, t0 + 2 * mp.pi / N   # golden-section search on the bracket
        g = (mp.sqrt(5) - 1) / 2
        for _ in range(200):
            x1, x2 = c - g * (c - a), a + g * (c - a)
            if sign * ang(x1) > sign * ang(x2): c = x2
            else: a = x1
        res.append(ang((a + c) / 2))
    return res
V = (mp.mpf(20), mp.mpf(0))
s0, s1 = silhouette(0, V), silhouette(1, V)
say('  (c) exterior pivot at 20: silhouette directions (rad) tau=0', [mp.nstr(x, 10) for x in s0],
    'tau=1', [mp.nstr(x, 10) for x in s1], 'differ by', mp.nstr(max(abs(a - b) for a, b in zip(s0, s1)), 5),
    '; tau=0 against +-asin(3/20):', mp.nstr(max(abs(s0[0] + mp.asin(mp.mpf(3) / 20)), abs(s0[1] - mp.asin(mp.mpf(3) / 20))), 5))
if '--q1c' in sys.argv: sys.exit()

say('Q2 (a new pivot reads it; its reach is a new thumb)')
def recover(a0, tau, b, beta, Kk, extra=False):
    P2 = (b * mp.cos(beta), b * mp.sin(beta))
    th = [2 * mp.pi * k / Kk for k in range(Kk)]
    rho, true = [], []
    for t in th:
        X, r = point(t, a0, tau, extra)
        u1 = unit(X)                    # P1's reading of X, a pair, no reach
        d2 = unit((X[0] - P2[0], X[1] - P2[1]))  # P2's reading of X
        tt = cross(P2, d2) / cross(u1, d2)       # where the two lines cross, along u1
        rho.append(tt / b); true.append(r / b)
    lr = [mp.log(x) for x in rho]
    mean = sum(lr) / Kk
    c = {n: 2 * sum(l * mp.cos(n * t) for l, t in zip(lr, th)) / Kk for n in range(1, Kk // 2)}
    s = {n: 2 * sum(l * mp.sin(n * t) for l, t in zip(lr, th)) / Kk for n in range(1, Kk // 2)}
    return rho, true, mean, c, s

b, beta = mp.mpf('0.4'), mp.mpf('0.3')
rho, true, mean, c, s = recover(A0, 1, b, beta, K)
say('  (a) placed at r/b, worst |rho - r/b| =', mp.nstr(max(abs(x - y) for x, y in zip(rho, true)), 5))
want_c = {2: mp.mpf('0.3'), 5: mp.mpf('0.1')}; want_s = {3: mp.mpf('0.2')}
err = max(max(abs(c[n] - want_c.get(n, 0)) for n in c), max(abs(s[n] - want_s.get(n, 0)) for n in s))
say('  (b) modes n>=1 against f, worst error =', mp.nstr(err, 5), '; c2, s3, c5 =', mp.nstr(c[2], 8), mp.nstr(s[3], 8), mp.nstr(c[5], 8))
say('  (c) mean', mp.nstr(mean, 12), 'against a0 - ln b', mp.nstr(A0 - mp.log(b), 12), 'diff', mp.nstr(mean - (A0 - mp.log(b)), 5))
say('  (d) H1 is no argument of recover(): the readings are pairs; to state rho in H1 multiply by b/H1, carried in')
worst_w, worst_m = mp.mpf(0), mp.mpf(0)
for k in (mp.mpf(7), mp.mpf('1e-3')):
    r2, _, m2, c2, s2 = recover(A0 + mp.log(k), 1, b * k, beta, K)
    worst_w = max(worst_w, max(abs(x - y) for x, y in zip(r2, rho)), abs(m2 - mean),
                  max(abs(c2[n] - c[n]) for n in c), max(abs(s2[n] - s[n]) for n in s))
    r3, _, m3, c3, s3 = recover(A0 + mp.log(k), 1, b, beta, K)
    worst_m = max(worst_m, abs((m3 - mean) - mp.log(k)), max(abs(c3[n] - c[n]) for n in c), max(abs(s3[n] - s[n]) for n in s))
say('  (e) world scaled (k=7, 1e-3): worst change', mp.nstr(worst_w, 5), '; shape alone: mean moves by ln k and modes not, worst', mp.nstr(worst_m, 5))

say('Q3 (rough: modes up to the level of detail), K = 16 with cos 10θ added')
_, _, m16, c16, s16 = recover(A0, 1, b, beta, 16, extra=True)
want_c16 = {2: mp.mpf('0.3'), 5: mp.mpf('0.1'), 6: mp.mpf('0.05')}
err16 = max(max(abs(c16[n] - want_c16.get(n, 0)) for n in c16), max(abs(s16[n] - want_s.get(n, 0)) for n in s16))
say('  recovered c1..c7:', [mp.nstr(c16[n], 6) for n in range(1, 8)], 's1..s7:', [mp.nstr(s16[n], 6) for n in range(1, 8)])
say('  worst error against f with 0.05 moved from n=10 to n=6:', mp.nstr(err16, 5))

# ---------------- folded: Q4 ----------------
say('Q4 (folded: the U octagon)')
def U(k=Fr(1)):
    return [(Fr(x) * k, Fr(y) * k) for x, y in [(0, 0), (4, 0), (4, 4), (Fr(5, 2), 4), (Fr(5, 2), 1), (Fr(3, 2), 1), (Fr(3, 2), 4), (0, 4)]]

def edges(P): return [(P[i], P[(i + 1) % len(P)]) for i in range(len(P))]

def samples(P, n):
    E = edges(P)
    L = [abs(b[0] - a[0]) + abs(b[1] - a[1]) for a, b in E]  # axis-aligned, so the length exactly
    tot = sum(L); pts = []
    for i in range(n):
        d = Fr(i * 2 + 1, 2 * n) * tot
        for (a, bb), l in zip(E, L):
            if d < l:
                t = d / l; pts.append((a[0] + t * (bb[0] - a[0]), a[1] + t * (bb[1] - a[1]))); break
            d -= l
    return pts

def inside(P, q):
    # strict point in polygon (crossing number); q is generic here (a midpoint)
    x, y = q; c = False
    for (a, b) in edges(P):
        if (a[1] > y) != (b[1] > y):
            xi = a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
            if xi > x: c = not c
    return c

def onb(P, q):
    for a, b in edges(P):
        if (b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0]) == 0 and min(a[0], b[0]) <= q[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= q[1] <= max(a[1], b[1]):
            return True
    return False

def visible(P, E, p, x):
    ts = {Fr(0), Fr(1)}
    dx, dy = x[0] - p[0], x[1] - p[1]
    for a, b in E:
        ex, ey = b[0] - a[0], b[1] - a[1]
        den = dx * ey - dy * ex
        if den == 0:
            # parallel: collinear overlap endpoints
            if (a[0] - p[0]) * dy - (a[1] - p[1]) * dx == 0:
                for v in (a, b):
                    t = ((v[0] - p[0]) * dx + (v[1] - p[1]) * dy) / (dx * dx + dy * dy)
                    if 0 < t < 1: ts.add(t)
            continue
        t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / den
        u = ((a[0] - p[0]) * dy - (a[1] - p[1]) * dx) / den
        if 0 < t < 1 and 0 <= u <= 1: ts.add(t)
    ts = sorted(ts)
    for t0, t1 in zip(ts, ts[1:]):
        tm = (t0 + t1) / 2
        q = (p[0] + tm * dx, p[1] + tm * dy)
        if onb(P, q) or not inside(P, q): return False
    return True

def vismask(P, S, p):
    E = edges(P); m = 0
    for i, x in enumerate(S):
        if visible(P, E, p, x): m |= 1 << i
    return m

P = U(); NS = 4000
t0 = time.time()
S = samples(P, NS)
FULL = (1 << NS) - 1
grid = [(Fr(i, 4), Fr(j, 4)) for i in range(1, 16) for j in range(1, 16)]
piv = [g for g in grid if inside(P, g) and not onb(P, g)]
say('  samples', len(S), 'pivots', len(piv))
masks = [vismask(P, S, g) for g in piv]
say('  visibility computed in %.0f s' % (time.time() - t0))
pc = lambda m: bin(m).count('1')
best1 = max(range(len(piv)), key=lambda i: pc(masks[i]))
say('  (a) largest fraction seen from one pivot:', pc(masks[best1]) / NS, 'at', piv[best1])
cover = [(i, j) for i, j in itertools.combinations(range(len(piv)), 2) if masks[i] | masks[j] == FULL]
say('  (b) pairs seeing all of it:', len(cover), ('e.g. %s %s' % (piv[cover[0][0]], piv[cover[0][1]])) if cover else '')
bestboth = max(itertools.combinations(range(len(piv)), 2), key=lambda ij: pc(masks[ij[0]] & masks[ij[1]]))
say('  (c) largest share seen by both of a pair:', pc(masks[bestboth[0]] & masks[bestboth[1]]) / NS, 'at', piv[bestboth[0]], piv[bestboth[1]])
if cover:
    i, j = max(cover, key=lambda ij: pc(masks[ij[0]] & masks[ij[1]]))
    say('      among covering pairs, share seen by both at most', pc(masks[i] & masks[j]) / NS)
found3 = None
for i, j, k in itertools.combinations(range(len(piv)), 3):
    a, bb, cc = masks[i], masks[j], masks[k]
    if (a & bb) | (a & cc) | (bb & cc) == FULL:
        found3 = (piv[i], piv[j], piv[k]); break
say('      a triple with every sample seen by two:', found3)
if not found3:
    # four: every sample seen by at least two of four
    found4 = None
    for q in itertools.combinations(range(len(piv)), 4):
        ms = [masks[x] for x in q]
        two = 0
        for a, bb in itertools.combinations(ms, 2): two |= a & bb
        if two == FULL: found4 = [piv[x] for x in q]; break
    say('      a quadruple with every sample seen by two:', found4)

# (d) visual hull from N exterior pivots on a circle
import math
def clip(poly, a, b):
    # keep the left side of the directed line a -> b
    res = []
    for k in range(len(poly)):
        p, q = poly[k], poly[(k + 1) % len(poly)]
        sp = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
        sq = (b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0])
        if sp >= 0: res.append(p)
        if (sp >= 0) != (sq >= 0):
            t = sp / (sp - sq); res.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return res
def area(poly): return abs(sum(poly[k][0] * poly[(k + 1) % len(poly)][1] - poly[(k + 1) % len(poly)][0] * poly[k][1] for k in range(len(poly)))) / 2
Pf = [(float(x), float(y)) for x, y in P]
for N in (3, 8, 36, 360):
    hull = [(-50, -50), (50, -50), (50, 50), (-50, 50)]
    for n in range(N):
        a = 2 * math.pi * n / N + 0.1
        V = (2 + 20 * math.cos(a), 2 + 20 * math.sin(a))
        angs = [math.atan2(y - V[1], x - V[0]) for x, y in Pf]
        mid = math.atan2(2 - V[1], 2 - V[0])
        rel = [((g - mid + math.pi) % (2 * math.pi)) - math.pi for g in angs]
        lo, hi = Pf[rel.index(min(rel))], Pf[rel.index(max(rel))]
        hull = clip(hull, hi, V)   # inside the wedge: clockwise of the ray to hi
        hull = clip(hull, V, lo)   # and counter-clockwise of the ray to lo
    say('  (d) visual hull from N = %d pivots: area %.6f' % (N, area(hull)))

# (e) scale the U and its pivots together by 7
P7 = U(Fr(7)); S7 = samples(P7, NS)
same = all(vismask(P7, S7, (g[0] * 7, g[1] * 7)) == masks[i] for i, g in enumerate(piv) if i % 20 == 0)
say('  (e) scaled by 7, visibility masks unchanged at every 20th pivot:', same)
