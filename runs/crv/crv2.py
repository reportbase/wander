# CRV run 2: the curve found without V (plan: plans/crv-plan.md, "Run 2 plan").
# Each corner's turn under the turn's metric g+ is a slope, kept as a pair; a triangle's three corners are composed
# (tangent addition, as complex products) and the leftover L = Im W / Re W is the curve. Every vertex sits at a doubled
# point, where q = sqrt(1 + s^2 + t^2) is rational, so the evidence is all fractions. C0 (sympy) and C6 (mpmath, the
# double vantage's route, a referee) come after the evidence block, which imports nothing but fractions.
import re, sys, time
t_start = time.time()
FAILS = []
def verdict(code, ok, msg):
    print(f"[{'held' if ok else 'KILLED'}] {code}: {msg}")
    if not ok: FAILS.append(code)

# >>> evidence
from fractions import Fraction as F

def dbl_plus(a, b):
    """Half-slopes (a, b), a^2 + b^2 < 1, to the doubled point (s, t) of the turn, with q = sqrt(1 + s^2 + t^2)."""
    r2 = a * a + b * b
    return (2 * a / (1 - r2), 2 * b / (1 - r2)), (1 + r2) / (1 - r2)

def dbl_minus(a, b):
    """The boost's doubled point in Klein's chart, with q = sqrt(1 - s^2 - t^2)."""
    r2 = a * a + b * b
    return (2 * a / (1 + r2), 2 * b / (1 + r2)), (1 - r2) / (1 + r2)

def corner(law, P, q, U, W):
    """The corner at P between edges to U and W, as the pair (re, im) whose ratio im/re is the corner's slope."""
    u = (U[0] - P[0], U[1] - P[1]); w = (W[0] - P[0], W[1] - P[1])
    uw = u[0] * w[0] + u[1] * w[1]; cr = u[0] * w[1] - u[1] * w[0]
    pu = P[0] * u[0] + P[1] * u[1]; pw = P[0] * w[0] + P[1] * w[1]
    r2 = P[0] ** 2 + P[1] ** 2
    if law == 'flat':
        return (uw, cr)
    if law == 'turn':
        return ((1 + r2) * uw - pu * pw, cr * q)
    if law == 'boost':
        return ((1 - r2) * uw + pu * pw, cr * q)

def mul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])

def ccw(pts):
    (x0, y0), (x1, y1), (x2, y2) = [p[0] for p in pts]
    return pts if (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0) > 0 else [pts[0], pts[2], pts[1]]

def tri_W(law, pts):
    """pts: three (point, q), counterclockwise. W = product of the three interior corners."""
    Wp = (F(1), F(0))
    for i in range(3):
        P, q = pts[i]; U = pts[(i + 1) % 3][0]; Wv = pts[(i - 1) % 3][0]
        Wp = mul(Wp, corner(law, P, q, U, Wv))
    return Wp

def shoelace(pts):
    (x0, y0), (x1, y1), (x2, y2) = [p[0] for p in pts]
    return abs((x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)) / 2

