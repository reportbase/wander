"""The laws between the Cauchy and two buckets: 1/(1 + alpha s + s^2), alpha = 2 c, c how far a and b overlap.
Exact in symbols or fractions where it says so, else to rounding. Nothing here is evidence about the world."""
from fractions import Fraction as Fr
from math import acos, cos, exp, log, pi, sin, sqrt
import random
import sympy as sp

print("1. What alpha is (symbols)")
c, a, b, C, be, ga, t, al = sp.symbols("c a b C beta gamma t alpha", real=True)
e1, e2 = sp.Matrix([1, 0]), sp.Matrix([c, sp.sqrt(1 - c**2)])
print("   two unit parts of overlap c, a of one and b of the other: size squared =", sp.expand(((a*e1 + b*e2).T*(a*e1 + b*e2))[0]))
print("   so alpha = 2c: 0 wholly different, 2 the same stuff, where it is", sp.factor((a**2 + 2*a*b + b**2)))

print()
print("2. A third member (symbols): a^2 + b^2 + C^2 + alpha (ab + bC + Ca), read from a toward the place (beta b, gamma C)")
form = a**2 + b**2 + C**2 + al*(a*b + b*C + C*a)
r = sp.Poly(sp.expand(form.subs({b: be*t, C: ga*t, a: 1})), t)
c2, c1, c0 = r.all_coeffs()
print("   toward that place alpha is", sp.factor(c1), "/ sqrt(", sp.factor(c2), ")")
diff = sp.factor(c1**2 - al**2*c2)
print("   it is alpha again only where", diff, "= 0 for every place: alpha =", sorted(set(sp.solve(sp.cancel(diff/(be*ga)), al))))
for A in (Fr(-1), Fr(1, 2), Fr(1), Fr(3, 2), Fr(0), Fr(2)):
    v = float(A)*2/sqrt(2 + float(A))
    print(f"      alpha = {str(A):>4}: toward a member {float(A):+.4f}, toward halfway between the other two {v:+.4f}")

print()
print("3. The read: K even places, the edges and the bit")
def psi(A): return acos(A/2)
def edge(A, j, K):
    if A == 2: return j/(K - j)
    p = psi(A); return sin(j*p/K)/sin((K - j)*p/K)
for A in (-1.5, -1, 0, 1, 1.5, 2):
    print(f"   alpha = {A:+.1f}, c = {A/2:+.2f}: edges at K = 4 " + ", ".join(f"{edge(A, j, 4):.4f}" for j in (1, 2, 3))
          + "; at K = 3 " + ", ".join(f"{edge(A, j, 3):.4f}" for j in (1, 2)) + f"; on the chord the nexus is {4/(2+A):.3f} times as dense as home")
small = sorted({Fr(p, q) for q in range(1, 41) for p in range(-2*q, 2*q + 1)})
def fold(x, K):                                                # 2cos(K y) from x = 2cos(y), exactly
    u, v = Fr(2), x
    for _ in range(K - 1): u, v = v, x*v - u
    return v
def least(A, K):                                               # is there a fraction x with 2cos(psi/K) = x, giving alpha A
    y = 2*cos(psi(float(A))/K); f = Fr(y).limit_denominator(2000); return fold(f, K) == A
for K in (3, 4, 5, 6):
    good = [str(A) for A in small if A > -2 and least(A, K)]
    print(f"   K = {K}: of {len(small)-1} fractions alpha (denominators to 40), the first edge's cosine is a fraction at {len(good)}: {', '.join(good[:14])}")

print()
print("4. The cycle: doubling, the bit by a sign, and putting back by undoing the whole (fractions)")
def double(A, p):                                              # relate a pair with itself: b/a = s -> (2s + A s^2)/(1 - s^2)
    x, y = p; return (x*x - y*y, 2*x*y + A*y*y)
def cycle(A, p):
    x, y = double(A, p)
    if x > 0: return 0, (x, y)
    return 1, (A*x + y, -x)                                    # undo the whole: the inverse of (a, b) -> (-b, a + A b)
random.seed(5)
for A in (Fr(-1), Fr(0), Fr(1), Fr(3, 2), Fr(2), Fr(3)):
    ok = bad = 0
    for _ in range(400):
        p = (Fr(random.randint(1, 60)), Fr(random.randint(1, 60))); q = p
        for _ in range(6):
            if q[0] == q[1]: break                             # on the edge
            side = 1 if q[1] > q[0] else 0
            bit, q = cycle(A, q)
            ok, bad = ok + (bit == side and q[0] >= 0 and q[1] >= 0), bad + (bit != side or q[0] < 0 or q[1] < 0)
    print(f"   alpha = {str(A):>3}: {ok} cycles, the sign tells the side and the pair comes back between home and the horizon; wrong {bad}")
s = sp.symbols("s", positive=True)
f = lambda x: 1/(1 + al*x + x**2)
near = (2*s + al*s**2)/(1 - s**2)
print("   the near half's share of the law after a doubling, over the law: ",
      sp.simplify(f(s)/sp.diff(near, s)/f(near)), "(so half from each half, at every alpha)")
