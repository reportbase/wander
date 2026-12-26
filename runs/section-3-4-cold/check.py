"""The figures behind the repairs of 26 December 2026 to *Reads and Writes* sections 3 and 4 (plans/section-3-4-cold.md).
Mathematics alone; no evidence about the world.  Run: python3 -I runs/section-3-4-cold/check.py   (some seconds)"""
from math import pi, sin, cos, tan, log2, lgamma, exp, log, sqrt
from statistics import NormalDist
import random

print("1. two counts of n parts, a slot of the turn apart about the nexus: how often the larger count is the right one")
def pmf(n, p): return [exp(lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) + k*log(p) + (n - k)*log(1 - p)) for k in range(n + 1)]
def right(n, K):
    h = pi/(4*K); a, b = pmf(n, sin(pi/4 - h)**2), pmf(n, sin(pi/4 + h)**2); up = r = 0.0
    for x, y in zip(a, b): r += y*(up + x/2); up += x
    return r
z = NormalDist().inv_cdf(0.75); c = pi/(sqrt(2)*z)
for n in (256, 1024, 4096): print(f"   n = {n}: " + ", ".join(f"K = {k:.2f} sqrt n right {right(n, k*sqrt(n)):.4f}" for k in (c/2, pi, c)))
print(f"   three times in four at K = {c:.4f} sqrt n, which is pi/(sqrt 2 z_0.75); the 1.6468 given before is half of it")

print("2. the wave of 8 laid on the law, 1 + cos(16x)/2: the turns by one K-th of the way that keep it")
f = lambda x: 1 + cos(16*x)/2
print("   K = 2 to 64, at:", [K for K in range(2, 65) if all(abs(f(j/50 + pi/(2*K)) - f(j/50)) < 1e-9 for j in range(200))],
      "; a whole quarter turn keeps it:", all(abs(f(j/50 + pi/2) - f(j/50)) < 1e-9 for j in range(200)))

print("3. m lumped parts read at their own K: how often the whole falls in another slot")
rng = random.Random(3426)
def wrong(K, m, T=40000):
    w = 0
    for _ in range(T):
        ts = [rng.random()*K for _ in range(m)]                    # turns, in slots; the middle of its slot is int(t) + 1/2
        true, lump = sum(ts), sum(int(t) + .5 for t in ts)
        o = (m - 1)*K/2                                            # the turns are counted from the middle, as aggregate.py does
        w += int((true - o) % K) != int((lump - o) % K)
    return w/T
for K in (8, 64): print(f"   K = {K}: " + ", ".join(f"m = {m}: {wrong(K, m, 40000 if m < 10 else 12000):.2f}" for m in (2, 3, 4, 5, 6, 7, 8, 9, 16, 64)))

print("4. an array of N on a bar K buttons wide, laid by tangents: the spacing at the bar's ends over the middle's, 1 + (pi K/2N)^2")
for K, N in ((21, 22), (21, 1000)): print(f"   K = {K}, N = {N}: {1 + (pi*K/(2*N))**2:.4f}")

print("5. K = log2 n: n times the loss,", ", ".join(f"n = {n}: {n*(1 - (sin(x := pi/(2*log2(n)))/x)**2):.0f}" for n in (10**6, 2**20)))
print("6. the stage's halves under 2/(1 + s)^3: shares 3/4 and 1/4, so", round(-(.75*log2(.75) + .25*log2(.25)), 3), "of a bit; the paint's own halves, 1")
print("7. the Cauchy per unit of the chord: 1 at home,", 1/(.5**2 + .5**2), "at the nexus; per unit of s: 1 at home, 0.5 at the nexus")
print("8. slots slid by a relation t of j K-ths of the way land on slots; t composed K times is j quarter turns, so home or the horizon, both met:",
      sorted({('home', 'the horizon')[j % 2] for j in range(1, 9)}))
