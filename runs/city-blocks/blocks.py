"""Walk n whole blocks, each east (a) or north (b): the ends are n + 1 corners, and only so many of a read's K places have one.  How many blocks until every place has one?
Beside runs/no-count/check.py, whose counts it takes over.  For the page city-blocks.html, section 3's "Where a stream comes in parts" (C3.17, R1843).
The ends lie a step of 1/n apart along the chord, a + b = 1; the narrowest places of a read of even K are the two beside the nexus, half of t = tan(pi/2K) wide there.
Run: python3 -I runs/city-blocks/blocks.py
"""
from bisect import bisect_right
from math import ceil, pi, tan
def edges(K): e = [tan(j * pi / (2 * K)) for j in range(K)]; e = [s / (1 + s) for s in e]; e[K // 2] = .5; return e + [1.0]  # b's share at each edge; the nexus the one a fraction can fall on (Niven)
def met(n, K, e): return len({min(K, bisect_right(e, b / n)) - 1 for b in range(n + 1)})
E = {K: edges(K) for K in range(2, 129, 2)}
print("places with a corner in them, of K = 8:", ", ".join(f"{n} blocks {met(n, 8, E[8])}" for n in (1, 2, 3, 5, 7, 9, 10, 11, 12)))
narrow = all(min(range(K), key=lambda j: round(E[K][j + 1] - E[K][j], 12)) == K // 2 - 1 and abs(E[K][K // 2 + 1] - .5 - tan(pi / 2 / K) / 2) < 1e-12 for K in E if K > 2)
print("the narrowest places are the two beside the nexus, t/2 wide, at every even K from 4 to 128:", narrow)
print("so 2/t blocks or more, about 4K/pi, are enough. Blocks from which on every place has a corner, as counted, beside 2/t:")
same = less = 0; worst = 0
for K in E:
    top = 2 / tan(pi / 2 / K); full = [met(n, K, E[K]) == K for n in range(1, ceil(top) + 2 * K)]; first = len(full) - next(i for i, f in enumerate(full[::-1] + [False]) if not f) + 1
    assert all(full[ceil(top - 1e-9) - 1:]); same += first == ceil(top - 1e-9); less += first < ceil(top - 1e-9); worst = max(worst, ceil(top - 1e-9) - first)
    if K in (2, 4, 8, 16, 32, 64, 128): print(f"   K = {K:3d}: {first:3d}, 2/t = {top:7.2f}, 4K/pi = {4 * K / pi:7.2f}")
print(f"never more than 2/t rounded up, at all {len(E)} even K; just that at {same}, fewer at {less}, by {worst} at the most")
print("with n blocks at most n + 1 places have a corner, so K - 1 blocks at least:", all(met(n, K, E[K]) <= min(K, n + 1) for K in E for n in range(1, 60)))
