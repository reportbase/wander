#!/usr/bin/env python3
"""IVG, an invented gravity played on the stage (plans/ivg-plan.md, committed first at 640394d9).

Two things are let go together on a road. b is the gap, a is how much it opens for a step of road. Empty road of length d
takes b to b + d*a. A lump of strength G takes a to a - G*b. That is all of this world's physics. Angles are the writer's
bookkeeping where they appear; the walks of G1, G2 and the pair in G3 are by the two rules alone.

Run:  python3 -I runs/ivg/ivg.py > runs/ivg/ivg.txt      (about a minute; the four lines side by side)
"""
import math, random
from fractions import Fraction as F
from multiprocessing import Pool
import numpy as np
from scipy.special import j1, y1, j0, y0, jn_zeros
from scipy.optimize import brentq, minimize
from scipy.integrate import solve_ivp, quad
import mpmath as mp

PI = math.pi

# ---------------------------------------------------------------------------------------------- G1
def road(g, p, lnU, h):
    """walk a road filled by c = g/u^p from u = 1, by half a road, a lump, half a road; the first a = 0 and b = 0, if met"""
    b, a, u, across, home = 0.0, 1.0, 1.0, None, None
    q = math.exp(h); n = int(lnU / h) + 1
    for k in range(n):
        v = u * q; d = v - u; m = (u + v) / 2
        b1 = b + a * d / 2; a1 = a - g / m**p * d * b1; b1 += a1 * d / 2
        if across is None and a1 <= 0: across = u * (v / u)**(a / (a - a1))
        if b1 <= 0 and k: return across, u + (v - u) * b / (b - b1), (b1, a1, v)
        b, a, u = b1, a1, v
        if b > 1e100: b, a = b / 1e100, a / 1e100
    return across, home, (b, a, u)

def never(g, p, b, a, U):
    """a bound, not a walk: from here on a stays over 0"""
    if p == 2: return g <= .25 and U * a / b > .5 - math.sqrt(.25 - g)
    return a > g * (b * U**(1 - p) / (p - 1) + a * U**(2 - p) * (1 / (p - 2) - 1 / (p - 1)))

def g1():
    o, bad = ['G1. HOW MUCH HAS TO BE THERE FOR A THING TO COME HOME'], []
    def place(name, got, want):
        off = abs(got / want - 1); o.append(f'   {name:34s} walked {got:<16.8g} worked out {want:<16.8g} off by {off:.1e}')
        if off > 1e-3: bad.append(name)
    for g in (1.0, .04):                                               # even, by its own scale: u - 1 is the road gone
        n = 20000; d = PI / math.sqrt(g) * 1.02 / n; b, a = 0.0, 1.0; ac = None
        for k in range(n):
            b1 = b + a * d / 2; a1 = a - g * d * b1; b1 += a1 * d / 2
            if ac is None and a1 <= 0: ac = (k + a / (a - a1)) * d
            if b1 <= 0 and k: hm = (k + b / (b - b1)) * d; break
            b, a = b1, a1
        place(f'p = 0, g = {g}: across', ac, PI / 2 / math.sqrt(g)); place(f'p = 0, g = {g}: home', hm, PI / math.sqrt(g))
    for g in (1.0, .1, .01):
        z0 = 2 * math.sqrt(g)
        def first(fn):
            z = z0 + 1e-6; s = fn(z)
            while fn(z + .01) * s > 0: z += .01
            return (brentq(fn, z, z + .01, xtol=1e-13) / 2)**2 / g
        A = first(lambda z: j1(z0) * y0(z) - y1(z0) * j0(z)); H = first(lambda z: (j1(z0) * y1(z) - y1(z0) * j1(z)))
        ac, hm, _ = road(g, 1, 40, 1e-3); place(f'p = 1, g = {g}: across', ac, A); place(f'p = 1, g = {g}: home', hm, H)
    for g in (.5, .3, .255):
        w = math.sqrt(g - .25); ac, hm, _ = road(g, 2, 60, 1e-3)
        place(f'p = 2, g = {g}: across', ac, math.exp((PI - math.atan(2 * w)) / w)); place(f'p = 2, g = {g}: home', hm, math.exp(PI / w))
    o.append('   the line, 2% to either side of it (home, or never by a bound; and where the thing is when the walk stops)')
    for p in (2, 2.5, 3, 4, 5):
        nu = 1 / (p - 2) if p > 2 else None
        line = .25 if p == 2 else float((p - 2) * mp.besseljzero(nu, 1) / 2)**2
        _, over, _ = road(line * 1.02, p, 80, 1e-3); _, under, (b, a, U) = road(line * .98, p, 40, 1e-3)
        nv = under is None and never(line * .98, p, b, a, U)
        last = all(math.atan(b / a / sc) > PI / 2 * (K - 1) / K for K in (2, 8, 32) for sc in (1e-3, 1, 1e3))
        o.append(f'   p = {p:<4} line {line:<9.5f} over: home at u = {over:<12.6g} under: {"never" if nv else "NOT SHOWN"}, in the last of the K places at K = 2, 8, 32 and three scales: {last}')
        if over is None or not nv or not last: bad.append(f'line p = {p}')
    r = random.Random(1); n = 0
    for _ in range(2000):
        D, G = F(r.randint(1, 60), r.randint(1, 30)), F(r.randint(1, 60), r.randint(1, 30))
        b, a = D, 1 - G * D
        if G * D > 1: ok = 1 / D + 1 / (b / -a) == G
        else: ok = a >= 0
        n += not ok
    o.append(f'   one lump, 2,000 in fractions: 1/D + 1/D\' = G and home only if GD is over 1; wrong in {n}')
    if n: bad.append('one lump')
    o.append('   G1 ' + ('KILLED: ' + ', '.join(bad) if bad else 'HELD'))
    return o

