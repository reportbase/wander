"""The next read comes when the thing has gone one place from home, and home goes that one place.  K is held, w = pi/K.
No clock is in the rule.  Exact parts on paths in whole steps, m of them to a place; the rest computed.  A few seconds.
Run: python3 -I runs/when-it-leaves/check.py
"""
import math, random
from fractions import Fraction as F
import numpy as np

def acts(path, w, home=0):
    """the record: +1 or -1 an act; also when, and the largest and the mean square of how far off home is"""
    rec, when, far, sq = [], [], 0, 0
    for t, x in enumerate(path):
        while abs(x - home) >= w:
            s = 1 if x > home else -1; home += s * w; rec.append(s); when.append(t)
        far = max(far, abs(x - home)); sq += (x - home) ** 2
    return rec, when, far, sq / len(path)

def walk(kind, n, rng):
    x, out, v = 0, [0], 1
    for i in range(n):
        if kind == 'by chance': x += rng.choice((-1, 1))
        elif kind == 'steadily': x += 1
        elif kind == 'to and fro': x += 1 if (i // 500) % 2 == 0 else -1
        elif kind == 'rests nine parts in ten': x += rng.choice((-1, 1)) if (i // 2000) % 10 == 0 else 0
        elif kind == 'keeps its way a while':
            if rng.random() < .02: v = -v
            x += v
        out.append(x)
    return out
KINDS = ['by chance', 'steadily', 'to and fro', 'rests nine parts in ten', 'keeps its way a while']
rng = random.Random(1)

print('1. Exact, on paths in whole steps with no jump')
ok = {k: True for k in ('off', 'pace', 'nest', 'home')}
for kind in KINDS:
    for _ in range(20):
        p = walk(kind, 4000, rng); m = rng.choice((2, 3, 5, 8, 12)); r, when, far, _q = acts(p, m)
        ok['off'] &= far < m
        slow = [x for x in p for _ in range(rng.randint(1, 6))]          # the same path at another pace, uneven
        ok['pace'] &= acts(slow, m)[0] == r
        for j in (2, 3, 4):                                             # places j times as wide, from the record alone
            h = [0]
            for s in r: h.append(h[-1] + s)
            ok['nest'] &= acts(h, j)[0] == acts(p, m * j)[0]
        ok['home'] &= all((p[t] - s0) == 0 for t, s0 in zip(when, np.cumsum(r) * m))
print('   between acts home is never a whole place off:', ok['off'])
print('   at an act home stands where the thing is, and has gone one place:', ok['home'])
print('   the same path at any other pace, even or not, leaves the same record:', ok['pace'])
print('   the record with places 2, 3 or 4 times as wide is read off this one:', ok['nest'])

print('\n2. How far off home is, on the mean, over w^2 (the quantization loss of K places is 1/12 of w^2 for a large K)')
def chance(m):
    """exact, a walk of whole steps begun at home and ended m off: (mean of the square off, mean steps to an act)"""
    G = [F(m - abs(x)) for x in range(-m + 1, m)]; T = sum(G)               # visits to x before the end
    return sum(g * x * x for g, x in zip(G, range(-m + 1, m))) / T / m ** 2, T
for m in (2, 4, 16, 64): q, T = chance(m); print(f'   by chance, {m:3d} steps to a place: {q} = {float(q):.5f}, an act each {T} steps')
print('   by chance, fine steps: 1/6, so 2 times the loss; an act each w^2 over the mean square gone in a unit of time')
print('   steadily: 1/3, so 4 times the loss; at the very most 1, so 12 times')

print('\n3. Beside the first page\'s write by the half, read by a clock, at the same number of reads as there are acts')
def clock(path, T, K0=8):
    """home to the middle of the kept place, next places half as wide as the step; no ring (steps small beside it)"""
    home, step, sq, bits, n = 0., 1., 0., 0., 0
    p = np.asarray(path, float)
    for i in range(0, len(p) - T, T):
        seg = p[i:i + T]; sq += ((seg - home) ** 2).sum()
        w = max(step / 2, 1e-9); d = p[i + T] - home; j = math.floor(d / w); new = home + (j + .5) * w
        step = abs(new - home); home = new; bits += abs(j + .5); n += 1
    return sq / (n * T), n, bits / n
m = 40
for kind in KINDS:
    p = walk(kind, 400000, rng); r, when, far, q = acts(p, m); T = max(1, round(len(p) / max(1, len(r))))
    c, n, j = clock(p, T)
    print(f'   {kind:26s} acts {len(r):6d}  off {q / m**2:.3f}   by a clock: reads {n:6d}  off {c / m**2:8.3f}   ratio {c / q:6.2f}')

print('\n4. How many more acts with places half as wide: how the thing goes, told with no clock')
for kind in KINDS:
    p = walk(kind, 400000, rng); print(f'   {kind:26s}', ' '.join(f'{len(acts(p, a)[0]) / max(1, len(acts(p, 2 * a)[0])):.2f}' for a in (5, 10, 20, 40, 80)))

print('\n5. Knocks: the act comes when the thing seems a place off, by a bell of spread e at each look; 100 looks to a step')
g = np.random.default_rng(2)
for e in (0, .1, .2, .3, .5):
    x = np.cumsum(g.normal(size=200000) * .01); see = x + g.normal(size=x.size) * e; home = 0; a = 0; sq = 0.
    still = g.normal(size=200000) * e; hs = 0; b = 0
    for u, v, s in zip(x.tolist(), see.tolist(), still.tolist()):
        if abs(v - home) >= 1: home += 1 if v > home else -1; a += 1
        sq += (u - home) ** 2
        if abs(s - hs) >= 1: hs += 1 if s > hs else -1; b += 1
    print(f'   e = {e:.1f} of a place: acts {a:6d} (20 or so are the thing\'s), off {sq / x.size:.3f}; a thing that holds still: {b} acts')

print('\n6. K = 2 on the ring: one place is a quarter round, so an act comes when the thing is at the nexus')
print('   half angle pi/4, b/a =', round(math.tan(math.pi / 4), 12), '; for K = 4 the act is at b/a =', round(math.tan(math.pi / 8), 5))
