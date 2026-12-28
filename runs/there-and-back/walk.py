"""A walk of whole steps with turns told as ratios, taken out and back by the same record. Beside TWK and PWL, whose claim this is (C11.2).
For the page there-and-back.html, section 11's "Run as code". A turn by the half-slope p/q takes a heading (c, s) to (c, s) times ((q2 - p2)/(q2 + p2), 2pq/(q2 + p2)).
Kept as fractions it is exact. Kept to d decimal places, the heading is put to the nearest one after each turn.
Run: python3 -I runs/there-and-back/walk.py   (seed 53)
"""
from fractions import Fraction as F
from math import cos, sin, radians, hypot, gcd
from statistics import median
import random
R = random.Random(53); TURNS = [(s * p, q) for q in range(1, 6) for p in range(1, 6) if gcd(p, q) == 1 for s in (1, -1)]
def walk(n): return [(R.choice(TURNS), R.randint(1, 4)) for _ in range(n)]
def there_and_back(w, turn, sum0):
    """out by w, half a turn, back by w read from its end with each turn undone; the place after every leg"""
    h, x, y = sum0; P = [(x, y)]
    for (p, q), n in w: h = turn(h, p, q); x += n * h[0]; y += n * h[1]; P.append((x, y))
    h = (-h[0], -h[1])
    for (p, q), n in reversed(w): x += n * h[0]; y += n * h[1]; h = turn(h, -p, q); P.append((x, y))
    return P
def exact(h, p, q): N = p * p + q * q; A, B = F(q * q - p * p, N), F(2 * p * q, N); return (h[0] * A - h[1] * B, h[0] * B + h[1] * A)
def placed(d):
    def turn(h, p, q):                                      # the heading in whole 10^-d's
        N = p * p + q * q; A, B = q * q - p * p, 2 * p * q; near = lambda v: (2 * v + N) // (2 * N); return (near(h[0] * A - h[1] * B), near(h[0] * B + h[1] * A))
    return turn
W = [walk(40) for _ in range(300)]; home = far = sym = 0; dig = []
for w in W:
    P = there_and_back(w, exact, ((F(1), F(0)), F(0), F(0))); home += P[-1] == (0, 0); sym += P == P[::-1]
    dig.append(len(str(max(P[40][0].denominator, P[40][1].denominator))))
print(f"fractions: {home} of 300 walks of 40 legs end exactly home, {sym} on every place of the way out again; digits in the farthest place's lower number, middle {median(dig)}, {min(dig)} to {max(dig)}")
for d in (1, 2, 3, 6, 9, 12, 15):
    m = [hypot(*there_and_back(w, placed(d), ((10 ** d, 0), 0, 0))[-1]) / 10 ** d for w in W]
    print(f"{d:2d} places: home exactly {sum(v == 0 for v in m)} of 300, middle miss {median(m):.2e} steps, {median(m) * 10 ** d:.1f} of the last place")
f = [hypot(*there_and_back(w, lambda h, p, q: (h[0] * ((q*q-p*p)/(q*q+p*p)) - h[1] * (2*p*q/(q*q+p*p)), h[0] * (2*p*q/(q*q+p*p)) + h[1] * ((q*q-p*p)/(q*q+p*p))), ((1., 0.), 0., 0.))[-1]) for w in W]
print(f"a computer's usual numbers: home exactly {sum(v == 0 for v in f)} of 300, middle miss {median(f):.1e} steps")
ok = 0
for _ in range(300):                                        # the classical way: the heading kept as whole degrees, its direction looked up afresh to 3 places
    h = x = y = 0; w = [(R.randint(-170, 170), R.randint(1, 4)) for _ in range(40)]; look = lambda a: (round(1000 * cos(radians(a % 360))), round(1000 * sin(radians(a % 360))))
    for t, n in w: h += t; c, s = look(h); x += n * c; y += n * s
    for t, n in reversed(w): c, s = look(h); x -= n * c; y -= n * s; h -= t
    ok += (x, y, h) == (0, 0, 0)
print(f"whole degrees added up and looked up to 3 places: home exactly {ok} of 300, by places that are not where the turns lead")