# ---------------------------------------------------------------------------------------------- G2
def world(r, n=40, push=True):
    """n lumps with road before each"""
    return [(F(r.randint(1, 24), r.randint(4, 9)), F(r.randint(-4 if push else 1, 16), r.randint(5, 9))) for _ in range(n)]

def g2():
    o, bad = ['G2. WHAT NO SUCH GRAVITY CAN CHANGE'], []
    r = random.Random(2); det = lambda p, q: p[0] * q[1] - p[1] * q[0]
    wrongC = wrongT = homes = checked = 0
    for w in range(200):
        W = world(r); T = []
        while len(T) < 4:
            t = (F(r.randint(-9, 9), r.randint(1, 5)), F(r.randint(-9, 9), r.randint(1, 5)))
            if t != (0, 0) and all(det(t, x) for x in T): T.append(t)
        cr = lambda: det(T[0], T[1]) * det(T[2], T[3]) / (det(T[0], T[2]) * det(T[1], T[3]))
        c0 = cr(); at = F(0); came = [[] for _ in T]
        for d, G in W:
            for i, (b, a) in enumerate(T):
                nb = b + d * a
                if a and 0 < -b / a <= d: came[i].append(at - b / a)
                T[i] = (nb, a)
            at += d; checked += 1; wrongC += cr() != c0
            T = [(b, a - G * b) for b, a in T]; checked += 1; wrongC += cr() != c0
        for i in range(4):
            homes += len(came[i])
            for x, y in zip(came[i], came[i][1:]):
                wrongT += sum(sum(x < z < y for z in came[j]) != 1 for j in range(4) if j != i)
    o.append(f'   four things, 200 worlds of 40 lumps: the cross-ratio changed in {wrongC} of {checked:,}; {homes:,} comings home, out of turn {wrongT}')
    if wrongC: bad.append('cross-ratio')
    if wrongT: bad.append('turn')
    edges = [math.tan(PI * (j / 8 - .5)) for j in range(1, 8)]
    worst = 0; N = 160000
    for w in range(3):                                                 # whole numbers all the way, 40 lumps
        W = world(r); th = (np.arange(N) + .5) / N * PI - PI / 2
        b = np.array([int(x) for x in np.round(np.sin(th) * 2**52)], dtype=object); a = np.array([int(x) for x in np.round(np.cos(th) * 2**52)], dtype=object)
        zb, za = (F(0), F(1)), (F(1), F(0))                            # the pair (i, 1): the spread's home and thumb, by the same two rules
        for d, G in W:
            b, a = b * d.denominator + a * d.numerator, a * d.denominator
            zb = (zb[0] + d * za[0], zb[1] + d * za[1])
            a, b = a * G.denominator - b * G.numerator, b * G.denominator
            za = (za[0] - G * zb[0], za[1] - G * zb[1])
        m = za[0]**2 + za[1]**2; home = (zb[0] * za[0] + zb[1] * za[1]) / m; thumb = abs(zb[1] * za[0] - zb[0] * za[1]) / m
        q = home.denominator * thumb.denominator; nh, nt = home.numerator * thumb.denominator, thumb.numerator * home.denominator
        x = np.array([((u * q - v * nh) / (v * nt)) if v else 1e300 for u, v in zip(b, a)], dtype=float)
        n = np.bincount(np.searchsorted(edges, x), minlength=8); worst = max(worst, abs(n / (N / 8) - 1).max())
        s = np.array([(u / v) if v else 1e300 for u, v in zip(b, a)], dtype=float); st = np.bincount(np.searchsorted(edges, s), minlength=8) / N
        o.append(f'   an even spread after 40 lumps: by its own home and thumb the eighths are off by at most {abs(n/(N/8)-1).max():.1e}; by the stage\'s they hold {np.round(st, 3).tolist()}')
    if worst > 1e-4: bad.append('spread')
    same = diff = n = 0
    for w in range(200):
        b, a, G = F(r.randint(1, 9), r.randint(1, 5)), F(r.randint(-9, 9), r.randint(1, 5)), F(r.randint(1, 9), r.randint(1, 9))
        cube = lambda b, a: (b, a - G * b**3)
        p, q = cube(b, a), cube(2 * b, 2 * a); same += p[1] / p[0] - q[1] / q[0] != 3 * G * b * b
        T = [(F(k + 1, r.randint(1, 5)), F(r.randint(-9, 9), 7)) for k in range(4)]
        if all(det(T[i], T[j]) for i in range(4) for j in range(i)):
            f = lambda T: det(T[0], T[1]) * det(T[2], T[3]) / (det(T[0], T[2]) * det(T[1], T[3])) if det(T[0], T[2]) * det(T[1], T[3]) else None
            n += 1; diff += f(T) != f([cube(*t) for t in T])
    o.append(f'   a pull that goes as the cube of the gap: two pairs with one b/a part by 3Gb², wrong in {same} of 200; four things\' cross-ratio changed in {diff} of {n}')
    if same or diff < n: bad.append('cube')
    o.append('   G2 ' + ('KILLED: ' + ', '.join(bad) if bad else 'HELD'))
    return o

