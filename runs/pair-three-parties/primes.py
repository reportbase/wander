# How a prime splits at three parties, and whether a read sees it.
# Run: python3 -I runs/pair-three-parties/primes.py  (about 2 minutes)
# A three-party relation is (w; x, y, z), whole numbers or all four halves (R1791), composed as turns
# compose; its length is w^2 + x^2 + y^2 + z^2. Everything exact, in whole numbers and fractions.
from fractions import Fraction as F
from itertools import product
from math import isqrt
from functools import lru_cache

def mul(p, q):
    a1, b1, c1, d1 = p; a2, b2, c2, d2 = q
    return (a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2,
            a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2)
def conj(q): return (q[0], -q[1], -q[2], -q[3])
def norm(q): return sum(x*x for x in q)
def is_rel(q):    # whole, or all four halves
    t = [2*x for x in q]
    return all(x.denominator == 1 for x in t) and (all(int(x) % 2 == 0 for x in t) or all(int(x) % 2 == 1 for x in t))

@lru_cache(None)
def of_length(n):
    out, r = [], isqrt(4*n)
    for t in product(range(-r, r+1), repeat=4):
        if sum(x*x for x in t) == 4*n and (all(x % 2 == 0 for x in t) or all(x % 2 == 1 for x in t)):
            out.append(tuple(F(x, 2) for x in t))
    return out

UNITS = of_length(1)
def cls(q):    # the class of q under turns of length 1 taken after it: q, q u for every unit u
    return min(mul(q, u) for u in UNITS)

def primes(n): return [p for p in range(2, n) if all(p % d for d in range(2, isqrt(p)+1))]
P = primes(50)

print(f"1. Every prime is a length at three parties; in how many ways, up to a turn of length 1 after it")
rows = []
for p in P:
    L = of_length(p)
    C = {cls(q) for q in L}
    rows.append((p, len(L), len(C)))
print("   " + ", ".join(f"{p}: {n} turns, {c} ways" for p, n, c in rows))
print(f"   odd p: 24(p + 1) turns and p + 1 ways, every p below 50: {all(n == 24*(p+1) and c == p+1 for p, n, c in rows if p > 2)}")
nex = [(F(1), F(1), F(0), F(0)), (F(1), F(0), F(1), F(0)), (F(1), F(0), F(0), F(1))]
print(f"   2: one way, and the three pairs' nexuses (1; 1, 0, 0), (1; 0, 1, 0), (1; 0, 0, 1) are in it: {len({cls(q) for q in nex}) == 1}")
def line_ways(p):    # relations a + b i of length p up to the four turns of length 1 after them
    L = {(a, b) for a in range(-p, p+1) for b in range(-p, p+1) if a*a + b*b == p}
    turn = lambda a, b: (-b, a)
    seen, ways = set(), 0
    for z in sorted(L):
        if z in seen: continue
        ways += 1; w = z
        for _ in range(4): seen.add(w); w = turn(*w)
    return ways
print("   on the line, two parties, ways up to a turn: " + ", ".join(f"{p}: {line_ways(p)}" for p in P[:9]) +
      f"; 2 one, 4k + 1 two (a relation and its mirror), 4k + 3 none, below 50: "
      f"{all(line_ways(p) == (1 if p == 2 else 2 if p % 4 == 1 else 0) for p in P)}\n")

print("2. The p + 1 ways are the p + 1 classes of shares by their remainders at p")
def to_matrix(q, p, x0, y0):
    # (w; x, y, z) -> w + x I + y J + z IJ over the remainders at p, I = [[0,-1],[1,0]], J = [[x0,y0],[y0,-x0]]
    inv2 = pow(2, -1, p)
    w, x, y, z = [(int(c*2) * inv2) % p for c in q]
    I = ((0, p-1), (1, 0)); J = ((x0, y0), (y0, (-x0) % p))
    IJ = tuple(tuple(sum(I[r][k]*J[k][c] for k in range(2)) % p for c in range(2)) for r in range(2))
    return tuple(tuple((w*(r == c) + x*I[r][c] + y*J[r][c] + z*IJ[r][c]) % p for c in range(2)) for r in range(2))
def share_of(M, p):
    # the line M sends everything onto, named by its share b/a at p, or the horizon
    col = (M[0][0], M[1][0]) if (M[0][0], M[1][0]) != (0, 0) else (M[0][1], M[1][1])
    a, b = col
    return 'h' if a == 0 else (b * pow(a, -1, p)) % p
