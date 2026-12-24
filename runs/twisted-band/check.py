"""The read on the twisted band. Exact, sympy and fractions. No evidence about the world.
The band: places (x, y, z) up to a multiple, with x^2 + y^2 - z^2 > 0 (runs/one-across/kinds.py). Its moves are those
that take reads to reads and keep the form. A read from home a runs over a + t d, a.d = 0, with d.d = 1, 0 or -1."""
from sympy import Matrix, Rational as R, diag, symbols, oo, simplify, eye, tan, atan, log, limit, pi, factor, N, zeros
from fractions import Fraction as F
from itertools import product
s, t, g = symbols('s t g', real=True)
G = diag(1, 1, -1)
def dot(p, r, M=G): return (p.T*M*r)[0]

print("1. The three reads from one home, a = (1, 0, 0). d is the read's direction")
for name, e, d, top in (("closed", 1, Matrix([0,1,0]), oo), ("edge", 0, Matrix([0,1,1]), oo), ("open", -1, Matrix([0,0,1]), 1)):
    a = Matrix([1,0,0]); assert dot(a,d) == 0 and dot(d,d) == e
    law = 1/(1 + e*t**2)
    comp = simplify((s + t)/(1 - e*s*t))
    # the law is unchanged when every place is moved on by s
    ok = simplify(law.subs(t, comp)*comp.diff(t) - law) == 0
    tot = pi/2 if e == 1 else oo; T = symbols('T', positive=True)
    F1 = {1: atan(T), 0: T, -1: log((1+T)/(1-T))/2}[e]; assert simplify(F1.diff(T) - law.subs(t,T)) == 0 and limit(F1, T, top, '-') == tot
    print(f"   {name:6}: law {law}, places up to t = {top}, two moves compose as {comp}, law unchanged: {ok}, weight from home to the end: {tot}")
print("   closed: K = 4 edges", [str(N(tan(j*pi/8), 5)) for j in (1,2,3)], ": the Cauchy's, at every K, as on the ball")
print("   going on by the same step from home, n times (step 1/2):")
for name, e in (("closed", 1), ("edge", 0), ("open", -1)):
    x, out = F(0), []
    for n in range(8):
        x = None if x is None else ((x + F(1,2))/(1 - e*x*F(1,2)) if 1 - e*x*F(1,2) != 0 else None); out.append(str(x))
    print(f"      {name:6}:", ", ".join(out[:7]))
print("   the closed one passes the place across and comes round; the edge one goes on without end; the open one nears 1 and never comes to it")

print("\n2. Which of a home's reads are which. Directions d = b + k c have d.d = 1 - k^2")
k = symbols('k', real=True)
print("   closed for |k| < 1, one read each at k = 1 and -1, open for |k| > 1.")
B = Matrix([[1,0,0],[0,R(5,4),R(3,4)],[0,R(3,4),R(5,4)]])
assert B.T*G*B == G and B*Matrix([1,0,0]) == Matrix([1,0,0])
ks = [R(0)]
for _ in range(5):
    v = B*Matrix([0,1,ks[-1]]); ks.append(v[2]/v[1])
print("   a move that keeps home takes the closed read k = 0 to k =", [str(q) for q in ks[1:]], ": never past 1")
print("   weight over the closed reads, dk/(1 - k^2):", limit(log((1+k)/(1-k))/2, k, 1, '-'), "each way: no K holds them together either")

print("\n3. What lies across from a: the places with a = 0. They are (0, 1, k), |k| < 1: one open read, and no more")
print("   three members each across from each other have the form", list(eye(3)), ", which is the ball's: none on the band")

print("\n4. Three members alike, overlap g each two (alpha = 2g). Which surface, by the signs of 1 - g, 1 - g, 1 + 2g")
M = Matrix(3,3, lambda i,j: 1 if i==j else g); print("   det =", factor(M.det()))
for v in (R(3), R(1), R(1,2), R(0), R(-1,4), R(-1,2), R(-3,4), R(-7,8), R(-1), R(-2)):
    ev = [1-v, 1-v, 1+2*v]; p, m, z = sum(bool(e>0) for e in ev), sum(bool(e<0) for e in ev), sum(bool(e==0) for e in ev)
    kind = {(3,0,0):"ball", (1,2,0):"saddle", (1,0,2):"flat", (2,0,1):"one read, no third", (2,1,0):"band"}[(p,m,z)]
    rd = "closed" if abs(v) < 1 else ("edge" if abs(v) == 1 else "open")
    print(f"   alpha = {str(2*v):5}: {kind:20} reads between members {rd if kind!='flat' else 'open'}")

print("\n5. An example, alpha = -7/4, K = 2: everything but the place across holds, and the law is not the Cauchy")
g0 = R(-7,8); M = Matrix(3,3, lambda i,j: 1 if i==j else g0)
n = M.inv()*Matrix([0,0,1])                       # the pole of the read of a and b
a, b, c = eye(3).col(0), eye(3).col(1), eye(3).col(2)
m = 2*(a + b)                                     # the middle place of a and b, of form 1
S = Matrix.hstack(m, b, n)*Matrix.hstack(a, m, n).inv()
print("   step about the read of a and b keeps the form:", simplify(S.T*M*S - M) == zeros(3), "; a to the middle to b:", S*a == m and S*m == b)
print("   the middle place is on the band:", dot(m,m,M), "; b goes on to", list(S*S*b), "= alpha b - a, not a")
P = Matrix.hstack(b, c, a); print("   the renaming a, b, c to b, c, a keeps the form:", P.T*M*P == M)
print("   that read closes: its own form", M[:2,:2].det(), "> 0; the read's pole has form", dot(n,n,M), "< 0: inside the edge, not a place")

print("\n6. Two closed reads in turn. A half round about one, then about the other, stretches a read, whatever K is")
def half(n, M): return 2*n*n.T*M/dot(n,n,M) - eye(3)
rng = range(-3,4); inside = [Matrix([i,j,4]) for i,j in product(rng,rng) if i*i+j*j < 16]
def tr(M, V): return [ (half(p,M)*half(q,M)).trace() for x,p in enumerate(V) for q in V[:x] ]
B1 = tr(G, inside); B2 = tr(eye(3), inside)
print(f"   band: {len(B1)} pairs of closed reads, trace above 3 (a stretch) in {sum(bool(v>3) for v in B1)}, least {N(min(B1),5)}")
print(f"   ball: the same {len(B2)} pairs, trace above 3 in {sum(bool(v>3) for v in B2)}, greatest {N(max(B2),5)}")
A = Matrix([1,0,0]); H1, H2 = half(Matrix([0,0,1]), G), half(Matrix([0,1,2]), G)
print("   both reads out of a (k = 0 and 1/2): a to", list(H2*H1*A), "; b to", list(H2*H1*Matrix([0,1,0])), "and on, toward the edge")
v = Matrix([0,1,0]); r = []
for _ in range(4): v = H2*H1*v; r.append(N(v[2]/v[1], 8))
print("   b's c over b:", r)
