"""A lamp on a post, tipped from straight down to level by K even clicks: how wide is the patch of road each click lights, and how many clicks tell where a thing lies.
The post is the thumb, its foot home, the level the horizon.  For the page lamp-post.html, section 3's "Calibrated against the map" (C3.32), "Where the slots fall" (C3.28) and section 9's "Extents by degrees" (C9.3).
Run: python3 -I runs/lamp-post/lamp.py
"""
from fractions import Fraction as F
from math import atan, tan, pi, log2, sqrt, inf
import random
R = random.Random(43); same = 0
for _ in range(1000):  # in fractions: t the slope of one click, e a patch's near edge
    t, e = F(R.randint(1, 40), R.randint(41, 400)), F(R.randint(0, 200), R.randint(1, 60))
    if e * t >= 1: e = F(1, 2)
    same += (e + t) / (1 - e * t) - e == t * (1 + e * e) / (1 - e * t)
print("a patch from e posts out is t(1 + e²)/(1 - e·t) wide, t one click's slope: exact in", same, "of 1000")
edge = lambda j, K: 0.0 if j == 0 else inf if j >= K else tan(j * pi / (2 * K))
def patch(d, K): j = min(K - 1, int(2 * K * atan(d) / pi)); return edge(j + 1, K) - edge(j, K)
print("\nto place a thing d posts out to within one post: (π/2)(1 + d²) clicks; beside it the fewest from which on the patch it lies in is never wider")
for d in (.5, 1, 2, 4, 8, 16, 32):
    K = pi / 2 * (1 + d * d); top = int(3 * K) + 40; k = max([n for n in range(1, top) if patch(d, n) > 1], default=0) + 1
    print(f"   d = {d:4}: {K:8.1f}, {k:5d}, {k / K:.3f} times; doublings {log2(K):.2f}")
print("   from 16 to 32 posts out the clicks go up", f"{(1 + 32**2) / (1 + 16**2):.3f}", "times, two doublings")
print("\nK clicks: patches ending by one post out; the last end; how far out a patch is still within a post, √(2K/π - 1)")
for K in (4, 8, 16, 32, 64, 128): print(f"   K = {K:3d}: {sum(edge(j, K) <= 1 + 1e-12 for j in range(1, K + 1)):2d}; {edge(K - 1, K):6.2f}, 2K/π = {2 * K / pi:6.2f}; {sqrt(2 * K / pi - 1):.2f}")
print("\nthe same clicks from a post h, for a thing 1 off: the patch over what it is with h = 1, (h + 1/h)/2")
for h in (.25, .5, 1, 2, 4): K = 10**6; print(f"   h = {h}: {h * patch(1 / h, K) / patch(1, K):.4f}, {(h + 1 / h) / 2:.4f}")
print("\neven patches instead: a road of L posts in K parts has every patch L/K; past its end there is none, at any K")
