# The unseen sign: (a, b) and (-a, -b) are one share. What, if anything, tells them apart?
# Run: python3 -I runs/unseen-sign/check.py  (a few seconds). Exact, in whole numbers and fractions.
from fractions import Fraction as F
from math import gcd
import random
random.seed(1)

# --- the line: two parties -------------------------------------------------------------
def quad(c, d):
    if c > 0 and d >= 0: return 0
    if c <= 0 and d > 0: return 1
    if c < 0 and d <= 0: return 2
    return 3
def rel(z, w): return (z[0]*w[0] - z[1]*w[1], z[0]*w[1] + z[1]*w[0])
def turn_q(z): return (-z[1], z[0])                      # a quarter turn
def neg(z): return (-z[0], -z[1])
def ring_place(z):
    # the place a read holds: the relation turned back by whole quarter turns into a, b >= 0, as a share
    for _ in range(quad(*z)): z = (z[1], -z[0])
    g = gcd(*z); return F(z[1], z[0]) if z[0] else 'horizon'
def slot(z, K):
    # the slot of K the ring place is in, by the quarter turns passed in K relatings (R1796)
    for _ in range(quad(*z)): z = (z[1], -z[0])
    c, d, q, j = 1, 0, 0, 0
    for _ in range(K):
        c, d = c*z[0] - d*z[1], c*z[1] + d*z[0]; q2 = quad(c, d); j += (q2 - q) % 4; q = q2
    return j

R = [(a, b) for a in range(-12, 13) for b in range(-12, 13) if (a, b) != (0, 0) and gcd(a, b) == 1]
print("1. On the line no read tells the sign")
same = all(ring_place(z) == ring_place(neg(z)) == ring_place(turn_q(z)) for z in R)
print(f"   {len(R)} relations: the ring place of (a, b), (-a, -b) and the quarter turn of (a, b) is one: {same}")
same = all(slot(z, K) == slot(neg(z), K) for z in R for K in range(2, 17))
print(f"   their slot of K, K = 2..16: the same: {same}")
ok = True
for _ in range(3000):
    z, w = random.choice(R), random.choice(R)
    ok &= ring_place(rel(z, w)) == ring_place(rel(neg(z), w)) == ring_place(rel(z, neg(w))) == ring_place(rel(neg(z), neg(w)))
print(f"   relating: the place of z w is the same whichever sign each has (3,000 pairs): {ok}")
ok = True
for _ in range(500):
    steps = [random.choice(R) for _ in range(8)]
    signs = [random.choice((1, -1)) for _ in range(8)]
    a = b = (1, 0); ra = []; rb = []
    for s, e in zip(steps, signs):
        a = rel(a, s); b = rel(b, s if e == 1 else neg(s)); ra.append(ring_place(a)); rb.append(ring_place(b))
    ok &= ra == rb
print(f"   a record of 8 relatings, each step's sign at random: the places read are the same (500 records): {ok}")
print("   so the sign, like every whole quarter turn, is folded away on the read's ring (the circle folded by the")
print("   quarter turn, R1735); the sign is two quarter turns\n")

print("2. The crossings of the join tell it, if each step turns less than a quarter")
Q1 = [z for z in R if z[0] > 0 and z[1] >= 0]       # steps that turn less than a quarter
ok = True; n = 0
for _ in range(2000):
    steps = [random.choice(Q1) for _ in range(random.randint(1, 12))]
    a = (1, 0); q = crossings = 0
    for s in steps:
        a = rel(a, s); q2 = quad(*a); crossings += (q2 - q) % 4; q = q2
    rep = a
    for _ in range(quad(*a)): rep = (rep[1], -rep[0])
    # a is the ring place turned on by the crossings: i^crossings times it
    b = rep
    for _ in range(crossings % 4): b = turn_q(b)
    ok &= b == a; n += 1
print(f"   {n} records: the relation is its ring place turned on by the crossings counted; the sign is whether")
print(f"   crossings mod 4 is 2 or 3: {ok}")
z = (3, 4)
print("   (3, 4) related with itself n times:")
a = (1, 0); q = c = 0; line = []
for n_ in range(1, 7):
    a = rel(a, z); q2 = quad(*a); c += (q2 - q) % 4; q = q2
    line.append(f"n = {n_}: {a}, crossings {c}, sign {'-' if c % 4 >= 2 else '+'}")
