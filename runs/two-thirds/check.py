# Are the two kinds of third connected? (plans/two-thirds.md)
#
# A third MEMBER is c in a + b + c = 1, a way the relation space can stand. A third PARTY is a thing that meets a pair and
# goes off changed. Quantum mechanics is put in: a pair is one thing on two ways, a and b its amplitudes with the phase
# held, a^2 + b^2 = 1; the third party starts at home e, is left at e by way a, and is turned by way b, to o e + k f, with
# o^2 + k^2 = 1. Exact in fractions unless a line says float. Made up from the premises: no evidence about the world.
import cmath
import math
import random
from fractions import Fraction as Q

import numpy as np

random.seed(1)
rng = np.random.default_rng(1)


def leg():  # a pair of fractions with squares adding to 1, neither nought
    while True:
        t = Q(random.randint(1, 40), random.randint(1, 40))
        if t != 1:
            a, b = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)
            return abs(a), b


cases = [(*leg(), *leg()) for _ in range(2000)]

print('1. A meeting is a turn of three members about the way that leaves the third party at home')
ok = 0
for a, b, o, k in cases:
    four = {('a', 'e'): a, ('a', 'f'): Q(0), ('b', 'e'): b * o, ('b', 'f'): b * k}      # the two things together
    turned = (a, o * b - k * 0, k * b + o * 0)                                          # (a, b, 0) turned about a
    ok += four[('a', 'f')] == 0 and (four[('a', 'e')], four[('b', 'e')], four[('b', 'f')]) == turned \
        and sum(x * x for x in turned) == 1
print(f'   {ok} of 2000 pairs: (a, b, 0) goes to (a, bo, bk), a the axis; one of the four ways the two things stand is empty')

print('   however large the third party and however many of them, how many members are there? (float)')
for ways in (2, 3, 4):
    worst = 0
    for _ in range(200):
        marks = np.ones((ways, 1), complex)
        for _ in range(random.randint(1, 4)):                                            # so many third parties
            d = random.randint(2, 5)
            m = rng.normal(size=(ways, d)) + 1j * rng.normal(size=(ways, d))
            m /= np.linalg.norm(m, axis=1)[:, None]
            marks = np.array([np.kron(x, y) for x, y in zip(marks, m)])
        low = np.linalg.qr(marks.T)[1].T                                                 # marks from way 1's own, in turn
        worst = max(worst, int((abs(low) > 1e-9).sum()))
    print(f'   a thing with {ways} ways: never more than {worst} members, {worst - ways} of them new')

print('2. What each two of the three say')
ok = 0
for a, b, o, k in cases:
    B, c = b * o, b * k
    kept = 2 * abs(a * c - 0 * B)                                                        # concurrence, 2|ad - bc| of the four
    seen, lean = 2 * a * B, a * a - (B * B + c * c)
    ok += kept == 2 * a * c and c / B == k / o and seen ** 2 + kept ** 2 + lean ** 2 == 1 and seen == 2 * a * b * o \
        and lean == 2 * a * a - 1
print(f'   {ok} of 2000: a with b, 2ab the pattern the pair still shows; b with c, c/b how far the third was turned;')
print('   a with c, 2ac what is kept between the two things; and (2ab)^2 + (2ac)^2 + (2a^2 - 1)^2 = 1, the place at twice')
print('   the turn from home a (Jakob and Bergou\'s relation, V^2 + C^2 + P^2 = 1)')

print('2b. Everything the pair does, alone or with one third party that stays, is a turn of (pattern, kept, lean)')


def rnd():  # the two things together, four fractions with squares adding to 1: rows the ways a and b, columns e and f
    a, b, o, k = random.choice(cases)
    p, q = leg()
    r = [[a * p, a * q], [b * o, b * k]]
    return r if random.random() < .5 else [[r[0][0], -r[0][1]], r[1]]


