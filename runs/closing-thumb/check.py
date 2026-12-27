"""What joining does to the thumb, what the count of members gives, and a system as a member.
Parts 1 to 3 are exact (fractions, or closed forms); part 4 draws, seed 4. See plans/closing-thumb.md."""
from fractions import Fraction as F
from math import gamma, pi
import random
import numpy as np


def mul(A, B):
    n = len(A)
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)) for i in range(n))


def eye(n):
    return tuple(tuple(F(i == j) for j in range(n)) for i in range(n))


def turn(n, i, j, up, back):
    """a quarter turn of members i and j: i goes to up * j, and j to -back * i"""
    M = [list(r) for r in eye(n)]
    M[i][i] = M[j][j] = F(0)
    M[j][i], M[i][j] = F(up), -F(back)
    return tuple(map(tuple, M))


def closes(G, cap=3000):
    """how many different turns the quarter turns G make, or None past the cap"""
    seen = {eye(len(G[0]))}
    todo = list(seen)
    while todo:
        new = []
        for A in todo:
            for g in G:
                B = mul(g, A)
                if B not in seen:
                    seen.add(B)
                    new.append(B)
        if len(seen) > cap:
            return None
        todo = new
    return len(seen)


def three(x, y, z):
    return [turn(3, 0, 1, x, 1 / F(x)), turn(3, 1, 2, y, 1 / F(y)), turn(3, 2, 0, z, 1 / F(z))]


print('1. ONE PAIR')
for t in (F(1), F(2), F(7, 3)):
    print('   thumb', t, 'and its inverse back: turns', closes([turn(2, 0, 1, t, 1 / t)]))
for t in (F(1), F(2), F(1, 2)):
    print('   thumb', t, 'the same both ways: turns', closes([turn(2, 0, 1, t, t)], 200))

print('2. THREE PAIRS, a thumb each, a-b, b-c, c-a')
for t in ((1, 1, 1), (2, 3, F(1, 6)), (2, 3, F(1, 5)), (2, 2, 2), (F(101, 100),) * 3):
    x, y, z = map(F, t)
    A, B, C = three(x, y, z)
    L = mul(C, mul(B, A))
    print('  ', [str(v) for v in (x, y, z)], 'round the loop', x * y * z, ' a comes back as', L[0][0], 'of itself; turns', closes([A, B, C]))
rnd = random.Random(1)
bad = 0
for _ in range(2000):
    x, y, z = (F(rnd.randint(1, 60), rnd.randint(1, 60)) for _ in range(3))
    A, B, C = three(x, y, z)
    L = mul(C, mul(B, A))
    if not (L[0][0] == x * y * z and L[1][0] == L[2][0] == 0):
        bad += 1
print('   2,000 triples: a comes back as the product of itself, wrong', bad)
bad = 0
for _ in range(60):
    x, y = (F(rnd.randint(1, 60), rnd.randint(1, 60)) for _ in range(2))
    bad += closes(three(x, y, 1 / (x * y))) != 24
print('   60 triples whose product is 1: turns not 24,', bad)

