"""Told afresh from each home, or looked up in a list already made (R1952). Reads and Writes section 4, "Told afresh, or already built".
Exact but where it says computed; evidence of nothing about the world. Run: python3 -I runs/rebuilt/check.py"""
from fractions import Fraction as F
from math import tan, atan, pi
import random
random.seed(1952)
def off(s, e):            # how a thing at ratio s stands from a home at e; None is the horizon
    d = 1 + s * e
    return None if d == 0 else (s - e) / d

things = [F(random.randint(-40, 40), random.randint(1, 40)) for _ in range(60)]
homes = [h for h in (F(random.randint(-40, 40), random.randint(1, 40)) for _ in range(300)) if h]
print('1. By the relation, home moved to', len(homes), 'places in turn,', len(things), 'things')
print('   things whose ratio is left as it was by some move:', sum(off(s, e) == s for s in things for e in homes))
nex = [(e + 1) / (1 - e) if e != 1 else None for e in homes]
print('   the nexus of every home, told from that home, is 1:', all(n is None or off(n, e) == 1 for n, e in zip(nex, homes)))
def rel(s, t): return off(s, t)
ok = True
for e in homes[:60]:
    for s in things[:12]:
        for t in things[:12]:
            a, b = off(s, e), off(t, e)
            if a is not None and b is not None and rel(a, b) != rel(s, t): ok = False
print('   how two things stand to each other is the same from every home:', ok)

print('2. The K edges, told from home, laid at another home and told from there again (computed)')
for K in (2, 5, 12):
    w = 0
    for e in homes[:100]:
        for j in range(1, K):
            t = tan(j * pi / (2 * K)); f = float(e)
            if abs(1 - t * f) > 1e-3:
                s = (t + f) / (1 - t * f); w = max(w, abs((s - f) / (1 + s * f) - t) / t)
    print(f'   K = {K:2d}: the same numbers from every home, to {w:.0e}')

print('3. By a list of N items round')
N = 22   # by construction a move of the bar changes no item's number
print('   an item more in the list: the turn of every item but the first is changed:', all(F(i, N) != F(i, N + 1) for i in range(1, N)))
