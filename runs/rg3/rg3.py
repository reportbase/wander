"""RG3: a three-dimensional Regge hinge without angles (plans/rg3-plan.md). Run from the root: python3 runs/rg3/rg3.py"""
import math, random
from fractions import Fraction as F
import mpmath as mp

CALLS = {'trig': 0}
_orig = {n: getattr(math, n) for n in ('sin', 'cos', 'tan', 'atan', 'atan2', 'acos', 'asin', 'sqrt')}
for n, fn in _orig.items():
    def wrap(*a, _fn=fn):
        CALLS['trig'] += 1
        return _fn(*a)
    setattr(math, n, wrap)                      # any trig or float sqrt on the exact path is counted

class Q:
    """p + q*sqrt(D), p, q Fractions, D a fixed rational."""
    def __init__(s, p, q=0, D=None):
        s.p, s.q, s.D = F(p), F(q), (F(D) if D is not None else None)
        if s.D is not None and s.q:
            n, d = s.D.numerator, s.D.denominator
            if math.isqrt(n) ** 2 == n and math.isqrt(d) ** 2 == d:      # a square D: fold the root in exactly
                s.p += s.q * F(math.isqrt(n), math.isqrt(d)); s.q = F(0)
    def __add__(s, o): o = s.c(o); return Q(s.p + o.p, s.q + o.q, s.D or o.D)
    def __sub__(s, o): o = s.c(o); return Q(s.p - o.p, s.q - o.q, s.D or o.D)
    def __neg__(s): return Q(-s.p, -s.q, s.D)
    def __mul__(s, o):
        o = s.c(o); D = s.D or o.D
        return Q(s.p * o.p + (s.q * o.q * D if s.q and o.q else 0), s.p * o.q + s.q * o.p, D)
    def c(s, o): return o if isinstance(o, Q) else Q(o, 0, s.D)
    def sign(s):                                # exact sign of p + q sqrt(D)
        a, b = s.p, s.q
        if b == 0: return (a > 0) - (a < 0)
        if a == 0: return (b > 0) - (b < 0)
        if (a > 0) == (b > 0): return 1 if a > 0 else -1
        m = a * a - b * b * s.D                 # |a| vs |b| sqrt D
        if m == 0: return 0
        return (1 if a > 0 else -1) if m > 0 else (1 if b > 0 else -1)
    def __float__(s): return float(s.p) + float(s.q) * _orig['sqrt'](float(s.D or 0))
    def mpf(s): return mp.mpf(s.p.numerator) / s.p.denominator + mp.mpf(s.q.numerator) / s.q.denominator * mp.sqrt(mp.mpf(s.D.numerator) / s.D.denominator if s.D else 0)
    def __repr__(s): return f'{s.p} + {s.q}*sqrt({s.D})' if s.q else f'{s.p}'

def norm(n, A, B):
    while not (A.sign() > 0 and B.sign() >= 0):
        A, B, n = B, -A, n + 1
    return [n, A, B]

def cmul(x, y):
    n1, A1, B1 = x; n2, A2, B2 = y
    return norm(n1 + n2, A1 * A2 - B1 * B2, A1 * B2 + B1 * A2)

dot = lambda u, v: sum(a * b for a, b in zip(u, v))
sub = lambda u, v: [a - b for a, b in zip(u, v)]
def det(u, v, w):
    return (u[0] * (v[1] * w[2] - v[2] * w[1]) - u[1] * (v[0] * w[2] - v[2] * w[0]) + u[2] * (v[0] * w[1] - v[1] * w[0]))

def factor(O, Hh, P, Qp):
    """z = (e.e)(a.b) - (e.a)(e.b) + i |e| det(e,a,b), exact in Q(sqrt(e.e)); arg = the dihedral at edge O-H."""
    e, a, b = sub(Hh, O), sub(P, O), sub(Qp, O)
    D = dot(e, e)
    R = dot(e, e) * dot(a, b) - dot(e, a) * dot(e, b)
    Im = Q(0, det(e, a, b), D)
    return [0, Q(R, 0, D), Im]

def hinge(tets):
    W = [0, None, None]
    for t in tets:
        f = norm(*factor(*t))
        if W[1] is None: W = f
        else: W = cmul(W, f)
    return W

def deficit_from(W):
    """2pi - arg(W), for comparison only (uses pi)."""
    n, A, B = W
    return 2 * mp.pi - (n * mp.pi / 2 + mp.atan2(B.mpf(), A.mpf()))

