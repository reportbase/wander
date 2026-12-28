"""The six of R1934, tried by a second reader: its examples, worked again in fractions. plans/six-again.md"""
from fractions import Fraction as F

print('1. How much, not the same both ways: all to none over a third of the round, none to all over the rest')
def much(x, y):                              # how much there is of x at y
    d = (y - x) % 1
    return 1 - 3 * d if d <= F(1, 3) else (3 * d - 1) / 2
P = [F(i, 60) for i in range(60)]
print('   turns keep it:', all(much(x + t, y + t) == much(x, y) for x in P for y in P for t in (F(1, 60), F(7, 60))))
print('   the same way of standing only once, told by how much and which side:',
      all(len({(much(h, y), (y - h) % 1 <= F(1, 3)) for y in P}) == 60 for h in P[:5]))
A = [y for y in P if much(F(0), y) == 0]
print('   none of home is at', *A, '; how much of that place is at home:', much(A[0], F(0)))
print('   K steps, then K more, for K = 2 to 7:', *[f'{K * F(1, 3 * K)} {2 * K * F(1, 3 * K)}' for K in range(2, 8)])

print('2. All ratios with neither all a nor all b among them')
Q = sorted({F(p, q) for p in range(1, 9) for q in range(1, 9)})
m = lambda p, q: min(p / q, q / p)
print('   times anything keeps how much:', all(m(3 * p / 7, 3 * q / 7) == m(p, q) for p in Q for q in Q), '; the same both ways:', all(m(p, q) == m(q, p) for p in Q for q in Q))
print('   some place has none of home:', any(m(F(1), q) == 0 for q in Q))
print('   the ways from n on, for n = 1, 2, 3 and so on: every few share one, and any one named is past by n =', int(max(Q)) + 1)

print('3. A ring of 12: how wide a kept place is, in ways, and whether the next read can have two places in it')
for K in (2, 3, 6): print('   K =', K, ' width', 6 // K, ' two places in it:', 6 // K >= 2, ' a way at its middle:', (6 // K) % 2 == 0)

print('4. Two ways side by side, at K = 2: a place holds the end it starts from')
slot = lambda h, x: int(((x - h) % 1) * 4)
x, y = F(1, 7), F(1, 7) + F(1, 10**9)
print('   from the first of them, one place:', slot(x, x) == slot(x, y), '; from the one farther on:', slot(y, x) == slot(y, y))