# ---------------------------------------------------------------------------------------------- G3, a pair
def waves(co, t):
    """f = t + sum of waves, and its first three rates; co is 5 pairs (sine, cosine)"""
    f, f1, f2, f3 = t.copy() if hasattr(t, 'copy') else t, 1.0, 0.0, 0.0
    for n in range(1, 6):
        A, B = co[2 * n - 2], co[2 * n - 1]; m = 2 * n; S, C = np.sin(m * t), np.cos(m * t)
        f = f + A * S + B * C; f1 = f1 + m * (A * C - B * S); f2 = f2 - m * m * (A * S + B * C); f3 = f3 - m**3 * (A * C - B * S)
    return f, f1, f2, f3

def pull(co, t):
    _, f1, f2, f3 = waves(co, t); return f1**2 + (f3 / f1 - 1.5 * (f2 / f1)**2) / 2

def walkpair(c, homes, N):
    """c on N even marks of a round of pi (middles), one row a pull; things let go at the homes (marks). Road to a = 0 and to b = 0"""
    P = c.shape[0]; d = PI / N; row = np.arange(P)[:, None]
    b = np.zeros((P, len(homes))); a = np.ones_like(b); ac = np.full_like(b, np.nan); hm = np.full_like(b, np.nan)
    for k in range(int(N * 1.3)):
        G = c[row, (homes[None, :] + k) % N] * d
        b1 = b + a * d / 2; a1 = a - G * b1; b1 = b1 + a1 * d / 2
        m = np.isnan(ac) & (a1 <= 0); ac[m] = (k + a[m] / (a[m] - a1[m])) * d
        if k:
            m = np.isnan(hm) & (b1 <= 0); hm[m] = (k + b[m] / (b[m] - b1[m])) * d
        b, a = b1, a1
        if not np.isnan(hm).any(): break
    return ac, hm