def classical(tets):
    s = mp.mpf(0)
    for O, Hh, P, Qp in tets:
        e, a, b = [list(map(lambda x: mp.mpf(x.numerator) / x.denominator, v)) for v in (sub(Hh, O), sub(P, O), sub(Qp, O))]
        ee = sum(x * x for x in e)
        pa = [a[i] - e[i] * sum(x * y for x, y in zip(a, e)) / ee for i in range(3)]
        pb = [b[i] - e[i] * sum(x * y for x, y in zip(b, e)) / ee for i in range(3)]
        s += mp.acos(sum(x * y for x, y in zip(pa, pb)) / mp.sqrt(sum(x * x for x in pa) * sum(x * x for x in pb)))
    return 2 * mp.pi - s

mp.mp.dps = 50
out = []
def say(*a):
    line = ' '.join(str(x) for x in a); print(line); out.append(line)

# rational points round the z axis: compose half-slope rotations exactly
def rot(c, s, t):          # rotate (c, s) by the angle with half-slope t: cos = (1-t^2)/(1+t^2), sin = 2t/(1+t^2)
    C, S = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)
    return c * C - s * S, c * S + s * C

def star(steps, zs=None):
    O, Hh = [F(0)] * 3, [F(0), F(0), F(1)]
    c, s = F(1), F(0); pts = []
    for k, t in enumerate([None] + steps):
        if t is not None: c, s = rot(c, s, t)
        z = zs[k] if zs else F(k, 7) - F(1, 3)
        pts.append([c, s, z])
    # the last point is glued to the first: give it the first's height so the glued faces are congruent
    pts[-1][2] = pts[0][2]
    return [(O, Hh, pts[k], pts[k + 1]) for k in range(len(steps))]

A_, B_ = F(1, 2), F(1, 3)     # half-slopes: alpha (cos 3/5), beta (cos 4/5), alpha + beta = 90 degrees

# ===== Q1 =====
CALLS['trig'] = 0
flat = star([A_, B_] * 4)
W = hinge(flat)
say('Q1 flat edge, 4 alpha + 4 beta: product', W, ' trig/float-root calls:', CALLS['trig'])
say('   positive rational after four quarter turns:', W[0] == 4 and W[2].sign() == 0 and W[1].q == 0)

# ===== Q2 =====
say('Q2 curved edges')
CALLS['trig'] = 0
W3 = hinge(star([A_, B_] * 3))
say('   3+3: product', W3, ' quarter turns', W3[0], '(3 means pi*3/2 + arg; pure -i direction if B=0 at n=3)')
worst = mp.mpf(0); rows = []; exact_calls = 0
for na in range(1, 7):
    for nb in range(0, 7):
        tets = star([A_] * na + [B_] * nb)
        c0 = CALLS['trig']; Wm = hinge(tets); exact_calls += CALLS['trig'] - c0
        ex = deficit_from(Wm); cl = classical(tets)
        worst = max(worst, abs(ex - cl))
        rows.append((na, nb, Wm[0], mp.nstr(ex, 6)))
say('   mixes', len(rows), ' worst |exact - arccos| =', mp.nstr(worst, 3), ' trig calls on the exact path:', exact_calls)
say('   e.g. 5a+4b:', [r for r in rows if r[:2] == (5, 4)], ' 3a+3b:', [r for r in rows if r[:2] == (3, 3)])

# ===== Q3 =====
say('Q3 frames')
random.seed(7)
def cayley():
    a, b, c, d = (random.randint(-5, 5) for _ in range(4))
    n = a * a + b * b + c * c + d * d or 1
    return [[F(a*a+b*b-c*c-d*d, n), F(2*(b*c-a*d), n), F(2*(b*d+a*c), n)],
            [F(2*(b*c+a*d), n), F(a*a-b*b+c*c-d*d, n), F(2*(c*d-a*b), n)],
            [F(2*(b*d-a*c), n), F(2*(c*d+a*b), n), F(a*a-b*b-c*c+d*d, n)]]
def move(t):
    M = cayley(); T = [F(random.randint(-9, 9), random.randint(1, 9)) for _ in range(3)]
    ap = lambda v: [sum(M[i][j] * v[j] for j in range(3)) + T[i] for i in range(3)]
    return tuple(ap(v) for v in t)
CALLS['trig'] = 0
same = True
for steps in ([A_, B_] * 4, [A_, B_] * 3, [A_] * 5 + [B_] * 4, [A_] * 2 + [B_]):
    base = hinge(star(steps)); moved = hinge([move(t) for t in star(steps)])
    # same argument: same quarter-turn count and B/A equal (A, B in Q(sqrt D) with D = 1 here)
    r1 = (base[2] * moved[1] - base[1] * moved[2]).sign()
    same &= base[0] == moved[0] and r1 == 0
