"""K places on every read, in place of one place across: what fails when a part is dropped. Exact. No evidence about the world.
Places are (a, b, c) up to a multiple, reads likewise by their pole or equation. The argument is in plans/k-for-across.md."""
from fractions import Fraction as F
from itertools import product, combinations
import random
random.seed(1)
def cross(u, v): return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
def dot(u, v): return sum(x*y for x, y in zip(u, v))
def det(u, v, w): return dot(u, cross(v, w))
def norm(u):
    k = next(x for x in u if x); return tuple(F(x, 1)/k for x in u)
V = [v for v in product(range(-4, 5), repeat=3) if any(v) and next(x for x in v if x) > 0]
V = sorted({norm(v) for v in V})

print("1. The ordinary case: a read's centre is its pole. Steps 4 to 6 of the argument, place by place")
def refl(z, x, M=None): # reflection with centre z and axis M (as an equation)
    M = M or z; k = F(2)*dot(M, x)/dot(M, z); return norm(tuple(k*q - p for p, q in zip(x, z)))
bad5 = bad6 = n5 = n6 = 0
for _ in range(2000):
    p, x, y = random.sample(V, 3)
    M1, M2 = cross(p, x), cross(p, y)
    if not any(M1) or not any(M2) or not any(cross(M1, M2)): continue
    z1, z2 = norm(M1), norm(M2); N = cross(z1, z2); w = norm(N); n5 += 1
    bad5 += not (w == p and refl(z1, w) == w and refl(z2, w) == w)
    z, q = random.sample(V, 2)                       # M has the equation z; its centre is z
    yy = cross(cross(z, q), z)                       # where the read zq meets M
    iota = cross(z, yy)                              # what is across from it along M
    n6 += 1; bad6 += norm(iota) != norm(cross(z, q))  # where q's own axis meets M
print(f"   the centre of the read of two centres is where their reads cross: {n5} tried, {bad5} wrong")
print(f"   where p's axis meets a read, by one step along that read alone: {n6} tried, {bad6} wrong")

print("\n2. Not its own: each read given a pairing of its own by some move of the whole, chosen read by read")
# on the read of home h and direction d, across from h + 0 d is put at m h + d, m any fraction: a move of the whole does it
h = (F(1), F(0), F(0)); straight = tot = 0
for _ in range(500):
    pts = []
    for d in ((0,1,0), (0,0,1), (0,1,1)):
        m = F(random.randint(-3, 3)); pts.append(tuple(m*x + y for x, y in zip(h, d)))
    tot += 1; straight += det(*pts) == 0
print(f"   what lies across from one home on three reads: on one read in {straight} choices of {tot}")

print("\n3. Not of every read: the band, a^2 + b^2 - c^2 above 0. K places that hold a read whole")
q = lambda u: u[0]**2 + u[1]**2 - u[2]**2
closed = opn = 0
for u, v in combinations([x for x in V if q(x) > 0], 2):
    g = u[0]*v[0] + u[1]*v[1] - u[2]*v[2]; dd = q(u)*q(v) - g*g
    closed += dd > 0; opn += dd <= 0
print(f"   of {closed + opn} reads tried by two of their places, {closed} have them and {opn} have none")

print("\n4. How many places there can be. Pairings a place never keeps, on remainders at p (places up to a multiple)")
for p in (3, 5, 7, 11, 13, 19, 23):
    two = sum((a*a + b*b) % p == 0 for a, b in [(1, t) for t in range(p)] + [(0, 1)])
    P3 = [(1, s, t) for s in range(p) for t in range(p)] + [(0, 1, t) for t in range(p)] + [(0, 0, 1)]
    three = min(sum((a*a + e*b*b + f*c*c) % p == 0 for a, b, c in P3) for e in range(1, p) for f in range(1, p))
    print(f"   p = {p:2}: a pair, {p+1} places, across from themselves {two}; with a third, {len(P3)} places, at the least {three}")
