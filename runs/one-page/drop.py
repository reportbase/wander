"""The model on one page: what is left when one of the things put in is dropped or changed. Exact or to rounding.
Nothing here is evidence about the world."""
import sympy as sp
from math import atan, log, pi, sin, sqrt, tan

print("1. Places alike, and closed, but not by a renaming alone: 1/(1 + alpha s + s^2), alpha above -2")
s = sp.symbols("s", positive=True)
def F(al, x):
    """The weight from home to x, in closed form."""
    if abs(al) < 2:
        d = sqrt(4 - al*al)
        return 2/d*(atan((2*x + al)/d) - atan(al/d))
    if al == 2:
        return x/(1 + x)
    d = sqrt(al*al - 4)
    return (log((2*x + al - d)/(2*x + al + d)) - log((al - d)/(al + d)))/d
def edges(al, K):
    """The K equal-weight edges, home to the horizon: half the weight lies below s = 1, by the exchange."""
    out = []
    for j in range(1, K):
        lo, hi = 0.0, 1e6
        for _ in range(200):
            m = (lo + hi)/2
            lo, hi = (m, hi) if F(al, m) < 2*F(al, 1)*j/K else (lo, m)
        out.append((lo + hi)/2)
    return out
def whole(al, K):
    """K like steps as one mixture, scaled so that all a goes to (0, 1). The step: (a, b) -> (a - e b, e a + (1 + al e) b)."""
    e = edges(al, K)[0]; M = [[1.0, 0.0], [0.0, 1.0]]
    for _ in range(K):
        M = [[M[0][j] - e*M[1][j] for j in (0, 1)], [e*M[0][j] + (1 + al*e)*M[1][j] for j in (0, 1)]]
    return [[round(M[i][j]/M[1][0], 9) + 0.0 for j in (0, 1)] for i in (0, 1)]
for al in (-1, 0, 1, 2, 3):
    kind = "a turn" if abs(al) < 2 else ("adding: one place kept, at a = -b" if al == 2 else "a boost: two places kept, outside")
    e = edges(al, 4)
    W4 = [whole(al, K) for K in (2, 4, 8)]; assert W4[0] == W4[1] == W4[2]; m = W4[1]
    print(f"   alpha = {al:+d}: {kind}; edges at K = 4: " + ", ".join(f"{x:.4f}" for x in e)
          + f"; K steps take (a, b) to ({m[0][0]:g} a {m[0][1]:+g} b, {m[1][0]:g} a {m[1][1]:+g} b)" + (": a renaming" if al == 0 else "")
          + f"; per unit of the chord, 1 at home and {sp.Rational(4, 2+al)} at the nexus")
b = sp.symbols("b", positive=True)
flat = sp.simplify((1/(1+s)**2).subs(s, b/(1-b))*sp.diff(b/(1-b), b))
print("   alpha = 2 on the chord, per unit of b with a + b = 1:", flat, "(flat: two buckets, one filled from the other)")

print("   each closes into a ring of K even places if what lies past the horizon is put back at home by undoing the K steps;")
print("   only at alpha = 0 is that putting back a change of names, (a, b) to (b, -a), and no mixing of a with b")

print()
print("2. One K only: a density that agrees with the Cauchy at some K and not at others")
print("   in the turn's own share, 1 + cos(16 x)/2 for x from 0 to pi/2; the exchange keeps it")
W = lambda x, y: (y-x) + 0.5*(sin(16*y)-sin(16*x))/16
for K in (2, 3, 4, 5, 8, 16):
    d = max(abs(W(j*pi/2/K, (j+1)*pi/2/K)/(pi/2) - 1/K) for j in range(K))
    print(f"   K = {K:2d}: the Cauchy's slots hold 1/K each to within {d:.6f}" + ("  same" if d < 1e-12 else "  parted"))

print()
print("3. One name preferred: a thumb of t, the edges t times the Cauchy's, and the exchange lost")
for t in (sp.Integer(1), sp.Integer(2), sp.Rational(1, 3)):
    print(f"   t = {t}: the middle edge at K = 2 is s = {t}; with the names swapped it is {1/t}")

print()
print("4. Mixture dropped: s^k in place of s, for a pair; joined, alike by its own rule, and kept by the exchange")
for k in (sp.Rational(1, 2), sp.Integer(1), sp.Integer(2)):
    ed = [tan(j*pi/8)**(1/float(k)) for j in (1, 2, 3)]
    dens = k*s**(k-1)/(1+s**(2*k))
    print(f"   k = {k}: edges at K = 4: " + ", ".join(f"{x:.4f}" for x in ed) + f"; density at home {sp.limit(dens, s, 0, '+')}")