print('3. THE COUNT: members, pieces, total of one, total joined, pairs, thumbs free, turns')
for n in range(1, 6):
    whole = 2 * pi ** (n / 2) / gamma(n / 2)
    u = [F(1), F(2), F(5), F(7), F(3)][:n]
    G = [turn(n, i, j, u[j] / u[i], u[i] / u[j]) for i in range(n) for j in range(i + 1, n)]
    print('  ', n, 2 ** n, f'{whole / 2 ** n:.6f} {whole:.6f}', n * (n - 1) // 2, n - 1, closes(G) if G else 1)

print('4. A SYSTEM AS A MEMBER: quarter, middle and three quarters of the share (the Cauchy: 0.414 1 2.414)')
rng = np.random.default_rng(4)
M = 1_000_000


def q(t):
    return ' '.join(f'{v:.3f}' for v in np.quantile(np.abs(t), (.25, .5, .75)))


def size(k):
    return np.sqrt(sum(rng.standard_normal(M) ** 2 for _ in range(k)))


for k in (1, 2, 4, 16, 64):
    print('   its members counted,', k, 'against', k, ':', q(size(k) / size(k)))
X = rng.standard_normal((4, M))
print('   two and two counted, a member of one against a member of the other:', q(X[2] / X[0]))
a = [pi / 2 * rng.random(M) for _ in range(3)]
print('   each system one member, whole against whole:', q(np.tan(a[0])), ' inside one:', q(np.tan(a[1])))
print('   each system one member, a member inside one against a member inside the other:', q(np.tan(a[0]) * np.cos(a[2]) / np.cos(a[1])))

print('5. FACINGS: swap a and b, and a quarter turn of thumb t is one of thumb 1/t (run the other way)')
P = ((F(0), F(1)), (F(1), F(0)))
bad = 0
for _ in range(2000):
    t = F(rnd.randint(1, 60), rnd.randint(1, 60))
    bad += mul(P, mul(turn(2, 0, 1, t, 1 / t), P)) != turn(2, 0, 1, -1 / t, -t)
print('   2,000 thumbs, wrong', bad, '; so unchanged by the swap only where t = 1/t, t = 1')

print('6. PACKAGING: four members as (a, b) and (c, d)')
X = np.abs(X)
X /= np.sqrt((X ** 2).sum(0))
p, r = np.hypot(X[0], X[1]), np.hypot(X[2], X[3])
o, i, j = r / p, X[1] / X[0], X[3] / X[2]
for lo, hi in ((0, .5), (.5, 2), (2, np.inf)):
    print(f'   whole against whole where b/a is {lo} to {hi}:', q(o[(i > lo) & (i < hi)]))
c = 1 / np.sqrt(1 + o * o)
back = np.array([c / np.sqrt(1 + i * i), c * i / np.sqrt(1 + i * i), c * o / np.sqrt(1 + j * j), c * o * j / np.sqrt(1 + j * j)])
print(f'   the four members rebuilt from the three shares, worst miss {np.abs(back - X).max():.1e}')
Y = np.abs(rng.standard_normal((3, M)))
print('   a against (b, c), the members inside counted:', q(np.hypot(Y[1], Y[2]) / Y[0]), ' greatest a, b, c:', *(f'{(Y.argmax(0) == k).mean():.3f}' for k in range(3)))
t, u = (pi / 2 * rng.random(M) for _ in range(2))
Z = np.array([np.cos(t), np.sin(t) * np.cos(u), np.sin(t) * np.sin(u)])
print('   a against (b, c), the package counted as one:', q(np.tan(t)), ' greatest a, b, c:', *(f'{(Z.argmax(0) == k).mean():.3f}' for k in range(3)))

print('7. A READ IS ONE RELATION: home against one place across, and against every place across totalled')
N = M // 4
for n in (2, 3, 4, 8, 20):
    X = rng.standard_normal((n, N))
    u = np.abs(rng.standard_normal(n - 1))
    u /= np.linalg.norm(u)
    print('  ', n, 'facings: toward one place', q(u @ X[1:] / X[0]), ' totalled', q(np.sqrt((X[1:] ** 2).sum(0)) / X[0]))

print('8. ON A TRIANGLE: the line from each corner through the level place of the side across from it')
CORNER = ((F(0), F(0)), (F(1), F(0)), (F(0), F(1)))


def lines(x, y, z):
    """the three lines, each as the numbers of p X + q Y + r = 0; the level place of a thumb t is t/(1 + t) of the way along"""
    out = []
    for i, t in enumerate((x, y, z)):
        A, B, C = CORNER[i], CORNER[(i + 1) % 3], CORNER[(i + 2) % 3]
        M = tuple(A[k] + (B[k] - A[k]) * t / (1 + t) for k in (0, 1))
        out.append((M[1] - C[1], C[0] - M[0], M[0] * C[1] - C[0] * M[1]))
    return out


def together(L):
    (a, b, c), (d, e, f), (g, h, i) = L
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g) == 0


for t in ((1, 1, 1), (2, 3, F(1, 6)), (2, 3, F(1, 5)), (F(101, 100),) * 3):
    print('  ', [str(F(v)) for v in t], 'the three lines meet in one place:', together(lines(*map(F, t))))
bad = off = 0
for _ in range(2000):
    x, y = F(rnd.randint(1, 40), rnd.randint(1, 40)), F(rnd.randint(1, 40), rnd.randint(1, 40))
    z = 1 / (x * y)
    L = lines(x, y, z)
    bad += not together(L)
    whole = 1 + x + x * y                                # the piles 1, x and x y, each at its corner
    X, Y = x / whole, x * y / whole
    off += any(u * X + v * Y + w != 0 for u, v, w in L)
    bad += together(lines(x, y, z * F(rnd.randint(2, 9))))
print('   2,000 triples whose product is 1, and as many whose is not: wrong', bad, '; the meeting place not where the piles 1, x and xy balance,', off)
wrong = sum(together(lines(*(F(n, 60),) * 3)) != (n == 60) for n in range(1, 241))
print('   one thumb for all three, from 1/60 to 4 by sixtieths: they meet at 1 alone, wrong', wrong)
