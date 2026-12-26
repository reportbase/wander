# Where the vantage stands, from four edges (*Reads and Writes* section 3, C3.21; 26 Dec 2026, Tom, asked whether to add that four edges also tell where the
# vantage stands: "yes, add the vantage to section 3"). Mathematics; needs mpmath.
#   python3 -I runs/read-alone/stands.py | diff - runs/read-alone/stands.txt
from fractions import Fraction as F
import random
from mpmath import mp, mpf, tan, atan, pi, sqrt, nstr
random.seed(26); mp.dps = 40
q = lambda a, b: F(random.randint(a, b), random.randint(1, 9))
def stands(e):                                                   # foot and distance squared, where the places e0e1, e1e2 look alike and e1e2, e2e3 do; None where the two never cross
    # looks alike: the distances to the outer edges are as the two widths (Apollonius), so x^2 + y^2 - 2 g x + k = 0, or a line across where the widths are the same
    def circ(a, b, c):
        u, w = (b - a) ** 2, (c - b) ** 2; return (w - u, w * a - u * c, w * a * a - u * c * c)      # (w-u)(x^2+y^2) - 2(..)x + (..) = 0
    A, B = circ(*e[:3]), circ(*e[1:]); d = 2 * (A[1] * B[0] - B[1] * A[0])
    if d == 0: return None
    x = (A[2] * B[0] - B[2] * A[0]) / d; C = A if A[0] else B
    return x, (2 * C[1] * x - C[2]) / C[0] - x * x if C[0] else None

print('1. A vantage anywhere, a line anywhere across its reads, and four reads each the last with one step t composed. In fractions:')
n = off = more = 0
while n < 3000:
    V = (q(-20, 20), q(-20, 20)); k = random.choice([(F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)), (F(1), F(0)), (F(-7, 25), F(24, 25))]); P = (q(-20, 20), q(-20, 20))
    h = (V[0] - P[0]) * -k[1] + (V[1] - P[1]) * k[0]; foot = (V[0] - P[0]) * k[0] + (V[1] - P[1]) * k[1]            # its distance off the line, and the place on the line nearest it
    if h == 0: continue
    t = F(random.randint(1, 12), 12) * F(1, 2); s = q(-9, 9); e = [s]
    try:
        for _ in range(7): e.append((e[-1] + t) / (1 - e[-1] * t))
    except ZeroDivisionError: continue
    if any(e[i + 1] < e[i] for i in range(3)): continue                                                              # the four in a row on the line, none past its end
    m = [foot + abs(h) * x for x in e]; got = stands(m[:4]); n += 1; off += got != (foot, h * h)
    slope = lambda a, b: (b - a) * abs(h) / (h * h + (a - foot) * (b - foot)) if h * h + (a - foot) * (b - foot) else None   # how one place looks from there
    more += any(slope(m[i], m[i + 1]) != t for i in range(7))
print(f'   {n} by chance. The four give the place on the line nearest the vantage and how far off the line it stands, the side left open: wrong in {off}.')
print(f'   And every later step looks the same from there, past the end of the line too: not so in {more}.')

print('\n2. Even steps and doublings have no such place.')
print('   Even 0 1 2 3: two lines straight across, which never cross:', stands([F(k) for k in range(4)]))
print('   Doublings 1 2 4 8: rings of 2 and 4 round nought, one inside the other:', stands([F(1), F(2), F(4), F(8)]))
print('   The same doublings as shares, 2^k/(2^k + 8): the distance squared comes less than nothing:', stands([F(2 ** k, 2 ** k + 8) for k in range(4)])[1])

print('\n3. It goes with the line, and K does not.')
t = F(1, 5); e = [F(1, 10)]
for _ in range(3): e.append((e[-1] + t) / (1 - e[-1] * t))
cross = lambda e: (e[2] - e[0]) * (e[3] - e[1]) / ((e[2] - e[1]) * (e[3] - e[0])); pic = [x / (1 + x / 2) for x in e]; a, b = stands(e), stands(pic)
print('   Four edges seen from (0, 1), and the same four in a picture of the line: the one number', cross(e) == cross(pic), '  the place told', a, 'and', b)
print('   Slid by 7 and made 3 times as large:', stands([7 + 3 * x for x in e]), 'which is slid by 7 and 3 times as far')

print('\n4. It is told as well as K is, and no better: put one of the four out by a billionth of a place, and the vantage is out by the share of its distance off the line that K is of itself.')
def K(e): return pi / 2 / atan(sqrt(3 - 4 / cross(e)))
for k in (4, 8, 16, 32, 93):
    out = []
    for at in (-mpf(3) / 2, mpf(k) / 2 - mpf(3) / 2, mpf(k) * 3 / 4 - mpf(3) / 2):
        e = [tan((at + j) * pi / (2 * k)) for j in range(4)]; one = both = 0
        for i in range(4):
            f = list(e); f[i] += (e[1] - e[0]) * mpf(10) ** -9; x, h2 = stands(f); one += abs(K(f) / k - 1); both += sqrt(x * x + (sqrt(h2) - 1) ** 2)
        out.append(f'{nstr(one * 10 ** 9, 3)} and {nstr(both * 10 ** 9, 3)}')
    print(f'   K = {k:2d}, times what the edges are out by, in places: straight ahead', out[0], '  half way round', out[1], '  three quarters', out[2])

print('\nClassical: the places from which two lengths side by side on a line look alike (Apollonius).')