def shows(co, H=np.arange(96) * PI / 96):
    """by the hand working: how far what lies across is off half way, over how uneven the pull is, both root mean square"""
    g = np.arange(192) * PI / 192; _, f1, _, _ = waves(co, g)
    if f1.min() < .05: return 9.0, 0.0
    un = math.sqrt(np.mean((pull(co, g) - 1)**2)); f0 = waves(co, H)[0]; t = H + PI / 2
    lo, hi = H + 1e-9, H + PI - 1e-9                                   # the rate of the gap, as f says it: falls through 0 once
    def F_(t): f, f1, f2, _ = waves(co, t); return np.cos(f - f0) * f1 - np.sin(f - f0) * f2 / (2 * f1)
    for _ in range(44):
        m = F_(t) > 0; lo = np.where(m, t, lo); hi = np.where(m, hi, t); t = (lo + hi) / 2
    return math.sqrt(np.mean((t - H - PI / 2)**2)) / max(un, 1e-12), un

def g3pair():
    o, bad = ['G3. CAN A GRAVITY HIDE IN THE STAGE?  a pair'], []
    N = 20000; mid = (np.arange(N) + .5) * PI / N; homes = np.arange(0, N, 50)
    co = np.zeros(10); co[2] = .05
    c = pull(co, mid); ac, hm = walkpair(c[None], homes, N); h = homes * PI / N
    off = np.abs(hm / PI - 1).max(); o.append(f'   the pull made to hide goes from {c.min():.4f} to {c.max():.4f}, {c.max()/c.min():.1f} times; from {len(h)} homes, home after pi of road, off by at most {off:.1e}')
    fa = np.abs(waves(co, h + ac[0])[0] - waves(co, h)[0] - PI / 2).max()
    o.append(f'   what lies across is off half way by up to {fa:.4f} by f (worked out 0.4089), {np.abs(ac[0]-PI/2).max():.4f} as road, {fa/PI*16:.2f} of the sixteen places at K = 8')
    if off > 1e-3: bad.append('home after pi')
    if abs(fa / .408948 - 1) > 1e-3: bad.append('off half way')
    for n, w in ((2, 1 / 3), (3, 1 / 6), (4, 2 / 15), (5, .1)):
        co = np.zeros(10); co[2 * n - 2] = .01 / (4 * n * (n * n - 1)); c = pull(co, mid); ac, hm = walkpair(c[None], homes, N)
        got = np.abs(ac - PI / 2).max() / .01; o.append(f'   a small wave, {n} to a round: what lies across is off by {got:.5f} of its height (worked out {w:.5f})')
        if abs(got / w - 1) > .02: bad.append(f'wave {n}')
    return o, bad

