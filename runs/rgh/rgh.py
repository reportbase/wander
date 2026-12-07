"""RGH: a Regge hinge from half-slopes (plans/rgh-plan.md). Run from the repository root: python3 runs/rgh/rgh.py"""
import math, itertools
from fractions import Fraction as F
import mpmath as mp

# --- count trigonometric calls and roots on the exact path -------------------------------------------------------------
CALLS = {'trig': 0, 'sqrt': 0}
_orig = {n: getattr(math, n) for n in ('sin', 'cos', 'tan', 'atan', 'atan2', 'acos', 'asin')}
for n, fn in _orig.items():
    def wrap(*a, _fn=fn):
        CALLS['trig'] += 1
        return _fn(*a)
    setattr(math, n, wrap)

def heron_half_slope(a, b, c):
    """tan(C/2) at the corner opposite c, exact for a Heronian triangle: Area/(s(s-c)) with Area from Heron, rational."""
    s = (a + b + c) / 2
    A2 = s * (s - a) * (s - b) * (s - c)
    A = F(int(rational_sqrt(A2.numerator)), int(rational_sqrt(A2.denominator)))
    return A / (s * (s - c))

def rational_sqrt(n):
    r = math.isqrt(n)
    assert r * r == n, 'not Heronian'
    return r

# --- an angle kept as (quarter turns n, A, B) with A > 0, B >= 0: arg = n*(pi/2) + atan(B/A) -----------------------------
def norm(n, A, B):
    while not (A > 0 and B >= 0):
        A, B, n = B, -A, n + 1          # multiply by -i, add a quarter turn
    return (n, A, B)

def mul(x, y):
    n1, A1, B1 = x; n2, A2, B2 = y
    return norm(n1 + n2, A1 * A2 - B1 * B2, A1 * B2 + B1 * A2)

def neg_conj(x):
    """-conj(z): arg -> pi - arg."""
    n, A, B = x
    if B == 0:
        return norm(2 - n, A, F(0))
    return norm(2 - n - 1, B, A)

def hinge(ts):
    W = (0, F(1), F(0))
    for t in ts:
        W = mul(W, norm(0, F(1), t))
    return W                            # arg W = (1/2) sum theta

def half_deficit(ts):
    return neg_conj(hinge(ts))          # arg = pi - (1/2) sum theta = eps/2

def to_angle(x):                        # for comparison only (uses pi)
    n, A, B = x
    return n * _orig['atan'](1.0) * 2 + _orig['atan2'](float(B), float(A))

def classical_deficit(tris):
    s = 0.0
    for a, b, c in tris:
        s += _orig['acos'](float((a * a + b * b - c * c) / (2 * a * b)))
    return 2 * mp.pi - s

out = []
def say(*a):
    line = ' '.join(str(x) for x in a); print(line); out.append(line)

