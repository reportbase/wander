#!/usr/bin/env python3
"""Why there should be no gap: the exact parts. See plans/why-no-gap.md. A few seconds, whole numbers and fractions
only, but for offering fractions to try and
setting a share beside the arctangent.   python3 -I runs/why-no-gap/check.py"""
from fractions import Fraction as F
from math import atan, pi, isqrt, tan
import random
random.seed(1)

print("A  The ways whose ratio is a fraction: what reads of them leave, and what they lack")
# A read at K = 2 leaves the side of home, and the handover lays the kept place over the whole: s -> 2s/(1 - s^2).
def bits(p, q, n):
    out = []
    for _ in range(n):                       # home at 0, places 0..1/2 (s >= 0) and 1/2..1 (s < 0) of the way round
        out.append(0 if p * q >= 0 and not (q == 0) else 1)
        p, q = 2 * p * q, q * q - p * p
    return out
# (the way round is the arctangent over pi, so the row of bits is the place's own, had with no arctangent)
n = 10
seen = set()                                 # a fraction is offered near the middle of each place, then read exactly
for j in range(2 ** n):
    f = F(tan(pi * (j + 0.5) / 2 ** n)).limit_denominator(10 ** 4)
    seen.add(tuple(bits(f.numerator, f.denominator, n)))
print(f"   every record of {n} reads at K = 2, all {2**n} of them, is left by some fraction: {len(seen) == 2**n}")
# half way from home to the nexus: s with 2s/(1 - s^2) = 1, s = root 2 less 1. No fraction; fractions close on it.
lo, hi = F(0), F(1)
steps = 0
while hi - lo > F(1, 10 ** 30):
    m = (lo + hi) / 2
    assert m * m + 2 * m != 1
    lo, hi = (m, hi) if m * m + 2 * m < 1 else (lo, m)
    steps += 1
print(f"   {steps} kept places, each within the last, both ends fractions, close on the root of 2 less 1, "
      f"which is none: {isqrt(2*10**40)**2 != 2*10**40}")

print("B  The shares are had with the gaps in")
worst = 0
for _ in range(200):
    q = random.randint(1, 40); p = random.randint(0, 5 * q)
    b = bits(p, q, 12)
    share = sum(x / 2 ** (i + 1) for i, x in enumerate(b))
    worst = max(worst, abs(share - atan(p / q) / pi))
print(f"   200 fractions, 12 reads each, sides alone: the share up to each agrees with the Cauchy's to {worst:.1e}, "
      f"a last place being {1/2**12:.1e}")

print("C  Counted off, the places can be shut into slots that weigh less than the whole")
def listing(N):                              # places round the ring, as fractions of the way round, each once
    out, q = [], 1
    while len(out) < N:
        out += [F(p, q) for p in range(q) if F(p, q).denominator == q]; q += 1
    return out[:N]
N = 400
L = listing(N)
slots = [(x - F(1, 2 ** (i + 3)), x + F(1, 2 ** (i + 3))) for i, x in enumerate(L)]   # weights 1/4, 1/8, 1/16, ...
print(f"   the first {N} places, slots of 1/4, 1/8, 1/16 and on: in all under one half: "
      f"{sum(b - a for a, b in slots) < F(1, 2)}")
iv = []
for a, b in slots:
    for k in (-1, 0, 1):
        c, d = max(a + k, F(0)), min(b + k, F(1))
        if c < d: iv.append((c, d))
iv.sort(); cov, free, end = F(0), [], F(0)
for a, b in iv:
    if a > end: free.append((end, a)); end = a
    if b > end: cov += b - end; end = b
if end < 1: free.append((end, F(1)))
print(f"   on a ring with no gap they leave {len(free)} pieces bare, {float(1 - cov):.3f} of the whole, "
      f"at least one half: {1 - cov >= F(1, 2)}")

print("D  A move that is no fraction's, had from moves that are")
# turns by fractions closing on the eighth turn: done eight times, how far from home
def rel(s, t): return (s + t) / (1 - s * t)
p, q = 0, 1
row = []
for _ in range(6):
    p, q = q, 2 * q + p                      # 1/2, 2/5, 5/12, ... to root 2 less 1
    s = F(p, q); h = s
    for _ in range(3): h = rel(h, s)         # four of them should be the horizon: 1/h goes to 0
    row.append(abs(float(1 / h)) if h else None)
print("   four steps of 1/2, 2/5, 5/12, ... miss what lies across by", ", ".join(f"{x:.1e}" for x in row))
