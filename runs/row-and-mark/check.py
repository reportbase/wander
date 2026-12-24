"""Do the row and the mark that whole numbers take come from the read, or from the record?  (plans/row-and-mark.md)

Exact: whole-number polynomials in the pair (a, b), and fractions. No angle and no root.
A ring of n places right round is where the relation (a, b), related with itself n times, has no b left:
F_n(a, b) = the b part of (a + ib)^n. A read of K places has 2K right round: K to what lies across, K more home."""
from fractions import Fraction as F
from math import gcd
import random

N = 48

def b_part(n):
    """F_n as whole-number coefficients of a^(n-j) b^j, by repeated relating."""
    re, im = [1], [0]                      # (a + ib)^0; index j is the power of b
    for _ in range(n):
        A = [0] * (len(re) + 1); B = [0] * (len(re) + 1)
        for j, (r, i) in enumerate(zip(re, im)):
            A[j] += r; B[j + 1] += r       # times a ; times ib
            B[j] += i; A[j + 1] -= i
        re, im = A, B
    return im

def strip(p):                              # b divides every F_n (home); take it out, then set a = 1 but keep degree
    assert p[0] == 0
    return p[1:]

def divides(p, q):
    """Does the form p divide the form q?  Coefficients lowest power of b first; a's powers follow from the degree."""
    p, q = [F(c) for c in p], [F(c) for c in q]
    if len(p) > len(q): return False
    for i in range(len(q) - len(p) + 1):   # lowest first: p[0] is never 0, since F_n has n a^(n-1) b
        c = q[i] / p[0]
        if c:
            for j, x in enumerate(p): q[i + j] -= c * x
    return not any(q)

G = {n: strip(b_part(n)) for n in range(1, N + 1)}
inside = {(k, n): divides(G[k], G[n]) for k in G for n in G}

print("1. One ring's places among another's, told in pairs alone")
wrong = sum(inside[k, n] != (n % k == 0) for k, n in inside)
print(f"   {len(inside)} pairs of rings to {N} places: k's places all among n's exactly where k divides n; wrong {wrong}")
primes = [n for n in G if n > 1 and all(not inside[k, n] for k in G if 1 < k < n)]
print("   rings with no shorter ring but home inside them:", primes)
print("   the same as the primes:", primes == [n for n in range(2, N + 1) if all(n % d for d in range(2, n))])
ok = sum(max(d for d in G if inside[d, k] and inside[d, n]) == gcd(k, n) for k, n in inside)
print(f"   the largest ring inside both is the common measure's: {ok} of {len(inside)}")

print("2. A row inside the relation space: 1/2 related with itself, again and again, from home")
def relate(p, q): return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])
def low(p):
    g = gcd(p[0], p[1]); p = (p[0] // g, p[1] // g)
    return p if (p[0] > 0 or (p[0] == 0 and p[1] > 0)) else (-p[0], -p[1])   # a ratio: the sign dropped
def repeats(p, m):
    seen, x = [], (1, 0)
    for _ in range(m): seen.append(low(x)); x = relate(x, p)
    return seen
r = repeats((2, 1), 2000)
print("   2000 places, all different:", len(set(r)) == 2000)
back = [(b, a) for a in range(1, 41) for b in range(-40, 41) if gcd(a, b) == 1 and (1, 0) in repeats((a, b), 60)[1:]]
print("   ratios b/a with parts to 40 that come home within 60 steps (and 1/0):", back, " 1/0:", (1, 0) in repeats((0, 1), 60)[1:])
def root3(n):                              # (1, root 3) related with itself n times; numbers p + q root 3 held as (p, q)
    mul = lambda x, y: (x[0] * y[0] + 3 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
    A, B, a, b = (1, 0), (0, 0), (1, 0), (0, 1)
    for _ in range(n):
        A, B = tuple(u - v for u, v in zip(mul(A, a), mul(B, b))), tuple(u + v for u, v in zip(mul(A, b), mul(B, a)))
    return B == (0, 0)
print("   not every ratio: root 3 is home first after", next(n for n in range(1, 50) if root3(n)))

print("3. The record: what is kept, act after act, of a thing that holds still (the handover, its place as a part of the whole)")
random.seed(1)
def run(x, K, n):
    """latest place alone, where the thing then stands on the stage, and the whole record as a nested place."""
    lo, width, out = F(0), F(1), []
    for _ in range(n):
        d = int(x * K); x = x * K - d; width /= K; lo += d * width
        out.append((d, x, (lo, width)))
    return out
things = came = nested = first = 0
had = set()
while len(had) < 400:
    K = random.randint(2, 6); q = random.randint(2, 97); x = F(random.randrange(q), q)
    if x.denominator == 1 or (K, x) in had: continue
    had.add((K, x))
    o = run(x, K, 60); things += 1
    last = [d for d, _, _ in o]                     # the last place kept, by itself: one of K, so it must come again
    came += all(len(set(last[i:i + K + 1])) <= K for i in range(60 - K))
    rec = [p for *_, p in o]
    nested += all(a <= c and c + v <= a + u and v < u for (a, u), (c, v) in zip([(F(0), F(1))] + rec, rec))
    # going back: each earlier place is K times wider, and none is wider than the whole
    back_steps, wd = 0, rec[-1][1]
    while wd * K <= 1: wd *= K; back_steps += 1
    first += back_steps == 60
print(f"   {things} things: which of the K was kept last, by itself, comes up again within K + 1 acts: {came}")
print(f"   every place kept, each inside the one before and smaller, so none comes again: {nested} of {things}")
print(f"   and going back it stops at the whole after as many steps as there were acts: {first} of {things}")

print("4. The same by the move: the next home at the middle of what the kept places leave together, the same K")
things = halves = one = 0
for _ in range(400):
    K = random.randint(2, 6); x = F(random.randrange(1, 10**6), 10**6 + 3)
    lo, width, good, single = F(int(x * K), K), F(1, K), True, True
    for _ in range(40):
        home = lo + width / 2
        edges = [home + F(j, K) for j in range(-K, K + 1)]              # the next read's edges, right round
        cut = [e for e in edges if lo < e < lo + width]
        single &= cut == [home]                                         # one edge only falls inside: one bit
        new = (lo, width / 2) if x < home else (home, width / 2)
        good &= lo <= new[0] and new[0] + new[1] <= lo + width and new[1] < width and new[0] <= x < new[0] + new[1]
        lo, width = new
    things += 1; halves += good; one += single
print(f"   {things} things, 40 acts: one edge falls inside each time: {one}; what is left is inside the last and half as wide: {halves}")

print("5. The row a record gives, with rings laid along it: which acts bring a step of k home")
m = 400
def ties(k):
    at, out = 0, []
    for act in range(1, m + 1):
        at = 0 if at == k - 1 else at + 1
        if at == 0: out.append(act)
    return out
land = {k: set(ties(k)) for k in range(2, m + 1)}
none = [n for n in range(2, m + 1) if not any(n in land[k] for k in range(2, n))]
print(f"   acts to {m} no shorter ring lands on: {len(none)}, the primes:", none == [n for n in range(2, m + 1) if all(n % d for d in range(2, int(n**.5) + 1))])