def place(m):
    (x, y), (z, w) = m
    return 2 * (x * z + y * w), 2 * (x * w - y * z), x * x + y * y - z * z - w * w      # pattern, kept, lean


own = lambda m, c, s: [[c * m[0][0] - s * m[1][0], c * m[0][1] - s * m[1][1]], [s * m[0][0] + c * m[1][0], s * m[0][1] + c * m[1][1]]]
meet = lambda m, c, s: [m[0], [c * m[1][0] - s * m[1][1], s * m[1][0] + c * m[1][1]]]
third = lambda m, c, s: [[c * r[0] - s * r[1], s * r[0] + c * r[1]] for r in m]
n = [0] * 5
for _ in range(2000):
    m, (c, s) = rnd(), leg()
    V, C, P = place(m)
    C2, S2 = c * c - s * s, 2 * s * c
    n[0] += V * V + C * C + P * P == 1
    n[1] += place(own(m, c, s)) == (C2 * V + S2 * P, C, C2 * P - S2 * V)                 # about kept, by twice the turn
    n[2] += place(meet(m, c, s)) == (c * V - s * C, s * V + c * C, P)                    # about lean, by the turn
    n[3] += place(third(m, c, s)) == (V, C, P)                                           # the third's own turning
    n[4] += place(meet(own(m, c, s), c, s)) != place(own(meet(m, c, s), c, s))
print(f'   {n[0]} of 2000 on the round of three squares; the pair\'s own turning turns pattern and lean and leaves what is kept: {n[1]};')
print(f'   a meeting turns pattern into kept and leaves the lean: {n[2]}; the third\'s own turning changes none: {n[3]};')
print(f'   the pair\'s turn first or the meeting first, two different places: {n[4]}')
m = [[Q(3, 5), Q(0)], [Q(4, 5), Q(0)]]
V, C, P = place(m)
o, k = Q(3, 5), Q(4, 5)
v, kept2 = V, C * C
for _ in range(2):
    kept2 += (v * k) ** 2
    v *= o
same = place(meet(meet(m, o, k), o, k))
print(f'   two meetings with the same third: pattern {same[0]}, kept {same[1]}; with two fresh ones: pattern {v}, kept squared {kept2}, no turn')

print('3. From the pair\'s side: b and c are one package')
ok = 0
for a, b, o, k in cases:
    ok += (b * o) ** 2 + (b * k) ** 2 == b * b and (2 * a * b * o) ** 2 < 4 * a * a * b * b
print(f'   {ok} of 2000: the shares of the two ways are as before; only kept reads of the pattern, 2ab short of its most, tell')
print('   and naming it the other way, the third party\'s home where way b leaves it, a and c are the package:')
ok = 0
for a, b, o, k in cases:
    one, two = (a, b * o, b * k), (a * o, a * k, b)
    ok += one[0] * one[1] == two[0] * two[2] and one[0] * one[2] == two[1] * two[2] and one != two
print(f'   {ok} of 2000: another place, with the same pattern and the same kept between the two. Which member is whose is the key\'s')

print('4. Reading the third party afterwards')
ok = 0
for a, b, o, k in cases:
    B, c = b * o, b * k
    ok += B / a == o * (b / a) and a * a + B * B == 1 - c * c
print(f'   {ok} of 2000: found at home, the pair\'s ratio b/a is o times what it was, a stretch, which no turn of the pair is;')
print('   found turned, the pair is at b. The first has chance 1 - c^2, the second c^2')

print('5. The same third party again, or a fresh one each time')
print('   K   steps    the same one, turned on    fresh ones    fresh ones needed for the pattern to fall to a half')
for K in (2, 4, 8, 16, 64):
    f = math.pi / (2 * K)
    print(f'   {K:<4d}{K:<9d}{abs(math.cos(K * f)):<27.4f}{math.cos(f) ** K:<14.4f}{math.log(.5) / math.log(math.cos(f)):.1f}')
