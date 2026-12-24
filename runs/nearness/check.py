"""Can 'keeps how near two places are' be left out of what makes K places alike? Nothing here is evidence about the world."""
import sympy as sp, math, random
from functools import reduce
print("1. Moves that take reads to reads, on a plane where reads crossing name the ratios (every read is every mixture)")
t, p, r, u, v, w = sp.symbols("t p r u v w", positive=True)
Qc = lambda t: sp.Matrix([[0, -1/t, 0], [t, 0, 0], [0, 0, 1]])                  # a -> t b, b -> -a/t, c left
P = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])                                # a -> b -> c -> a
Qa = lambda t: P*Qc(t)*P.T
Qb = lambda t: P*Qa(t)*P.T
print("   the three quarter turns, alike under a -> b -> c -> a, may still count one of a as t of b, one of b as t of c, one of c as t of a")
loop = sp.simplify(Qb(t)*Qa(t)*Qc(t)*sp.Matrix([1, 0, 0]))
print("   once round, a comes back as", tuple(loop), ": with t not 1 no nearness and no weight is kept")
X = sp.Matrix([[0, v, 0], [u, 0, 0], [0, 0, w]])                                # the naming a <-> b: a -> u b, b -> v a, c -> w c
eqs = [sp.numer(sp.together(e)) for e in list(X*Qc(t)*X.inv() - Qc(t).inv()) + list(X*Qa(t)*X.inv() - Qb(t).inv()) + list(X*Qb(t)*X.inv() - Qa(t).inv()) if sp.simplify(e) != 0]
print("   put in that naming a as b, and b as a, changes nothing: t, u/w, v/w =", sp.solve([e.subs(w, 1) for e in eqs], [t, u, v], dict=True), ": so t = 1")
for K in (2, 3, 8):
    a = sp.pi/(2*K); T = lambda ax: sp.Matrix(3, 3, lambda i, j: sp.rot_axis3(-a)[(i - ax - 1) % 3, (j - ax - 1) % 3])
    print(f"   K = {K}: the steps then keep a^2 + b^2 + c^2:", all(sp.simplify(T(i).T*T(i) - sp.eye(3)) == sp.zeros(3) for i in range(3)), "; so nearness is kept, and was not put in")

print()
print("2. Steps that keep the even weight and nothing else. K = 2, all three members alike, a as b too, each read between members carried to itself")
def field(q):                                          # flow of H = a b c (a^2 - b^2) on the ball: keeps the even weight, a, b, c and the ring of a and b, goes with the quarter turn about c
    x, y, z = q; g = (y*z*(3*x*x - y*y), x*z*(x*x - 3*y*y), x*y*(x*x - y*y))
    return (y*g[2] - z*g[1], z*g[0] - x*g[2], x*g[1] - y*g[0])
def norm(q): l = math.sqrt(sum(a*a for a in q)); return [a/l for a in q]
def h(q, T, n=8):
    d = T/n
    for _ in range(n):
        k1 = field(q); k2 = field([a + d/2*b for a, b in zip(q, k1)]); k3 = field([a + d/2*b for a, b in zip(q, k2)]); k4 = field([a + d*b for a, b in zip(q, k3)])
        q = norm([a + d/6*(b + 2*c + 2*e + f) for a, b, c, e, f in zip(q, k1, k2, k3, k4)])
    return q
def turn(q, a): c, s = math.cos(a), math.sin(a); return [c*q[0] - s*q[1], s*q[0] + c*q[1], q[2]]
def step(ax, q, T, K=2):                               # ax = 2 about c; the others by renaming a -> b -> c -> a
    k = (ax + 1) % 3; q = q[k:] + q[:k]; q = h(turn(h(q, -T), math.pi/(2*K)), T); k = (3 - k) % 3; return q[k:] + q[:k]
R = random.Random(1); T0 = .8
q = norm([R.gauss(0, 1) for _ in range(3)]); two = step(2, step(2, q, T0), T0); quarter = turn(q, math.pi/2)
print(f"   K steps are the quarter turn about c: off by {math.dist(two, quarter):.1e}")
def area(q, T, e=1e-4):
    k = [0, 0, 0]; k[min(range(3), key=lambda i: abs(q[i]))] = 1; d = sum(a*b for a, b in zip(q, k)); u = norm([a - d*b for a, b in zip(k, q)])
    v = [q[1]*u[2] - q[2]*u[1], q[2]*u[0] - q[0]*u[2], q[0]*u[1] - q[1]*u[0]]
    f = lambda s, w: step(0, norm([a + s*b for a, b in zip(q, w)]), T)
    A = [(a - b)/(2*e) for a, b in zip(f(e, u), f(-e, u))]; B = [(a - b)/(2*e) for a, b in zip(f(e, v), f(-e, v))]
    return math.sqrt((A[1]*B[2] - A[2]*B[1])**2 + (A[2]*B[0] - A[0]*B[2])**2 + (A[0]*B[1] - A[1]*B[0])**2)
print("   how a small patch's weight changes under a step, at 200 places: between", " and ".join(f"{m:.6f}" for m in (lambda A: (min(A), max(A)))([area(norm([R.gauss(0, 1) for _ in range(3)]), T0) for _ in range(200)])))
home = [1., 0., 0.]; pl = [home]
for _ in range(4): pl.append(step(2, pl[-1], T0))
print("   the K places from a:", ", ".join(f"({q[0]:.3f}, {q[1]:.3f}, {q[2]:.3f})" for q in pl[:3]), ": home, the nexus, all b")
q = norm([math.cos(.3), math.sin(.3), 0]); s2 = step(2, q, T0); print(f"   but a place of the pair at b/a = {q[1]/q[0]:.4f} goes to {s2[1]/s2[0]:.4f}, where the turn takes it to {math.tan(.3 + math.pi/4):.4f}")
def grow(T, seed, n, e=1e-6):
    R = random.Random(seed); q = norm([R.gauss(0, 1) for _ in range(3)]); o = norm([q[0] + e, q[1] - e, q[2]]); tot = 0; d0 = math.dist(q, o)
    for _ in range(n):
        a = R.randrange(3); q, o = step(a, q, T), step(a, o, T); d = math.dist(q, o); tot += math.log(d/d0); o = norm([x + (y - x)*e/d for x, y in zip(q, o)]); d0 = math.dist(q, o)
    return tot
print("   two near places, 6,000 steps, four runs: their distance is multiplied by e to the", ", ".join(f"{grow(T0, k, 6000):.1f}" for k in range(4)), "; under the turn", ", ".join(f"{abs(grow(0., k, 1000)):.1f}" for k in range(2)))
print("   so a weight kept is not enough: every read has its K places, the even weight is kept, and nearness is not (computed)")
