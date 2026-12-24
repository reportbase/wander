"""With three members, are the ways a, b and c stand with no part negative enough for the first page? plans/three-sides.md
A place is (a, b, c) up to one factor of either sign. "The triangle" is the places with no part negative.
python3 -I runs/three-sides/check.py > runs/three-sides/check.txt"""
import itertools, math
import numpy as np, sympy as sp
R = np.random.default_rng(1)

def turn(ax, t):                                        # ax 0, 1, 2: about a, b, c; about c it takes a toward b
    i, j = [(1, 2), (2, 0), (0, 1)][ax]; M = np.eye(3); M[i, i] = M[j, j] = math.cos(t); M[i, j] = -math.sin(t); M[j, i] = math.sin(t); return M
def inside(v, e=1e-12): return (v >= -e).all(-1) | (v <= e).all(-1)
def even(n): v = R.normal(size=(n, 3)); return v/np.linalg.norm(v, axis=1)[:, None]

print("1. The first page's clauses, inside the triangle alone")
a, b, c = sp.symbols('a b c')
s = sp.solve([sp.Eq(a, 2*(b + c)), sp.Eq(b, 2*(a + c))], [a, b])
print("   two reads that do not cross in it: a = 2(b + c) and b = 2(a + c) cross at (a, b, c) = c *", (s[a]/c, s[b]/c, 1))
p = np.abs(even(4*10**6)).reshape(-1, 4, 3); x = np.cross(np.cross(p[:, 0], p[:, 1]), np.cross(p[:, 2], p[:, 3]))
print(f"   of 1,000,000 pairs of reads, each through two places of it, the share that cross in it: {inside(x).mean():.3f}")
print("   across from a = b = c is a + b + c = 0: no place in it. Across from any place with all three parts above 0 there is none either")
t = np.abs(even(10**6))
print("   one step about c, the share of its places it keeps in it:", ", ".join(f"K = {K}: {inside(t@turn(2, math.pi/2/K).T).mean():.3f} (1 - 1/K = {1 - 1/K:.3f})" for K in (2, 3, 8)))

print("\n2. Could the triangle have K steps of its own? A move of it that takes reads to reads and has an undoing has no part negative, nor has its undoing")
n = m = 0
for e in itertools.product(range(3), repeat=9):
    M = (e[0:3], e[3:6], e[6:9])
    d = M[0][0]*(M[1][1]*M[2][2] - M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2] - M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1] - M[1][1]*M[2][0])
    if not d: continue
    cof = [[M[(j+1) % 3][(i+1) % 3]*M[(j+2) % 3][(i+2) % 3] - M[(j+1) % 3][(i+2) % 3]*M[(j+2) % 3][(i+1) % 3] for j in range(3)] for i in range(3)]
    if all(q*d >= 0 for r in cof for q in r):
        n += 1; m += all(sum(v > 0 for v in r) == 1 for r in M)
print(f"   tables of whole numbers 0 to 2 that are such moves: {n}; of these, {m} only rename the members and scale them")
print("   such a move takes each member to a member, so none takes a to a place between a and b, as a step with K of 2 or more must")

print("\n3. So the steps need more places. Which?")
Q = [sp.Matrix(np.rint(turn(i, math.pi/2)).astype(int)) for i in range(3)]
G = {tuple(sp.eye(3))}; new = list(G)
while new:
    nx = []
    for g in new:
        for q in Q:
            h = tuple(q*sp.Matrix(3, 3, g))
            if h not in G: G.add(h); nx.append(h)
    new = nx
def cls(v): k = 1 if v[0] > 0 else -1; return tuple(k*int(sp.sign(u)) for u in v)
print(f"   the quarter turns about a, b and c make {len(G)} turns; they take the triangle onto {len({cls(sp.Matrix(3, 3, g)*sp.Matrix([1, 1, 1])) for g in G})} triangles, by sign:", sorted({cls(sp.Matrix(3, 3, g)*sp.Matrix([1, 1, 1])) for g in G}, reverse=True))
v = even(10**6); print(f"   every place is in one of the four; the share of the even weight each has: {', '.join(f'{(((np.sign(v)*np.sign(v[:, :1])) == k).all(1)).mean():.3f}' for k in [(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)])}")
for K in (2, 3):
    left = even(10000); S = [turn(i, sg*math.pi/2/K) for i in range(3) for sg in (1, -1)]; seen = [np.eye(3)]; layer = [np.eye(3)]; out = []
    for k in range(9):
        for M in layer: left = left[~inside(left@M)]
        out.append(len(left))
        if not len(left): break
        nl = []
        for M in layer:
            for q in S:
                N = q@M
                if min(np.abs(N - O).max() for O in seen) > 1e-9: seen.append(N); nl.append(N)
        layer = nl
    print(f"   K = {K}: of 10,000 places anywhere, how many no image of the triangle has reached after 0, 1, 2, ... steps: {out}")

