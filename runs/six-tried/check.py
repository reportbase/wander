"""The six of R1932, tried by a second reader: its chief counterexamples, worked again. plans/six-tried.md"""
from fractions import Fraction as F
from itertools import product

print('1. A crowd is parted by a read from inside it')
# a way is (part of the round, so many steps too small to add up), read as the first and then the second
def add(p, q): return ((p[0] + q[0]) % 1, p[1] + q[1])
def slot2(home, x):                                       # K = 2 right round: which of the 4 places x is in
    d = ((x[0] - home[0]) % 1, x[1] - home[1])
    if d[0] == 0 and d[1] < 0: return 3                   # just before home is the last place
    k = int(d[0] * 4)
    return k - 1 if d[0] * 4 == k and d[1] < 0 else k
x, y = (F(1, 7), 0), (F(1, 7), 1)
print('   the same place from the old home:', slot2((F(0), 0), x) == slot2((F(0), 0), y), '; from a home at the second of them:', slot2(y, x) == slot2(y, y))

print('2. A row for each home, and the rows not one row')
# dyadic parts of a round with a whole number beside; the amount hangs on plus or minus the difference alone
half = (F(1, 2), 0)
els = [(F(i, 64), n) for i in range(64) for n in range(-3, 4)]
def times(g, k): return ((g[0] * k) % 1, g[1] * k)
print('   ways that are their own mirror:', [str(g[0]) + ',' + str(g[1]) for g in els if times(g, 2) == (0, 0)])
print('   K for which some step comes to what lies across at the K-th go and not before:',
      [k for k in range(2, 17) if any(times(g, k) == half and all(times(g, j) != half for j in range(1, k)) for g in els)])

print('3. A ring of 12 ways has any place home, one row, and an end to every collection')
print('   K for which K steps come to what lies across:', [k for k in range(2, 13) if any(k * g % 12 == 6 and all(j * g % 12 != 6 for j in range(1, k)) for g in range(12))])

print('4. A record of any places at all is some moving thing\'s')
ok = True
for rec in product(range(4), repeat=5):                  # K = 2, right round 4; home to the middle, the next places as wide as the step
    home, w, thing = F(0), F(1, 4), []
    for k in rec:
        k %= int(1 / w); mid = home + (k + F(1, 2)) * w; thing.append(mid % 1)
        go = (mid - home + F(1, 2)) % 1 - F(1, 2); home = mid % 1
        w = F(1, 4)
        while w > abs(go): w /= 2
    # read the thing back by the same rule
    home, w, back = F(0), F(1, 4), []
    for t in thing:
        k = int(((t - home) % 1) / w); back.append(k); mid = home + (k + F(1, 2)) * w
        go = (mid - home + F(1, 2)) % 1 - F(1, 2); home = mid % 1; w = F(1, 4)
        while w > abs(go): w /= 2
    ok &= len(back) == 5 and all(b == a % 4 or b % 4 == a for a, b in zip(rec, back))
print('   all 1,024 records of five reads:', ok)

print('5. Two rows: a move done four times that brings all back, and is no contradiction')
q = lambda p: (1 - p[0], p[1] if p[0] else -p[1])         # changes the rows over, and turns one of them round
pts = [(r, v) for r in (0, 1) for v in (-2, -1, 1, 2)]
f = lambda p, n: p if n == 0 else f(q(p), n - 1)
print('   two goes move places:', any(f(p, 2) != p for p in pts), '; four bring all back:', all(f(p, 4) == p for p in pts))
maps = []                                                 # moves of two rows of 4 that keep or turn each row and may change them over
for sw, a, b in product((0, 1), repeat=3):
    maps.append({(r, v): (r ^ sw, (3 - v) if (a if r == 0 else b) else v) for r in (0, 1) for v in range(4)})
print('   moves of two rows that bring all back at the third go, other than moving nothing:',
      sum(all(m[m[m[p]]] == p for p in m) and any(m[p] != p for p in m) for m in maps))
