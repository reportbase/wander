"""Things in the world that halve their step (plans/halving-world.md).

Made-up rods and streams: they show what follows from the mechanics put in, and are no evidence about the world."""
from fractions import Fraction as F
import math, random
random.seed(1847)

print('1. A rod that breaks at the middle of each piece, against R1847\'s rule with m = 0 (exact, 1,000 grains, 12 acts)')
ok = True
for _ in range(1000):
    x = F(random.randrange(1, 10**12), 10**12)
    lo, hi, h, s = F(0), F(1), F(1, 2), F(1, 4)
    for _ in range(12):
        ok &= h == (lo + hi) / 2
        if x > h: lo, h = h, h + s
        else: hi, h = h, h - s
        s /= 2
    ok &= lo <= x <= hi and hi - lo == F(1, 2**12)
print('   the piece\'s middle is home by the rule at every act:', ok)

print('2. Where the pull is greatest, held along its length by a drag of like size everywhere (a tent), or bending by its own weight')
for name, f in (('drag', lambda x: min(x, 1 - x)), ('own weight', lambda x: x * (1 - x) / 2)):
    g = [i / 1000 for i in range(1001)]
    print(f'   {name}: greatest at {max(g, key=f)} of the piece; a half has {f(.5) * (F(1, 2) if name == "drag" else F(1, 4)) / f(.5)} of the whole\'s')

print('3. Breaks off the middle: a rod with flaws. Bits an act tells of a grain, and how long the piece with the grain is after 12 acts')
def rod(k, drag, n=4000, cells=400):
    """k: the Weibull modulus (large = strength alike everywhere). First break where pull / strength is greatest."""
    bits = L = 0.0
    for _ in range(n):
        best, u = -1, .5
        for i in range(1, cells):
            x = i / cells
            r = (min(x, 1 - x) if drag else 1.0) / (-math.log(random.random())) ** (1 / k)
            if r > best: best, u = r, x
        bits += -(u * math.log2(u) + (1 - u) * math.log2(1 - u))
    return bits / n
for k in (3, 10, 50):
    print(f'   strength spread, modulus {k:2}: held by a drag {rod(k, True, 400):.3f} bits an act; pulled alike all along {rod(k, False, 400):.3f}')
print(f'   a break anywhere alike: {1 / (2 * math.log(2)):.3f} = 1/(2 ln 2)')

print('4. Two like things sharing, one at s and one held at m, come to (s + m)/2: the rule\'s step')
s, m = F(1, 4), F(1, 16)
out = []
for _ in range(6): out.append(str(s)); s = (s + m) / 2
print('   ', ', '.join(out), '-> 1/16')

print('5. A piece that grows by m at each end between acts and splits at its middle holds a thing that moves at most m (exact)')
for m in (F(1, 64), F(1, 5)):
    good = True
    for _ in range(300):
        x = F(random.randrange(1, 10**9), 10**9); lo, hi = F(0), F(1)
        for _ in range(40):
            lo -= m; hi += m; x += m * F(random.randrange(-1000, 1001), 1000)
            mid = (lo + hi) / 2
            if x > mid: lo = mid
            else: hi = mid
            good &= lo <= x <= hi
    print(f'   m = {m}: held {good}; width after a split {float(hi - lo):.4f}, 2m = {float(2 * m):.4f}')

print('6. The rod\'s breaks and the read\'s edges are not the same places after the first: shares of b at K = 4')
t = math.tan(math.pi / 8)
print(f'   rod 1/4, 1/2, 3/4; read {t / (1 + t):.4f}, 1/2, {1 / (1 + t):.4f}')
