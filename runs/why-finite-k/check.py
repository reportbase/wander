"""Why K is finite: exact checks for plans/why-finite-k.md. Whole numbers and fractions, no data.
A place on the ring is a pair (a, b) up to one factor; a step is composed by the even turn."""
from fractions import Fraction as F
from math import gcd, log2, isqrt

def comp(p, q):
    a, b = p[0]*q[0] - p[1]*q[1], p[0]*q[1] + p[1]*q[0]
    g = gcd(a, b); a, b = a//g, b//g
    return (-a, -b) if a < 0 or (a == 0 and b < 0) else (a, b)

print("A. One step done again and again. Does it come home, and is any place between home and the next?")
ok = True
for step in [(1, 1), (2, 1), (3, 1), (3, 2), (5, 1), (9, 1)]:
    s, home = F(step[1], step[0]), (1, 0)
    p, back, between = step, None, None
    for n in range(2, 2001):
        p = comp(p, step)
        if p == home: back = n; break
        if between is None and p[0] and 0 < F(p[1], p[0]) < s: between = n
        if between and n > 400: break
    print(f"   step b/a = {s}: " + (f"home after {back}, nothing between: K places" if back else
          f"not home in {n} steps; step {between} lands between home and the next"))
    ok &= (back is None) == (between is not None)
print("   a step that never comes home puts places between home and the next:", ok)

print("B. The ring of all ways: slots from home, each with width, that never end, close on a way to stand.")
print("   Edges at b/a = 0, 1, 2, 4, 8, ... close on the horizon. Give the horizon's slot any width, from E out:")
for k in (3, 10, 40, 200):
    E = 2**k; n = 1 + sum(1 for j in range(k + 5) if 2**j < E)
    print(f"      E = 2^{k}: {n} slots from home, then the horizon's")
    ok &= n == k + 1

print("C. With a gap it fails. Fractions alone, edges closing from both sides on the root of 2 less 1:")
# convergents of sqrt2 - 1, below and above in turn
h0, k0, h1, k1, lo, hi = 0, 1, 1, 2, [F(0)], [F(1, 2)]
for i in range(60):
    h0, k0, h1, k1 = h1, k1, 2*h1 + h0, 2*k1 + k0
    (lo if i % 2 == 0 else hi).append(F(h1, k1))
c = all(x < y for x, y in zip(lo, lo[1:])) and all(x > y for x, y in zip(hi, hi[1:]))
c &= all((x + 1)**2 < 2 for x in lo) and all((x + 1)**2 > 2 for x in hi)
print(f"   {len(lo)} edges below, rising, and {len(hi)} above, falling, none the last; every slot has width")
print("   and one next to it on either side, and no fraction is left in none:", c)
ok &= c

print("D. Bits do not give it. An answer that may fall anywhere, even over a stretch of 1/K of the ring:")
for K in (2, 3, 8):
    # information = (evenness of the answer over the ring) - (its spread given the thing) = 0 - log2(1/K)
    print(f"   K = {K}: leaves {0 - log2(1/K):.4f} bits, a read of {K} places leaves {log2(K):.4f}")
print("   the same bits, with endless answers and no K places.")

print("E. Kept against knocks, each put back at every act (one slot of width 1, knocks of 0.4 and less):")
import random
r = random.Random(1); place = 0; amount = F(0); lost = 0
for _ in range(10000):
    k = F(r.randint(-400, 400), 1000)
    lost += not (F(-1, 2) <= k < F(1, 2))   # the place is put back to its middle, unless it left its slot
    amount += k                             # a point has no middle to go back to
print(f"   10,000 knocks: the place left {lost} times; the point is off by {abs(float(amount)):.0f}")
ok &= lost == 0
print("ALL", ok)
