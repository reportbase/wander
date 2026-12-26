"""The straight line's stretch, and what it tells of K (swing.html's still view, plans/claim-demos.md, section 15).
    python3 -I runs/read-alone/stretch.py > runs/read-alone/stretch.txt        a second or two; needs mpmath

Tom, 26 December 2026: "the fish eye distortion is always present with the ring", and then "the fish eye is the only known way that k could be derivred".

A read's K places are even round the ring.  On a straight line the edges lie at their slopes from where one stands, and the places swell."""
from mpmath import mp, mpf, tan, atan, sqrt, pi, rand, nstr
mp.dps = 50
step = lambda K: pi / 2 / K                                     # one place, as a part of the turn the dual vantage would name
cross = lambda f: (f[2] - f[0]) * (f[3] - f[1]) / ((f[2] - f[1]) * (f[3] - f[0]))
told = lambda K: 4 / (3 - tan(step(K)) ** 2)                      # by the slope of one step alone
back = lambda c: pi / 2 / atan(sqrt(3 - 4 / c))

print('1. The stretch is in the line and has no K in it.')
print('   One place, half way round to the horizon, against the one straight ahead:')
print('   ' + '   '.join(f'K = {K}: {nstr((tan(pi / 4 + step(K) / 2) - tan(pi / 4 - step(K) / 2)) / (2 * tan(step(K) / 2)), 5)}' for K in (2, 4, 8, 16, 32, 93, 1000)) + '   and 2 in the end, which is 1 + s^2 at s = 1')
print('   The old view of swing.html kept the middle place 52 wide in a frame of 860. The share of the way round that the frame held:')
print('   ' + '   '.join(f'K = {K}: {nstr(2 * atan(430 * tan(step(K)) / 52) / pi, 2)}' for K in (2, 4, 8, 16, 32, 93)) + '   the still view: 0.8 at every K')

print('\n2. Four edges in a row, on any straight line, tell K. With t the slope of one step, each edge the last with t composed, e -> (e + t)/(1 - e t),')
print('   (e3 - e1)(e4 - e2) / ((e3 - e2)(e4 - e1)) = 4/(3 - t^2), wherever they are on the ring, from wherever they are seen; t is tan(pi/2K).')
import random
from fractions import Fraction as F
random.seed(26)                                                 # mpmath draws from it, so that the output is the same each time
def row(e, t): f = [e]; [f.append((f[-1] + t) / (1 - f[-1] * t)) for _ in range(3)]; return f
pairs = [(F(-b, 41), F(a, 40)) for a in range(1, 40) for b in range(1, 40)]
print(f'   In fractions, with no angle and no root: {len(pairs)} pairs of a first edge and a step, off in {sum(cross(row(e, t)) != 4 / (3 - t * t) for e, t in pairs)} of them.')
print('   Tried from 300 places each, the line moved, turned, tilted and resized by chance (a map (p x + q)/(r x + s)):')
for K in (2, 3, 4, 8, 16, 32, 93):
    worst = mpf(0); kb = mpf(0)
    for _ in range(300):
        x = rand() * pi; p, q, r, s = [rand() * 4 - 2 for _ in range(4)]
        c = cross([(p * v + q) / (r * v + s) for v in (tan(x + j * step(K)) for j in range(4))])
        worst = max(worst, abs(c - told(K))); kb = max(kb, abs(back(c) - K))
    print(f'   K = {K:2d}   the number {nstr(told(K), 9):>11}   off by under 1e-40: {worst < mpf(10) ** -40}   K had back to 1e-38: {kb < mpf(10) ** -38}')
print('   The chord a + b = 1 is one of these lines, b/(a + b) being such a map of b/a. So it is the same number there.')

print('\n3. Even marks give 4/3, and that is no K at all.')
print('   How far over 4/3, times K^2: ' + '   '.join(f'{K}: {nstr((told(K) - mpf(4) / 3) * K * K, 4)}' for K in (4, 8, 32, 93, 1000)) + '   and pi^2/9 =', nstr(pi ** 2 / 9, 4), 'in the end')
print('   How near the four edges have to be placed, as a part of a place\'s width, to tell K from K + 1 at the worst:')
f0 = [mpf(0), mpf(1), mpf(2), mpf(3)]; h = mpf(10) ** -20
slope = sum(abs(cross([v + (h if i == j else 0) for i, v in enumerate(f0)]) - cross(f0)) / h for j in range(4))
print('   ' + '   '.join(f'K = {K}: 1 part in {nstr(2 * slope / (told(K) - told(K + 1)), 2)}' for K in (4, 8, 16, 32, 93)))

print('\n4. Fewer than four tell nothing of K. Any three marks on a line can be taken to any other three by such a map:')
def three(a, b):                                                # the map taking a's three to b's, by the cross-ratio with a fourth
    return lambda x: (lambda k: (b[0] * (b[1] - b[2]) - k * b[2] * (b[1] - b[0])) / ((b[1] - b[2]) - k * (b[1] - b[0])))((x - a[0]) * (a[1] - a[2]) / ((x - a[2]) * (a[1] - a[0])))
a = [tan(mpf('0.2') + j * step(4)) for j in range(3)]; b = [tan(mpf('-0.4') + j * step(93)) for j in range(3)]; m = three(a, b); e = mpf(10) ** -30
print('   three edges of K = 4 laid on three of K = 93, off by under 1e-25:', max(abs(m(a[0]) - b[0]), abs(m(a[1]) - b[1]), abs(m(a[2] + e) - b[2])) < mpf(10) ** -25)
print('\nThe pieces are classical: the cross-ratio of four lines through a point is the same on any line across them, and it is all that four have.')