allok = True
for p in P[1:]:
    x0, y0 = next((x, y) for x in range(p) for y in range(p) if (x*x + y*y + 1) % p == 0)
    J = ((x0, y0), (y0, (-x0) % p))
    assert all(sum(J[r][k]*J[k][c] for k in range(2)) % p == (p-1)*(r == c) for r in range(2) for c in range(2))
    shares = {}
    for q in of_length(p):
        M = to_matrix(q, p, x0, y0)
        assert (M[0][0]*M[1][1] - M[0][1]*M[1][0]) % p == 0
        shares.setdefault(cls(q), set()).add(share_of(M, p))
    ok = all(len(s) == 1 for s in shares.values()) and len({next(iter(s)) for s in shares.values()}) == p + 1
    allok &= ok
print(f"   odd p below 50: each way names one share, and the p + 1 ways name all p + 1 shares, home and the horizon: {allok}")
print("   (the remainders at p carry three-party relations as 2 x 2 tables; a relation of length p is a table that")
print("    sends every pair onto one line, and the line is a share at p)\n")

print("3. A read sees a split prime as a turn of the directions in whole numbers over p")
def turn_matrix(q):
    n = norm(q); out = []
    for e in [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]:
        v = mul(mul(q, tuple(F(c) for c in e)), conj(q))
        out.append(tuple(F(v[k]) / n for k in (1, 2, 3)))
    return tuple(zip(*out))
def det3(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
            + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
ok3 = True; counts = []
for p in P[1:]:
    T = {turn_matrix(q) for q in of_length(p)}
    for M in T:
        ok3 &= det3(M) == 1
        ok3 &= all(sum(M[r][k]*M[c][k] for k in range(3)) == (r == c) for r in range(3) for c in range(3))
        ok3 &= max(x.denominator for row in M for x in row) == p
    counts.append((p, len(T)))
print(f"   odd p below 50: every such turn keeps length, turns and does not mirror, and has p for its denominator: {ok3}")
print(f"   distinct turns, 12(p + 1): {all(c == 12*(p+1) for p, c in counts)}  ({', '.join(f'{p}: {c}' for p, c in counts[:5])}, ...)")
M = turn_matrix((F(1), F(1), F(1), F(0)))
print(f"   at 3, (1; 1, 1, 0): rows {[[str(x) for x in r] for r in M]}")
two = [p for p in P[1:] if any(a*a + b*b == p for a in range(1, isqrt(p)+1) for b in range(1, isqrt(p)+1))]
print(f"   on the line a turn of the pair with denominator p exists only at {two}, the primes 4k + 1\n")

print("4. A length factors one way once the order of its primes is chosen")
def divides_left(pi, a, p):    # a = pi rho with rho a relation?
    r = mul(conj(pi), a); rho = tuple(x / p for x in r)
    return is_rel(rho)
res = []
for p, q in [(3, 5), (5, 3), (3, 7), (7, 3), (5, 7), (3, 11), (13, 5)]:
    Lp = of_length(p); prim = of_length(p*q)    # p and q apart, so no whole number but 1 divides these
    ways = [len({cls(pi) for pi in Lp if divides_left(pi, a, p)}) for a in prim]
    res.append((p, q, len(prim), set(ways)))
print("   " + "; ".join(f"length {p}·{q}, {p} first: {n} relations, ways {sorted(w)}" for p, q, n, w in res))
a = mul((F(1), F(1), F(1), F(0)), (F(1), F(2), F(0), F(0)))
f1 = [pi for pi in of_length(3) if divides_left(pi, a, 3)][0]
f2 = [pi for pi in of_length(5) if divides_left(pi, a, 5)][0]
r1 = tuple(x/3 for x in mul(conj(f1), a)); r2 = tuple(x/5 for x in mul(conj(f2), a))
print(f"   (1; 1, 1, 0)(1; 2, 0, 0) = {tuple(str(x) for x in a)}: 3 first, {tuple(str(x) for x in f1)} then {tuple(str(x) for x in r1)};"
      f" 5 first, {tuple(str(x) for x in f2)} then {tuple(str(x) for x in r2)}")
A = (F(3), F(0), F(0), F(0))
print(f"   the length 9 as 3 itself, (3; 0, 0, 0): {len({cls(pi) for pi in of_length(3) if divides_left(pi, A, 3)})} ways, 3 first"
      " (a whole number is not one way: every way of 3 divides it)")
