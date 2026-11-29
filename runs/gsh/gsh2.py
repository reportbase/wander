"""GSH run 2 (run 1 with P3 oriented away from the mass and P4 adaptive): gravity's sum in shares of directions, without pi (plans/gsh-plan.md).

Every triangle of directions seen from the mass at the origin gives a pair w = D + iN with
N/D = tan(Omega/2) (Van Oosterom and Strackee 1983). Corners have whole coordinates and whole
distances, so N and D are whole numbers. Triangles are joined by multiplying their w's
(tangent addition kept as a pair). No pi, no angle, no trig in P1-P3, P5, P6; P4 uses sin and
cos only to compare a quadrature against the formula.
"""
import math, random, itertools
import numpy as np
import sympy as sp

random.seed(1301)

# whole-coordinate points with whole distance, |x|,|y|,|z| <= 30
PTS = []
for x, y, z in itertools.product(range(-30, 31), repeat=3):
    if (x, y, z) == (0, 0, 0):
        continue
    r2 = x * x + y * y + z * z
    r = math.isqrt(r2)
    if r * r == r2:
        PTS.append(((x, y, z), r))
PLANE = [p for p in PTS if p[0][2] == 0]

def dot(a, b): return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def sub(a, b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2])

def w_of(A, B, C):
    (a, ra), (b, rb), (c, rc) = A, B, C
    N = dot(a, cross(b, c))
    D = ra*rb*rc + dot(a, b)*rc + dot(a, c)*rb + dot(b, c)*ra
    return (D, N)

def mul(p, q): return (p[0]*q[0] - p[1]*q[1], p[0]*q[1] + p[1]*q[0])

def half(z):
    """'up' arg in (0,pi], 'zero' arg 0, 'low' arg in (-pi,0)."""
    re, im = z
    if im > 0 or (im == 0 and re < 0): return 'up'
    if im == 0 and re > 0: return 'zero'
    if im < 0: return 'low'
    raise ValueError('w = 0')

