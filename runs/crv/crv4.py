# CRV run 4: the curve in half-slopes (plan: plans/crv-plan.md, "Run 4 plan"). Points z = a + ib, fractions only in
# the evidence block. An edge's direction at A toward B is tau = (B - A)(1 + A conj(B)) for the turn, (B - A)(1 - A conj(B))
# for the boost, B - A flat; a corner is conj(tau_AB) tau_AC; a counterclockwise triangle's three multiply to W, and
# L = Im W / Re W. E1 (sympy) and E2's slope route (run 2's functions, read from crv2.py) sit outside the block.
import re, time, random
t0 = time.time()
FAILS = []
def verdict(code, ok, msg):
    print(f"[{'held' if ok else 'KILLED'}] {code}: {msg}")
    if not ok: FAILS.append(code)

# >>> evidence
from fractions import Fraction as F
FRAC_OK = [True]
def chk(*xs):
    for x in xs:
        if isinstance(x, tuple): chk(*x)
        elif type(x) is not F: FRAC_OK[0] = False
def cm(x, y): return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])
def cj(x): return (x[0], -x[1])
def sub(x, y): return (x[0] - y[0], x[1] - y[1])
SG = {'turn': 1, 'boost': -1}
def tau(law, A, B):
    if law == 'flat': return sub(B, A)
    p = cm(A, cj(B))
    return cm(sub(B, A), (1 + SG[law] * p[0], SG[law] * p[1]))
def corner(law, A, B, C):
    return cm(cj(tau(law, A, B)), tau(law, A, C))
def shoe(P):
    (x0, y0), (x1, y1), (x2, y2) = P
    return ((x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)) / 2
def chart(law, z):
    """Where the law's geodesics are straight: the gnomonic chart (turn), Klein's (boost), the plane itself (flat)."""
    if law == 'flat': return z
    r2 = z[0] ** 2 + z[1] ** 2
    k = 1 - r2 if law == 'turn' else 1 + r2
    return (2 * z[0] / k, 2 * z[1] / k)
def orient(law, P):
    return P if shoe([chart(law, z) for z in P]) > 0 else [P[0], P[2], P[1]]
def tri(law, P):
    P = orient(law, P)
    W = (F(1), F(0))
    for i in range(3):
        W = cm(W, corner(law, P[i], P[(i + 1) % 3], P[(i - 1) % 3]))
    return W
def weight(law, z):
    r2 = z[0] ** 2 + z[1] ** 2
    return 4 / (1 + SG[law] * r2) ** 2
def to_slopes(z):
    r2 = z[0] ** 2 + z[1] ** 2
    return (2 * z[0] / (1 - r2), 2 * z[1] / (1 - r2)), (1 + r2) / (1 - r2)
def from_slopes(s, q):
    return (s[0] / (1 + q), s[1] / (1 + q))

OFF = [(-1, -1), (1, 0), (0, 1)]
CENTRES = [(F(1, 5), F(1, 7)), (F(1, 2), F(1, 3))]
# E5 (and E2's triangles)
E5 = {}
for law in ('turn', 'boost'):
    for c in CENTRES:
        rows = []
        for k in range(2, 13):
            d = F(1, 2 ** k)
            P = [(c[0] + d * o[0], c[1] + d * o[1]) for o in OFF]
            W = tri(law, P); L = W[1] / W[0]
            wbar = sum(weight(law, z) for z in P) / 3
            A = abs(shoe(P)); R = L / (wbar * A)
            chk(W, L, wbar, A, R)
            rows.append(dict(d=d, P=P, L=L, R=R))
        E5[(law, c)] = rows

# E3, E4: 200 random rational triangles
rng = random.Random(4)
def draw():
    while True:
        den = rng.randint(1, 50)
        z = (F(rng.randint(-50, 50), den), F(rng.randint(-50, 50), rng.randint(1, 50)))
        if z[0] ** 2 + z[1] ** 2 < F(81, 100): return z
RAND = []
while len(RAND) < 200:
    P = [draw() for _ in range(3)]
    if any(shoe([chart(law, z) for z in P]) == 0 for law in ('turn', 'boost', 'flat')): continue
    RAND.append(P)
