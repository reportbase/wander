"""One write for a thing that moves and one that holds still.  A read comes at a beat, or as soon as the thing has gone one place from
home, whichever is first.  At a beat home goes to the middle of the kept place, else it goes the one place.  The next places are as wide as home
has gone, at the farthest, since the last beat.  Only the order of beats and leavings is used, so a path is a list of places gone to with beats among them.
On a line, for moves small beside the round.  Exact parts in fractions.  Under a minute.   Run: python3 -I runs/one-write/check.py
"""
import math, random, sys
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F

class Home:
    def __init__(s, w=1, h=0, least=0): s.least = least; s.h = s.hb = h; s.w = w; s.g = 0; s.acts = s.leaves = 0; s.off = 0
    def _gone(s): s.g = max(s.g, abs(s.h - s.hb), s.least); s.w = s.g
    def to(s, x):                                                   # the thing goes evenly to x
        while abs(x - s.h) >= s.w: s.h += s.w if x > s.h else -s.w; s.leaves += 1; s.acts += 1; s._gone()
        s.off = max(s.off, abs(x - s.h) / s.w)
    def beat(s, x):
        s.h += s.w / 2 if x >= s.h else -s.w / 2; s.acts += 1; s._gone(); s.hb = s.h; s.g = 0
        s.off = max(s.off, abs(x - s.h) / s.w)

def exact():
    out = ['1. Exact, in fractions']; r = random.Random(5)
    H = Home(F(1)); [H.beat(F(3, 11)) for _ in range(60)]; out.append(f'   a thing that holds still: after 60 beats a place is 1/2^{math.log2(1 / H.w):.0f} of the first, and home is within one of the thing: {abs(F(3, 11) - H.h) <= H.w}')
    worst = 0; hold = True
    for run in range(1500):
        H = Home(F(r.choice((1, 1, 8)), r.choice((1, 3)))); x = F(0); kind = r.randrange(4); d = r.choice((1, -1))
        for b in range(24):
            lo = x                                                  # in one beat the thing stays within 1 from end to end
            c = F(r.randint(0, 16), 16); a, z = x - c, x + 1 - c
            for _ in range(r.randint(0, 4)):
                x = r.choice((a, z)) if kind == 0 else a + F(r.randint(0, 16), 16) if kind < 3 else (z if d > 0 else a); H.to(x)
                if b > 12: worst = max(worst, H.w)
            H.beat(x); hold &= H.off <= 1
            if b > 12: worst = max(worst, H.w)
    out.append(f'   home never more than a place from the thing, 1,500 paths: {hold}'); out.append(f'   the widest place after 12 beats, over the most the thing covers in a beat: {float(worst):.3f} found; never over 6 by the argument')
    a, b = Home(F(1)), Home(F(1)); [a.to(F(k, 3)) for k in range(9)]; [b.to(F(k // 50, 3)) for k in range(450)]; out.append(f'   with no beat, a path and the same path with rests in it leave home and its places alike: {(a.h, a.w, a.acts) == (b.h, b.w, b.acts)}')
    for rest in (10, 40, 160):
        H = Home(F(1)); [H.beat(F(1, 3)) for _ in range(rest)]; n = H.acts; x = F(1, 3); c = []
        for _ in range(6): x += 1; H.to(x); H.beat(x); c.append(H.acts - n); n = H.acts
        out.append(f'   {rest:3d} beats at rest and then on evenly, 1 a beat: reads in the beats that follow {c}, home at most {float(H.off):.2f} of a place off')
    H = Home(F(1)); x = F(0); ws = []
    for i in range(300): x += F(1); H.to(x); H.beat(x); ws.append(float(H.w))
    out.append(f'   on evenly, 1 a beat, the places at the beats, the last eight: {ws[-8:]}'); return out

def moves(kind, r):
    v = 1
    while True:
        if kind == 'evenly': yield 1.
        elif kind == 'by chance, a bell': yield r.gauss(0, 1)
        elif kind == 'rests nine beats in ten': yield r.gauss(0, 1) * math.sqrt(10) if r.random() < .1 else 0.
        elif kind == 'keeps its way a while': v = -v if r.random() < .1 else v; yield v * 1.
        elif kind == 'to and fro each beat': v = -v; yield v * 1.
KINDS = ['evenly', 'by chance, a bell', 'rests nine beats in ten', 'keeps its way a while', 'to and fro each beat']

def stream(kind, n=12000, looks=64, seed=3):
    """over M, the mean square move in a beat: home's mean square off, the loss w^2/12; reads a beat.  This write, then the first page's by the half"""
    r = random.Random(seed); H = Home(1., 0, 1e-9); x = 0.; h, st = 0., 1.; q = L = q2 = L2 = 0.; m = M = 0; T = 1; big = 0.
    for i, d in zip(range(n), moves(kind, r)):
        big = max(big, abs(d)); a = x
        for k in range(looks):
            if 'chance' in kind or 'rests' in kind: x += r.gauss(0, 1) * (abs(d) and (1 if 'chance' in kind else math.sqrt(10))) / math.sqrt(looks)
            else: x += d / looks
            H.to(x); q += (x - H.h) ** 2; q2 += (x - h) ** 2; L += H.w ** 2 / 12
        M += (x - a) ** 2; H.beat(x); w = st / 2; j = math.floor((x - h) / w); e = h + (j + .5) * w; st = max(abs(e - h), 1e-9); h = e; L2 += w * w / 12
    M /= n; return f'   {kind:26s} this write: off {q / n / looks / M:.3f}, loss {L / n / looks / M:.3f}, reads a beat {H.acts / n:.2f}   first page by the half: off {q2 / n / looks / M:.3f}, loss {L2 / n / M:.3f}, reads 1' + ('' if 'way' in kind or 'fro' in kind else f'; worked to as many reads {q2 / n / looks / M / (H.acts / n) ** (2 if kind == "evenly" else 1):.3f}')

def knocks(e_looks):
    looks = e_looks; r = random.Random(9); H = Home(1.); w = q = 0.; n = 4000
    for i in range(n):
        for _ in range(looks): H.to(r.gauss(0, 1))
        H.beat(r.gauss(0, 1))
        if i > 100: w += H.w; q += H.h ** 2
    return f'   {looks:4d} looks a beat: places settle at {w / (n - 101):.2f} of the knocks\' spread, home {math.sqrt(q / (n - 101)):.2f} of it off, reads a beat {H.acts / n:.2f}'

if __name__ == '__main__':
    with ProcessPoolExecutor(4) as p:
        e = p.submit(exact); s = [p.submit(stream, k) for k in KINDS]; k = [p.submit(knocks, l) for l in (4, 16, 64, 256)]
        print('\n'.join(e.result())); print('\n2. Streams, all over M'); [print(f.result()) for f in s]
        print('\n3. A thing that holds still, seen with knocks'); [print(f.result()) for f in k]