print('   the same one after 2K steps: the whole pattern again, turned round:', all(
    abs(math.cos(2 * K * math.pi / (2 * K)) + 1) < 1e-12 for K in (2, 4, 8, 16, 64)))
a, b = Q(3, 5), Q(4, 5)
o, k = Q(12, 13), Q(5, 13)
p = (a, b, Q(0))
fwd = lambda p: (p[0], o * p[1] - k * p[2], k * p[1] + o * p[2])
back = lambda p: (p[0], o * p[1] + k * p[2], -k * p[1] + o * p[2])
print('   turned back by the same turn, it is as if it had not been:', back(fwd(p)) == p)
B, c2 = b, Q(0)
for _ in range(5):
    c2 += (B * k) ** 2
    B *= o
print('   five fresh ones: still three members, a^2 + b^2 + c^2 =', a * a + B * B + c2, '; the pattern is', o ** 5, 'of what it was')

print('6. What the third fixes: read the pair first or the third party first, the chances are to be the same')
# share of the far member at ratio s: W(s), odds R = W/(1 - W). Found at home, the ratio is o(t) s. The two orders agree
# just when R(s o(t)) = R(s)(1 - W(t)), for every s and t.
laws = {'s^2/(1 + s^2), Born\'s': lambda s: s * s / (1 + s * s), 's/(1 + s), lots pooled': lambda s: s / (1 + s),
        's^4/(1 + s^4)': lambda s: s ** 4 / (1 + s ** 4), '(2/pi) arctan s': lambda s: 2 / math.pi * math.atan(s),
        '1 - 2^(-s)': lambda s: 1 - 2 ** -s}
S = [.1 * 1.3 ** i for i in range(18)]
for name, W in laws.items():
    R = lambda s: W(s) / (1 - W(s))
    turn = max(abs(R(s / math.sqrt(1 + t * t)) / (R(s) * (1 - W(t))) - 1) for s in S for t in S)

    def o_of(s, t):  # the stretch that would make the orders agree at this s
        lo, hi, want = 0., 1., R(s) * (1 - W(t))
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if R(s * mid) < want else (lo, mid)
        return (lo + hi) / 2
    spread = max(max(o_of(s, t) for s in S) - min(o_of(s, t) for s in S) for t in S)
    print(f'   {name:25s} with the turn\'s stretch, off by up to {turn:7.1e}; with a stretch of its own, that stretch '
          f'{"the same from every s" if spread < 1e-9 else f"differs with s by up to {spread:.2f}"}')
print('   (float). A power has a stretch of its own, (1 + t^p)^(-1/p), and s^(p/2) for s makes it Born\'s: one law, renamed')

print('7. On the side: the loss of a read of K places is what fresh thirds would take, one for each step still to come')
for K in (2, 3, 8, 32):
    x = math.pi / (2 * K)
    left = 1.
    for j in range(1, 40):
        d = x / 2 ** j                                       # home's j-th step to come, in the pair's phase
        e1, e2 = (1, 1), (cmath.exp(1j * d), cmath.exp(-1j * d))
        left *= abs(sum(u * v for u, v in zip(e1, e2)) / 2)  # a third turned one way by a and the other by b
    print(f'   K = {K:<3d} pattern squared left by the thirds {left ** 2:.12f}   what the read holds {(math.sin(x) / x) ** 2:.12f}')

print('8. On the side: a pair met by others like it')
for K in (2, 3, 4, 5):
    good = 0
    for a, b, *_ in cases[:200]:
        re, im = Q(1), Q(0)
        for _ in range(K):
            re, im = re * a - im * b, re * b + im * a        # K of the pair together, the even and the odd counts of b
        norm = Q(2) ** (K - 1)                               # so many ways to each of the two, squared length
        good += (re * re + im * im) / norm == Q(1, 2 ** (K - 1))
    print(f'   K = {K}: K alike, read once together, give the K-fold turn with chance 1 in {2 ** (K - 1)}, the same at every place: {good} of 200')
