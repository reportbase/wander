"""What the two clauses of the K places do for the weight (plans/one-step.md, R1850). Exact, in fractions.

A read's K steps taken twice leave its places and are a reflection, with that read as axis and a centre off it. On any
read through the centre the reflection keeps two places: the centre, and where that read meets the axis."""
from fractions import Fraction as F
import random
random.seed(1850)

def refl(c, x):
    """The change of names on a read's ratios that keeps the two places c and x and nothing else, as a 2 by 2."""
    return ((c + x, -2 * c * x), (F(2), -(c + x)))
def mul(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def go(M, s): return (M[0][0] * s + M[0][1]) / (M[1][0] * s + M[1][1])
def kind(M):
    d = M[0][0] * M[1][1] - M[0][1] * M[1][0]; t = M[0][0] + M[1][1]
    q = t * t / d - 4
    return 'stretch' if q > 0 else 'turn' if q < 0 else 'slide'
def r(): return F(random.randint(-40, 40), random.randint(1, 9))

print('1. Two reads\' own reflections, met on a third read: each keeps a centre and a place on its axis')
own = {'stretch': 0, 'turn': 0, 'slide': 0}; car = dict(own)
for _ in range(4000):
    c1, c2, x1, x2 = r(), r(), r(), r()
    if 0 in (c1, c2) or c1 == c2 or len({c1, x1}) < 2 or len({c2, x2}) < 2: continue
    own[kind(mul(refl(c1, x1), refl(c2, x2)))] += 1
    if c1 * c2 != -1: car[kind(mul(refl(c1, -1 / c1), refl(c2, -1 / c2)))] += 1
print('   what lies across chosen read by read:', own)
print('   what lies across carried along (across from s is -1/s):', car)

print('2. A stretch keeps no weight: the places from 1 to 2 under one, gone through 1, 5 and 20 times')
M = mul(refl(F(1), F(3)), refl(F(5), F(6))); lo, hi = F(1), F(2)
for n in range(1, 21):
    lo, hi = go(M, lo), go(M, hi)
    if n in (1, 5, 20): print(f'   {n:2} goes: {float(lo):.6f} to {float(hi):.6f}')

print('3. By turns the weight 1/(1 + s^2) is kept: s to (ps + q)/(-qs + p)')
bad = 0
for _ in range(2000):
    p, q, s = r(), r(), r()
    if p - q * s == 0 or (p, q) == (0, 0): continue
    t = (p * s + q) / (p - q * s); ds = (p * p + q * q) / (p - q * s) ** 2
    bad += ds / (1 + t * t) != 1 / (1 + s * s)
print('   wrong:', bad)