def g3many():
    o, bad = [], []
    r = np.random.default_rng(3); M = 1000; g = (np.arange(M) + .5) * PI / M; C, cos_ = [], []
    while len(C) < 2000:                                               # made-up pulls that come home after pi from everywhere
        k = r.normal(size=10) * (r.random(10) < .6); base = np.zeros(10)
        for n in range(1, 6): base[2*n-2:2*n] = k[2*n-2:2*n] * (.1 if n == 1 else 1 / (4 * n * (n * n - 1)))
        if not base[2:].any(): continue
        want = 10**r.uniform(-2, 0); lo, hi = 0.0, 1.0
        un = lambda s: (math.sqrt(np.mean((pull(base * s, g) - 1)**2)) if waves(base * s, g)[1].min() > .05 else 99)
        while un(hi) < want: hi *= 2
        for _ in range(30): m = (lo + hi) / 2; lo, hi = (m, hi) if un(m) < want else (lo, m)
        if abs(un(lo) / want - 1) < .01: C.append(pull(base * lo, g)); cos_.append(base * lo)
    C = np.array(C); ac, hm = walkpair(C, np.arange(0, M, 20), M); un = np.sqrt(np.mean((C - 1)**2, axis=1))
    ratio = np.sqrt(np.mean((ac - PI / 2)**2, axis=1)) / un
    o.append(f'   2,000 made-up pulls uneven by {un.min():.3f} to {un.max():.3f}: home after pi off by at most {np.abs(hm/PI-1).max():.1e}; off half way over unevenness: least {ratio.min():.4f}, middle {np.median(ratio):.4f}, most {ratio.max():.4f}')
    small = un < .1; o.append(f'   of the {small.sum()} uneven by under 0.1 the least is {ratio[small].min():.4f}')
    return o, float(ratio.min()), [cos_[i] for i in np.argsort(ratio)[:10]]

def push(co):
    """one made-up pull pushed by a search to show less"""
    sc = np.array([.1, .1] + [1 / (4 * n * (n * n - 1)) for n in range(2, 6) for _ in (0, 1)])
    def cost(x): q, u = shows(x * sc); return q + (0 if .01 <= u <= 1 else 5 + abs(math.log(max(u, 1e-9))))
    s = minimize(cost, co / sc, method='Nelder-Mead', options=dict(maxfev=1500, xatol=1e-6, fatol=1e-8)); return float(s.fun), s.x * sc

def g3sum(first, many, best):
    o, bad = first; o = o + many[0]; N = 20000; mid = (np.arange(N) + .5) * PI / N
    best.sort(key=lambda z: z[0]); u = shows(best[0][1])[1]; c = pull(best[0][1], mid); ac, hm = walkpair(c[None], np.arange(0, N, 50), N)
    rw = math.sqrt(np.mean((ac - PI / 2)**2)) / math.sqrt(np.mean((c - 1)**2))
    o.append(f'   ten of them pushed to show less: {", ".join(f"{z[0]:.4f}" for z in best)}; the least walked again by the two rules {rw:.4f}, uneven by {u:.3f}, home off by {np.abs(hm/PI-1).max():.1e}')
    if min(many[1], rw, best[0][0]) < .05: bad.append('an uneven pull that keeps both')
    o.append('   G3, a pair: ' + ('KILLED: ' + ', '.join(bad) if bad else 'HELD'))
    return o

