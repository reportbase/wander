# The cancellation proposition in Reads and Writes (11 Dec 2026, A of the v59 review):
# a set of faces w(n.u) sums to a faceless W(u) exactly when the orientations average every
# spherical harmonic of degree l to zero for each l >= 1 where w's Legendre coefficient c_l != 0
# (Funk-Hecke). Here: c_l for the spin face ((1+x)/2)^m, m = 1..6, and for Lambert's max(0, x).
from sympy import symbols, integrate, legendre, Rational, Piecewise, simplify
x = symbols('x')
def c(f, l, a=-1):
    return simplify(Rational(2*l+1, 2) * integrate(f * legendre(l, x), (x, a, 1)))
print("spin face ((1+x)/2)^m: Legendre coefficients c_0..c_8")
for m in range(1, 7):
    cs = [c(((1 + x) / 2) ** m, l) for l in range(9)]
    nz = [l for l, v in enumerate(cs) if v != 0]
    print(f" m={m} (spin j={Rational(m,2)}):", cs, " nonzero l:", nz)
print("Lambert max(0,x): c_0..c_12 (integral over x in [0,1])")
cs = [Rational(2*l+1, 2) * integrate(x * legendre(l, x), (x, 0, 1)) for l in range(13)]
print(" ", cs)
print("  nonzero l:", [l for l, v in enumerate(cs) if v != 0])
# Approximate case: Lambert faces on the regular solids' vertices (t-designs, t = 2, 3, 3, 5, 5),
# W(u) = sum max(0, n_i.u) over 200,000 directions u; the spread (max - min)/mean is the face left over.
import numpy as np
g = (1 + 5 ** 0.5) / 2
def norm(a): a = np.array(a, float); return a / np.linalg.norm(a, axis=1)[:, None]
from itertools import product
cube = norm(list(product([-1, 1], repeat=3)))
octa = norm([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]])
tetra = norm([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
ico = norm([p for a in (-1, 1) for b in (-g, g) for p in ([0, a, b], [a, b, 0], [b, 0, a])])
dod = norm(list(cube) + [p for a in (-1, 1) for b in (-1, 1) for p in ([0, a/g, b*g], [a/g, b*g, 0], [b*g, 0, a/g])])
rng = np.random.default_rng(1); u = rng.normal(size=(200000, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
print("Lambert faces max(0, n.u), spread of W over 200,000 directions:")
for name, S, t in [("tetrahedron", tetra, 2), ("octahedron", octa, 3), ("cube", cube, 3), ("icosahedron", ico, 5), ("dodecahedron", dod, 5)]:
    W = np.maximum(0, u @ S.T).sum(1)
    print(f"  {name:12s} N={len(S):2d} t={t}: mean {W.mean():.4f} (N/4 = {len(S)/4:.4f}), (max - min)/mean = {(W.max()-W.min())/W.mean():.4f}")
for name, S in [("tetrahedron", tetra), ("octahedron", octa), ("cube", cube), ("icosahedron", ico), ("dodecahedron", dod)]:
    for m in (1, 2, 4, 6):
        W = (((1 + u @ S.T) / 2) ** m).sum(1)
        print(f"  spin face m={m} on {name:12s}: (max - min)/mean = {(W.max()-W.min())/W.mean():.2e}")
