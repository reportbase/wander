"""What it costs to tell a thing when no range is given (Reads and Writes §5, "What no range costs").

A thing of size B is told against a known one of size A by reads of K places on a pair's ring, s = B/A from 0 without
end. To what fineness is it told after so many bits, and what would an even list given the range 0 to B have taken?
The arctangent is used here as the referee only: the kept slots are worked out by pairs. Standard library only.
    python3 -I runs/no-range/check.py | diff - runs/no-range/check.txt
"""
import random
from fractions import Fraction as F
from math import atan, atan2, hypot, log2, pi

rng = random.Random(25)


def mid(p, q):
    a, b = p[0] + q[0], p[1] + q[1]
    n = hypot(a, b)
    return (a / n, b / n)


def handover(s, K, n):
    """n reads of K = 2^m places, each kept place laid over the whole again: the last kept slot's edges, as pairs."""
    lo, hi = (1.0, 0.0), (0.0, 1.0)
    for _ in range(n * K.bit_length() - n):
        m = mid(lo, hi)
        if m[0] * s >= m[1]:
            lo = m
        else:
            hi = m
    return lo, hi


def move(s, K, n):
    """n reads of any K, home at the middle of what all the kept places leave: that stretch, in parts of the whole turn
    from all a to all b, in fractions."""
    t = F(atan(s) / (pi / 2))
    j = int(t * K)
    lo, hi = F(j, K), F(j + 1, K)
    for _ in range(n - 1):
        home = (lo + hi) / 2
        cut = [e for e in (home + F(i, K) for i in range(-K, K + 1)) if lo < e < hi]
        assert cut == [home]                      # one edge falls in what is left, and it is home's
        if t >= home:
            lo = home
        else:
            hi = home
    return lo, hi


def cost(s, f):
    """bits to tell a thing at s = B/A to within f of itself: log2 of pi/(2ab f), ab = s/(1 + s^2)"""
    return log2(pi * (s + 1 / s) / (2 * f))


print("1. What is left after the reads, by either way, against log2(pi/(2ab f)), f the slot over the thing")
worst = 0.0
count = 0
for _ in range(4000):
    s = 2 ** rng.uniform(-20, 20)
    K = 2 ** rng.randint(1, 6)
    n = rng.randint(1, 40)
    if not 10 <= n * log2(K) <= 44:
        continue
    lo, hi = handover(s, K, n)
    if lo[1] == 0 or hi[0] == 0:
        continue
    w = (hi[1] * lo[0] - lo[1] * hi[0]) / (hi[0] * lo[0])
    m = (lo[1] / lo[0] * hi[1] / hi[0]) ** 0.5
    if w / m > 0.02:
        continue
    count += 1
    worst = max(worst, abs(n * log2(K) - cost(m, w / m)))
print(f"   the handover: {count} things, K 2 to 64, largest difference {worst:.4f} bit")
worst = 0.0
count = 0
for _ in range(3000):
    s = 2 ** rng.uniform(-12, 12)
    K = rng.randint(2, 40)
    n = rng.randint(8, 30)
    lo, hi = move(s, K, n)
    assert hi - lo == F(1, K * 2 ** (n - 1))
    # the edges as slopes, by the difference of turns so that nothing washes out
    mt = float((lo + hi) / 2) * pi / 2
    from math import cos, sin
    a, b = cos(mt), sin(mt)
    w, m = float(hi - lo) * pi / 2 / a ** 2, b / a
    if w / m > 0.02:
        continue
    count += 1
    worst = max(worst, abs(log2(K) + n - 1 - cost(m, w / m)))
print(f"   the move: {count} things, K 2 to 40, one edge in what is left at every act, largest difference {worst:.4f} bit")

print("2. Least where the known thing is as large as the thing told")
for _ in range(2000):
    A, B = F(rng.randint(1, 999), rng.randint(1, 999)), F(rng.randint(1, 999), rng.randint(1, 999))
    c = (A * A + B * B) / (2 * A * B)
    assert c >= 1 and (c == 1) == (A == B)
    A2 = B * B / A                                # as many times too large as A is too small
    assert (A2 * A2 + B * B) / (2 * A2 * B) == c
print("   1/(2ab) = (A^2 + B^2)/(2AB) is 1 at A = B and above it elsewhere, the same at A and B^2/A: 2000 pairs, exact")
print(f"   there it is log2(pi/f); an even list from 0 to B takes log2(1/f): {log2(pi):.2f} bits more, whatever f")
print("   A out by a factor, either way, adds: " + ", ".join(f"{r}: {log2((r + 1 / r) / 2):.2f}" for r in (2, 10, 1000)))

print("3. Twice as far, the known thing the same (far out)")
s = 2.0 ** 30
print(f"   to the same part of itself: {cost(2 * s, 0.01) - cost(s, 0.01):.4f} bit; "
      f"to the same amount: {cost(2 * s, 0.005) - cost(s, 0.01):.4f} bits")

print("4. Only which doubling it is in, from 2^m to 2^(m + 1), against Elias's gamma code of m + 1")
for m in (3, 10, 40, 300):
    share = atan2(2.0 ** m, 1 + 2.0 ** (2 * m + 1)) / (pi / 2)
    print(f"   m = {m}: {-log2(share):.2f} bits; {2 * (m + 1).bit_length() - 1}")

print("5. Other laws, by Lindstrom's formula (2019, eq. 17): -log2(s p(s)), p the density on 0 to no end")
laws = {"two buckets, 1/(1+s)^2": lambda s: 1 / (1 + s) ** 2,
        "the Cauchy, 2/(pi(1+s^2))": lambda s: 2 / (pi * (1 + s * s)),
        "a posit's, 1/2 then 1/(2s^2)": lambda s: 0.5 if s < 1 else 0.5 / (s * s)}
far = 2.0 ** 40
for name, p in laws.items():
    N = 200000                                    # the whole weight is 1: summed over 0 to 1 and, by s -> 1/s, past it
    whole = sum(p((i + 0.5) / N) + p(N / (i + 0.5)) * (N / (i + 0.5)) ** 2 for i in range(N)) / N
    print(f"   {name}: whole {whole:.6f}; at the nexus {-log2(p(1.0)):.2f} bits; far out log2(s) + {-log2(far * p(far)) - 40:.2f}")
