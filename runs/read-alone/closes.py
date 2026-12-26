# By what each vantage knows a ring closes (*Reads and Writes* section 6, C6.7; 26 Dec 2026, Tom: "this may offer a more specific contrast of shv and dhv.
# in shv, the fisheye is the circles curviture, but you never see it because a correctly derived k collapses the circularity to zero.  yet the first and last items
# join.", then, of the wording worked out from it, "yes, add the contrast to section 6"). Mathematics; needs mpmath.
#   python3 -I runs/read-alone/closes.py | diff - runs/read-alone/closes.txt
from fractions import Fraction as F
import random
from mpmath import mp, mpf, mpc, tan, sin, cos, atan, atan2, pi, sqrt, nstr, taylor
random.seed(26); mp.dps = 40
q = lambda a, b: F(random.randint(a, b), random.randint(1, 9))
def number(e): return (e[2] - e[0]) * (e[3] - e[1]) / ((e[2] - e[1]) * (e[3] - e[0]))

print('1. The dual vantage: three marks on a circle, with their lengths, give the curve\'s size, one over the radius, however fine the count. In fractions, squared:')
def on(R, c, s): return c[0] + R * (1 - s * s) / (1 + s * s), c[1] + R * 2 * s / (1 + s * s)
n = off = 0
while n < 3000:
    R = q(1, 20); c = (q(-9, 9), q(-9, 9)); s = q(-9, 9); step = F(1, random.randint(2, 400))
    if s * step == 1: continue
    s2 = (s + step) / (1 - s * step)
    if s2 * step == 1: continue
    p = [on(R, c, x) for x in (s, s2, (s2 + step) / (1 - s2 * step))]
    d2 = lambda a, b: (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
    two = (p[1][0] - p[0][0]) * (p[2][1] - p[0][1]) - (p[2][0] - p[0][0]) * (p[1][1] - p[0][1])
    n += 1; off += 4 * two * two / (d2(p[0], p[1]) * d2(p[1], p[2]) * d2(p[0], p[2])) != 1 / R ** 2
print(f'   {n} circles, places and steps by chance, a step from a half to a four-hundredth as a half-slope: wrong in {off}.')
def bends(N):
    p = [mpc(cos(2 * pi * j / N), sin(2 * pi * j / N)) for j in range(N)]; tot = mpf(0)
    for j in range(N):
        u, v = p[(j + 1) % N] - p[j], p[(j + 2) % N] - p[(j + 1) % N]; w = v / u; tot += atan2(w.imag, w.real)
    return tot / (2 * pi)
print('   And it closes because its bends add up. Each corner\'s bend from the marks, all of them together, in whole turns:', ', '.join(f'{N} corners {nstr(bends(N), 12)}' for N in (5, 16, 64)))

print('\n2. The single vantage, from where it stands: each place is the last with one step composed, so every one looks the same, at every K, K = 2 among them (stands.py, joined.py).')

print('\n3. The single vantage, on a line, no length known: what four edges in a row show is how far their one number stands over 4/3, the even one. It is t^2/(3 - t^2), t one step.')
n = off = 0
while n < 3000:
    t = F(random.randint(1, 60), 100); e = [q(-9, 9)]
    try:
        for _ in range(3): e.append((e[-1] + t) / (1 - e[-1] * t))
        got = number(e) / F(4, 3) - 1
    except ZeroDivisionError: continue
    n += 1; off += got != t * t / (3 - t * t)
print(f'   In fractions, {n} by chance: wrong in {off}.')
share = lambda x: tan(x) ** 2 / (3 - tan(x) ** 2); loss = lambda x: 1 - (sin(x) / x) ** 2 if x else mpf(0)
print('      K   four edges show   the quantization loss   one over the other   all 2K places\' together   K steps got from it, home to across, over a quarter turn')
for K in (2, 3, 4, 8, 16, 32, 64, 1000):
    x = pi / (2 * K); s = share(x); step = atan(sqrt(3 - 4 / (mpf(4) / 3 * (1 + s))))
    print(f'   {K:4d}   {nstr(s, 5):>15}   {nstr(loss(x), 5):>21}   {nstr(s / loss(x), 5):>18}   {nstr(2 * K * s, 5):>24}   {nstr(K * step / (pi / 2), 12)}')
print('   For a fine read both are x^2/3, x = pi/2K, which is pi^2/(12 K^2). Their next parts:', nstr(taylor(share, 0, 4)[4], 6), 'and', nstr((loss(mpf('1e-6')) - mpf('1e-12') / 3) / mpf('1e-24'), 6), 'of x^4.')

print('\n4. Never nothing: t^2/(3 - t^2) is nought only where t is, and one of the K steps from home to across never is. Even steps show nought, and never come home (joined.py).')
print('\n5. The whole line swells as much at every K: a place half way round to the horizon over the one straight ahead, K = 4, 16, 64, 1000:', ', '.join(nstr((tan(pi / 4 + pi / (4 * K)) - tan(pi / 4 - pi / (4 * K))) / (2 * tan(pi / (4 * K))), 6) for K in (4, 16, 64, 1000)))
print('\nClassical: the curve of three points (Menger), the bends of a closed figure adding to a whole turn, and that a number of four near points feels a change only by the square of the step (the Schwarzian).')