print("     " + "; ".join(line[:3])); print("     " + "; ".join(line[3:]))
a1, a2 = (1, 1), turn_q((1, 1))
print(f"   with a step of a quarter turn or more the count is lost: one step of (1, 1) and one of its quarter turn {a2}")
print(f"   leave the same place, {ring_place(a1)} and {ring_place(a2)}, with {quad(*a1)} and {quad(*a2)} quarter turns passed, and no place")
print(f"   read between to tell them apart\n")

# --- three parties --------------------------------------------------------------------
def mul(p, q):
    a1, b1, c1, d1 = p; a2, b2, c2, d2 = q
    return (a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2,
            a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2)
def conj(q): return (q[0], -q[1], -q[2], -q[3])
def norm(q): return sum(x*x for x in q)
def dirs(q):    # the turn of the three directions, rational
    n = norm(q); cols = []
    for e in [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]:
        v = mul(mul(q, e), conj(q)); cols.append(tuple(F(v[k], n) for k in (1, 2, 3)))
    return tuple(zip(*cols))
def mm(A, B): return tuple(tuple(sum(A[r][k]*B[k][c] for k in range(3)) for c in range(3)) for r in range(3))
I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))

print("3. At three parties no read of the directions tells it")
QQ = [(w, x, y, z) for w in range(-3, 4) for x in range(-3, 4) for y in range(-3, 4) for z in range(-3, 4) if (w, x, y, z) != (0, 0, 0, 0)]
print(f"   {len(QQ)} relations: the directions' turn of q and of -q is one: {all(dirs(q) == dirs(tuple(-x for x in q)) for q in QQ)}")
i = (0, 1, 0, 0); r = (1, 1, 1, 1)                    # a half turn about a leg; the renaming, doubled
cases = [("a half turn about a leg, twice", [i, i]), ("the same, four times", [i]*4),
         ("the renaming, three times", [r]*3), ("the renaming, six times", [r]*6)]
for name, path in cases:
    p = (1, 0, 0, 0); M = I3
    for s in path: p = mul(p, s); M = mm(M, dirs(s))
    sc = F(p[0], abs(p[0])) if p[0] else 0
    print(f"   {name:31}: directions home {M == tuple(tuple(F(x) for x in row) for row in I3)}, relation {'+1' if sc == 1 else '-1'} times a length")
print()

print("4. A record of the directions tells it, if each step turns them less than a half turn")
def lift(M):
    # a relation q with dirs(q) = M, up to a factor (rational, no root)
    t = M[0][0] + M[1][1] + M[2][2]
    cands = [(1 + t, M[2][1] - M[1][2], M[0][2] - M[2][0], M[1][0] - M[0][1]),
             (M[2][1] - M[1][2], 1 + M[0][0] - M[1][1] - M[2][2], M[0][1] + M[1][0], M[0][2] + M[2][0]),
             (M[0][2] - M[2][0], M[0][1] + M[1][0], 1 - M[0][0] + M[1][1] - M[2][2], M[1][2] + M[2][1]),
             (M[1][0] - M[0][1], M[0][2] + M[2][0], M[1][2] + M[2][1], 1 - M[0][0] - M[1][1] + M[2][2])]
    return max(cands, key=lambda v: max(abs(x) for x in v))
def dot(p, q): return sum(x*y for x, y in zip(p, q))
small = [q for q in QQ if q[0] > 0]                   # w > 0: turns the directions less than a half turn
ok = True
for _ in range(1000):
    path = [random.choice(small) for _ in range(random.randint(1, 10))]
    p = (1, 0, 0, 0); M = tuple(tuple(F(x) for x in row) for row in I3); L = (F(1), F(0), F(0), F(0))
    for s in path:
        p = mul(p, s); M = mm(M, dirs(s))
        c = lift(M)
        L = c if dot(c, L) > 0 else tuple(-x for x in c)
    # the lift L should be the relation p up to a positive factor
    k = next(F(x) / y for x, y in zip(L, p) if y)
    ok &= k > 0 and all(F(x) == k*y for x, y in zip(L, p))
print(f"   1,000 records of up to 10 steps, each less than a half turn: the sign read back from the directions alone,")
print(f"   each step taken the near way, is the relation's: {ok}")
print(f"   with half turns allowed it is lost: (0; 1, 0, 0) twice and (0; 1, 0, 0) then (0; -1, 0, 0) turn the directions")
p1 = mul(i, i); p2 = mul(i, (0, -1, 0, 0))
print(f"   alike at every step ({mm(dirs(i), dirs(i)) == mm(dirs(i), dirs((0, -1, 0, 0)))}) and end at {p1} and {p2}")