print("   put back past the horizon: (a, b) -> (alpha a + b, -a); a renaming only at alpha = 0; at alpha = 2 it keeps a + b:",
      sp.expand((2*a + b) - a))

print()
print("5. What K places hold of the whole, the information about the nexus")
def share(A, K):
    if A == 2: return 1 - 1/K**2
    p = psi(A)
    return (sin(p/K)/(p/K))**2*(1 - sin(2*p)/(K*sin(2*p/K)))/(1 - sin(2*p)/(2*p)) if abs(sin(2*p/K)) > 1e-12 else None
def direct(A, K, n=200000):                                    # the same by sums over ln s, no formula used
    g = lambda u: 1/(A + exp(u) + exp(-u))
    h = 60/n; us = [-30 + (i + .5)*h for i in range(n)]; w = [g(u)*h for u in us]; T = sum(w)
    I = sum(x*((exp(u) - exp(-u))/(A + exp(u) + exp(-u)))**2 for x, u in zip(w, us))/T
    IK = 0
    for j in range(K):
        lo = 0 if j == 0 else 1/(A + edge(A, j, K) + 1/edge(A, j, K)); hi = 0 if j == K - 1 else 1/(A + edge(A, j+1, K) + 1/edge(A, j+1, K))
        IK += ((hi - lo)/T)**2*K
    return IK/I
print("   J = 1 - share, by the formula (and by sums, K = 2):")
for A in (-1.9, -1.5, -1, -.5, 1e-9, .5, 1, 1.5, 2):
    print(f"   alpha = {A:+.1f}: K = 2 {1-share(A,2):.4f} ({1-direct(A,2):.4f}), K = 4 {1-share(A,4):.4f}, K = 16 {1-share(A,16):.6f}, K^2 J at K = 64 {(1-share(A,64))*4096:.4f}")
for K in (2, 4, 64):
    J, A = min((1 - share(-2 + 4*i/4000, K), -2 + 4*i/4000) for i in range(1, 4000))
    print(f"   least J at K = {K}: {J:.6f} at alpha = {A:.3f}")

print()
print("6. A fine read misses least at the Cauchy, over every law and not this family alone")
x = sp.symbols("x", positive=True); ps = sp.symbols("psi", positive=True)
lead = ps**2/3*(2*ps + sp.sin(2*ps))/(2*ps - sp.sin(2*ps))
print("   in the family K^2 J tends to (psi^2/3)(2 psi + sin 2 psi)/(2 psi - sin 2 psi), cos psi = alpha/2;")
print("   at psi = pi/2 it is", lead.subs(ps, sp.pi/2), ", its slope", sp.simplify(sp.diff(lead, ps).subs(ps, sp.pi/2)),
      ", its second slope", sp.N(sp.diff(lead, ps, 2).subs(ps, sp.pi/2), 6))
# h(x): the density per unit of ln s at the place with a share x of the weight below it. K even places miss, of the
# information int h'^2, the spread of h' inside each place: (1/12K^2) int h''^2 as K grows. h is 0 at home and the horizon.
print("   any law: K^2 J tends to (1/12) int h''^2 / int h'^2, h = 0 at both ends; with h = sum c_n sin(n pi x) that is")
print("   (pi^2/12) sum n^4 c_n^2 / sum n^2 c_n^2, at least pi^2/12 =", round(pi*pi/12, 6), "and equal only for h = c sin(pi x)")
hs = {"the Cauchy, sin(pi x)/pi": sp.sin(sp.pi*x)/sp.pi, "two buckets, x(1 - x)": x*(1 - x),
      "the Cauchy in s^2, sin(pi x) twice as tall": 2*sp.sin(sp.pi*x)/sp.pi, "x(1 - x)(1 + x(1 - x))": x*(1-x)*(1+x*(1-x)),
      "leaning, x(1 - x)(2 - x)": x*(1-x)*(2-x)}
for name, h in hs.items():
    q = sp.integrate(sp.diff(h, x, 2)**2, (x, 0, 1))/sp.integrate(sp.diff(h, x)**2, (x, 0, 1))/12
    print(f"      {name}: {sp.N(q, 7)}")
sx = sp.tan(sp.pi*x/2)
print("   h = c sin(pi x) is the law with ln s = (1/(c pi)) ln tan(pi x/2) + a constant: s = t tan(pi x/2)^k, a thumb t and a power k;")
print("   check, k = t = 1: 1/(d ln s/dx) =", sp.simplify(sx/sp.diff(sx, x)))
print("   not so for few places: least J in the family at K = 2 is off alpha = 0, and a law with corners at the edges misses nothing:")
print("   s with density 1/2 below 1 and 1/(2 s^2) above (h = min(x, 1 - x)): its two places hold", 2*(Fr(1,2)**2 + Fr(1,2)**2), "of 1")
