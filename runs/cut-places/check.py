"""Places cut another way (swing.html): the K places cut even by the step, by the path, by the share, and by the read's own law with a wave laid
on it, and how long a swing that goes round at one pace is in each.  p is the part of the way round from home to home, 0 to 1, and the swing's
pace makes it the time.  Mathematics alone; no evidence about the world.  Run: python3 -I runs/cut-places/check.py [the page's numbers, as JSON]
(under a second)"""
from math import sin, cos, pi
from fractions import Fraction as Q
import json, sys
# a law is told by its share of the way from home to the place p; the places' edges are where that is j/2K.  Found here by halving on the share
# itself, never by turning it back, as the page does for three of the four
SHARE = {'step': lambda p, m: p, 'path': lambda p, m: (1 - cos(pi*p))/2,
         'share': lambda p, m: sin(pi*p)/(sin(pi*p) + abs(cos(pi*p)))/2 if p <= .5 else 1 - sin(pi*p)/(sin(pi*p) + abs(cos(pi*p)))/2,
         'wave': lambda p, m: p + sin(2*pi*m*p)/(4*pi*m)}
def edges(K, cut, m=0):
    out = [0.]
    for j in range(1, 2*K):
        lo, hi = out[-1], 1.
        for _ in range(60):
            mid = (lo + hi)/2
            if SHARE[cut](mid, m)*2*K < j: lo = mid
            else: hi = mid
        out.append((lo + hi)/2)
    return out + [1.]
def times(e): n = len(e) - 1; return [(b - a)*n for a, b in zip(e, e[1:])]
def ratio(e): t = times(e); return 1. if max(t) - min(t) < 1e-9 else min(t)/max(t)
LAWS = [('step', 0), ('path', 0), ('share', 0)] + [('wave', m) for m in range(1, 17)]; KS = range(2, 33)
E = {(c, m, K): edges(K, c, m) for c, m in LAWS for K in KS}; table = [[ratio(E[c, m, K]) for K in KS] for c, m in LAWS]
print("1. The K from 2 to 32 at which the swing is as long in each place as in any other")
for (c, m), row in zip(LAWS, table): print(f"   {c + (' ' + str(m) if m else ''):8s}", ", ".join(str(K) for K, v in zip(KS, row) if v == 1) if sum(v == 1 for v in row) < 31 else "every one")
print("2. A wave of m is level where K goes into m and nowhere else, by the table:", all((row[K-2] == 1) == (m % K == 0) for (c, m), row in zip(LAWS, table) if c == 'wave' for K in KS))
print("   and by whole numbers: the wave leaves the edge j where it was only if m j/K is whole, and that is so for every j where K goes into m and nowhere else:", all(all((Q(m*j, K)).denominator == 1 for j in range(2*K)) == (m % K == 0) for m in range(1, 17) for K in KS))
print("3. How long the swing is in each place from a top to the middle, in even shares")
for c, m, K in [('step', 0, 8), ('path', 0, 8), ('share', 0, 8), ('wave', 8, 8), ('wave', 8, 16), ('wave', 8, 3), ('wave', 8, 5)]:
    print(f"   {c + (' ' + str(m) if m else ''):8s} K = {K:2d}: " + " ".join(f"{t:.3f}" for t in times(E[c, m, K])[:K]))
print("4. The least of the gap from level, 1 less the shortest over the longest, among all the squares that are not level: %.4f" % min(1 - v for row in table for v in row if v < 1))
if len(sys.argv) > 1:
    page = json.load(open(sys.argv[1]))
    print("5. The page's own 19 rows of 31 against these, farthest apart: %.1e;" % max(abs(a - b) for p, q in zip(page['every'], table) for a, b in zip(p, q)),
          "its edges, five laws at K = 2, 3, 8, 16 and 32: %.1e" % max(abs(a - b) for (c, m), rows in zip([('step', 0), ('path', 0), ('share', 0), ('wave', 8), ('wave', 5)], page['edges']) for K, e in zip([2, 3, 8, 16, 32], rows) for a, b in zip(e, E[c, m, K])))