E3 = dict(round=True, doubled=True)
E4s = dict(flat=True, turn=0, boost=0)
for P in RAND:
    for z in P:
        s, q = to_slopes(z)
        if (1 + s[0] ** 2 + s[1] ** 2) != q * q: E3['doubled'] = False
        if from_slopes(s, q) != z: E3['round'] = False
    Wf = tri('flat', P); Wt = tri('turn', P); Wb = tri('boost', P)
    chk(Wf, Wt, Wb)
    if not (Wf[1] == 0 and Wf[0] < 0): E4s['flat'] = False
    if Wt[1] / Wt[0] > 0: E4s['turn'] += 1
    if Wb[1] / Wb[0] < 0: E4s['boost'] += 1

# E4: fans and patches
DIRS = {3: [(1, 0), (-1, 1), (-1, -2)], 4: [(1, 0), (0, 1), (-1, 0), (0, -1)],
        5: [(1, 0), (1, 2), (-1, 1), (-1, -1), (1, -2)], 6: [(2, 1), (0, 1), (-2, 1), (-2, -1), (0, -1), (2, -1)],
        7: [(1, 0), (1, 1), (-1, 2), (-2, 1), (-1, -1), (0, -1), (2, -1)],
        8: [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]}
C0 = (F(1, 5), F(1, 7)); dl = F(1, 20)
FANS = {}
for k, dirs in DIRS.items():
    Ns = [(C0[0] + dl * x, C0[1] + dl * y) for x, y in dirs]
    p = (F(1), F(0))
    for j in range(k):
        p = cm(p, corner('turn', C0, Ns[j], Ns[(j + 1) % k]))
    chk(p); FANS[k] = p
PATCH = {}
for n in (2, 4, 8):
    h = F(1, 8 * n)
    G = {(i, j): (C0[0] + i * h, C0[1] + j * h) for i in range(n + 1) for j in range(n + 1)}
    pt = (F(1), F(0)); Ls = []
    for i in range(n):
        for j in range(n):
            for t3 in ((G[i, j], G[i + 1, j], G[i + 1, j + 1]), (G[i, j], G[i + 1, j + 1], G[i, j + 1])):
                W = tri('turn', list(t3)); pt = cm(pt, W); Ls.append(W[1] / W[0])
    bnd = [(i, 0) for i in range(n + 1)] + [(n, j) for j in range(1, n + 1)] + \
          [(i, n) for i in range(n - 1, -1, -1)] + [(0, j) for j in range(n - 1, 0, -1)]
    WP = (F(1), F(0)); N = len(bnd)
    for m in range(N):
        WP = cm(WP, corner('turn', G[bnd[m]], G[bnd[(m + 1) % N]], G[bnd[(m - 1) % N]]))
    den = WP[0] ** 2 + WP[1] ** 2
    ratio = cm(pt, cj(WP)); ratio = (ratio[0] / den, ratio[1] / den)
    Lc = F(0)
    for x in Ls: Lc = (Lc + x) / (1 - Lc * x)
    chk(pt, WP, ratio, Lc)
    PATCH[n] = dict(ratio=ratio, LP=WP[1] / WP[0], Lc=Lc, T=2 * n * n)
# <<< evidence

print(f"CRV run 4, {time.strftime('%Y-%m-%d')}\n")
src = open(__file__).read()
block = src.split('# >>> evidence')[1].split('# <<< evidence')[0]
code = re.sub(r'"""[\s\S]*?"""', '', '\n'.join(l.split('#')[0] for l in block.splitlines()))
code = code.replace('random.Random', '').replace('rng.randint', '')
banned = re.findall(r'\b(sqrt|atan2?|pi|math|mpmath|sympy|numpy|tan|cos|sin|exp|log|float|mpf|is_square)\b', code)

print("== E1: the direction from the circle (sympy)")
import sympy as sp
x, y, u, v = sp.symbols('x y u v', real=True)
A = x + sp.I * y; B = u + sp.I * v
for law, sg in (('turn', 1), ('boost', -1)):
    # Mobius sending A to 0 and its opposite point (-1/conj A for the turn, 1/conj A for the boost) to infinity;
    # near A it is (z - A) times conj(A)/(|A|^2 + sg); so the direction at A toward B is M(B) (|A|^2 + sg)/conj(A).
    opp = -sg / sp.conjugate(A)
    MB = (B - A) / (B - opp)
    dirB = MB * (A * sp.conjugate(A) + sg) / sp.conjugate(A) * sg   # sg: for the boost (|A|^2 - 1) < 0 inside, made positive
    t_ = (B - A) * (1 + sg * A * sp.conjugate(B))
    prod = sp.expand(sp.simplify(dirB * sp.conjugate(t_)))
    im = sp.simplify(sp.im(prod)); re_ = sp.factor(sp.simplify(sp.re(prod)))
    verdict('E1', im == 0, f"{law}: Im(direction from the circle x conj(tau)) = {im}; Re = {re_}")
