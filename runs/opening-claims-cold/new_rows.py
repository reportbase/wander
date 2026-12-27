"""What the rows added to the claims page on 27 December 2026 say, where the paper gave no script (plans/opening-claims-cold.md).

Run from the repository root:  python3 -I runs/opening-claims-cold/new_rows.py
Closed forms and exact counts; no draws and no data. Each heading names the claim.
"""
from fractions import Fraction as F
from math import atan, gcd, log, log2, pi, sin, cos, tan

import mpmath as mp

mp.mp.dps = 30


def h2(p):
    return 0.0 if p in (0, 1) else -(p * log2(p) + (1 - p) * log2(1 - p))


print("C4.12, an array of N laid by one tangent, x = tan(πk/N): the spacing at the ends of a bar that shows K at the "
      "middle's spacing, over the middle's")
for K, N in ((8, 50), (8, 500), (16, 50)):
    x = pi * K / (2 * N)
    k = N * atan(x) / pi
    e = 1e-6
    r = (tan(pi * (k + e) / N) - tan(pi * (k - e) / N)) / (tan(pi * e / N) - tan(-pi * e / N))
    print(f"   K = {K}, N = {N}: {r:.6f}, 1 + (πK/2N)² = {1 + x * x:.6f}")

print("C2.36, K slots of equal weight on the chord: the widest over the narrowest, in shares")
for K in (8, 16, 64):
    e = [tan(j * pi / (2 * K)) for j in range(K)]
    s = [t / (1 + t) for t in e] + [1.0]
    w = [b - a for a, b in zip(s, s[1:])]
    print(f"   K = {K}: {max(w) / min(w):.2f}")

print("C3.28, the first edge and the last, in thumbs")
for K in (8, 256):
    print(f"   K = {K}: {tan(pi / (2 * K)):.6f} and {1 / tan(pi / (2 * K)):.3f}; π/2K = {pi / (2 * K):.6f}, 2K/π = {2 * K / pi:.3f}")

print("C3.30, log₂ K = the bits the kept slot carries + the paint's lean, for shares spread evenly (density 1/(1 + s)²)")
for K in (2, 4, 8, 16):
    s = [tan(j * pi / (2 * K)) for j in range(K)]
    c = [t / (1 + t) for t in s] + [1.0]
    p = [b - a for a, b in zip(c, c[1:])]
    H = -sum(q * log2(q) for q in p)
    D = abs(sum(q * log2(K * q) for q in p))
    print(f"   K = {K}: {H:.4f} + {D:.4f} = {H + D:.4f}")
print(f"   and as K grows (ln(π/2) + π/2 − 2)/ln 2 = {(log(pi / 2) + pi / 2 - 2) / log(2):.4f}")

print("C3.31, a calibration (m, c) under g = (px + q)/(rx + s): the density's form at g(x) for the pivot and thumb g(m + ic)")
worst = 0
for m, c, p, q, r, s in ((0, 1, 1, 1, -1, 1), (2, 3, 2, 1, 1, 1), (-1, 2, 5, 3, 3, 2)):
    z = (p * mp.mpc(m, c) + q) / (r * mp.mpc(m, c) + s)
    for x in (mp.mpf("0.3"), mp.mpf(4), mp.mpf(-7)):
        g = (p * x + q) / (r * x + s)
        dg = mp.mpf(p * s - q * r) / (r * x + s) ** 2
        worst = max(worst, abs(z.imag * dg / ((g - z.real) ** 2 + z.imag ** 2) - mp.mpf(c) / ((x - m) ** 2 + c ** 2)))
print("   the largest difference under 1e-25:", worst < mp.mpf(10) ** -25)

print("C3.32, a thing d thumbs out is told to within a thumb by K = (π/2)(1 + d²) slots: the slot's width there")
for d in (3, 10, 100):
    K = pi / 2 * (1 + d * d)
    j = atan(d) * 2 * K / pi
    print(f"   d = {d}: K = {K:.1f}, {log2(K):.2f} bits, width {tan((j + .5) * pi / (2 * K)) - tan((j - .5) * pi / (2 * K)):.3f}")

print("C5.71, three members: the two that a handover lands together carry weights as t² to 1; what is told of which, the mean over the pair's density")
mean = mp.quad(lambda a: h2(float(mp.sin(a) ** 2)), [0, mp.pi / 8, mp.pi / 4, 3 * mp.pi / 8, mp.pi / 2]) / (mp.pi / 2)
print(f"   {float(mean):.5f} bits, 2 − 1/ln 2 = {2 - 1 / log(2):.5f}")
print("   t's own weight t²/(1 + t²)² and 1/t's, (1/t²)/(1 + 1/t²)², counted per unit of t, added, against 1/(1 + t²):",
      [str(t * t / (1 + t * t) ** 2 + (1 / t ** 2) / (1 + 1 / t ** 2) ** 2 / t ** 2 == 1 / (1 + t * t)) for t in (F(1, 3), F(2), F(7, 5))])

print("C6a.23, neighbours among the fractions from 0 to 1 to a height N, laid as slots: how far their bits fall short of equal slots'")
for N in (100, 400, 1600):
    a, b, c, d = 0, 1, 1, N
    M, S, C = 0, 0.0, 0.0
    while True:
        w = atan(1 / (b * d + a * c)) / (pi / 4)          # the map's weight between a/b and c/d, of the near half
        S += w * log2(w)
        l = 1 / (b * d)                                   # and as a length on the line of fractions
        C += l * log2(l)
        M += 1
        if (c, d) == (1, 1):
            break
        k = (N + b) // d
        a, b, c, d = c, d, k * c - a, k * d - b
    print(f"   N = {N}: {M} slots, 3N²/π² = {3 * N * N / pi ** 2:.0f}; {log2(M) + S:.5f} by the map, {log2(M) + C:.5f} by length")
z3 = float(mp.zeta(3))
own = (log(3 / pi ** 2) + 12 * z3 / pi ** 2) / log(2)
G = float(mp.catalan)
chord = (4 * G / pi - log(pi)) / log(2)
print(f"   the count's own (ln(3/π²) + 12ζ(3)/π²)/ln 2 = {own:.5f}, the chord's (4G/π − ln π)/ln 2 = {chord:.5f}, together {own + chord:.5f}")
