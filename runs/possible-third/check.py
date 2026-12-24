"""Can one premise, a possible third with no place preferred, stand for mixture and for the change of names?
Exact, in symbols or fractions, unless a line says otherwise. Nothing here is evidence about the world."""
from fractions import Fraction as Fr
import itertools, random
import sympy as sp
s, l, r, t, C, be, ga = sp.symbols("s ell r t C beta gamma", positive=True)

print("1. No place preferred leaves three kinds of stage (classical, Helmholtz and Lie): bent like a ball, flat, bent like a saddle.")
print("   What lies across from a home, at one reach r every way round, is a ring. Is that ring itself a read (straight)?")
for name, S in (("ball", sp.sin(r)), ("flat", r), ("saddle", sp.sinh(r))):
    top = sp.diff(S, r)                              # it turns aside from straight by top/S, per unit of its length
    z = {"ball": [v for v in sp.solve(top, r) if 0 < v < sp.pi], "flat": [], "saddle": []}[name]
    assert name == "ball" or sp.simplify(top - {"flat": 1, "saddle": sp.cosh(r)}[name]) == 0      # 1 and cosh r are never 0
    print(f"      {name:6}: it turns aside by ({top})/({S}); straight at r = {z if z else 'none'}")
print("   Only on the ball, and only at a quarter turn: what lies across is then a read.")

print()
print("2. Without that clause: three members alike, a reach ell apart. The law even along the read a to b, in shares")
for name, c, Sn in (("ball", sp.cos(l), sp.sin(l)), ("saddle", sp.cosh(l), sp.sinh(l))):
    # place A + sB, <A,A> = <B,B> = 1, <A,B> = c: its distance from a has cosine (1 + s c)/sqrt(1 + 2 s c + s^2)
    q = 1 + 2*s*c + s**2
    d = sp.diff((1 + s*c)/sp.sqrt(q), s)             # = -(+) sin(distance) * distance'
    sin2 = sp.simplify((1 - (1 + s*c)**2/q) if name == "ball" else ((1 + s*c)**2/q - 1))
    print(f"      {name:6}: (law)^2 - ({Sn}/(1 + 2 s {c} + s^2))^2 =", sp.simplify(d**2/sin2 - Sn**2/q**2))
x = s/(1 + s)
print("      flat  : the place at a share s/(1+s) of the way, law", sp.factor(sp.diff(x, s)))
print("   So alpha = 2 cos ell on the ball, 2 on the flat (two buckets), 2 cosh ell on the saddle: the whole family, by reach.")
print("   Three alike on the ball stand less than a third of a turn apart, so with a third alpha is above", 2*sp.cos(2*sp.pi/3))

print()
print("3. The reach from a to the place beta b + gamma c on the b-c read: cosine C(beta + gamma)/sqrt(beta^2 + gamma^2 + 2 C beta gamma)")
e = C*(be + ga)/sp.sqrt(be**2 + ga**2 + 2*C*be*ga)
print("   its square less C^2 is", sp.factor(sp.simplify(e**2 - C**2)), ": the same every way only at C = 0 (or C = 1, all in one place)")
print("   flat: from a to b is ell, to the middle of b and c", sp.sqrt(3)/2, "ell: not the same, so two buckets are out")

print()
print("4. Mixture: shares named by reads crossing, from a, b, c and the place where the three are equal, no formula used")
def cr(u, v):
    w = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    return tuple(Fr(y) for y in w)
A, B, Cc, N = (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)
AB, BC, CA = cr(A, B), cr(B, Cc), cr(Cc, A)
M = cr(cr(Cc, N), AB); Q = cr(cr(B, N), CA); R = cr(cr(A, N), BC)      # the pairs' nexuses
def add(p, q):                                                         # on a-b: up through c to the read b-Q, over, and down
    U = cr(cr(p, Cc), cr(B, Q)); V = cr(cr(A, U), BC); W = cr(cr(q, V), cr(B, Q)); return cr(cr(Cc, W), AB)
def mul(p, q):                                                         # by the read from c through each, and the read from a through (1, 1, 1)
    X = cr(cr(M, Cc), cr(A, R))                                        # (1,1,1)
    P = cr(cr(p, Cc), cr(A, R))                                        # (1,p,p)
    K = cr(cr(q, X), BC); return cr(cr(P, K), AB) if K != (0, 0, 0) else None
val = lambda p: p[1]/p[0]
random.seed(1); ok = bad = okm = badm = 0
def place(x): return (Fr(1), x, Fr(0))
for _ in range(400):
    x, y = Fr(random.randint(1, 30), random.randint(1, 30)), Fr(random.randint(1, 30), random.randint(1, 30))
    g = val(add(place(x), place(y))); ok += g == x + y; bad += g != x + y
    if y != 1:
        g = val(mul(place(x), place(y))); okm += g == x*y; badm += g != x*y
print(f"   sums right {ok}, wrong {bad}; products right {okm}, wrong {badm}")
p, run = M, []
for _ in range(6): run.append(str(val(p))); p = add(p, M)
print("   the nexus's share added to itself:", ", ".join(run))

print()
print("5. The change of names: a quarter turn about c, in K equal steps")
for K in (2, 3, 4, 5, 6):
    c1, s1 = sp.cos(sp.pi/(2*K)), sp.sin(sp.pi/(2*K))
    T = sp.Matrix([[c1, -s1, 0], [s1, c1, 0], [0, 0, 1]])
    print(f"      K = {K}: K steps take (a, b, c) to", tuple((sp.simplify((T**K)))*sp.Matrix(sp.symbols('a b c'))) if K < 5 else tuple(sp.Matrix(T**K).evalf(20).applyfunc(lambda v: sp.Integer(round(v)))*sp.Matrix(sp.symbols('a b c'))))

print()
print("6. What definite places are for: the moves that keep every read straight but not its places")
D = sp.diag(1, t, 1)
print("   (a, b, c) to (a, t b, c) keeps a, b and c and every read straight, and takes the nexus of a and b to the share", (D*sp.Matrix([1, 1, 0]))[1], ":")
print("   with it allowed no law is kept. A read's K places are its own, so only t = 1 is a move.")

print()
print("7. One K is enough: at K = 2 the nexuses are definite places, and with a, b and c they fix every place in fractions")
m = sp.symbols("m1:10"); G = sp.Matrix(3, 3, m)
eqs = []
for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1)):
    v = sp.Matrix(v); w = v.cross(G*v); eqs += list(w)
print("   maps keeping reads straight, and a, b, c and two nexuses where they are:", sp.solve(eqs, m, dict=True)[-1], "with the rest 0: no move but staying")
