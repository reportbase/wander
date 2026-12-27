#!/usr/bin/env python3
"""The checks behind plans/section-2-cold.md, a cold reading of section 2 of Reads and Writes (26 Dec 2026).
Exact where it says exact (fractions or symbols), computed otherwise. Needs numpy, scipy and sympy. Seconds.
Run: python3 -I runs/section-2-cold/check.py"""
import math
import random
from fractions import Fraction as F

import numpy as np
import sympy as sp
from scipy import integrate, optimize, special, stats

pi = math.pi
s, x = sp.symbols("s x", positive=True)


def head(t):
    print("\n" + t)


print("Section 2, read cold: the points that a calculation settles")

head("1. Recombining, repeatable, no ratio left where it was, neither name preferred: is that the Cauchy alone?")
law = lambda a, b, al, be: (a + b + al * a * b) / (1 + be * a * b)
random.seed(2)
fail = tried = 0
for _ in range(3000):
    a, b, c = (F(random.randint(1, 40), random.randint(1, 40)) for _ in range(3))
    try:
        fail += law(law(a, b, 1, -1), c, 1, -1) != law(a, law(b, c, 1, -1), 1, -1)
        tried += 1
    except ZeroDivisionError:
        pass
print(f"   s + t + st over 1 - st: repeats in any grouping, {fail} failures in {tried} (exact);"
      f" its test alpha^2 + 4 beta = {1 - 4}, below zero")
al = sp.Integer(1)
f = 1 / (1 + s + s**2)
print("   its weight 1/(1 + s + s^2) is kept by the exchange:", sp.simplify(f.subs(s, 1 / s) / s**2 - f) == 0)
y = sp.symbols("y")
print("   the horizon composed with itself: this law", sp.limit((2 * y + y**2) / (1 - y**2), y, sp.oo),
      "; the turn", sp.limit(2 * y / (1 - y**2), y, sp.oo))
t = sp.simplify(law(s, sp.Integer(-2), 1, -1))
dbl = lambda v: (2 * v + v**2) / (1 - v**2)
print("   it leaves a pair too, s and s with -2:", sp.simplify(dbl(s) - dbl(t)) == 0, "; and its fractions stay fractions")

head("2. Does a proper total between the two ends mean a pair is left?")
print("   two buckets, 1/(1 + s)^2: home to the horizon totals", sp.integrate(1 / (1 + s)**2, (s, 0, sp.oo)),
      "; composed with itself, s goes to", sp.factor((2 * s + 2 * s**2) / (1 - s**2)), ", one to one: no pair")
print("   right round, negative ratios counted, its total has no bound (at -1)")

head("3. The lemniscate's nexus, and its fractions, in the ratio")
L = integrate.quad(lambda v: 1 / math.sqrt(1 + math.sin(v)**2), 0, pi / 2)[0]
u = lambda r: integrate.quad(lambda v: 1 / math.sqrt(1 + math.sin(v)**2), 0, math.asin(r))[0]
sl = lambda v: optimize.brentq(lambda r: u(r) - v, 0, 1, xtol=1e-14)
rat = lambda j, K: sl(L * j / K) / sl(L * (K - j) / K)
print(f"   total {L:.6f}; its height at the nexus {sl(L / 2):.6f}, the turn's {math.sin(pi / 4):.6f}: neither a fraction")
print("   its ratio at the nexus", round(rat(4, 8), 9), "; edges at K = 8", [round(rat(j, 8), 3) for j in (1, 2, 3, 4)])
print("   height 1/2 with itself: the lemniscate 4 sqrt(15)/17, the turn",
      sp.sin(2 * sp.asin(sp.Rational(1, 2))), ": neither a fraction")
r = sp.symbols("r", positive=True)
s2 = r**2 * (1 + r**2) / (1 - r**2)
R2 = 4 * r**2 * (1 - r**4) / (1 + r**4)**2
twice = R2 * (1 + R2) / (1 - R2)
print("   ratio s with itself, squared, is 4s^2((1 + s^2)^2 + 4s^2)/((1 - s^2)^2 (1 + s^2)^2) (exact):",
      sp.simplify(twice - 4 * s2 * ((1 + s2)**2 + 4 * s2) / ((1 - s2)**2 * (1 + s2)**2)) == 0)
v = F(1, 4)
print("   ratio 1/2 with itself, squared:", 4 * v * ((1 + v)**2 + 4 * v) / ((1 - v)**2 * (1 + v)**2),
      "= (4 sqrt(41)/15)^2; the turn gives 4/3")
hit = [(p, q) for q in range(1, 500) for p in range(1, 500) if math.gcd(p, q) == 1
       and math.isqrt(p**4 + 6 * p * p * q * q + q**4)**2 == p**4 + 6 * p * p * q * q + q**4]
print("   ratios p/q whose double is a fraction (p^4 + 6p^2q^2 + q^4 a square), p and q under 500:", len(hit))

head("4. A pendulum's edge a quarter of the way: the turn's 0.4142, the cube's 0.3646")
for deg in (10, 30, 60, 90, 150):
    m = math.sin(math.radians(deg) / 2)**2
    q = special.ellipk(m)
    e = lambda w: special.ellipj(w, m)
    k = math.sqrt(m)
    ang = 2 * math.asin(k * e(q / 4)[0]) / (2 * math.asin(k * e(3 * q / 4)[0]))
    print(f"   {deg:3} degrees each way: by its angle {ang:.4f}, by the sine of half its angle, the older run's,"
          f" {e(q / 4)[0] / e(3 * q / 4)[0]:.4f}, by its rate {e(3 * q / 4)[1] / e(q / 4)[1]:.4f}")