def join(ws):
    """Product of the pairs and the number of full turns passed (half-angle = arg + 2pi*wraps)."""
    P, k = (1, 0), 0
    for f in ws:
        hp, hf = half(P), half(f)
        Q = mul(P, f)
        g = math.gcd(abs(Q[0]), abs(Q[1]))
        Q = (Q[0] // g, Q[1] // g)
        hq = half(Q)
        if hp == 'up' and hf == 'up' and hq != 'up': k += 1
        if hp == 'low' and hf == 'low' and hq == 'up': k -= 1
        P = Q
    return P, k

def contains_origin(T):
    """Is the origin strictly inside the tetrahedron? (exact, by signs of volumes)"""
    v = [t[0] for t in T]
    O = (0, 0, 0)
    def vol(a, b, c, d): return dot(sub(b, a), cross(sub(c, a), sub(d, a)))
    s = vol(*v)
    if s == 0: return None
    signs = [vol(O, v[1], v[2], v[3]), vol(v[0], O, v[2], v[3]), vol(v[0], v[1], O, v[3]), vol(v[0], v[1], v[2], O)]
    if any(x == 0 for x in signs): return None
    return all((x > 0) == (s > 0) for x in signs)

def outward_faces(T):
    v = [t[0] for t in T]
    cen = tuple(sum(p[i] for p in v) for i in range(3))  # 4 x centroid
    faces = []
    for i, j, k in [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]:
        a, b, c = v[i], v[j], v[k]
        n = cross(sub(b, a), sub(c, a))
        if dot(n, sub(tuple(4 * x for x in a), cen)) < 0:
            j, k = k, j
        faces.append((T[i], T[j], T[k]))
    return faces

out = []
def say(*s):
    line = ' '.join(str(x) for x in s); print(line); out.append(line)

say(f'points with whole coordinates and whole distance: {len(PTS)}, in the plane z = 0: {len(PLANE)}')

# ---- P1, P2: tetrahedra
inside, outside, tries = [], [], 0
while (len(inside) < 200 or len(outside) < 200) and tries < 10**6:
    tries += 1
    T = random.sample(PTS, 4)
    c = contains_origin(T)
    if c is None: continue
    if c and len(inside) < 200: inside.append(T)
    if (not c) and len(outside) < 200: outside.append(T)
fail1 = fail2 = 0
for T in inside:
    P, k = join([w_of(*f) for f in outward_faces(T)])
    if not (P[1] == 0 and P[0] > 0 and k == 1): fail1 += 1
for T in outside:
    P, k = join([w_of(*f) for f in outward_faces(T)])
    if not (P[1] == 0 and P[0] > 0 and k == 0): fail2 += 1
# irregular octahedron on the axes
ax = {'+x': ((3, 0, 0), 3), '-x': ((-5, 0, 0), 5), '+y': ((0, 7, 0), 7), '-y': ((0, -9, 0), 9),
      '+z': ((0, 0, 11), 11), '-z': ((0, 0, -13), 13)}
octa = []
for sx, sy, sz in itertools.product('+-', repeat=3):
    a, b, c = ax[sx + 'x'], ax[sy + 'y'], ax[sz + 'z']
    # orient outward: normal along (sx, sy, sz)
    n = cross(sub(b[0], a[0]), sub(c[0], a[0]))
    sgn = (1 if sx == '+' else -1, 1 if sy == '+' else -1, 1 if sz == '+' else -1)
    if dot(n, sgn) < 0: b, c = c, b
    octa.append(((a, b, c), sz))
Po, ko = join([w_of(*f) for f, _ in octa])
oct_ok = Po[1] == 0 and Po[0] > 0 and ko == 1
say(f'P1 inside: {len(inside)} tetrahedra, failures {fail1}; irregular octahedron: product sign {Po[0] > 0}, '
    f'imag {Po[1]}, wraps {ko}  -> {"not killed" if fail1 == 0 and oct_ok else "KILLED"}')
say(f'P2 outside: {len(outside)} tetrahedra, failures {fail2}  -> {"not killed" if fail2 == 0 else "KILLED"}')

# ---- P3: caps whose rim lies in the plane z = 0 through the mass
def angle_order(pts):
    # order planar points round the origin without angles: by half-plane then cross product
    import functools
    def hp(p): x, y = p[0][0], p[0][1]; return 0 if (y > 0 or (y == 0 and x > 0)) else 1
    def cmp(p, q):
        if hp(p) != hp(q): return hp(p) - hp(q)
        cz = p[0][0]*q[0][1] - p[0][1]*q[0][0]
        return -1 if cz > 0 else (1 if cz < 0 else 0)
    return sorted(pts, key=functools.cmp_to_key(cmp))

def encircles(poly):
    # origin strictly inside the convex-or-star polygon ordered round it: every consecutive cross > 0
    n = len(poly)
    return all(poly[i][0][0]*poly[(i+1) % n][0][1] - poly[i][0][1]*poly[(i+1) % n][0][0] > 0 for i in range(n))

caps, fail3, t3 = 0, 0, 0
while caps < 20 and t3 < 10**5:
    t3 += 1
    poly = angle_order(random.sample(PLANE, random.randint(3, 8)))
    if not encircles(poly): continue
    up = caps % 2 == 0
    apex = random.choice([p for p in PTS if (p[0][2] > 0 if up else p[0][2] < 0)])
    n = len(poly)
    ws = []
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        ws.append(w_of(apex, a, b) if up else w_of(apex, b, a))  # run 2: away from the mass
    P, k = join(ws)
    if not (P[1] == 0 and P[0] < 0 and k == 0): fail3 += 1
    caps += 1
Pu, ku = join([w_of(*f) for f, sz in octa if sz == '+'])
up_ok = Pu[1] == 0 and Pu[0] < 0 and ku == 0
say(f'P3 caps on a plane through the mass: {caps}, failures {fail3}; octahedron upper half: real {Pu[0]} '
    f'(negative {Pu[0] < 0}), imag {Pu[1]}, wraps {ku}  -> {"not killed" if fail3 == 0 and up_ok else "KILLED"}')

# ---- P4: flux of r/|r|^3 through a flat triangle by quadrature, against the formula
xg, wg = np.polynomial.legendre.leggauss(40)
xg = (xg + 1) / 2; wg = wg / 2
def flux_tri(a, b, c):
    a, b, c = map(np.array, (a, b, c))
    n = np.cross(b - a, c - a)  # |n| = 2 area
    U, V = np.meshgrid(xg, xg, indexing='ij'); W = np.outer(wg, wg)
    # Duffy map from the square: p = a + u*(b - a) + u*v*(c - b), dA = u * |n| du dv
    P = a[None, None, :] + U[..., None] * (b - a) + (U * V)[..., None] * (c - b)
    r3 = np.linalg.norm(P, axis=-1) ** 3
    return float(np.sum(W * U * (P @ n) / r3))
def kids(a, b, c):
    ab, bc, ca = [tuple((np.array(p) + np.array(q)) / 2) for p, q in ((a, b), (b, c), (c, a))]
    return ((a, ab, ca), (ab, b, bc), (ca, bc, c), (ab, bc, ca))
MAXD = [0]
def flux_sub(a, b, c, depth, whole=None):
    # run 2: adaptive, refine until a triangle and its four children agree to 1e-13 (at most depth 9)
    if whole is None: whole = flux_tri(a, b, c)
    ks = kids(a, b, c); parts = [flux_tri(*t) for t in ks]
    if abs(sum(parts) - whole) < 1e-13 or depth >= 9:
        MAXD[0] = max(MAXD[0], depth); return sum(parts)
    return sum(flux_sub(*t, depth + 1, p) for t, p in zip(ks, parts))
def plane_ratio(a, b, c):
    a, b, c = map(np.array, (a, b, c)); n = np.cross(b - a, c - a)
    size = max(np.linalg.norm(b - a), np.linalg.norm(c - b), np.linalg.norm(a - c))
    return abs(a @ n) / np.linalg.norm(n) / size
worst, n4, wr = 0.0, 0, None
while n4 < 50:
    A, B, C = random.sample(PTS, 3)
    D, N = w_of(A, B, C)
    if D == 0 and N == 0: continue
    f = flux_sub(A[0], B[0], C[0], 0)
    dev = abs(math.sin(f / 2) * D - math.cos(f / 2) * N) / math.hypot(D, N)
    # sign as well: (cos, sin) of f/2 must point the same way as (D, N)
    same = (math.cos(f / 2) * D + math.sin(f / 2) * N) > 0
    d_ = dev if same else 1.0
    if d_ > worst: worst, wr = d_, plane_ratio(A[0], B[0], C[0])
    n4 += 1
say(f'P4 quadrature flux of r/|r|^3 (G = m = 1, no pi) against the half-slope N/D: worst {worst:.2e} over 50 triangles (deepest level {MAXD[0]}; worst triangle\'s plane {wr:.3g} sizes from the mass)  '
    f'-> {"not killed" if worst < 1e-10 else "KILLED"}')

# ---- P5: a quad split by either diagonal
fail5 = 0
for _ in range(200):
    while True:
        q = random.sample(PTS, 4)
        w1 = [w_of(q[0], q[1], q[2]), w_of(q[0], q[2], q[3])]
        w2 = [w_of(q[0], q[1], q[3]), w_of(q[1], q[2], q[3])]
        if all(w != (0, 0) for w in w1 + w2): break
    P1_, _ = join(w1); P2_, _ = join(w2)
    if not (P1_[1] * P2_[0] == P2_[1] * P1_[0] and P1_[0] * P2_[0] + P1_[1] * P2_[1] > 0): fail5 += 1
say(f'P5 a spatial quad split by either diagonal, 200 quads: products the same direction, failures {fail5}  '
    f'-> {"not killed" if fail5 == 0 else "KILLED"}')

# ---- P6: the root the share needs is each corner's distance
a = sp.Matrix([1, 1, 1]); b = sp.Matrix([2, 3, 6]); c = sp.Matrix([-6, 2, 3])
ra, rb, rc = sp.sqrt(3), 7, 7
t = sp.nsimplify(a.dot(b.cross(c)) / (ra * rb * rc + a.dot(b) * rc + a.dot(c) * rb + b.dot(c) * ra))
t = sp.radsimp(t)
irr = not t.is_rational
say(f'P6 one corner at distance sqrt 3: half-slope {t}, rational: {t.is_rational}  -> {"not killed" if irr else "KILLED"}')
allrat = True  # with whole distances N and D are whole numbers by construction (checked in P1-P5: Python ints)
say('    with three whole distances every N and D above is a whole number (Python ints throughout)')

open('runs/gsh/gsh-run2.txt', 'w').write('\n'.join(out) + '\n')
