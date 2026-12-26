# The swelling added round (*Reads and Writes* section 6, C6.8; 26 Dec 2026, Tom: "if you added up the fish eye
# distortion of a given k all the way around the circle I wonder if that connects to the circle", then "Add it to the
# paper"). Mathematics; needs mpmath.
#   python3 -I runs/read-alone/round.py | diff - runs/read-alone/round.txt
from fractions import Fraction as F
import random
from mpmath import mp, mpf, tan, sin, pi, nstr
random.seed(26); mp.dps = 40

print('1. A place on the line is wider than the one straight ahead by its swelling, exactly 1 + s s\', s and s\' its edges,')
print('   s\' one step on from s, s\' = (s + t)/(1 - s t). In fractions:')
n = off = 0
while n < 3000:
    s = F(random.randint(-90, 90), random.randint(1, 9)); t = F(1, random.randint(2, 400))
    if s * t == 1: continue
    s2 = (s + t) / (1 - s * t); n += 1; off += (s2 - s) != t * (1 + s * s2)
print(f'   {n} places and steps by chance: wrong in {off}.')

print('2. The swelling taken out, every place is as wide as the one straight ahead, t = tan(pi/2K), and the K places from')
print('   home to what lies across add to K t. Against pi/2, beside what four edges show, the quantization loss and pi^2/12K^2:')
print('       K    K t over pi/2   four edges     loss         pi^2/12K^2')
for K in (2, 3, 4, 8, 16, 32, 64, 1024):
    x = pi / (2 * K); t = tan(x); loss = 1 - (sin(x) / x) ** 2
    print(f'   {K:6d}   {nstr(K * t / (pi / 2) - 1, 6):>12s}   {nstr(t * t / (3 - t * t), 6):>10s}   {nstr(loss, 6):>10s}   {nstr(pi ** 2 / (12 * K * K), 6):>10s}')
print('   For a fine read the excess is pi^2/12K^2 and then pi^4/120K^4: what is left after the first, times K^4,')
print('   ' + ', '.join(f'K {K}: {nstr((K * tan(pi / (2 * K)) / (pi / 2) - 1 - pi ** 2 / (12 * K * K)) * K ** 4, 8)}' for K in (64, 1024, 2 ** 20)) + f'; pi^4/120 = {nstr(pi ** 4 / 120, 8)}.')

print('3. The straight lines across the places of the circle drawn whole add to K sin(pi/2K), under pi/2. Their total over')
print('   pi/2, squared, less what a read of K keeps, 1 - the loss:')
print('   ' + ', '.join(f'K {K}: ' + ('0 to 35 places' if abs((K * sin(pi / (2 * K)) / (pi / 2)) ** 2 - (sin(pi / (2 * K)) / (pi / (2 * K))) ** 2) < mpf(10) ** -35 else 'off') for K in (2, 3, 8, 64)))
print('   and the two sums from either side, K sin(pi/2K) < pi/2 < K tan(pi/2K): ' + ', '.join(f'K {K}: {K * sin(pi / (2 * K)) < pi / 2 < K * tan(pi / (2 * K))}' for K in (2, 3, 8, 64, 1024)))

print('4. The widths themselves, swelling and all, from home to the last edge before the horizon, which is endless:')
for K in (2, 8, 64):
    t = tan(pi / (2 * K)); s = [mpf(0)]
    for j in range(K - 1): s.append((s[-1] + t) / (1 - s[-1] * t))
    print(f'   K {K}: {nstr(s[-1], 6)}, and the last place is endless')
