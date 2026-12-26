# K is when the fisheye stops mattering (*Reads and Writes* section 3, C3.22, R1870; 26 Dec 2026, Tom: "relation space
# does not give K.  k is when the fish eye distortion is small enough not to matter."; part 7 is R1876's). Mathematics; needs mpmath.
#   python3 -I runs/read-alone/matters.py | diff - runs/read-alone/matters.txt
from fractions import Fraction as F
import random
from mpmath import mp, mpf, tan, sin, pi, sqrt, nstr
random.seed(26); mp.dps = 40

add = lambda s, t: (s + t) / (1 - s * t)
step = lambda K: tan(pi / (2 * K))                              # the slope of one step
eye = lambda K: sqrt(1 + step(K) ** 2) - 1                      # the outer half of the place next to home over the inner, less 1
half = lambda K: tan(pi / (4 * K))
amount = lambda K: step(K) - 2 * half(K)                        # the outer half's width less the inner's, the scale being 1

def first(f, e):
    K = 2
    while f(K) > e: K += 1
    return K

print('1. The place next to home runs from 0 to t. Cut it into two halves alike in weight, at u, two steps of u making t.')
print('   The outer half over the inner, squared, against 1 + t^2, in fractions:')
off = 0
for _ in range(3000):
    u = F(random.randint(1, 200), random.randint(201, 2000)); t = add(u, u)
    off += ((t - u) / u) ** 2 != 1 + t * t
print(f'   3000 places by chance: wrong in {off}.')

print('2. The fisheye there, sqrt(1 + t^2) - 1; the second place over the first, less 1; and the quantization loss:')
print('       K     fisheye      2nd over 1st   pi^2/8K^2    loss         fisheye/loss')
for K in (2, 3, 4, 8, 16, 32, 64, 1024):
    x = pi / (2 * K); t = step(K); loss = 1 - (sin(x) / x) ** 2
    nxt = nstr((add(t, t) - t) / t - 1, 5) if K > 2 else 'endless'
    print(f'   {K:6d}   {nstr(eye(K), 5):>10s}   {nxt:>10s}   {nstr(pi ** 2 / (8 * K * K), 5):>10s}   {nstr(loss, 5):>10s}   {nstr(eye(K) / loss, 5):>8s}')
print('   The second place over the first at 2K is the two halves at K: ' +
      ', '.join(f'K {K}: ' + ('the same' if abs((add(step(2 * K), step(2 * K)) / step(2 * K) - 2) - eye(K)) < mpf(10) ** -35 else 'off') for K in (2, 3, 8, 100)))

print('3. The first K at which it is no more than a share given beforehand, by halves and by the next place over:')
for e in ('0.1', '0.01', '0.001', '0.0001'):
    e = mpf(e); K = first(eye, e); L = first(lambda k: eye(mpf(k) / 2), e)
    print(f'   {nstr(e, 1):>7s}: K = {K:3d} ({nstr(eye(K), 3)}, and {nstr(eye(K - 1), 3)} at one K less);  by the next place K = {L}')

print('4. Where what matters is an amount, the scale comes in. The outer half is wider by the scale times t - 2u, about')
print('   pi^3/32K^3. The first K, the scale being so many times what matters:')
print('   ' + ', '.join(f'{r}: K = {first(amount, 1 / mpf(r))}' for r in (100, 1000, 10 ** 4, 10 ** 5, 10 ** 6)))
print('   ' + ', '.join(f'K {K}: (t - 2u) K^3 = {nstr(amount(K) * K ** 3, 6)}' for K in (8, 64, 1024)) + f'; pi^3/32 = {nstr(pi ** 3 / 32, 6)}')

print('5. Farther out. The place that begins at the nexus over the first; its own two halves, less 1; the same times K; and the')
print('   last two places before the endless one, the outer over the inner:')
for K in (4, 8, 32, 256, 1024):
    s = [mpf(0)]
    for j in range(K - 1): s.append(add(s[-1], step(K)))
    w = [b - a for a, b in zip(s, s[1:])]
    m = add(s[K // 2], half(K)); own = (s[K // 2 + 1] - m) / (m - s[K // 2]) - 1
    print(f'   K {K:4d}: {nstr(w[K // 2] / w[0], 5):>7s}   {nstr(own, 4):>9s}   {nstr(own * K, 4):>6s}   {nstr(w[-1] / w[-2], 5):>7s}')

print('6. Any place can be home. Turned so that its near edge is home, a place runs from 0 to t again. In fractions:')
n = off = 0
while n < 3000:
    s, t = F(random.randint(-90, 90), random.randint(1, 9)), F(1, random.randint(2, 400))
    if s * t == 1: continue
    n += 1; off += add(add(s, t), -s) != t
print(f'   {n} places and steps by chance: wrong in {off}.')

print('7. One K for each threshold (R1876). The fisheye next to home and the quantization loss both fall at every step of K:')
top = 2000; e = [eye(K) for K in range(2, top + 1)]; l = [1 - (sin(pi / (2 * K)) / (pi / (2 * K))) ** 2 for K in range(2, top + 1)]
print(f'   K = 2 to {top}: the fisheye rises or stays in {sum(b >= a for a, b in zip(e, e[1:]))}, the loss in {sum(b >= a for a, b in zip(l, l[1:]))}, and at nothing in {sum(x <= 0 for x in e + l)}.')
bad = 0
for _ in range(500):
    y = mpf(10) ** random.uniform(-5.5, -0.4); under = [x < y for x in e]; k = under.index(True)
    bad += not all(under[k:]) or any(under[:k])
print(f'   500 thresholds by chance: a K past the first that is not under it, or one before it that is, in {bad}.')
