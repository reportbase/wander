"""The separate claims inside the first page's four things: what each does (plans/clauses.md).  Exact mathematics, and
random places only to look; nothing here is evidence about the world."""
from fractions import Fraction as F
from itertools import product
from math import gcd, pi, cos, sin
import cmath, random
import numpy as np
random.seed(1); rng = np.random.default_rng(1)

print("1. K = 1 allowed: how a and b stand may take two numbers (three members with complex parts)")
def across(n, p):                 # the read whose places are at right angles to n; what lies across from p on it
    v = np.conj(np.cross(n, p)); return v / np.linalg.norm(v)
def same(p, q): return abs(abs(np.vdot(p, q)) - 1) < 1e-9
def unit(v): return v / np.linalg.norm(v)
def rand(): return unit(rng.normal(size=3) + 1j * rng.normal(size=3))
def basis(n):                     # two places across from each other on the read of n
    p = across(n, rand()); return p, across(n, p)
def step(n, v):                   # one move of the whole: (x, y, z) to (-y*, x*, z*) in places p, q of the read, and n
    p, q = basis_of[tuple(n)]; x, y, z = np.vdot(p, v), np.vdot(q, v), np.vdot(n, v)
    return -np.conj(y) * p + np.conj(x) * q + np.conj(z) * n
basis_of = {}; ok = dict(across=0, home=0, twice=0, reads=0, carried=0, stays=0); N = 300
for _ in range(N):
    n = rand(); basis_of[tuple(n)] = basis(n); p = across(n, rand())
    ok["across"] += same(step(n, p), across(n, p)) and abs(np.vdot(step(n, p), p)) < 1e-9
    ok["home"] += same(step(n, step(n, p)), p)
    v = rand(); w = step(n, step(n, v)); r = v - 2 * np.vdot(n, v) * n
    ok["twice"] += same(w, r)                              # twice is the reflection with that read as its axis
    x, y = rand(), rand(); z = unit(x + (.3 + .8j) * y)
    ok["reads"] += abs(np.linalg.det(np.array([step(n, x), step(n, y), step(n, z)]))) < 1e-9
    U = np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))[0]
    ok["carried"] += same(U @ across(n, p), across(U @ n, U @ p))
print(f"   of {N}: one step comes to what lies across, not home {ok['across']}; two come home {ok['home']}; two are the reflection "
      f"{ok['twice']}; reads go to reads {ok['reads']}; carried along {ok['carried']}")
print("   K of 2 or more on such a read (a ball's surface): goes till home, by place, for every way to turn a ball")
for K in range(2, 7):
    fewest = []
    for j, flip in product(range(1, 2 * K), (1, -1)):      # a turn by j/2K of the way round, with or without the ends changed over
        t = 2 * pi * j / (2 * K); R = np.diag([1, 1, flip]) @ np.array([[cos(t), -sin(t), 0], [sin(t), cos(t), 0], [0, 0, 1]])
        def goes(v):
            w = v
            for g in range(1, 4 * K + 1):
                w = R @ w
                if np.linalg.norm(w - v) < 1e-9: return g
        fewest.append(goes(np.array([0., 0., 1.])))
    print(f"   K = {K}: {2*K} are wanted from every home; from an end of the axis, the most any gives is {max(fewest)}")

print("2. A relation space with gaps: places got by square roots alone.  Which K have their step (cos of 1/K of a quarter turn)")
phi = lambda n: sum(gcd(i, n) == 1 for i in range(1, n + 1))
two = lambda n: n & (n - 1) == 0
print("   K to 20 with their places:", [K for K in range(2, 21) if two(phi(4 * K))], "  without:", [K for K in range(2, 21) if not two(phi(4 * K))])

print("3. An odd count right round: three places 60 degrees apart on a read, the ring being 180 degrees")
s = [F(0), F(1), F(2)]; print("   1.5 goes would come across; places at sixths of the ring that a place at 0 reaches:", sorted({(2 * g) % 6 for g in range(6)}), "across is 3")

print("4. By a move, from a known start, a thing that holds still on the pair's ring: 300 things, 12 acts")
def acts(K, x, by):               # places one wide, 2K right round, edges at home + j; home next at the middle of ...
    way, h, homes, left = 2 * K, F(0), [], None
    for _ in range(12):
        homes.append(h); a = h + (x - h) % way // 1; b = a + 1
        if left is None: left = (a, b)
        else:
            k = round((left[0] - a) / way); a, b = a + k * way, b + k * way
            left = (max(left[0], a), min(left[1], b))
        assert (x - left[0]) % way <= left[1] - left[0]
        h = ((a + b) / 2 if by == "last" else (left[0] + left[1]) / 2) % way
    return homes, left[1] - left[0]
for K in (2, 3, 5):
    xs = [F(random.randrange(10**9), 10**9) * 2 * K for _ in range(300)]
    last = [acts(K, x, "last") for x in xs]; every = [acts(K, x, "all") for x in xs]
    print(f"   K = {K}: at the middle of the last kept place alone, homes ever reached {len({h for hs, _ in last for h in hs})}, "
          f"what is left {max(w for _, w in last)} of a place; at the middle of what all the kept places leave, {max(w for _, w in every)}")
print("   and then, does the last home hold all the picks?")
for K in (2, 3, 4, 5, 8):
    homes = {}; clash = 0
    first = [(F(2 * j + 1, 2 * K), F(1, 2 * K), (j,)) for j in range(K)]
    acts = 0
    while first and acts < 9:
        acts += 1; nxt = []
        for h, half, picks in first:
            if h in homes: clash += 1
            homes[h] = picks
            for side in (0, 1): nxt.append((h + (half / 2 if side else -half / 2), half / 2, picks + (side,)))
        first = nxt
    print(f"   K = {K}: {len(homes)} runs of picks to {acts} acts, each with a last home of its own; shared: {clash}")
