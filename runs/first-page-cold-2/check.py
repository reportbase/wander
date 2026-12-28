#!/usr/bin/env python3
"""Checks behind plans/first-page-cold-2.md: figures and conditions on the first page of Reads and Writes.
Made data throughout; it shows what follows from the write as stated and says nothing of the world."""
import math, random
from fractions import Fraction as F
PI = math.pi
def wrap(x): return (x + PI) % (2 * PI) - PI
def first_k(step): return max(2, math.ceil(PI / abs(step) - 1e-9))
def run(n, lean=0.0, next_door=0.0, seed=1, shrink=False, tail=200):
    r = random.Random(seed); x = r.uniform(-PI, PI); home = 0.0; K = 4; off = []
    for i in range(n):
        d = wrap(x - home); w = PI / K
        seen = d + (r.gauss(0, lean) if lean else 0)
        j = math.floor(seen / w)
        if next_door and r.random() < next_door: j += r.choice((-1, 1))
        step = (j + .5) * w
        home = wrap(home + step); K = min(first_k(step), 10**12)
        off.append(wrap(x - home))
    return off
def rms(v): return math.sqrt(sum(a * a for a in v) / len(v))
def ok(name, t, note=''): print(('True ' if t else 'FALSE'), name, note)

# A. a still thing, a lean with a width of its own: closed in on to about the lean and no nearer
a = [rms([e for s in range(40) for e in run(n, lean=.01, seed=s)[n // 2:]]) for n in (60, 600, 3000)]
ok('A own-width lean 0.01: off by about 1.1 leans, the same after 60, 600 and 3000 reads',
   all(1.0 < v / .01 < 1.25 for v in a), ' '.join('%.4f' % v for v in a))
# B. a lean that goes with the places, next door once in ten: closed in on without end (double precision runs out ~1e-12)
b = sorted(abs(run(n, next_door=.1, seed=s)[-1]) for n in (30,) for s in range(400))
c = sorted(abs(run(n, next_door=.1, seed=s)[-1]) for n in (10,) for s in range(400))
ok('B next door 1 in 10: middling run goes on closing in, 10 reads against 30', b[200] < c[200] / 1e4, '%.1e %.1e' % (c[200], b[200]))
# C. places next to the step: the width over the step, by K the first count
ok('C after a step near half the round, K = 2 and places come to about half the step',
   abs((PI / first_k(.99 * PI)) / (.99 * PI) - .505) < .001)
ok('C from K = 2, third quarter place: two thirds', abs((PI / first_k(.75 * PI)) / (.75 * PI) - 2 / 3) < 1e-12)
ok('C small steps: never under 0.99 of the step for steps under a hundredth',
   all((PI / first_k(s)) / s > .99 for s in [.01 * (i + 1) / 500 for i in range(500)]))
# D. swapping the names: s -> 1/s leaves 1 and -1
ok('D s = 1/s at 1 and at -1, and nowhere else', [s for s in (F(n, m) for n in range(-9, 10) if n for m in range(1, 10) if math.gcd(n, m) == 1) if s == 1 / s] == [F(-1), F(1)])
# E. a pair alone, one K: a density with the Cauchy's K = 2 edges that is another law
def G(t, e=.2): return t + e * math.sin(4 * t) / 4          # share of a quarter turn t, turn's symmetry at K = 2 kept
q = PI / 2
ok('E one K alone: same edge at K = 2, another at K = 3', abs(G(q / 2) - q / 2) < 1e-12 and abs(G(q / 3) - q / 3) > .01)
# F. one rule for the step is exact only for m up to half a slot: past it, W settles past a slot's width and more
def W(m, n=200):
    w = 1.0
    for _ in range(n): w = w / 2 + 2 * m
    return w
ok('F width before a read settles at 4m: 2 slots, all round at K = 2 being 4, is reached at m = 1/2', abs(W(.5) - 2) < 1e-9)
