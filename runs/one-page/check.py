"""The one-page model (plans/one-page-model.md): does the page's chain hold, and does the levels law follow from it?
Exact (sympy) for the read, a recursion for the levels. Nothing here is evidence about the world."""
import sympy as sp
from math import atan2, log2, pi, sin, sqrt

print("1. The read, from three premises")
al, ga = sp.symbols("alpha gamma", real=True)
# A recombination M sends the pair (a, b) to M(a, b); a share is s = b/a. Home is (1, 0), the horizon (0, 1).
# The step T keeps some law 1/(1 + alpha s + gamma s^2) (no end is kept fixed): T = x I + y G.
G = sp.Matrix([[-al/2, -ga], [1, al/2]])
Q = sp.Matrix([[1, al/2], [al/2, ga]])                       # the form a^2 + alpha a b + gamma b^2
print("   G keeps the form: G'Q + QG =", sp.simplify(G.T*Q + Q*G) == sp.zeros(2))
x, y = sp.symbols("x y", real=True)
far = (x*sp.eye(2) + y*G)                                     # K steps together
xs = sp.solve(far[0, 0], x)[0]                                # home goes to the horizon: no a left
far = far.subs(x, xs)
back = sp.simplify(far*sp.Matrix([0, 1]))                     # K more, begun at the horizon
print("   home goes to the horizon; K steps more bring the horizon to (a, b) =", tuple(back))
print("   that is home only if alpha =", sp.solve(back[1], al))
g = sp.solve(sp.Eq(ga, 1/ga), ga)
print("   the exchange turns gamma into 1/gamma, so gamma =", [v for v in g if v > 0], "(a law with weight, gamma > 0)")
# T commutes with the quarter turn, so T is x I + y J, a turn: the K edges
for K in (2, 3, 4, 6, 8, 12):
    T = sp.Matrix([[sp.cos(sp.pi/(2*K)), -sp.sin(sp.pi/(2*K))], [sp.sin(sp.pi/(2*K)), sp.cos(sp.pi/(2*K))]])
    v = (T**K*sp.Matrix([1, 0])).applyfunc(lambda e: sp.nsimplify(sp.N(e, 40), tolerance=1e-30))
    w = (T**(2*K)*sp.Matrix([1, 0])).applyfunc(lambda e: sp.nsimplify(sp.N(e, 40), tolerance=1e-30))
    print(f"   K = {K:2d}: after K steps {tuple(v)}, after 2K {tuple(w)}")
print("   the nexus is the first edge at K = 2: tan(pi/4) =", sp.tan(sp.pi/4))

print("   what a law with alpha not 0 does (gamma = 1):")
for a0 in (-1.0, -0.5, 0.5, 1.0):
    d = sqrt(1 - a0*a0/4)
    half = atan2(d, a0/2)                                     # angle from home to the horizon in the law's own turn
    half = half if half > 0 else half + pi
    first, second = half, pi - half                           # the two facings' turns
    print(f"      alpha = {a0:+.1f}: home to the horizon {first/pi:.4f} of the ring, the horizon to home {second/pi:.4f}")

print()
print("2. J, two ways of saying what a read misses")
for K in (2, 4, 16, 256):
    R = sin(pi/(2*K))/(pi/(2*K))
    print(f"   K = {K:3d}: 1 - R^2 = {1-R*R:.6f}, 1 - R = {1-R:.6f}, times K^2: {(1-R*R)*K*K:.4f}, {(1-R)*K*K:.4f}")

print()
print("3. The levels law (four parts a level), downward from the whole's K")
def nest(Kn, n, form):
    """n written levels over parts; each level's misses K E|e| equal the J of the level above, the whole's its own."""
    J = (lambda k: 1-(sin(pi/(2*k))/(pi/(2*k)))**2) if form == 2 else (lambda k: 1-sin(pi/(2*k))/(pi/(2*k)))
    if Kn > 1e4 or n > 3:                                     # sin loses the digits: the series, past K = 1000
        J0 = J; J = lambda k: J0(k) if k < 1000 else (pi*pi/12 if form == 2 else pi*pi/24)/k**2
    c = sqrt(2/pi); Ks = [Kn]; crit = J(Kn)
    for lev in range(n, 1, -1):
        k = Ks[-1]
        S = crit/(k*c)                                        # this level's composed error, from its own misses
        nextcrit = J(k)
        k2 = sqrt((1/3 + 4*(nextcrit/c)**2))/S                # S^2 = 4/(12 k2^2) + 4 (nextcrit/(k2 c))^2
        Ks.append(k2); crit = nextcrit
    Ks.append(0.4668*Ks[-1]/crit)                             # K E|e| of four parts at K1
    return Ks
print("   against runs 6 and 7's own solutions:")
for Kn, n in ((11.54, 2), (20.12, 2), (3.490, 3), (4.540, 3), (5.869, 3)):
    print(f"      {n} levels, whole K = {Kn}: " + ", ".join(f"{k:.4g}" for k in nest(Kn, n, 2)), f"(parts 2^{log2(nest(Kn, n, 2)[-1]):.2f})")
print("   how fast each level's K grows with the whole's (slope in logs, whole K near 1000):")
for form in (2, 1):
    A, B = nest(1000., 6, form), nest(1010., 6, form)
    print(f"      J as 1 - R^{form}: " + ", ".join(f"{log2(b/a)/log2(1.01):.3f}" for a, b in zip(A, B)))
e = [1, 3]
while len(e) < 9: e.append(e[-1] + 2*e[-2])
print("   the rule e' = e + 2 e'':", e, "ratios", [f"{b/a:.3f}" for a, b in zip(e, e[1:])])
print("   bits a level holds, log2 K, for a whole of 8:", ", ".join(f"{log2(k):.1f}" for k in nest(8., 6, 2)))
