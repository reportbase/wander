"""The three kinds of surface of reads (Salzmann 1969), and which has one place across on every read. Exact, sympy.
One plane of reads, cut three ways by the form x^2 + y^2 + e z^2, places that are multiples of each other being one.
What lies across from p on a read is the read's place q with p.q = 0 in that form (mutual, since p.q = q.p)."""
from sympy import Matrix, Rational as R, diag, symbols, solve, simplify
u = symbols('u', real=True)
def across(p, d, G):            # on the read of p and d, places p*m + d
    m = symbols('m')
    s = solve((p.T*G*(p*m + d))[0], m)
    return (p*s[0] + d) if s else p
def q(p, G): return (p.T*G*p)[0]
X, Y, Z = Matrix([1,0,0]), Matrix([0,1,0]), Matrix([0,0,1])
ball, sad = diag(1,1,1), diag(1,1,-1)
print("1. The ball, opposite places one: every place there. Across from a on the reads to b and to c:",
      list(across(X,Y,ball)), list(across(X,Z,ball)), "; both there, never itself")
print("2. Inside the edge of the saddle's plane (x^2 + y^2 < z^2). From c = (0, 0, 1), toward a: across is",
      list(across(Z,X,sad)), ", form", q(across(Z,X,sad),sad), "> 0: not there. Every read is open, and none has a place across")
print("3. Outside that edge (x^2 + y^2 > z^2), the band with a half twist. From a = (1, 0, 0):")
for t in (R(0), R(1,2), R(9,10), R(1), R(2)):
    d = Y + Z*t; a2 = across(X, d, sad); f = q(X*u + d, sad)
    kind = "closed, all of it there" if 1-t*t > 0 else "open, part of it cut away"
    print(f"   toward b + {t} c: form along the read u^2 + {1-t*t}: {kind}; across has form {q(a2,sad)}:",
          "there" if q(a2,sad) > 0 else "not there")
# two closed reads cross there; two open ones need not. A read is given by its pole n: places p with p.n = 0
def cross(n1, n2): return (sad*n1).cross(sad*n2)
bad = tot = 0
V = [Matrix([i,j,7]) for i in range(-4,5) for j in range(-4,5) if i*i+j*j < 49]
for i, n1 in enumerate(V):
    for n2 in V[:i]:
        tot += 1; bad += int(q(cross(n1,n2),sad)) <= 0
print(f"   of {tot} pairs of closed reads, {bad} do not cross there")
n1, n2 = Matrix([1,0,0]), Matrix([0,1,0]); c = cross(n1,n2)
print("   the open reads a = 0 and b = 0 would cross at", list(c), ", form", q(c,sad), ": not there")
o = Matrix([1,0,0]); k = 0
for n in V: k += int(q(cross(o,n),sad)) <= 0
print(f"   the open read a = 0 against {len(V)} closed reads: {k} do not cross it (Lemma 1.9: a closed read meets every read)")
