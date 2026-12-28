"""How far off a tree is, from two sightings along a path: the miss, as a share of the distance, by how far apart the two places are.
Distances in paces, straight out from the path; each sighting slips by a bell of 2 degrees, the two apart from each other.
For the page tree-sights.html.  The law is section 9's "Parallax: the pivot moved" (C9.2) with the two slips a bell each and not in turn.
Run: python3 -I runs/two-sights/tree.py
"""
import numpy as np
E, MID = np.radians(2.), .6744897501960817                                                 # the slip, and a bell's middling size
def law(x, d, l):
    """the middling miss as a share of d, the tree x to one side of the middle of the l paces walked"""
    c = lambda u: 1 + (u / d) ** 2
    return MID * E * d / l * np.hypot(c(l / 2 + x), c(l / 2 - x))
def tries(x, d, l, n=400000, seed=5):
    R = np.random.default_rng(seed); p, q = np.arctan2(d, l / 2 + x) + E * R.standard_normal(n), np.arctan2(d, l / 2 - x) + E * R.standard_normal(n)
    s = 1 / np.tan(p) + 1 / np.tan(q); got = l / s; got[got < 0] = np.inf                     # looks that never cross ahead tell no end to it
    return got
print("the two looks as slopes, 3 and 6 give the distance as a share of the walk:", 3 * 6 / (3 + 6))
r = np.exp(np.linspace(np.log(.02), np.log(200), 400001)); f = law(0, 1., r); i = f.argmin()
print(f"straight out from the middle, the least miss is with the places {r[i]:.4f} times the distance apart: {f[i]:.5f} of it, or 1 part in {1 / f[i]:.1f}")
print("places apart / distance   the law, best = 1   (k + 1/k)/2   400,000 tries, best = 1")
for q in (.125, .25, .5, 1, 2, 4, 8, 16, 32):
    k = 2 / q; g = tries(0, 6., 6 * q); print(f"{q:12.3f}{law(0, 6., 6 * q) / f[i]:20.4f}{(k + 1 / k) / 2:16.4f}{np.median(np.abs(g / 6 - 1)) / f[i]:18.3f}")
print("the page's three, the tree 6 paces off, the miss in paces: " + ", ".join(f"{l:g} apart {np.median(np.abs(tries(0, 6., l) - 6)):.2f}" for l in (1.5, 12, 44)))
X, D = np.meshgrid(np.linspace(-24, 24, 961), np.linspace(.25, 24, 951)); F = law(X, D, 12.); j = np.unravel_index(F.argmin(), F.shape)
print(f"every place for the tree, 12 paces walked: the least miss with it {abs(X[j]):.3f} to the side and {D[j]:.3f} off, {F[j] / f[i]:.4f} of the best")
print("off to one side it is never less than straight out with the same walk and distance:", bool(np.all(F >= law(0, D, 12.) - 1e-12)))
a = np.radians(np.array([45, 60, 75, 85])); l = 12.; x, d = l / 2 * np.cos(2 * a), l / 2 * np.sin(2 * a)
print("round the circle on the walk, where the looks cross square, best = 1: " + ", ".join(f"{v:.3f}" for v in law(x, d, l) / f[i]))
print("nothing walked: the looks differ by the slips alone, and cross where one stands. The walk not counted: twice the walk, twice the distance,", end=' ')
print("the looks the same:", bool(np.allclose([np.arctan2(6, 6), np.arctan2(6, 6)], [np.arctan2(12, 12), np.arctan2(12, 12)])))
