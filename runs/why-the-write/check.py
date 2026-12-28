"""What is put in for the write, and which parts have a reason (plans/why-the-write.md).
The ring is written as fractions of once round (the writer's chart). A read of K has 2K places
right round, home an edge. Made things only: no evidence about the world."""
from fractions import Fraction as F
import math, random
H = F(1, 2)

def off(x):                      # signed gap, -1/2 <= x < 1/2
    return (x + H) % 1 - H

def read(home, K, thing):        # the place the thing is in: side, how many places out, width
    w = F(1, 2 * K); d = off(thing - home)
    side = 1 if d >= 0 else -1
    j = d // w if side > 0 else -(-d // w) - 1 if (-d) % w == 0 else (-d) // w
    return side, j, w

def count(step):                 # the first K whose places are no wider than the step
    return max(2, math.ceil(1 / (2 * step)))

# A. The mirror that lays a place on itself, its ends changed over, leaves two points alone:
#    its middle, and the point across from that. Only the middle is in the place.
ok = True
for K in range(2, 40):
    w = F(1, 2 * K)
    for j in range(2 * K):
        a, b = j * w, (j + 1) * w
        fixed = [x for x in ((a + b) / 2 % 1, ((a + b) / 2 + H) % 1) if (a + b - x) % 1 == x]
        inside = [x for x in fixed if 0 < (x - a) % 1 < w]
        # x -> a+b-x leaves x alone only if 2x = a+b once round, which has these two answers
        ok &= len(fixed) == 2 and inside == [(a + b) / 2]
        # a read from either has the same edges
        ok &= {(fixed[0] + i * w) % 1 for i in range(2 * K)} == {(fixed[1] + i * w) % 1 for i in range(2 * K)}
print("A mirror leaves the middle alone, and what lies across, with the same edges:", ok)

# B. Home at a part f of the way along the place from its near end, a still thing beside home.
#    Within the step on both sides: 1-f <= f. A whole bit from the next read's side of home: f = 1/2.
both = []
for n in range(1, 60):
    f = F(n, 60)
    within = max(f, 1 - f) <= f
    even = f == 1 - f                       # the two sides hold as much of the place
    if within and even: both.append(f)
print("B still thing within the step, and home cutting the place evenly, only at:", *both)
worst = {F(n, 60): max(F(n, 60), 1 - F(n, 60)) for n in range(1, 60)}
print("  farthest home can be off, in places: least at", min(worst, key=worst.get), "where it is", min(worst.values()))

# C. The whole write with home at f instead of the middle.
def run(f, seed, move, n=24, K=4):
    r = random.Random(seed); home = F(0); thing = F(r.randrange(2 ** 40), 2 ** 40); Ks = [K]; miss = []
    for _ in range(n):
        s, j, w = read(home, K, thing)
        step = (j + f) * w; home = (home + s * step) % 1
        miss.append(float(abs(off(thing - home))))
        K = count(min(step, H)); Ks.append(K)
        if move: thing = (thing + F(int(r.gauss(0, move) * 2 ** 40), 2 ** 40)) % 1
    return Ks, miss
print("C home at a part f of the kept place, 300 made things, 24 reads")
print("   f     still: K by doublings, middle and least    moving by 1/1000: miss over the move")
for f in (F(1, 10), F(1, 4), F(1, 3), F(2, 5), H, F(3, 5), F(2, 3), F(3, 4), F(9, 10)):
    d = sorted(math.log2(run(f, s, 0)[0][-1] / 4) for s in range(300))
    m = [x for s in range(300) for x in run(f, s, 1e-3)[1][14:]]
    rms = math.sqrt(sum(x * x for x in m) / len(m)) / 1e-3
    print(f"  {str(f):>5}   {d[150]:6.1f} {d[0]:6.1f}{'':28}{rms:8.2f}")

# D. Home left where it was. With K doubled a still thing is told a bit a read all the same.
ok = True
for s in range(300):
    t = F(random.Random(s).randrange(2 ** 40), 2 ** 40); K = 3; old = None
    for _ in range(20):
        sd, j, w = read(F(0), K, t); lo = j * w if sd > 0 else -(j + 1) * w
        if old: ok &= old[0] <= lo and lo + w <= old[0] + old[1] and w == old[1] / 2
        old = (lo, w); K *= 2
print("D home never moved, K doubled: each place half the last and inside it:", ok)
# but the gap between two kept places' middles can then be nothing, and no whole K is that narrow
t = F(1, 5); a = read(F(0), 3, t); b = read(F(0), 3, t); c = read(F(0), 9, F(1, 4))
mid = lambda r: r[0] * (r[1] + H) * r[2]
print("  gap of middles, the same K twice:", mid(b) - mid(a), "; K = 3 then 9, a thing at a middle:",
      mid(c) - mid(read(F(0), 3, F(1, 4))))
# home moved: it is an edge of its own read, so the step is half a place or more
low = min((j + H) for K in range(2, 60) for t in range(0, 997) for _, j, _ in [read(F(0), K, F(t, 997))])
print("  home moved to the middle: least step, in places:", low)

# E. Knocking home or moving the thing the other way: the same record.
ok = True
for s in range(300):
    r = random.Random(s); kn = [F(r.randrange(-2 ** 30, 2 ** 30), 2 ** 36) for _ in range(20)]
    t0 = F(r.randrange(2 ** 40), 2 ** 40); recs = []
    for who in (0, 1):
        home, t, K, rec = F(0), t0, 4, []
        for k in kn:
            sd, j, w = read(home, K, t); rec.append((sd, j, K)); st = (j + H) * w
            home = (home + sd * st) % 1; K = count(st)
            if who: home = (home + k) % 1
            else: t = (t - k) % 1
        recs.append(rec)
    ok &= recs[0] == recs[1]
print("E home knocked, or the thing moved the other way: one record:", ok)
