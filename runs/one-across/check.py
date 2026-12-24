"""Can 'what lies across from a home is itself a relation space' be left out? Nothing here is evidence about the world."""
import sympy as sp, math, itertools, random
al, t, x, y = sp.symbols("alpha t x y", real=True)
print("1. The clause dropped, everything else kept: three members alike, a reach of 60 degrees apart on the ball, places opposite being one place")
h = sp.Rational(1, 2); q3 = sp.sqrt(3)
A, B, C = (sp.Matrix(v)/sp.sqrt(2) for v in ([1, 1, 0], [1, 0, 1], [0, 1, 1]))
print("   how a and b, b and c, c and a stand, as cosines:", A.dot(B), B.dot(C), C.dot(A), ": alike under every renaming")
def rot(u, th):
    u = u/sp.sqrt(u.dot(u)); X = sp.Matrix([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]]); return (sp.eye(3) + sp.sin(th)*X + (1 - sp.cos(th))*X*X).applyfunc(sp.nsimplify)
for K in (2, 4):
    S = rot(A.cross(B), sp.pi/3/K); far = (S**K*A).applyfunc(sp.simplify)
    print(f"   K = {K}: the step takes reads to reads and keeps the even weight:", (S.T*S - sp.eye(3)).applyfunc(sp.simplify) == sp.zeros(3), "; K steps take a to b:", (far - B).applyfunc(sp.simplify) == sp.zeros(3, 1), end="; ")
    on = (S**K*B).applyfunc(sp.simplify); print("K more take b to a:", any((on - s*A).applyfunc(sp.simplify) == sp.zeros(3, 1) for s in (1, -1)), ", but to b - a:", (on - (B - A)).applyfunc(sp.simplify) == sp.zeros(3, 1))
print("   its edges for K = 4:", ", ".join(f"{math.sin(j*math.pi/12)/math.sin((4 - j)*math.pi/12):.4f}" for j in (1, 2, 3)), "; the Cauchy's:", ", ".join(f"{math.tan(j*math.pi/8):.4f}" for j in (1, 2, 3)))
print("   so every other clause holds and the law is 1/(1 + s + s^2): the clause cannot simply go")

print()
print("2. In its place: on each read a home has one place across from it")
R = sp.Matrix([[0, -1], [1, al]])
F = sp.Matrix([[1, al/2], [al/2, 1]])
print("   K steps that take a to b and keep a^2 + alpha a b + b^2:", (R.T*F*R - F).applyfunc(sp.simplify) == sp.zeros(2), "; they take b to alpha b - a")
print("   b is across from a, so a is across from b, and what the K steps carry b to is across from b: one place only if alpha =", sp.solve(sp.Matrix.hstack(R*sp.Matrix([0, 1]), sp.Matrix([1, 0])).det(), al)[0])
print("   the flat law (alpha = 2) and the saddle's (above 2) go with the rest: b then has two places across, one each way")

print()
print("3. The whole of it, where crossing reads names the ratios. The step about c is let turn about another place, c + r(a + b), to stretch c's part by m, and to count one of a as t of b")
import numpy as np
P = np.array([[0., 0, 1], [1, 0, 0], [0, 1, 0]])
def steps(r, m, t, K):
    th = math.pi/2/K; D = np.diag([1, t, 1.]); T = np.array([[math.cos(th), -math.sin(th), 0], [math.sin(th), math.cos(th), 0], [0, 0, m]]); Bm = np.array([[1, 0, r], [0, 1, r], [0, 0, 1.]])
    S = Bm@D@T@np.linalg.inv(D)@np.linalg.inv(Bm); S /= abs(np.linalg.det(S))**(1/3); a = P@S@P.T; return [S, a, P@a@P.T]
def stretch(M): e = np.abs(np.linalg.eigvals(M)); return max(e)/min(e)
rnd = random.Random(3)
words = [[(rnd.randrange(3), rnd.random() < .5) for _ in range(n)] for n in range(2, 41) for _ in range(40)]
def worst(r, m, t, K):
    G = steps(r, m, t, K); I = [np.linalg.inv(g) for g in G]; w = 1
    for W in words:
        M = np.eye(3)
        for i, inv in W: M = M@(I if inv else G)[i]
        w = max(w, stretch(M))
        if w > 1e3: break
    return w
for K in (2, 3):
    print(f"   K = {K}, turning about c, no stretch, one of a as one of b: the most any of {len(words)} chains of steps stretches a read: {worst(0, 1, 1, K):.6f}")
    off = [(r, m, t) for r in (-1.5, -.4, -.05, 0, .05, .4, 1.5) for m in (.8, .98, 1, 1.02, 1.3) for t in (.9, 1, 1.1) if (r, m, t) != (0, 1, 1)]
    ws = [worst(*o, K) for o in off]; k = min(range(len(off)), key=lambda i: ws[i])
    print(f"   {len(off)} others, off by as little as .05, .02 and .1: chains that stretch some read were found for {sum(w > 1.01 for w in ws)} of them; the least, {min(ws):.3g} times, at r, m, t = {off[k]}")
print("   a chain that stretches a read draws its places to one end and from the other. A place's one across would have to be drawn with it, and cannot be, so none of these is left")