head("5. The chord")
g = lambda a: 1 / (a * a + (1 - a)**2)


def gauss(h, lo, hi, n):
    p, w = np.polynomial.legendre.leggauss(n)
    return (hi - lo) / 2 * float(np.sum(w * h(lo + (hi - lo) * (p + 1) / 2)))


print("   its total by 20 points, off by", f"{abs(gauss(g, 0, 1, 20) - pi / 2):.0e}", "; the arc halved, by 40, off by",
      round(pi / 2 - gauss(lambda p: 1 / np.sqrt(1 - p * p), -1, 1, 40) / 2, 4), "which is",
      round(1 - gauss(lambda p: 1 / np.sqrt(1 - p * p), -1, 1, 40) / pi, 4), "of it")
sh = [2.0**n / (1 + 2.0**n) for n in range(8)]
d = np.diff(sh)
print("   doublings of b/a: each takes of the one before", [round(float(z), 2) for z in d[1:] / d[:-1]])
print("   per unit of ln s the density is", sp.simplify((s / (1 + s**2)).subs(s, sp.exp(x)).rewrite(sp.cosh)),
      "; half as high at ln s =", round(math.acosh(2), 3), "; Jeffreys's, in the log-odds of its own share, at", round(2 * math.acosh(2), 3))

head("6. The one that lands on T(s): does an uneven weight always lean?")
h = lambda w: 1 + (0.5 * math.sin(8 * w) if w < pi / 4 else 0)
print("   a weight the exchange does not keep, its median at the nexus:",
      round(integrate.quad(h, 0, pi / 4)[0], 6), round(integrate.quad(h, pi / 4, pi / 2)[0], 6),
      "; which of the two, over all, is even; at one place", round(h(.1) / (h(.1) + h(.1 + pi / 4)), 3))

head("7. Members in directions: are they independent of one another?")
z = abs(np.random.default_rng(3).standard_normal((400000, 3)))
z /= np.linalg.norm(z, axis=1)[:, None]
print("   a's part against c's, correlation", round(float(np.corrcoef(z[:, 0], z[:, 2])[0, 1]), 3),
      "; b/a against c's part", round(float(np.corrcoef(np.arctan2(z[:, 1], z[:, 0]), z[:, 2])[0, 1]), 3))

head("8. Three alike on the ball, alpha = 2 cos l")
for deg in (60, 90, 120):
    print(f"   {deg} degrees: alpha {2 * math.cos(math.radians(deg)):+.0f}; of a read's round (180 degrees)"
          f" {F(deg, 180)}, of the relation's own whole round {F(deg, 360)}")

head("9. The pair, with the signs kept and read back")
rel = lambda a, b: (a + b) / (1 - a * b)
back = lambda a: -1 / a if a < 0 else a
two = lambda a: rel(a, a)
print("   signs kept: 1/2 and -2 land on", two(F(1, 2)), two(F(-2)), "; 3 and -1/3 on", two(F(3)), two(F(-1, 3)))
print("   read back: -2 is", back(F(-2)), "; 1/2 and 3 land on", back(two(F(1, 2))), back(two(F(3))),
      ": another pair, a nexus apart, and the same bit")

head("10. K places on the read about c alone, for one K: is the pair's law the Cauchy?")
wave = lambda w: w + math.sin(8 * w) / 16
at = optimize.brentq(lambda w: wave(w) - wave(pi / 2) / 8, 0, pi / 4)
print(f"   even weight times 1 + cos(8 angle)/2, kept by the K = 2 step: an eighth of it ends at {math.tan(at):.3f},"
      f" the Cauchy's at {math.tan(pi / 16):.3f}")

head("11. K slots on the chord, the widest to the narrowest")
share = lambda w: math.sin(w) / (math.sin(w) + math.cos(w))
for K in (8, 16, 64):
    wd = np.diff([share(pi / 2 * j / K) for j in range(K + 1)])
    print(f"   a read of K = {K}: {wd.max() / wd.min():.2f}")


def look(c, K):
    e = np.linspace(c - pi / 8, c + pi / 8, K + 1)
    un = lambda w: share(w) if w >= 0 else share(w + pi / 2) - 1
    wd = np.diff([un(w) for w in e])
    return wd.max() / wd.min()


print(f"   a look of half: at the nexus, K = 8, {look(pi / 4, 8):.2f}; K = 16, centred on the join {look(0, 16):.2f},"
      f" 14 degrees off it {look(math.radians(14), 16):.2f}")

head("12. Numbers of the section found right")
print("   middles for 3, 4 and 20 facings", [round(float(math.sqrt(n - 1) / stats.t.ppf(.75, n - 1)), 3) for n in (3, 4, 20)])
print("   half of all ratios, 2 against 2 and 64 against 64",
      [[round(float(q), 2) for q in np.sqrt(stats.f.ppf([.25, .75], k, k))] for k in (2, 64)])
pa = integrate.quad(lambda w: math.atan2(1, math.cos(w)), 0, pi / 4)[0] / (pi / 4) / (pi / 2)
print("   b and c packaged as one: a the greatest", round(pa, 3), ", b and c", round((1 - pa) / 2, 3))
print("   totals for 2, 3, 4 and 5 members over pi/2",
      [round(float(2 * pi**(n / 2) / special.gamma(n / 2) / 2**n / (pi / 2)), 6) for n in (2, 3, 4, 5)])
