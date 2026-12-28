"""Does any of the three things held beside the six (R1936) follow from them? plans/three-beside.md
Exact but where it says computed; evidence of nothing about the world. Run: python3 -I runs/three-beside/check.py"""
from fractions import Fraction as F
from math import atan, pi

print('1. A read with endless places, each with a width: from home, slots each half as wide as the last, closing on 1/4 of the round')
e = [F(0)] + [F(1, 4) - F(1, 4) / 2**n for n in range(1, 40)]
w = [q - p for p, q in zip(e, e[1:])]
print('   every one has a width:', all(x > 0 for x in w), '; each has a next after it:', all(e[i + 1] == e[i] + w[i] for i in range(39)))
gap = [F(1, 4) - x for x in e]
print('   the slot that starts at 1/4 has none next before it: each of the first', len(w), 'stops short of 1/4:', all(g > 0 for g in gap), '; the last by', f'{float(gap[-1]):.0e}')
print('   any of them can be read again, by its own halves:', all(x / 2 > 0 for x in w))
print('   alike instead, each as wide as the first, how many fit in the round at most:', int(1 / w[0]), '; as wide as the tenth:', int(1 / w[9]))

print('2. Steps counted anew. True turn t of a place, own count s: n goes of (3 + 4i)/5 are given n goes of another turn')
t, s = atan(4 / 3) / pi % 1, 2 ** .5 % 1            # places are lines, so a round is half a turn; both never come home
near = lambda x: min(x % 1, -x % 1)
P = [(n, near(n * s), near(n * t)) for n in range(1, 20001)]
L = [p for p in P if p[1] < 1e-3]
print('   places within 1/1000 of home by their own count, of 20,000:', len(L), '; how far from home by the true turn: from',
      f'{min(p[2] for p in L):.3f} to {max(p[2] for p in L):.3f} (1/2 is what lies across)', '(computed)')
print('   their mean, 1/4 if they lie evenly:', f'{sum(p[2] for p in L) / len(L):.3f}')

print('3. Two reads toward x and y from a home off their line, cut between them: two sectors, ends counted in')
def side(p, q, x): return (p[1]*q[2]-p[2]*q[1])*x[0] + (p[2]*q[0]-p[0]*q[2])*x[1] + (p[0]*q[1]-p[1]*q[0])*x[2]
p, x, y, c, d = (1, 0, 0), (1, 1, 2), (1, 2, 1), (0, 1, 1), (0, 1, -1)
R = [(i, j, k) for i in range(-4, 5) for j in range(-4, 5) for k in range(-4, 5) if (i, j, k) != (0, 0, 0)]
f = lambda z: side(p, c, z) * side(p, d, z)
print('   every way is in one or the other:', all(f(z) >= 0 or f(z) <= 0 for z in R), '; x and y each in one alone:', f(x) * f(y) < 0)

print('4. Names by counting steps, home to across, j to K - j')
n = lambda b, a: (atan(b / a) / (pi / 2)) / (1 - atan(b / a) / (pi / 2))
print('   a pair: the exchange turns it over:', abs(n(2, 1) * n(1, 2) - 1) < 1e-12, '; nothing else is asked of a pair')
for a, b, c_ in ((1, 2, 3), (1, 1, 2), (2, 3, 7)):
    print('   three,', (a, b, c_), ': b/a, c/b and a/c by count multiply to', f'{n(b, a) * n(c_, b) * n(a, c_):.4f}', '; by crossing to', F(b, a) * F(c_, b) * F(a, c_), '(computed)')
