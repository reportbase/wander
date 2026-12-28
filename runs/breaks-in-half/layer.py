"""A stiff layer drawn out lengthwise by something softer, for the page breaks-in-half.html; section 15a's "A layer that breaks" (C5.40).
Beside runs/halving-world/check.py and runs/section-15a-cold/check.py, whose claim this is. Made-up layers: what follows from the mechanics put in, no evidence about the world.
The pull at a place grows with how far it is from the piece's nearer end, up to a reach R, past which it is level. The drag D rises, and a piece parts where D x pull first meets the strength.
Run: python3 -I runs/breaks-in-half/layer.py   (seed 59)
"""
from fractions import Fraction as F
from math import log, log2
from statistics import mean, median
import random
R = random.Random(59); N = 2048
def strength(k):
    """k None: alike all along, but for one part in 10^9 to settle a tie; else spread by Weibull's law of modulus k"""
    return [1 + 1e-9 * R.random() if k is None else (-log(1 - R.random())) ** (1 / k) for _ in range(N + 1)]
def breaks(S, reach, most, lo=0, hi=N, d0=0., out=None):
    """every break as (drag, lo, where, hi), a piece's own two parts after it"""
    out = [] if out is None else out
    if hi - lo < 2: return out
    d, x = min((S[i] / min(i - lo, hi - i, reach) * N, i) for i in range(lo + 1, hi)); d = max(d, d0)
    if d <= most: out.append((d, lo, x, hi)); breaks(S, reach, most, lo, x, d, out); breaks(S, reach, most, x, hi, d, out)
    return out
B = breaks(strength(None), N, 100)
print("short, alike: every break at its piece's middle:", all(2 * x == lo + hi for _, lo, x, hi in B), "| pieces", len(B) + 1, "| drag asked, a halving each:", sorted({round(b[0]) for b in B}))
print("   home's step the next places' width at every act, for every grain:", all(F(abs((lo + x) - (lo + hi)), 2) == F(x - lo, 2) for _, lo, x, hi in B))
def told(B):
    """where in its piece each break falls, by the piece's length, and the bits a grain's act leaves"""
    e = lambda u: -(u * log2(u) + (1 - u) * log2(1 - u)); L = [(hi - lo, (x - lo) / (hi - lo)) for _, lo, x, hi in B]
    return L, sum(n * e(u) for n, u in L) / sum(n for n, _ in L)
for name, k, reach in (("short, flaws", 10, N), ("long, alike", None, N // 16), ("long, flaws", 10, N // 16)):
    A = [told(breaks(strength(k), reach, 100)) for _ in range(40)]; big = [abs(u - .5) for L, _ in A for n, u in L if n > 2 * N // 16]; small = [abs(u - .5) for L, _ in A for n, u in L if n <= 2 * N // 16]
    print(f"{name}: off its piece's middle, of the piece: {mean(big):.3f} in pieces over an eighth long, {mean(small):.3f} in shorter ones; {mean(b for _, b in A):.3f} bits an act")
print("a break anywhere alike: 0.250 off, 0.721 bits")
