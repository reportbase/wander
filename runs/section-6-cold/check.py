# Sections 6 and 6a read cold: the figures behind the list in plans/section-6-cold.md (26 Dec 2026, Tom: "yes", asked
# whether to read them cold). Mathematics; needs mpmath. A few seconds.
#   python3 -I runs/section-6-cold/check.py | diff - runs/section-6-cold/check.txt
from math import gcd, log2
from mpmath import mp, mpf, tan, atan, sin, cos, pi, sqrt, nstr, nint, log, exp, quad
mp.dps = 30

print('1. A thumb of t, said two ways. By the first page the nexus goes to s = t, so a turn x has s = t tan x and relating is (s + u)/(1 - s u/t^2).')
print('   By 6a and 15b relating is (s + u)/(1 - t^2 s u), so s = tan(x)/t and the nexus is at s = 1/t. The exact points, b/a to 12 (the horizon left out):')
def exact(ang):
    out = []
    for a in range(1, 13):
        for b in range(-12, 13):
            if gcd(a, abs(b)) == 1 and any(abs(n * ang(mpf(b) / a) / pi - nint(n * ang(mpf(b) / a) / pi)) < mpf(10) ** -20 for n in range(1, 25)): out.append((mpf(b) / a, f'{b}/{a}'))
    return ', '.join(x for _, x in sorted(out))
for t2, name in ((mpf(3), '3'), (mpf(1) / 3, '1/3'), (mpf(2), '2')):
    t = sqrt(t2); print(f'   t^2 = {name:4s} nexus at t: {exact(lambda s: atan(s / t)):28s} nexus at 1/t: {exact(lambda s: atan(s * t))}')
print('   The count is the same either way, since t^2 and 1/t^2 are the same fraction times a square; the points are not.')

print('2. The straight lines across the places, their total over pi/2, squared: what a read of K keeps, or what it misses?')
for K in (2, 3, 8, 32):
    x = pi / (2 * K); r2 = (K * sin(x) / (pi / 2)) ** 2
    kept = (quad(lambda p: cos(2 * p), [-x / 2, x / 2]) / x) ** 2          # the phase's first harmonic kept over one even place, squared
    print(f'   K = {K:2d}: squared {nstr(r2, 6)}, what a phase told in 2K even places right round keeps {nstr(kept, 6)}, what it misses {nstr(1 - kept, 6)}')

print('3. A place half way round to the horizon over the one straight ahead, each faced at its middle:',
      ', '.join(f'K {K}: {nstr((tan(pi / 4 + pi / (4 * K)) - tan(pi / 4 - pi / (4 * K))) / (2 * tan(pi / (4 * K))), 5)}' for K in (2, 4, 8, 32)))
print('   and the K tan(pi/2K) of the next passage takes the place that starts straight ahead, one step wide:',
      ', '.join(f'K {K}: {nstr(tan(pi / (2 * K)), 5)} against {nstr(2 * tan(pi / (4 * K)), 5)}' for K in (2, 4, 8, 32)))

print('4. A wrong B*, f times too large or too small: what it costs each amount is the factor f, the same at every place, so it is least nowhere.')
print('   What is least at a median is the guess: known only to lie between lo and hi, the guess with the least worst factor is their middle by ratio.')
lo, hi = mpf(1), mpf(9); best = min((max(hi / g, g / lo), g) for g in [lo * (hi / lo) ** (mpf(i) / 1000) for i in range(1001)])
print(f'   between 1 and 9: guess {nstr(best[1], 6)}, worst factor {nstr(best[0], 6)}; the plain middle 5 has {nstr(max(hi / 5, mpf(5) / lo), 6)}')
print('   (The turn told is off by most at the nexus, not least: f = 1.1 at s = 0.1, 1, 10:', ', '.join(nstr(atan(mpf('1.1') * s) - atan(s), 4) for s in (mpf('0.1'), mpf(1), mpf(10))) + ')')

print('5. One among N by reads of K: by the handover ceil(log N / log K), and by moves, one bit a read once the first is had, at K = 8:')
for N, K in ((10, 8), (10 ** 6, 8), (10 ** 6, 64)):
    n, m = 1, K
    while m < N: m *= K; n += 1
    print(f'   N = {N}, K = {K}: {n} by the handover; {1 + max(0, -(-(log2(N) - log2(K)) // 1)):.0f} by moves')

print('6. The page K on a straight relation space: its K pointers are one look, each 1/(2K) of the whole weight, so its 2K finds once round are the places of a read of 2K: at K = 8, 16.')
print('7. An address in digits of the nexus, half of the way to the horizon: base 2', '0.1', 'and base 3', '0.' + '1' * 6 + '..., without end, so an odd K does not finish it either.')

import random
from fractions import Fraction as F
from math import atan2, cos as fcos, hypot, pi as fpi
print('8. Is the sign told by the crossings of the join, "counted while each step turns less than a quarter"? Two records with the same places:')
mul = lambda p, q: (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])
def place(p):                                        # turned back by whole quarters until neither part is negative
    a, b = p
    while not (a > 0 and b >= 0): a, b = b, -a
    return F(b, a)
for steps in ([(1, 3), (2, 1)] * 2, [(1, 3), (1, -2)] * 2):
    p, at = (1, 0), []
    for s in steps: p = mul(p, s); at.append(str(place(p)))
    print(f'   steps {steps}: ends at {p}, places {", ".join(at)}')
random.seed(6)
def wrong(most, both, n=4000):
    bad = 0
    for _ in range(n):
        p, was, turned = (1, 0), 0.0, 0.0
        for _ in range(random.randint(2, 8)):
            while True:
                s = (random.randint(1, 12), random.randint(-12 if both else 0, 12))
                if gcd(*s) == 1 and abs(atan2(s[1], s[0])) < most - 1e-9: break
            p = mul(p, s); now = atan2(place(p).numerator, place(p).denominator); q = fpi / 2
            turned += (now - was + q / 2) % q - q / 2 if both else (now - was) % q; was = now
        bad += abs(fcos(turned) - p[0] / hypot(*p)) > 1e-6
    return bad
print(f'   the sign read back from the places alone, wrong in: {wrong(fpi / 2, False)} of 4000 where every step goes one way and is under a quarter;')
print(f'   {wrong(fpi / 4, True)} of 4000 where steps go either way and each is under an eighth; {wrong(fpi / 2, True)} of 4000 where they go either way and each is under a quarter.')

print('9. Which circle has straight lines adding to K sin(pi/2K)? The unit circle about the vantage has K places from home to across, and the lines across them add to')
print('   2K sin(pi/4K). K sin(pi/2K) is a quarter of the 2K-sided polygon inside that circle, a side to every two places, as K tan(pi/2K) is a quarter of the one outside.')
for K in (2, 8): print(f'   K = {K}: over pi/2 and squared, the first {nstr((2 * K * sin(pi / (4 * K)) / (pi / 2)) ** 2, 5)}, the second {nstr((K * sin(pi / (2 * K)) / (pi / 2)) ** 2, 5)}, what a read keeps {nstr((sin(pi / (2 * K)) / (pi / (2 * K))) ** 2, 5)}')
print('   all-round.html faces each place at its middle, so its sum is over by', ', '.join(f'{nstr(100 * (2 * K * tan(pi / (4 * K)) / (pi / 2) - 1), 3)}% at K = {K}' for K in (2, 8)), 'where the passage has', ', '.join(f'{nstr(100 * (K * tan(pi / (2 * K)) / (pi / 2) - 1), 3)}%' for K in (2, 8)))
