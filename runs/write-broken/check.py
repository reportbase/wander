"""The write, broken (follow.html): the next read's places f times as wide as home's last step, for seventeen f.  The page goes by
floating numbers; this goes by whole fractions, so it is exact.  A thing that holds still, 400 of it set evenly round the ring, each met from
K = 2; K the nearest whole number, 2 at the least.  Exact mathematics; no evidence about the world.
Run: python3 -I runs/write-broken/check.py   (about ten seconds)"""
from fractions import Fraction as Q
from math import floor
import json, sys
F = [Q(1, 4) + Q(r, 8) for r in range(17)]; MANY, READS = 400, 24
def read(d, K, f):
    """the place of the K the thing is in is kept, home goes to its middle, and the next places are f of that step"""
    s = Q(1, 2*K); step = (max(-K, min(K-1, floor(d/s))) + Q(1, 2))*s
    return d - step, max(2, floor(1/(2*f*abs(step)) + Q(1, 2))), step
def runs(f):
    ds = [(Q(2*j+1, 2*MANY) - Q(1, 2), 2) for j in range(MANY)]; mid, out = [], []
    for _ in range(READS):
        ds = [read(d, K, f)[:2] for d, K in ds]; mid.append(sorted(abs(d) for d, _ in ds)[MANY//2]); out.append([K for _, K in ds])
    return mid, out
print("1. How far off home is, in parts of the way round, in the middle case; and K, the least and the most of the 400, after 24 reads")
print("     f    after 1      after 6      after 12     after 24     K at 24, least and most"); table = []
for f in F:
    mid, K = runs(f); table.append([float(m) for m in mid]); print(f"   {float(f):5.3f} " + " ".join(f"{float(mid[k-1]):12.3e}" for k in (1, 6, 12, 24)) + f"    {min(K[-1]):.3g}, {max(K[-1]):.3g}")
print("2. K = 2, once there: the next K after a step to the first place and to the second")
print("   " + "; ".join(f"f = {float(f):.3f}: {read(Q(1, 100), 2, f)[1]}, {read(Q(3, 10), 2, f)[1]}" for f in F if f >= Q(11, 8)))
print("3. Twice as wide, from any K up to 400: does K ever grow, whatever place is kept?", any(max(2, floor(1/(4*(i + Q(1, 2))*Q(1, 2*K)) + Q(1, 2))) > K for K in range(2, 401) for i in range(K)))
d, K = Q(1, 97), 50; steps = []
for _ in range(40): d, K, s = read(d, K, Q(2)); steps.append(s)
print("   a thing that holds still, met at K = 50: K is", K, "after 40 reads, and the last six steps, in places, are", ", ".join(str(s*2*K) for s in steps[-6:]))
if len(sys.argv) > 1:
    page = json.load(open(sys.argv[1])); gap = lambda k: max(abs(p[k] - q[k])/q[k] for p, q in zip(page, table))
    print("4. The page's own 17 rows against these, farthest apart as a part of the number: " + ", ".join(f"by read {n} {max(gap(k) for k in range(n)):.1e}" for n in (6, 8, 10, 12, 24)))
    print("   (the page draws a still thing's finer digits at random as its places come to need them, so its last reads are other things as good)")
