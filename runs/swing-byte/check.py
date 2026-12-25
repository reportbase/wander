"""A byte from a swing that only goes round (25 Dec 2026, Tom: "Let's see if this mechanism can create bytes from just
rotating the swing").  Exact, in fractions, but for the two parts that say "computed".  No data: the swing is made.

A swing's height and rate go round a pair's ring once a crossing, so waiting turns it and nothing else has to.  Home stays
where it is, at the middle of the path.  A read has K = 2: two places from home to what lies across, two more coming home,
edges at 0, 1/4, 1/2, 3/4 of the ring.  A byte is one of 256 places from home to across; the first read also tells which
half of the ring, which the paper's count leaves out.  So eight reads can tell 512 places right round at the very most."""
from fractions import Fraction as F
import math, random
random.seed(25)
R = 512
def cell(u): return int((u % 1) * R)
def quarter(u): return int((u % 1) * 4)

def by_what_is_kept(u, slip=0):
    """The swing is at u at the first read.  Each wait is one crossing, and as much more or less as brings the middle of
    what is left to home.  slip: the pace is off by this share.  Gives the place named, and the waits."""
    q = quarter(u); lo, wide, at, waits = F(q, 4), F(1, 4), u, []
    gone = F(0)                                            # how far round it is believed to have gone since the first read
    for n in range(7):
        turn = -(lo + wide / 2 + gone) % 1
        if turn > F(1, 2): turn -= 1
        wait = 1 + turn; waits.append(wait); gone += wait; at += wait * (1 + slip)
        past = (at % 1) < F(1, 2)                          # past home, or not yet there: the one thing asked
        wide /= 2
        if past: lo += wide
    return int(lo * R), waits

print("1. EACH WAIT SET BY THE PLACE KEPT (exact)")
wrong = 0; total = []; turns = set()
for c in range(R):
    for part in (F(1, 1000), F(1, 2), F(999, 1000)):
        got, waits = by_what_is_kept((c + part) / R); wrong += got != c; total.append(sum(waits))
        turns.add(tuple(abs(w - 1) for w in waits[1:]))
print(f"   {3 * R} starts, three in each of {R} places: {wrong} named wrong, so 256 bytes, each from one place of 256, on either half")
print("   after the first, each wait is a crossing and this much more or less:", ", ".join(str(t) for t in sorted(turns)[0]), "" if len(turns) == 1 else "NOT ALWAYS")
print(f"   the eight reads take {float(min(total)):.2f} to {float(max(total)):.2f} crossings")

print("2. WAITS SET BEFOREHAND, NOTHING KEPT (exact)")
def told(waits):
    """How many places right round eight reads tell apart: their edges cut the ring, and no more is told than the cuts."""
    at, cuts = F(0), set()
    for w in [F(0)] + waits:
        at += w; cuts |= {(F(j, 4) - at) % 1 for j in range(4)}
    return cuts
most = 0
for _ in range(3000): most = max(most, len(told([F(random.randrange(1, 10**6), 10**6) for _ in range(7)])))
best = sorted(told([1 + F(1, 32)] * 7)); gaps = {b - a for a, b in zip(best, best[1:] + [best[0] + 1])}
print(f"   3,000 lots of seven waits: never more than {most} places of the {R}, 4 edges a read and 8 reads")
print(f"   even waits, a crossing and 1/32: {len(best)} places, all alike: {gaps == {F(1, 32)}}; so 16 of 256, half a byte")
print(f"   waits doubled do no better for where it is: {len(told([F(3, 1000) * 2**k for k in range(7)]))}")

print("3. WAITS DOUBLED, FROM A KNOWN START: THE BYTE OF ITS PACE (exact)")
wrong = 0
for c in range(R):
    t = (c + F(1, 3)) / R; lo, wide = F(quarter(t), 4), F(1, 4)
    for k in range(1, 8):
        half = quarter(t * 2**k); wide /= 2
        if half % 2 != int(lo * 2**k * 4) % 2: lo += wide      # the newest digit: which half of the quarter kept so far
    wrong += int(lo * R) != c
print(f"   let go from home and read after 1, 2, 4 ... 128 goes: {R} paces, {wrong} named wrong; 128 goes")

print("4. A PACE THAT IS NOT QUITE KNOWN (computed)")
for e in (3e-3, 1e-3, 3e-4, 1e-4, 3e-5, 1e-5):
    n = 4000; ok = near = 0
    for _ in range(n):
        u = random.random(); g, _w = by_what_is_kept(F(u), F(e)); d = (g - cell(F(u)) + R // 2) % R - R // 2
        ok += d == 0; near += abs(d) <= 1
    print(f"   off by {e:.0e}: the byte right {ok / n:.3f}, right or the next one {near / n:.3f}")

print("5. THE FIRST PAGE'S WRITE, K FREE: PLACES HALF AS WIDE AS THE LAST STEP (computed)")
count = {}
for _ in range(20000):
    x = F(random.randrange(10**12), 10**12); home, K, lo, hi, n = F(0), 2, F(0), F(1), 0
    while True:
        n += 1; s = F(1, 2 * K); d = (x - home + F(1, 2)) % 1 - F(1, 2); i = math.floor(d / s)
        a = x - d + i * s; b = a + s                             # the place kept, laid beside the thing's own turn of the ring
        lo, hi = max(lo, a) if n > 1 else a, min(hi, b) if n > 1 else b
        if math.floor(lo * R) == math.ceil(hi * R) - 1: break
        step = (i + F(1, 2)) * s; home += step; K = max(2, round(1 / abs(step)))
        if n == 1: lo, hi = a, b
    count[n] = count.get(n, 0) + 1
N = sum(count.values())
print("   reads until one byte is left:", ", ".join(f"{k}: {v / N:.3f}" for k, v in sorted(count.items()) if v / N >= 0.001), f"; mean {sum(k * v for k, v in count.items()) / N:.2f}")
