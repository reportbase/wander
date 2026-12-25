#!/usr/bin/env python3
"""How many of the 256 come back right from a swing that is not perfect: home off the middle, and the swing dying down.
A second reckoning beside swing-byte.html's own, by SWB's reader (runs/swb/own_home.py, kept) on a swing drawn here: it goes as a
sine, its width shrinking by a share at every crossing, with home at a part e of its width when the byte begins.  The page's three
paces, and one it has not: the last crossing; the last two halved, both sides alike; the last two by side; the last four, changing.
Each of the 256 is tried four ways, on either side of home, going out and coming back, and each way counts a quarter.  A made swing, no evidence of anything.
About a second.  Account: plans/swing-byte.md, "A swing that is not perfect".  Tom, 25 Dec 2026: "yes, add all three to the byte demo"."""
import math, os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'swb'))
import numpy as np
from own_home import kept
from both_sides import changing
from swb import wrap
class Swing:
    def __init__(s, e, loss, n=24, at=6):
        s.g = lambda t: math.exp(-loss * (t - at)) * math.sin(math.pi * t) - e; c = []
        for k in range(n):                                   # from top to top it passes home once
            a, b = k - 0.5, k + 0.5
            for _ in range(50):
                m = (a + b) / 2
                if s.g(a) * s.g(m) <= 0: b = m
                else: a = m
            c.append((a + b) / 2)
        s.c = np.array(c); s.D = np.diff(s.c)
    def where(s, t): i = int(np.searchsorted(s.c, t, 'right')) - 1; return i, (t - s.c[i]) / s.D[i]
    def past(s, t, i, m): return (s.where(t)[0] - i - m) % 2 == 0
def right(e, loss):
    S = Swing(e, loss); n = [0, 0, 0, 0]
    for i in (6, 7):
        a, b = S.D[i - 2], S.D[i - 1]; p = (a + b) / 2; r = (a + b) / (S.D[i - 4] + S.D[i - 3])
        for c in range(512):
            u = (c + 0.5) / 512; t = S.c[i] + u * S.D[i]
            for j, v in enumerate([kept(S, t, *q) for q in ((b, b), (p, p), (a, b))] + [changing(a * r, b * r, r, kept, S, t)]): n[j] += abs(wrap(float(v - u))) * 512 < 0.75
    return [v / 4 for v in n]
print('of the 256, right (each tried four ways, on either side of home, going out and coming back, and each counts a quarter)')
print('home off, a part of the width   lost a crossing   the last   two halved   two by side   four, changing')
for e in (0, 0.02, 0.05, 0.1, 0.2):
    for loss in (0, 0.01):
        r = right(e, loss); print(f'{e:12.2f} {loss:28.2f} {r[0]:10.1f} {r[1]:12.1f} {r[2]:13.1f} {r[3]:16.1f}')
