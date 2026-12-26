# Joined at any count (*Reads and Writes* section 3, C3.20; 26 Dec 2026). Tom, after "The stretch tells K": "you can prove this at any N, by showing the
# first and last items are joined at any N." Mathematics; needs mpmath.
#   python3 -I runs/read-alone/joined.py | diff - runs/read-alone/joined.txt
# A step is one move of the line that takes mixtures to mixtures, the same from every mark: M = [[p, q], [r, s]] on pairs (a, b). "Joined after N" is that N
# steps bring a mark home. If one mark that is not left where it is comes home, so does every one, since N steps are then no move at all (three marks kept).
from fractions import Fraction as F
import random
from mpmath import mp, mpf, sin, cos, pi, rand, nstr
random.seed(26); mp.dps = 400
det = lambda p, q: p[0] * q[1] - p[1] * q[0]                       # marks held as pairs, so the horizon is a mark like any other
cross = lambda p, q, r, s: det(r, p) * det(s, q) / (det(r, q) * det(s, p))

print('1. Four in a row under one step have one number, x/(x - 1) with x = (p + s)^2/(ps - qr), whichever mark they begin at.')
n = off = 0
while n < 3000:
    p, q, r, s = (F(random.randint(-9, 9)) for _ in range(4)); D = p * s - q * r; T = p + s
    if D <= 0 or T == 0 or T * T == D: continue
    a = [(F(random.randint(-9, 9)), F(random.randint(1, 9)))]
    for _ in range(3): a.append((p * a[-1][0] + q * a[-1][1], r * a[-1][0] + s * a[-1][1]))
    if det(a[1], a[0]) == 0: continue
    x = T * T / D; off += cross(*a) != x / (x - 1); n += 1
print(f'   In fractions, {n} steps and marks by chance: off in {off}.')
print('   Even marks 0 1 2 3:', cross(*[(F(k), F(1)) for k in range(4)]), '  doublings 1 2 4 8:', cross(*[(F(2) ** k, F(1)) for k in range(4)]), '  and a turn has more than 4/3.')

print('\n2. Only a turn comes home, at any N.')
print('   N steps are M times u(N) less u(N - 1), with u(1) = 1, u(0) = 0 and each the last times (p + s) less the one before times (ps - qr). So they are no move only where u(N) = 0.')
print('   At x = 4, even steps, u(N) is N, and past x = 4, doublings and their like, it is more: never 0. Below x = 4, the turns, every way it can be 0 is found:')
def u(N, x):                                                     # u(N) with ps - qr = 1; an odd one is a polynomial in x, an even one that times p + s, left out here: where p + s = 0 every mark is home at the second step
    e, o = F(0), F(1)                                            # u(0)/T and u(1)
    if N % 2 == 0:
        for k in range(1, N): e, o = (e, x * e - o) if k % 2 == 0 else (o - e, o)
        return e
    for k in range(1, N): e, o = (o - e, o) if k % 2 else (e, x * e - o)
    return o
allin = True; short = True; big = True
for N in range(3, 121):
    want = (N - 1) // 2                                          # as many places as the polynomial's degree
    pts = [F(0)] + [F(int(2 ** 40 * 4 * float(cos((j + 0.5) * pi / N)) ** 2), 2 ** 40) for j in range(want - 1, 0, -1)] + [F(4)]
    v = [u(N, x) for x in pts]; allin &= sum(v[i] * v[i + 1] < 0 for i in range(len(v) - 1)) == want
    big &= u(N, F(4)) == (N if N % 2 else F(N, 2)) and all(abs(u(N, F(4) + d)) > abs(u(N, F(4))) for d in (F(1, 100), F(1), F(50)))
print('   N = 3 to 120, in fractions: as many changes of sign between x = 0 and 4 as there can be zeros, so all are there:', allin, '  none at 4, nor at three places past it:', big)

print('\n3. The count, from four edges alone: go on by the one number, each next mark the one that gives the last three the same, till the first comes round.')
def nxt(p, q, r, c):
    A, B = det(r, p), c * det(r, q); s = (A * q[0] - B * p[0], A * q[1] - B * p[1]); m = max(abs(s[0]), abs(s[1])); return (s[0] / m, s[1] / m)
def run(four, most):
    c = cross(*four); a = list(four)
    for n in range(4, most + 1):
        a.append(nxt(a[-3], a[-2], a[-1], c))
        if abs(det(a[n], a[0])) < mpf(10) ** -60: return n
    return None
def line(a):                                                     # the line tilted, slid and resized by chance
    while True:
        m = [mpf(random.randint(-40, 40)) / 10 for _ in range(4)]
        if abs(m[0] * m[3] - m[1] * m[2]) > .5: return [(m[0] * x + m[1] * y, m[2] * x + m[3] * y) for x, y in a]
def ring(N, times=1): e = mpf(random.randint(0, 10 ** 6)) / 10 ** 6 * pi; return line([(sin(e + j * times * pi / N), cos(e + j * times * pi / N)) for j in range(4)])
bad = [N for N in list(range(4, 201)) + [997, 1000] if run(ring(N), N + 5) != N]
print('   Rings of 4 to 200 places, of 997 and of 1000, each from a place and on a line got by chance: wrong at', bad)
print('   Even marks, 5000 steps:', run([(mpf(k), mpf(1)) for k in range(4)], 5000), '  doublings, 1000 steps:', run([(mpf(2) ** k, mpf(1)) for k in range(4)], 1000))
print('   A read of K = 2 to 64 comes home after 2K and not before, so K steps end at another place and K more come home:', all(run(ring(2 * K), 2 * K + 5) == 2 * K for K in range(2, 65)))

print('\n4. Joined is not enough by itself.')
for N in (8, 93):
    m = [(F(k), F(1)) for k in range(N)]; c = [cross(*[m[(j + i) % N] for i in range(4)]) for j in range(N)]
    print(f'   {N} even marks, the last called next to the first: the fours have the numbers', ', '.join(f'{v} ({c.count(v)} times)' for v in sorted(set(c))) + '; one step for all has one')
c = cross(*ring(7, 2)); print('   And a turn can come home after more than one time round: steps of 2/7 of it join after', run(ring(7, 2), 50), 'with the number', nstr(c, 6), 'against', nstr(cross(*ring(7)), 6), 'for 7 places once round.')
print('\nClassical: the three kinds of step on a line, and that one which comes home after N goes is a turn by some N-th parts of the way round.')