def is_square(x):
    x = F(x)
    if x < 0: return False
    def isq(n):
        r = int(n ** 0.5) if n < 2 ** 52 else None
        if r is None:
            lo, hi = 0, 1 << ((n.bit_length() + 1) // 2 + 1)
            while lo < hi:
                m = (lo + hi + 1) // 2
                if m * m <= n: lo = m
                else: hi = m - 1
            r = lo
        for c in (r - 1, r, r + 1):
            if c >= 0 and c * c == n: return True
        return False
    return isq(x.numerator) and isq(x.denominator)

EVID = {}
# C1 bookkeeping: every vertex checked doubled, every value a Fraction
VERT_OK = [True]; FRAC_OK = [True]
def vert(law, a, b):
    (s, t), q = (dbl_plus if law != 'boost' else dbl_minus)(F(a), F(b))
    r2 = s * s + t * t
    lhs = 1 + r2 if law != 'boost' else 1 - r2
    if not (lhs == q * q and q > 0 and is_square(lhs)): VERT_OK[0] = False
    for x in (s, t, q):
        if type(x) is not F: FRAC_OK[0] = False
    return ((s, t), q)

def check_frac(*xs):
    for x in xs:
        if isinstance(x, tuple):
            check_frac(*x)
        elif type(x) is not F:
            FRAC_OK[0] = False

# C5 and C2: the shrinking triangles
OFF = [(-1, -1), (1, 0), (0, 1)]
C5 = {}
for law in ('turn', 'boost'):
    for (a0, b0) in ((F(1, 5), F(1, 7)), (F(1, 2), F(1, 3))):
        rows = []
        for k in range(2, 9):
            d = F(1, 2 ** k)
            hv = [(a0 + d * o[0], b0 + d * o[1]) for o in OFF]
            pts = ccw([vert(law, a, b) for a, b in hv])
            W = tri_W(law, pts); Wf = tri_W('flat', pts)
            L = W[1] / W[0]
            wbar = sum(1 / p[1] ** 3 for p in pts) / 3
            A = shoelace(pts)
            Rr = L / (wbar * A)
            check_frac(W, Wf, L, wbar, A, Rr)
            rows.append(dict(d=d, hv=hv, pts=pts, W=W, Wf=Wf, L=L, wbar=wbar, A=A, R=Rr))
        C5[(law, a0, b0)] = rows

# C3: fans about an interior doubled vertex
DIRS = {3: [(1, 0), (-1, 1), (-1, -2)], 4: [(1, 0), (0, 1), (-1, 0), (0, -1)],
        5: [(1, 0), (1, 2), (-1, 1), (-1, -1), (1, -2)], 6: [(2, 1), (0, 1), (-2, 1), (-2, -1), (0, -1), (2, -1)],
        7: [(1, 0), (1, 1), (-1, 2), (-2, 1), (-1, -1), (0, -1), (2, -1)],
        8: [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]}
C3 = {}
a0, b0, dl = F(1, 5), F(1, 7), F(1, 20)
C = vert('turn', a0, b0)
for k, dirs in DIRS.items():
    Ns = [vert('turn', a0 + dl * x, b0 + dl * y) for x, y in dirs]
    prod = (F(1), F(0))
    for j in range(k):
        prod = mul(prod, corner('turn', C[0], C[1], Ns[j][0], Ns[(j + 1) % k][0]))
    check_frac(prod)
    C3[k] = prod

# C4: a patch of 2n^2 triangles against its boundary corners
C4 = {}
for n in (2, 4, 8):
    h = F(1, 8 * n)
    G = {(i, j): vert('turn', F(1, 5) + i * h, F(1, 7) + j * h) for i in range(n + 1) for j in range(n + 1)}
    prodT = (F(1), F(0)); Ls = []
    for i in range(n):
        for j in range(n):
            for tri in ((G[i, j], G[i + 1, j], G[i + 1, j + 1]), (G[i, j], G[i + 1, j + 1], G[i, j + 1])):
                Wt = tri_W('turn', ccw(list(tri)))
                prodT = mul(prodT, Wt); Ls.append(Wt[1] / Wt[0])
    bnd = [(i, 0) for i in range(n + 1)] + [(n, j) for j in range(1, n + 1)] + \
          [(i, n) for i in range(n - 1, -1, -1)] + [(0, j) for j in range(n - 1, 0, -1)]
    WP = (F(1), F(0)); N = len(bnd)
    for m in range(N):
        P = G[bnd[m]]; U = G[bnd[(m + 1) % N]][0]; Wv = G[bnd[(m - 1) % N]][0]
        WP = mul(WP, corner('turn', P[0], P[1], U, Wv))
    den = WP[0] ** 2 + WP[1] ** 2
    ratio = ((prodT[0] * WP[0] + prodT[1] * WP[1]) / den, (prodT[1] * WP[0] - prodT[0] * WP[1]) / den)
    Lc = F(0)
    for x in Ls:                       # tangent addition of the small leftovers
        Lc = (Lc + x) / (1 - Lc * x)
    check_frac(prodT, WP, ratio, Lc)
    C4[n] = dict(T=2 * n * n, N=N, ratio=ratio, LP=WP[1] / WP[0], Lc=Lc)

# reported: the triangle home, (3/4, 0), (0, 3/4), all doubled points of the turn
HOME = ccw([((F(0), F(0)), F(1)), ((F(3, 4), F(0)), F(5, 4)), ((F(0), F(3, 4)), F(5, 4))])
WH = tri_W('turn', HOME); LH = WH[1] / WH[0]
# <<< evidence

print(f"CRV run 2, {time.strftime('%Y-%m-%d')}\n")
src = open(__file__).read()
block = src.split('# >>> evidence')[1].split('# <<< evidence')[0]
code_only = '\n'.join(l.split('#')[0] for l in block.splitlines())
code_only = re.sub(r'"""[\s\S]*?"""', '', code_only)
banned = re.findall(r'\b(sqrt|atan2?|pi|math|mpmath|sympy|numpy|tan|cos|sin|exp|log|float|mpf)\b', code_only)
# the integer square-root test uses n ** 0.5 only as a first guess, confirmed by exact integer squaring
print("== C1: all fractions")
verdict('C1', VERT_OK[0], "every vertex a doubled point: 1 + r^2 (1 - r^2 for the boost) equals q^2 with q rational")
verdict('C1', FRAC_OK[0], "every corner pair, W, L, weight, area and ratio is a Fraction")
verdict('C1', not banned, f"the evidence block names no root, pi or transcendental call (found: {sorted(set(banned)) or 'none'})")

print("\n== C2: the sign is the law's")
okf = okp = okm = True
for (law, a0_, b0_), rows in C5.items():
    for r in rows:
        if not (r['Wf'][1] == 0 and r['Wf'][0] < 0): okf = False
        if law == 'turn' and not (r['L'] > 0 and r['W'][0] < 0): okp = False
        if law == 'boost' and not (r['L'] < 0 and r['W'][0] < 0): okm = False
for n, c in C4.items():
    pass
verdict('C2', okf, "flat corners: W real and negative exactly (L = 0) for all 28 triangles")
verdict('C2', okp, "turn: L > 0 (Re W < 0) for all 14 triangles")
verdict('C2', okm, "boost: L < 0 (Re W < 0) for all 14 triangles")

print("\n== C3: the full turn closes at a point")
for k, p in C3.items():
    verdict('C3', p[1] == 0 and p[0] > 0, f"k = {k}: product Im = {p[1]}, Re > 0: {p[0] > 0}")

print("\n== C4: additivity by tangent addition")
for n, c in C4.items():
    rr = c['ratio']
    verdict('C4', rr[1] == 0 and rr[0] > 0,
            f"n = {n}: {c['T']} triangles, {c['N']} boundary corners; product of W over boundary W: Im = {rr[1]}, "
            f"Re > 0: {rr[0] > 0}; patch L = {float(c['LP']):.12e}, small L composed = {float(c['Lc']):.12e}, "
            f"equal exactly: {c['LP'] == c['Lc']}")

print("\n== C5: the leftover is the weighted area")
for (law, a0_, b0_), rows in C5.items():
    target = 1 if law == 'turn' else -1
    print(f"-- {law}, half-slope centre ({a0_}, {b0_})")
    facs = []; prev = None
    for r in rows:
        dev = r['R'] - target
        fac = (prev / dev) if prev is not None else None
        if fac is not None: facs.append(fac)
        prev = dev
        print(f"   d = {str(r['d']):6s} L = {float(r['L']): .6e}  R - ({target}) = {float(dev): .4e}"
              + (f"  factor {float(fac):.4f}" if fac is not None else '')
              + f"   (L digits: {len(str(r['L'].numerator))}/{len(str(r['L'].denominator))})")
    lastok = all(abs(f - 4) <= F(1, 4) for f in facs[-3:])
    verdict('C5', lastok, f"{law} ({a0_}, {b0_}): last three halving factors " +
            ', '.join(f"{float(f):.4f}" for f in facs[-3:]) + " within 4 +- 0.25")
    verdict('C5', abs(rows[-1]['R'] - target) < F(1, 1000),
            f"{law} ({a0_}, {b0_}): |R - ({target})| at d = 1/256 = {float(abs(rows[-1]['R'] - target)):.3e} < 1e-3")

print("\n== C0: the corner from the metric (sympy)")
import sympy as sp
s, t, u1, u2, w1, w2 = sp.symbols('s t u1 u2 w1 w2', real=True)
X = sp.Matrix([s, t]); u = sp.Matrix([u1, u2]); w = sp.Matrix([w1, w2]); r2 = s ** 2 + t ** 2
cr = u1 * w2 - u2 * w1
for name, sg in (('turn', 1), ('boost', -1)):
    g = ((1 + sg * r2) * sp.eye(2) - sg * X * X.T) / (1 + sg * r2) ** 2
    detg = sp.simplify(g.det())
    want = 1 / (1 + sg * r2) ** 3
    gl = (u.T * g * w)[0]
    mine_re = (1 + sg * r2) * (u.T * w)[0] - sg * (X.T * u)[0] * (X.T * w)[0]
    # metric's slope: sqrt(det g) cr / g(u, w) = (1 + sg r2)^(-3/2) cr / gl; ours: cr sqrt(1 + sg r2) / mine_re
    diff1 = sp.simplify(detg - want)
    diff2 = sp.simplify(gl * (1 + sg * r2) ** 2 - mine_re)
    verdict('C0', diff1 == 0 and diff2 == 0,
            f"{name}: det g - (1 {'+' if sg > 0 else '-'} r^2)^-3 = {diff1}; g(u, w)(1 {'+' if sg > 0 else '-'} r^2)^2 - "
            f"our real part = {diff2}, so slope = cr*q/re")

print("\n== C6: two routes, one number (referee, mpmath at 40 digits)")
from mpmath import mp, mpf, quad, tan as mtan
mp.dps = 40
def area_tri(P):
    (x0, y0), (x1, y1), (x2, y2) = [(mpf(a.numerator) / a.denominator, mpf(b.numerator) / b.denominator) for a, b in P]
    jac = abs((x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0))
    def fw(uu, ww):
        S = x0 + uu * (x1 - x0) + ww * (x2 - x0); T = y0 + uu * (y1 - y0) + ww * (y2 - y0)
        return (1 + S * S + T * T) ** mpf('-1.5')
    return jac * quad(lambda uu: quad(lambda ww: fw(uu, ww), [0, 1 - uu]), [0, 1])
for (law, a0_, b0_), rows in C5.items():
    if law != 'turn': continue
    for r in rows:
        if r['d'] < F(1, 32): continue
        Ar = area_tri([p[0] for p in r['pts']])
        Lm = mpf(r['L'].numerator) / r['L'].denominator
        dv = abs(Lm - mtan(Ar))
        verdict('C6', dv < mpf('1e-30'), f"({a0_}, {b0_}) d = {r['d']}: area {mp.nstr(Ar, 15)}, |L - tan(area)| = {mp.nstr(dv, 3)}")

print("\n== reported")
P = sp.Matrix([sp.Rational(1, 3), sp.Rational(1, 3)])
U = sp.Matrix([sp.Rational(1, 2), sp.Rational(1, 3)]); Wv = sp.Matrix([sp.Rational(1, 3), sp.Rational(1, 2)])
uu = U - P; ww = Wv - P; rr2 = (P.T * P)[0]
re_ = (1 + rr2) * (uu.T * ww)[0] - (P.T * uu)[0] * (P.T * ww)[0]
im_ = (uu[0] * ww[1] - uu[1] * ww[0]) * sp.sqrt(1 + rr2)
print(f"non-doubled vertex (1/3, 1/3), edges to (1/2, 1/3) and (1/3, 1/2): corner slope = {sp.nsimplify(im_ / re_)}"
      f" (1 + r^2 = {1 + rr2}: one root a vertex, no pi)")
r = C5[('turn', F(1, 5), F(1, 7))][-1]
for c in (2, 3):
    print(f"weight c/q^3 with c = {c}: R at d = 1/256 = {float(r['L'] / (c * r['wbar'] * r['A'])):.6f} (1/c = {1/c:.6f})")
print(f"triangle home, (3/4, 0), (0, 3/4): W = {WH}, L = {LH} = {float(LH):.15f}")

print(f"\n{len(FAILS)} killed: {sorted(set(FAILS)) or 'none'}; {time.time() - t_start:.1f} s")