print("   (Re is |B - A|^2 (1 + |A|^2) for the turn, |B - A|^2 (1 - |A|^2) for the boost: positive, so tau points toward B)")

print("\n== E2: two routes, one fraction")
s2 = open('runs/crv/crv2.py').read().split('# >>> evidence')[1].split('# C5 and C2: the shrinking triangles')[0]
R2 = {}; exec(s2, R2)
same = 0; tot = 0; bad = []
for (law, c), rows in E5.items():
    for r in rows:
        pts = R2['ccw']([R2['vert'](law, a, b) for a, b in r['P']])
        W2 = R2['tri_W'](law, pts); L2 = W2[1] / W2[0]
        tot += 1
        if L2 == r['L']: same += 1
        else: bad.append((law, c, r['d']))
verdict('E2', same == tot, f"{same} of {tot} triangles (turn and boost, two centres, d = 1/4 to 1/4096): half-slope L == slope L exactly")

print("\n== E3: every rational point")
verdict('E3', FRAC_OK[0] and not banned, f"every value a Fraction: {FRAC_OK[0]}; names in the evidence block: {sorted(set(banned)) or 'none'}")
verdict('E3', E3['doubled'] and E3['round'], f"600 vertices: each a doubled slope point {E3['doubled']}, and back exactly {E3['round']}")

print("\n== E4: signs, closing, additivity")
verdict('E4', E4s['flat'], "flat W real and negative for all 200")
verdict('E4', E4s['turn'] == 200, f"turn L > 0 for {E4s['turn']} of 200")
verdict('E4', E4s['boost'] == 200, f"boost L < 0 for {E4s['boost']} of 200")
for k, p in FANS.items():
    verdict('E4', p[1] == 0 and p[0] > 0, f"fan k = {k}: Im {p[1]}, Re > 0 {p[0] > 0}")
for n, P_ in PATCH.items():
    r = P_['ratio']
    verdict('E4', r[1] == 0 and r[0] > 0, f"patch n = {n} ({P_['T']} triangles): ratio Im {r[1]}, Re > 0 {r[0] > 0}; "
            f"patch L = small L composed: {P_['LP'] == P_['Lc']} ({float(P_['LP']):.10e})")

print("\n== E5: the limit with the chord area")
for (law, c), rows in E5.items():
    tg = 1 if law == 'turn' else -1
    dev = [r['R'] - tg for r in rows]
    fac = [dev[i - 1] / dev[i] for i in range(1, len(dev))]
    print(f"-- {law}, centre ({c[0]}, {c[1]})")
    for i, r in enumerate(rows):
        print(f"   d = 1/{r['d'].denominator:<5d} L = {float(r['L']): .6e}  R - ({tg}) = {float(dev[i]): .6e}"
              + (f"  factor {float(fac[i - 1]):.5f}" if i else ''))
    verdict('E5', all(abs(f - 2) <= F(1, 10) for f in fac[-3:]),
            f"{law} {c[0]},{c[1]}: last three factors " + ', '.join(f"{float(f):.5f}" for f in fac[-3:]) + " within 2 +- 0.1")
    verdict('E5', abs(dev[-1]) < F(1, 1000), f"{law} {c[0]},{c[1]}: |R - ({tg})| at 1/4096 = {float(abs(dev[-1])):.3e}")
    d1, d2 = rows[-2]['d'], rows[-1]['d']
    b_ = (dev[-2] / d1 ** 2 - dev[-1] / d2 ** 2) / (d1 - d2) if False else None
    c1 = (dev[-1] * d1 - dev[-2] * d2) / (d2 * d1 * (d1 - d2)) * 0  # unused
    # exact fit dev = c1 d + c2 d^2 from the two smallest sizes
    c2 = (dev[-2] / d1 - dev[-1] / d2) / (d1 - d2); c1 = dev[-1] / d2 - c2 * d2
    print(f"   reported: R - ({tg}) = c1 d + c2 d^2 with c1 = {float(c1):.6f}, c2 = {float(c2):.4f}")
print("\n== reported: L digits (numerator/denominator) at d = 1/4096, half-slope route")
for (law, c), rows in E5.items():
    L = rows[-1]['L']; print(f"   {law} {c[0]},{c[1]}: {len(str(abs(L.numerator)))}/{len(str(L.denominator))}")
print(f"\n{len(FAILS)} killed: {sorted(set(FAILS)) or 'none'}; {time.time() - t0:.1f} s")