# ---------------------------------------------------------------------------------------------- G3, a, b and c
def g3three():
    o, bad = ['G3. CAN A GRAVITY HIDE IN THE STAGE?  a, b and c'], []
    even = (lambda e: (lambda t: e * math.sin(t)**2, lambda t: 2 * e * math.sin(t) * math.cos(t)))
    odd = (lambda e: (lambda t: e * math.cos(t) * math.sin(t)**2, lambda t: e * (2 * math.sin(t) * math.cos(t)**2 - math.sin(t)**3)))
    def lap(h, h1, i):
        """straight on from the nearest approach to the next, by the surface's own equation; the turn about the place, at half a lap and a whole"""
        L = math.sin(i)
        def rhs(s, y):
            t, v, ph = y; A = 1 + h(t); st = math.sin(t); w = L / st**2
            return (v, (st * math.cos(t) * w * w - A * h1(t) * v * v) / A**2, w)
        def turn(s, y): return y[1]
        turn.direction = 0
        z = solve_ivp(rhs, (0, 9), (i, 0.0, 0.0), method='DOP853', rtol=1e-12, atol=1e-13, events=turn)
        ev = [y for s, y in zip(z.t_events[0], z.y_events[0]) if s > 1e-3]
        return ev[0][2] - PI, ev[1][2] - 2 * PI
    for e in (.1, .02, -.05):
        h, h1 = even(e); row = []
        for d in (10, 30, 60, 80):
            half, whole = lap(h, h1, math.radians(d)); w = 2 * PI * e * math.sin(math.radians(d)); row.append(f'{d}: {math.degrees(whole):.4f} ({math.degrees(w):.4f})')
            if abs(whole / w - 1) > 1e-3 or abs(half / (w / 2) - 1) > 1e-3: bad.append(f'e = {e}, {d}')
        o.append(f'   e = {e:<5} degrees a lap misses home by, at least theta: walked (worked out)  ' + ', '.join(row))
    worst = 0
    for e in (.1, .3):
        h, h1 = odd(e); worst = max([worst] + [abs(lap(h, h1, math.radians(d))[1]) for d in (10, 30, 60, 80)])
    o.append(f'   more at one place and less at its opposite, e = 0.1 and 0.3: a lap misses home by at most {worst:.1e}')
    if worst > 1e-6: bad.append('the sign kept')
    for e in (.1, .3):
        for nm, (h, h1) in (('even', even(e)), ('odd', odd(e))):
            k = lambda t: 1 / (1 + h(t))**2 + math.cos(t) * h1(t) / (math.sin(t) * (1 + h(t))**3)
            T = 2 * PI * quad(lambda t: k(t) * math.sin(t) * (1 + h(t)), 0, PI, epsabs=1e-12)[0]
            o.append(f'   e = {e} {nm:4s}: squeeze {k(1e-6):.5f} at the place, {k(PI/2):.5f} at the rim, {k(PI-1e-6):.5f} opposite; in all {T/PI:.9f} pi')
            if abs(T / (4 * PI) - 1) > 1e-6 or abs(k(1e-6) - (1 + 2 * e)) > 1e-6 or (nm == 'even' and abs(k(PI / 2) - (1 + e)**-2) > 1e-9): bad.append('total')
    o.append('   G3, a, b and c: ' + ('KILLED: ' + ', '.join(bad) if bad else 'HELD'))
    return o

# ---------------------------------------------------------------------------------------------- G4
def follow(th, slopes=False):
    """the first page's write after a thing: home to the middle of the place kept, the next places half as wide as that step"""
    home, w, D, Wd = 0.0, PI / 4, [], []
    K = 2; hb, ha = 0.0, 1.0
    for x in th:
        d = (x - home + PI / 2) % PI - PI / 2
        if slopes:                                                     # the same place told with no angle: signs against the edges' slopes
            b, a = math.sin(x), math.cos(x); s, t = b * ha - a * hb, a * ha + b * hb
            if t < 0: s, t = -s, -t
            j = -1 if s < 0 else 0
            for m in range(1, K):
                E = math.tan(m * PI / 2 / K)
                if s < 0 and -s >= E * t and -s > 0: j = -m - 1
                if s >= 0 and s >= E * t: j = m
        else: j = math.floor(d / w)
        m = (j + .5) * w; home += m; D.append(m); Wd.append(w)
        if slopes: hb, ha = math.sin(home), math.cos(home)
        K = max(2, round(PI / abs(m))); w = PI / 2 / K
    return np.array(D), np.array(Wd)