print("\n4. Could the other three be read back, as a pair's negative ratio is?")
r2 = sp.sqrt(2)
A = sp.Matrix([[r2, 0, 0], [0, 1, -1], [0, 1, 1]]); C = sp.Matrix([[1, -1, 0], [1, 1, 0], [0, 0, r2]]); Qc = Q[2]
def foldc(v):
    if v[2] < 0: v = -v
    for _ in range(4):
        if v[0] >= 0 and v[1] >= 0: return sp.simplify(v)
        v = Qc*v
def foldm(v): return v.applyfunc(sp.Abs)
def one(u, w): return sp.simplify(u.cross(w)) == sp.zeros(3, 1)
x = sp.Matrix([3, 1, 2])
print("   a pair: the quarter turn and a step about c, either first, the same:", sp.simplify(Qc*C - C*Qc) == sp.zeros(3), ". So a pair's reading back agrees with its steps")
print("   read back about c, (3, 1, 2) and its quarter turn", tuple(Qc*x), "are one place. After one step about a (K = 2):", tuple(foldc(A*x)), "and", tuple(foldc(A*(Qc*x))), "; one place:", one(foldc(A*x), foldc(A*(Qc*x))))
y = sp.Matrix([3, 1, -2])
print("   a sign simply dropped, (3, 1, 2) and (3, 1, -2) are one place. After one step about a:", tuple(foldm(A*x)), "and", tuple(foldm(A*y)), "; one place:", one(foldm(A*x), foldm(A*y)))
for K in (2, 3):
    # if a place and its quarter turn about c are one, and the steps respect it, so are a place and its quarter turn about any place the steps take c to
    S = [turn(i, sg*math.pi/2/K) for i in range(3) for sg in (1, -1)]; W = [np.eye(3)]
    for _ in range(4): W += [q@M for M in W[-6**_:] for q in S]
    ax = np.array([M@np.array([0, 0, 1.]) for M in W]); ax = np.unique(np.round(ax, 9), axis=0)
    pts = np.array([[1, 0, 0.]]); test = even(1500); gaps = []
    for _ in range(3):
        k = ax[None]; P = pts[:, None]; new = (np.cross(k, P) + k*(k*P).sum(-1, keepdims=True)).reshape(-1, 3)
        pts = np.unique(np.round(np.vstack([pts, new]), 6), axis=0)
        if len(pts) > 8000: pts = pts[R.choice(len(pts), 8000, False)]
        gaps.append(round(math.degrees(np.arccos(np.clip(np.abs(test@pts.T).max(1).min(), -1, 1))), 1))
    print(f"   K = {K}: the places that would have to be one place with a: the farthest any place is from one of them, in degrees, after 1, 2, 3 rounds: {gaps}")

print("\n5. What the four are together, and what stays as it was")
print("   K steps about c take a to", tuple(int(u) for u in Qc*sp.Matrix([1, 0, 0])), "and 2K take it to", tuple(int(u) for u in Qc**2*sp.Matrix([1, 0, 0])), ", which is a: a read carried on past the place across comes home, once, after 2K steps")
z = sp.symbols('z', positive=True)
w = 1/(1 + a**2 + b**2)**sp.Rational(3, 2)
print("   from home a, b and c on either side: the weight adds to", sp.simplify(2*sp.pi*sp.integrate(z/(1 + z**2)**sp.Rational(3, 2), (z, 0, sp.oo))), ", one hemisphere; with none negative", sp.simplify(sp.pi/2*sp.integrate(z/(1 + z**2)**sp.Rational(3, 2), (z, 0, sp.oo))))
v = even(4*10**6)
for name, k in (("none negative", (1, 1, 1)), ("c on the other side", (1, 1, -1)), ("b on the other side", (1, -1, 1)), ("a on the other side", (1, -1, -1))):
    u = v[((np.sign(v)*np.sign(v[:, :1])) == k).all(1)]; q = np.abs(u[:, 1]/u[:, 0])
    print(f"   {name:20s}: K = 4 edges of b against a, sizes only: {', '.join(f'{e:.3f}' for e in np.quantile(q, (.25, .5, .75)))}; a the greatest {np.mean(np.abs(u).argmax(1) == 0):.3f}")
print("   the Cauchy's edges: 0.414, 1.000, 2.414; a third")
