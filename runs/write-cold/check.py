# The first page's three clauses for the write, run as they are written on a pair's ring (plans/write-cold.md).
# The ring is turned by an angle; home to what lies across is a quarter turn, 90 degrees, and the read's own turn is twice
# that angle, once right round being 2 pi. K places from home to what lies across, 2K right round. K for the next read is
# whole. Streams are made for it: no evidence about the world. Six seconds: python3 -I runs/write-cold/check.py
import numpy as np
from fractions import Fraction as F
P = np.pi
loss = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2          # 1 - sinc^2(pi/2K)
wrap = lambda d: (d + P / 2) % P - P / 2

def read(off, K):                                        # which place, and home's step to its middle
    w = P / (2 * K)
    k = np.clip(np.floor(off / w), -K, K - 1)
    return k, (k + .5) * w

print('1. HOW K IS MADE WHOLE. A thing that holds still, K = 2 at the first read, 200,000 places')
R = {'nearest': np.rint, 'down': lambda k: np.floor(k + 1e-9), 'up': lambda k: np.ceil(k - 1e-9)}
for r, f in R.items():
    rng = np.random.default_rng(1)
    x = rng.uniform(0, P, 200000); h = np.zeros_like(x); K = np.full_like(x, 2); same = []; far = 0; b = [1.]
    for i in range(9):
        k, s = read(wrap(x - h), K); h = h + s
        if i: far = max(far, np.mean((k < -2) | (k > 1)))
        K2 = np.maximum(2, f(P / abs(s))); same.append(np.mean(K2 <= K)); K = K2; b.append(np.log2(K).mean())
    print('  %-7s K does not grow at the first read for %.2f of them, at a later one for %.2f; outside the four nearest %.2f; bits a read %.2f'
          % (r, same[0], max(same[1:]), far, (b[9] - b[3]) / 6))

print('2. A THING THAT MOVES. The mean square of the move, as so many times the loss; the share the move takes from what is')
print('   held, as so many times the loss; and the mean square, as so many times home\'s own miss after a read')
def run(draw, n=3000, T=600, seed=2):
    rng = np.random.default_rng(seed)
    off = np.full(n, .01); K = np.full(n, 8.); L = E = S = 0; C = 0; c = 0
    for i in range(T):
        d = draw(rng, n); k, s = read(wrap(off + d), K); off = wrap(off + d) - s
        if i >= 150:
            L += loss(K).mean(); E += (4 * off * off).mean(); S += (4 * d * d).mean(); C += np.exp(2j * d).mean(); c += 1
        K = np.maximum(2, np.rint(P / np.maximum(abs(s), 1e-15)))
    return S / L, (1 - abs(C / c) ** 2) / (L / c), S / E
laws = {'a bell': lambda q: lambda r, n: r.normal(size=n) * q, 'even': lambda q: lambda r, n: r.uniform(-1, 1, n) * q * 3 ** .5,
        'one size': lambda q: lambda r, n: r.choice([-1., 1.], n) * q,
        'rests 9 in 10': lambda q: lambda r, n: r.normal(size=n) * q * (r.random(n) < .1)}
print('   spread of a move when one is made, in degrees of 90 to what lies across')
for nm, l in laws.items():
    print('  %-14s' % nm + '  '.join('%2d: %5.1f %5.1f %5.1f' % ((g,) + run(l(np.radians(g)))) for g in (1, 10, 20, 30, 45)))
for g in (.001, .01, .1):                                # the Cauchy as the law of the moves, scale g in the read's own turn
    print('  Cauchy, %5.3f  %5.1f %5.1f %5.1f' % ((g,) + run(lambda r, n: np.arctan(np.tanh(g / 2) * np.tan(P * (r.random(n) - .5))), 4000, 900)))

print('3. ONE JUMP OF 1, THEN A REST. Home was as near as you like before it, by d')
d = F(1, 10 ** 9); off = d; w = F(1, 2); L = E = F(0); o = []
for i in range(12):                                      # home has just stepped 1 and stands d from the thing
    k = off // w; s = (k + F(1, 2)) * w; off -= s; L += w * w / 12; E += off * off; o.append(float(abs(off))); w = abs(s) / 2
print('  home is off after each read by', ', '.join('%.4f' % v for v in o[:5]))
print('  the losses come to %.5f (11/480 = %.5f), home\'s own misses to %.5f (1/15 = %.5f)' % (L, 11 / 480, E, 1 / 15))

print('4. THE WRITE\'S OWN STEPS. Their squares, over the loss of the place a thing that holds still starts in')
for f in (1., .5):
    rng = np.random.default_rng(4); e = rng.uniform(-.5, .5, 1000000); w = np.full_like(e, f / 2); S = 0
    for i in range(12):
        s = (np.floor(e / w) + .5) * w; e = e - s; S += (s * s).mean(); w = f * abs(s)
    print('  places %.1f of the step: %.3f' % (f, 12 * S))