WANT = {0: (.0209, .0209, .0295), .25: (.0215, .0333, .0304), .5: (.0236, .0583, .0334), .75: (.0276, .0912, .0391)}
def g4one(job):
    sp, seed = job; r = random.Random(1000 * seed + int(sp * 100)); n = 20000
    x = [r.uniform(0, PI), r.uniform(0, PI)]; th = [[], []]; mv = [[], []]; gs = []; L = []
    for k in range(n):
        while True:
            g = .1 * math.exp(sp * r.gauss(0, 1) - sp * sp / 2)
            if g <= 1.5: break
        G = r.uniform(.02, .2) if r.random() < .02 else 0; where = r.random() * g
        for i in (0, 1):
            y = x[i] + where; kick = 0.0
            if G: b, a = math.sin(y), math.cos(y); kick = math.atan2(b * a - (a - G * b) * b, a * (a - G * b) + b * b)
            x[i] += g + kick; th[i].append(x[i]); mv[i].append(kick)
        gs.append(g); L.append(G)
    gs, L = np.array(gs), np.array(L); R = [follow(t) for t in th]; kk = [np.array(m) for m in mv]
    if seed == 0 and sp == .5: assert all(np.array_equal(R[0][0][:3000], follow(th[0][:3000], True)[0]) for _ in (0,)), 'slopes and angles keep different places'
    wrap = lambda z: (z + PI / 2) % PI - PI / 2
    e = [wrap(R[i][0] - gs - kk[i]) for i in (0, 1)]; W = R[0][1]; keep = slice(50, None)
    broke = int((np.abs(e[0][1:]) > (W[1:] + W[:-1]) / 2 + 1e-9)[50:].sum())
    rms = lambda z: math.sqrt(np.mean(z[keep]**2))
    M = np.mean((gs + kk[0])[keep]**2); lossW = np.mean(W[keep]**2) / 12 / M
    lump = np.flatnonzero(L > 0); lump = lump[lump > 50]; two = wrap(R[1][0] - R[0][0]); one = R[0][0] - .1
    told2 = np.mean(np.abs(wrap(two - 0)[lump]) > 2 * rms(e[1] - e[0])); fals2 = np.mean(np.abs(two[(L == 0)][50:]) > 2 * rms(e[1] - e[0]))
    return sp, rms(e[0]), rms(e[0] + gs - .1), rms(wrap(e[1] - e[0])), broke, lossW, told2, fals2

def g4(res):
    o, bad = ['G4. WHAT A RECORD TELLS OF WHAT IS THERE, WITH A BEAT AND WITHOUT', '   miss, root mean square over all acts, five seeds of 20,000 acts: found (said before)',
              '   spread   one thing, beat known   one thing, not known    two things, not known   two over one   the loss over the move'], []
    broke = 0
    for sp in (0, .25, .5, .75):
        A = np.array([x[1:] for x in res if x[0] == sp]); m = A.mean(0); w = WANT[sp]; broke += int(A[:, 3].sum())
        o.append(f'   {sp:<8} ' + '   '.join(f'{m[i]:.4f} ({w[i]:.4f}) {m[i]/w[i]:.2f}' for i in range(3)) + f'   {m[2]/m[1]:.2f}           {m[4]:.4f}')
        for i in range(3):
            hi = 1.75 if sp == .75 and i != 1 else 1.25
            if not .75 <= m[i] / w[i] <= hi: bad.append(f'spread {sp}, ' + ('one, known', 'one, not known', 'two')[i])
        if sp >= .5 and m[2] >= m[1]: bad.append(f'two no better at {sp}')
        o.append(f'            not predicted: of the lumps, {m[5]:.0%} move the two against each other by over twice the miss; acts with no lump that do, {m[6]:.1%}')
    o.append(f'   the bound, half of the two places kept: broken {broke} times')
    if broke: bad.append('the bound')
    o.append('   G4 ' + ('KILLED: ' + ', '.join(bad) if bad else 'HELD'))
    return o

def go(job):
    return globals()[job[0]](*job[1:])

if __name__ == '__main__':
    jobs = [('g3many',), ('g2',), ('g3pair',), ('g1',), ('g3three',)] + [('g4one', (sp, s)) for sp in (0, .25, .5, .75) for s in range(5)]
    with Pool(4) as p:
        A = [p.apply_async(go, (j,)) for j in jobs]; many = A[0].get(); B = [p.apply_async(push, (c,)) for c in many[2]]
        R = [x.get() for x in A]; best = [x.get() for x in B]
    print('\n'.join('\n'.join(x) for x in (R[3], R[1], g3sum(R[2], many, best), R[4], g4(R[5:]))))
