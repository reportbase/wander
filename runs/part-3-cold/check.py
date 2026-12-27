#!/usr/bin/env python3
"""Part III of Reads and Writes, read cold: the calculations behind the list in plans/part-3-cold.md.

27 December 2026 (Tom: "yes, read Part III cold"). Each part answers one or more points of the list, which names it by
its number in brackets. Nothing here is a test of the world: it asks whether sentences of sections 12 to 16 and the
Closing are true as they stand.

    python3 -I runs/part-3-cold/check.py > runs/part-3-cold/check.txt        (a few seconds; numpy, scipy)
"""
import cmath
import math
from fractions import Fraction as F

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq


def head(n, s):
    print(f"\n[{n}] {s}")


head(1, "where a row of N masses parts from its smear: one number, or one for each layout?")
layouts = [("ACT's own", -3, 5, 1, 1.5), ("deeper", -3, 5, 2, 1.5), ("read from higher", -3, 5, 1, 4),
           ("short", -1, 3, .5, 1), ("far end on the left", -10, 2, 1, 1.5), ("long", 0, 20, 1, 1)]
for name, l1, l2, c, d in layouts:
    e = l2 if abs(l2) >= abs(l1) else l1
    z = complex(e, c)
    du = (2j * d / (z * z + d * d)).conjugate()
    part = lambda k: abs(k * (l2 - l1) * du / 2 / cmath.sinh(k * (l2 - l1) * du / 2) - 1) - 1
    ks = np.arange(.05, 80, .05)
    i = next(i for i in range(len(ks) - 1) if part(ks[i]) < 0 <= part(ks[i + 1]))
    print(f"    {name:20s} K = {brentq(part, ks[i], ks[i + 1]):8.4f} N")
print(f"    for a real x, |x/sinh x - 1| at x = 1, 5, 20: {', '.join(f'{1 - x / math.sinh(x):.6f}' for x in (1, 5, 20))}, never 1")

head(2, "a weight the exchange leaves alone, with a mean: ln s spread as a bell about 0")
g = lambda s: math.exp(-math.log(s) ** 2 / 2) / (s * math.sqrt(2 * math.pi))
print(f"    w(1/s)/s^2 over w(s) at s = 0.3, 2, 7: {', '.join(f'{g(1 / s) / s ** 2 / g(s):.12f}' for s in (.3, 2, 7))}")
print(f"    its median {'1' if abs(quad(g, 0, 1)[0] - .5) < 1e-9 else '?'}, its mean {quad(lambda t: math.exp(t - t * t / 2) / math.sqrt(2 * math.pi), -40, 40)[0]:.4f}")
print("    with any density at home, the far side falls as that density over s^2, and then there is no mean")

head(3, "three bits at 0.1757 bits a read")
print(f"    3/0.1757 = {3 / .1757:.2f} reads, so 18 and not 17")

head(4, "an edge of M slots under the K-fold: does it come back?")
for K, M in ((2, 7), (2, 6), (10, 7), (3, 8)):
    back, never = {}, 0
    for j in range(1, 2 * M):
        x = y = F(j, 2 * M)                     # an edge's place round the ring, home at 0 and the horizon at 1/2
        seen, n = set(), 0
        while True:
            y = K * y % 1
            n += 1
            if y == x:
                back[n] = back.get(n, 0) + 1
                break
            if y in seen:
                never += 1
                break
            seen.add(y)
    print(f"    K = {K:2d}, M = {M}: edges back after {', '.join(f'{a} passes ({b} of them)' for a, b in sorted(back.items())) or 'none'}; never back {never}")

head(5, "laws the handover h = (s - 1/s)/2 keeps besides the Cauchy, with no density")
r = 1 / math.sqrt(3)
h = lambda s: (s - 1 / s) / 2
print(f"    h(1/sqrt 3) = {h(r):.6f} and h(-1/sqrt 3) = {h(-r):.6f}: half at each stays so for ever, and is no Cauchy")

head(6, "slopes that are fractions, with a share of the turn that is a fraction too")
print("    0 has the share 0 and 1 has the share 1/2; Niven's theorem allows no other but the horizon")

head(7, "the lean of a ratio of two totals of d squares, F(d, d), from the Cauchy, in bits")
cau = lambda s: 2 / math.pi / (1 + s * s)
for d in (1, 2, 3, 4):
    B = math.gamma(d / 2) ** 2 / math.gamma(d)
    f = lambda s: s ** (d / 2 - 1) / ((1 + s) ** d * B)
    ln = lambda u: f(math.exp(u)) * math.exp(u)
    whole = sum(quad(lambda u: ln(u) * math.log2(f(math.exp(u)) / cau(math.exp(u))), *ab, limit=400)[0] for ab in ((-60, 0), (0, 60)))
    out = []
    for N in (4, 256):
        e = [-80] + [math.log(math.tan(j * math.pi / 2 / N)) for j in range(1, N)] + [80]
        out.append(sum(p * math.log2(p * N) for p in (quad(ln, a, b, limit=200)[0] for a, b in zip(e, e[1:])) if p > 0))
    print(f"    d = {d}: four slots {out[0]:.4f}, 256 slots {out[1]:.4f}, no slots {whole:.4f}")

head(8, "the primes below 100 that divide some a^2 + t^2, for a thumb t; those dividing t^2 left out")
primes = [p for p in range(3, 100) if all(p % q for q in range(2, p))]
for name, t2 in (("t = 1", 1), ("t = 2", 4), ("t = 3", 9), ("t = root 3", 3), ("t = root 2", 2)):
    print(f"    {name:11s} {', '.join(str(p) for p in primes if t2 % p and any((a * a + t2) % p == 0 for a in range(p)))}")

head(9, "two relations in lowest terms, neither an exact point, that give a prime's ratio")
for (a, b), (c, d) in (((3, 1), (7, 1)), ((3, 2), (8, -1))):
    x, y = a * c - b * d, a * d + b * c
    n = math.gcd(x, y)
    print(f"    {b}/{a} and {d}/{c} give ({x}, {y}), norm {x * x + y * y}; with {n} taken out ({x // n}, {y // n}), norm {(x * x + y * y) // n ** 2}")

head(10, "where a relation of three members carries the legs, turning v to q v q*")
def mul(p, q):
    a, b, c, d = p
    e, f, g, i = q
    return a * e - b * f - c * g - d * i, a * f + b * e + c * i - d * g, a * g - b * i + c * e + d * f, a * i + b * g - c * f + d * e
for q in ((F(1, 2),) * 4, (1, 1, 1, 0)):
    n = sum(x * x for x in q)
    legs = [mul(mul(q, (0, *v)), (q[0], -q[1], -q[2], -q[3]))[1:] for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    print(f"    ({q[0]}; {q[1]}, {q[2]}, {q[3]}): " + "; ".join(f"{m} to ({', '.join(str(F(x) / n) for x in leg)})" for m, leg in zip("abc", legs)))

head(11, "the product of the densities along the handover's orbit, against U^2(1 + u^2)/(L^2 u^2(1 + U^2)), L = 256")
u = .37 / 256
orb = [u]
for _ in range(8):
    orb.append(2 * orb[-1] / (1 - orb[-1] ** 2))
prod = math.prod(1 / (1 + x * x) for x in orb[:8])
for name, U in (("U the last place read from", orb[7]), ("U one step past it", orb[8])):
    print(f"    {name:27s} {U * U * (1 + u * u) / (256 ** 2 * u * u * (1 + U * U)):.6f} against {prod:.6f}")