say('   (a) random rational frames: arguments identical:', same, ' trig calls:', CALLS['trig'])
e = [F(1), F(1), F(2)]; u = [F(1), F(-1), F(0)]
w = [e[1]*u[2]-e[2]*u[1], e[2]*u[0]-e[0]*u[2], e[0]*u[1]-e[1]*u[0]]
xy = [(1, 0), (2, 1), (1, 1), (0, 1), (-1, 2), (-2, 1), (-1, -1), (1, -2)]
pts = [[F(x) * u[i] + F(y) * w[i] + F(1, 3) * e[i] * k / 8 for i in range(3)] for k, (x, y) in enumerate(xy)]
O = [F(0)] * 3
CALLS['trig'] = 0
tilt = [(O, e, pts[k], pts[(k + 1) % 8]) for k in range(8)]
Wt = hinge(tilt)
say('   (b) tilted edge e=(1,1,2), D=6: product', Wt, ' trig calls:', CALLS['trig'])
say('       positive rational after four quarter turns:', Wt[0] == 4 and Wt[2].sign() == 0 and Wt[1].q == 0,
    ' factors in Q(sqrt6):', all(norm(*factor(*t))[2].D == 6 for t in tilt))

# ===== Q4 =====
say('Q4 lengths only (Cayley-Menger)')
def from_lengths(t):
    O, Hh, P, Qp = t
    pts4 = [O, Hh, P, Qp]
    d2 = [[dot(sub(x, y), sub(x, y)) for y in pts4] for x in pts4]
    ee = d2[0][1]; aa = d2[0][2]; bb = d2[0][3]
    ea = (ee + aa - d2[1][2]) / 2; eb = (ee + bb - d2[1][3]) / 2; ab = (aa + bb - d2[2][3]) / 2
    R = ee * ab - ea * eb
    gram = [[ee, ea, eb], [ea, aa, ab], [eb, ab, bb]]
    V36 = (gram[0][0]*(gram[1][1]*gram[2][2]-gram[1][2]**2) - gram[0][1]*(gram[1][0]*gram[2][2]-gram[1][2]*gram[2][0])
           + gram[0][2]*(gram[1][0]*gram[2][1]-gram[1][1]*gram[2][0]))   # det Gram = (6V)^2 = 36 V^2
    return R, V36, ee
allsq = True; eq = True
for tets in (star([A_, B_] * 3), [move(t) for t in star([A_] * 5 + [B_] * 4)], tilt):
    for t in tets:
        R, V36, ee = from_lengths(t)
        r = math.isqrt(V36.numerator) ** 2 == V36.numerator and math.isqrt(V36.denominator) ** 2 == V36.denominator
        allsq &= r
        fz = factor(*t)
        im2 = fz[2] * fz[2]                       # (|e| det)^2 = e.e * det^2 = e.e * 36V^2
        eq &= fz[1].p == R and im2.q == 0 and im2.p == V36 * ee
say('   every 36V^2 a rational square (one square class, D):', allsq, '; lengths route equals the coordinate route exactly:', eq)

# ===== Q5 =====
say('Q5 five regular tetrahedra of edge 1')
# from lengths: e.e = a.a = b.b = 1, all dots 1/2: R = 1/4, 36V^2 = det Gram = 1/2, D = 1 -> Im = sqrt(1/2) = (1/2) sqrt 2
f5 = [0, Q(F(1, 4), 0, F(2)), Q(0, F(1, 2), F(2))]
W5 = norm(*f5)
for _ in range(4): W5 = cmul(W5, norm(*f5))
ex = deficit_from(W5); cl = 2 * mp.pi - 5 * mp.acos(mp.mpf(1) / 3)
say('   product', W5, ' quarter turns', W5[0], ' signs A,B:', W5[1].sign(), W5[2].sign())
say('   deficit', mp.nstr(ex, 12), ' classical', mp.nstr(cl, 12), ' |diff|', mp.nstr(abs(ex - cl), 3))

# ===== Q6 =====
k = F(7, 3)
t = star([A_])[0]; f0 = factor(*t); f1 = factor(*[[k * x for x in v] for v in t])
say('Q6 scale x7/3: real part x k^4:', f1[1].p == f0[1].p * k ** 4, ' imaginary x k^4:', f1[2].q * f1[2].q * f1[2].D == f0[2].q ** 2 * f0[2].D * k ** 8)

open('runs/rg3/rg3-out.txt', 'w').write('\n'.join(out) + '\n')
