"""HTT predictions, from the continuum laws alone: no lattice point is counted here.

Directions of points in the positive octant under a norm cutoff ||x|| <= N have, on the simplex
w = x/(x1+x2+x3), density proportional to ||w||^-3 (the cone's volume).  Every statistic below is
scale-free, so it is an integral of that density.  Checks against closed forms are printed beside.
The product's leading term and the heuristic first-order term are worked out in the plan; their
numbers are printed here.
"""
import math
from mpmath import mp, mpf, quad, sqrt, findroot, zeta, euler, diff, pi

mp.dps = 30
NORMS = {
    'sum':    lambda a, b, c: a + b + c,
    'length': lambda a, b, c: sqrt(a*a + b*b + c*c),
    'larger': lambda a, b, c: max(a, b, c),
}

def dens(norm, w1, w2):
    w3 = 1 - w1 - w2
    return NORMS[norm](w1, w2, w3) ** -3

def mass(norm, w1lo, w1hi, w2range=None):
    """Integral of the density over w1 in [w1lo, w1hi], w2 in [0, 1-w1] (or a sub-range)."""
    def inner(w1):
        lo, hi = (mpf(0), 1 - w1) if w2range is None else w2range(w1)
        if hi <= lo:
            return mpf(0)
        pts = [lo, hi]
        # the larger-norm density has kinks where two coordinates tie; split there
        for p in [(1 - w1) / 2, w1, 1 - 2 * w1]:
            if lo < p < hi:
                pts.insert(-1, p)
        pts = sorted(pts)
        return quad(lambda w2: dens(norm, w1, w2), pts)
    pts = [w1lo, w1hi]
    for p in [mpf(1)/3, mpf(1)/2, 1 / (1 + sqrt(2))]:  # the last: where the cone a^2 = b^2 + c^2 begins
        if w1lo < p < w1hi:
            pts.insert(-1, p)
    return quad(inner, sorted(pts))

def cone(w1):
    # w2 range with w2^2 + (1-w1-w2)^2 <= w1^2, i.e. a1 >= sqrt(a2^2 + a3^2)
    r = 1 - w1
    disc = 2 * w1 * w1 - r * r  # from 2 w2^2 - 2 r w2 + r^2 - w1^2 <= 0
    if disc <= 0:
        return (mpf(0), mpf(0))
    s = sqrt(disc)
    return (max(mpf(0), (r - s) / 2), min(r, (r + s) / 2))

out = []
for n in NORMS:
    tot = mass(n, mpf(0), mpf(1))
    s4 = mass(n, mpf(1)/2, mpf(1)) / tot                # a >= b + c
    s3 = mass(n, mpf(0), mpf(1), cone) / tot            # a^2 >= b^2 + c^2
    med = findroot(lambda m: mass(n, mpf(0), m) / tot - mpf(1)/2, mpf('0.29'))  # median of a/(a+b+c)
    out.append((n, med, s3, s4))
    print(f"{n:7s} median a/(a+b+c) = {float(med):.8f}   P(a^2>=b^2+c^2) = {float(s3):.8f}   P(a>=b+c) = {float(s4):.8f}")

print()
print("closed-form checks:")
print(f"  sum    median 1-1/sqrt2 = {1-1/math.sqrt(2):.8f}, P(a>=b+c) 1/4")
print(f"  length P(a^2>=b^2+c^2) 1-1/sqrt2 = {1-1/math.sqrt(2):.8f}")
print(f"  larger P(a^2>=b^2+c^2) pi/12 = {math.pi/12:.8f}, P(a>=b+c) 1/6 = {1/6:.8f}")
print()
print("pair quartiles of b/a (each norm's 2D law, unchanged by a third party):")
print(f"  sum 1/3, 3;  length tan(pi/8) = {math.tan(math.pi/8):.8f}, {math.tan(3*math.pi/8):.8f};  larger 1/2, 2")
print()
q = 1 - 1 / math.sqrt(2)
delta = float(euler) - 0.5
r3 = float(diff(zeta, 3) / zeta(3))
print(f"product, leading: upper quartile of ln(b/a)/ln N -> 1 - 1/sqrt2 = {q:.8f}  (2D: 1/2)")
print(f"  delta = gamma - 1/2 = {delta:.8f};  zeta'(3)/zeta(3) = {r3:.8f}")
ca = 3 * delta
cp = 3 * delta - 3 * r3
print(f"  heuristic: all triples  q = {q:.6f} (1 + {ca:.6f}/ln N);  primitive q = {q:.6f} (1 + {cp:.6f}/ln N)")
for e in [5, 6, 7, 8]:
    L = e * math.log(10)
    print(f"    N = 1e{e}: all {q*(1+ca/L):.6f}   primitive {q*(1+cp/L):.6f}")

# The count of triples with abc <= N: D3(N) = N P2(ln N) + O(N^(1/2+)), P2 the residue of zeta(s)^3 N^s / s at s = 1:
# with zeta(s) = 1/(s-1) + gamma - gamma1 (s-1) + ..., P2(L) = L^2/2 + (3 gamma - 1) L + (1 - 3 gamma + 3 gamma^2 - 3 gamma1).
# Primitive triples: sum over d of mu(d) D3(N/d^3).
from mpmath import stieltjes, log
g, g1 = euler, stieltjes(1)
P2 = lambda L: L * L / 2 + (3 * g - 1) * L + (1 - 3 * g + 3 * g * g - 3 * g1)
def mu(n):
    r, k = 1, 2
    while k * k <= n:
        if n % k == 0:
            n //= k
            if n % k == 0:
                return 0
            r = -r
        k += 1
    return -r if n > 1 else r
print()
print(f"sum-of-cone check: sum P(a^2>=b^2+c^2) = 1 - ln 2 = {1 - math.log(2):.8f}")
print(f"count: P2(L) = L^2/2 + {float(3*g-1):.8f} L + {float(1-3*g+3*g*g-3*g1):.8f}   (gamma1 = {float(g1):.8f})")
for e in [5, 6, 7, 8]:
    N = mpf(10) ** e
    allc = N * P2(log(N))
    prim = sum(mu(d) * (N / d**3) * P2(log(N / d**3)) for d in range(1, int(N ** (mpf(1)/3)) + 1))
    print(f"    N = 1e{e}: all {float(allc):.6e}   primitive {float(prim):.6e}")