# ===== R1 =====
say('R1: Heronian hinges, spokes 5, isosceles 5-5-6 (apex) and 5-5-8 (apex)')
CALLS['trig'] = 0
T6 = heron_half_slope(F(5), F(5), F(6)); T8 = heron_half_slope(F(5), F(5), F(8))
say('  apex half-slopes', T6, T8)
flat = hinge([T6, T6, T8, T8])
say('  two of each: W (n, A, B) =', flat, ' -> W =', (-1) ** (flat[0] // 2) * flat[1] if flat[0] % 2 == 0 and flat[2] == 0 else 'not real')
worst = 0.0; signs_ok = True; nmix = 0
for k in range(1, 9):
    for m in range(k + 1):
        ts = [T6] * m + [T8] * (k - m)
        e2 = half_deficit(ts)
        ex = 2 * to_angle(e2)
        tris = [(F(5), F(5), F(6))] * m + [(F(5), F(5), F(8))] * (k - m)
        cl = float(classical_deficit(tris))
        # bring the exact one into the classical's range by whole turns
        d = ex - cl; d -= round(d / (2 * math.pi)) * 2 * math.pi
        worst = max(worst, abs(d)); nmix += 1
        flatmix = (2 * m + 2 * (k - m) == 4 and m == 2)
trigR1 = CALLS['trig']
say('  mixes', nmix, 'worst |2 atan - classical| =', '%.2e' % worst, ' trig calls on the exact path:', trigR1)
# sign: fewer than flat positive, more negative (using exact pair)
def sign_eps(ts):
    n, A, B = half_deficit(ts)
    q = n % 4          # eps/2 in (-pi, pi]: quarter index mod 4
    if q == 0 and B == 0: return 0
    return +1 if q in (0, 1) else -1
say('  signs: 1x8:', sign_eps([T8]), ' 6+8:', sign_eps([T6, T8]), ' 2+2 flat:', sign_eps([T6, T6, T8, T8]),
    ' 3+3:', sign_eps([T6] * 3 + [T8] * 3))
def tef(ts):
    n, A, B = half_deficit(ts)
    if n % 2 == 0: return B / A
    return 'infinite (eps = pi, A = 0)' if B == 0 else -A / B
say('  t_eps (exact) for 6+6+8:', tef([T6, T6, T8]), ' for 6+6+6+8:', tef([T6] * 3 + [T8]), ' for 3+3:', tef([T6] * 3 + [T8] * 3))

# ===== R2 =====
say('R2: scale (an identity)')
ok = True
for k in (F(7, 3), F(10 ** 6)):
    for tri in [(5, 5, 6), (5, 5, 8), (13, 14, 15), (3, 4, 5)]:
        a, b, c = (F(x) for x in tri)
        ok &= heron_half_slope(a, b, c) == heron_half_slope(k * a, k * b, k * c)
say('  every half-slope the same Fraction under k = 7/3, 10^6:', ok)

# ===== R3 =====
say('R3: the 13-14-15 corners at one vertex')
tA = heron_half_slope(F(14), F(15), F(13)); tB = heron_half_slope(F(13), F(15), F(14)); tC = heron_half_slope(F(13), F(14), F(15))
say('  half-slopes', tA, tB, tC)
W = hinge([tA, tB, tC]); E = half_deficit([tA, tB, tC])
say('  W =', W, ' (n=1, B=0: W = i*A, so A of W in the plain chart is 0)  eps/2 =', E, '-> eps/2 =',
    '%.15f' % to_angle(E), ' pi/2 =', '%.15f' % (math.pi / 2))

# ===== R4 =====
say('R4: Gauss-Bonnet with no pi')
def closed(vertices):
    P = (0, F(1), F(0))
    for ts in vertices:
        P = mul(P, half_deficit(ts))
    return P
disph = closed([[tA, tB, tC]] * 4)
say('  disphenoid 13-14-15: product of -conj(W) =', disph, ' -> quarter turns', disph[0], ', positive real:', disph[2] == 0 and disph[0] % 4 == 0)
tBase = heron_half_slope(F(5), F(6), F(5))   # base corner of 5-5-6: opposite a slant 5
apexv = [T6] * 4; equv = [tBase] * 4
oct_ = closed([apexv, apexv] + [equv] * 4)
say('  square double pyramid, faces 5-5-6: base half-slope', tBase, ' product =', oct_, ' quarter turns', oct_[0])
say('  trig calls through R4:', CALLS['trig'] - trigR1, '(the to_angle comparisons use the saved originals)')

# ===== R5 =====
say('R5: Flamm\'s paraboloid, r_s = 1')
mp.mp.dps = 50
def flamm(N, u0=mp.mpf(1), u1=mp.mpf(6)):
    trig = 0; roots = 0
    rings = []; u = u0; j = 0
    while u <= u1:
        r = 1 + u * u
        rings.append((u, r, j)); j += 1
        u = u + mp.sqrt(3) / 2 * mp.pi * mp.sqrt(r) / N
    P = []
    for (u, r, j) in rings:
        ring = []
        for k in range(N):
            ph = 2 * mp.pi * (k + 0.5 * (j % 2)) / N
            ring.append(mp.matrix([r * mp.cos(ph), r * mp.sin(ph), 2 * u])); trig += 2
        P.append(ring)
    tris = []
    for j in range(len(P) - 1):
        for k in range(N):
            a, b = (j, k), (j, (k + 1) % N)
            if j % 2 == 0:
                c, d = (j + 1, k), (j + 1, (k - 1) % N)
                tris += [(a, b, c), (a, c, d)]
            else:
                c, d = (j + 1, (k + 1) % N), (j + 1, k)
                tris += [(a, c, d), (a, b, c)]
    pt = lambda v: P[v[0]][v[1]]
    def d2(x, y):
        w = pt(x) - pt(y); return w[0] ** 2 + w[1] ** 2 + w[2] ** 2
    adj = {}
    for t in tris:
        for v in t: adj.setdefault(v, []).append(t)
    res = []
    for j in range(1, len(P) - 1):
        for k in (0,):   # every vertex of a ring is alike by symmetry (up to the stagger); one a ring
            v = (j, k)
            W = (0, mp.mpf(1), mp.mpf(0)); area = mp.mpf(0); cl = mp.mpf(0)
            for t in adj[v]:
                o = [x for x in t if x != v]
                a2, b2, c2 = d2(v, o[0]), d2(v, o[1]), d2(o[0], o[1])
                a, b, c = mp.sqrt(a2), mp.sqrt(b2), mp.sqrt(c2); roots += 3
                s = (a + b + c) / 2
                tt = mp.sqrt((s - a) * (s - b) / (s * (s - c))); roots += 1
                W = mul(W, norm(0, mp.mpf(1), tt))
                area += mp.sqrt(s * (s - a) * (s - b) * (s - c)) / 3
                cl += mp.acos((a2 + b2 - c2) / (2 * a * b))
            e2 = neg_conj(W)
            n, A, B = e2
            eps = 2 * (n * mp.pi / 2 + mp.atan2(B, A))       # comparison only
            eps_cl = 2 * mp.pi - cl
            eps = eps - mp.nint((eps - eps_cl) / (2 * mp.pi)) * 2 * mp.pi
            r = rings[j][1]
            res.append((r, eps, eps_cl, area, eps / area, -1 / (2 * r ** 3)))
    return res, trig, roots

for N in (64, 128, 256):
    res, trig, roots = flamm(N)
    negall = all(x[1] < 0 for x in res)
    agree = max(abs(x[1] - x[2]) for x in res)
    rel = [abs(x[4] / x[5] - 1) for x in res]
    half = res[len(res) // 2:]
    sl = lambda i: (mp.log(abs(half[-1][i])) - mp.log(abs(half[0][i]))) / (mp.log(half[-1][0]) - mp.log(half[0][0]))
    say(f'  N={N}: rings {len(res)} interior, deficits all negative {negall}, |half-slope - acos| max {mp.nstr(agree, 3)},'
        f' density/K - 1: max {mp.nstr(max(rel), 4)} median {mp.nstr(sorted(rel)[len(rel)//2], 4)},'
        f' slopes outer half: deficit {mp.nstr(sl(1), 4)}, density {mp.nstr(sl(4), 4)}; cos/sin (mesh) {trig}, roots {roots}')

open('runs/rgh/rgh-out.txt', 'w').write('\n'.join(out) + '\n')
