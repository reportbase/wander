# PND run 4 (runs 1-3: git history): the large swing. Predictions in plans/pnd-plan.md, committed before this script. Run: python3 runs/pnd/pnd.py
import mpmath as mp
from fractions import Fraction as F
from math import isqrt
V = {}
def R_of(k): return 2 / mp.pi * mp.ellipk(mp.mpf(k) ** 2)
def real(rel, vals):
    r = abs(sum(c * v for c, v in zip(rel, vals))); print('     residual at 600 digits:', mp.nstr(r, 5))
    return r < mp.mpf(10) ** -580

# N1: the period by quadrature of the swing itself, T = 4 * int_0^th0 dth / sqrt(2 g/L (cos th - cos th0))
mp.mp.dps = 270
k = mp.mpf(3) / 5; th0 = 2 * mp.asin(k)
Rs = []
for L, g in [(1, 1), (7, 1), (1, mp.mpf(1) / 3), (1000, mp.mpf('9.81'))]:
    L, g = mp.mpf(L), mp.mpf(g)
    T = 4 * mp.quad(lambda w: 2 * w / mp.sqrt(4 * g / L * mp.sin(th0 - w * w / 2) * mp.sin(w * w / 2)), [0, mp.sqrt(th0) / 2, mp.sqrt(th0)])
    Rs.append(T / (2 * mp.pi * mp.sqrt(L / g)))
spread = max(abs(r - Rs[0]) for r in Rs); gapK = abs(Rs[0] - R_of(k))
print('N1 R at four (L, g):', mp.nstr(Rs[0], 15), ' spread', mp.nstr(spread, 3), ' against (2/pi)K', mp.nstr(gapK, 3))
V['N1'] = spread < mp.mpf(10) ** -250 and gapK < mp.mpf(10) ** -250

# N2
def basis2(kn, kd, kpn):
    k = mp.mpf(kn) / kd
    return [R_of(k), 1, mp.pi, 1 / mp.pi, mp.pi ** 2, mp.log(2), mp.log(3), mp.log(5), mp.log(13), mp.log(17)]
ok = True
for kn, kd, kpn in [(3, 5, 4), (5, 13, 12), (8, 17, 15)]:
    mp.mp.dps = 300
    vals = basis2(kn, kd, kpn)
    rel = mp.pslq(vals, maxcoeff=10 ** 12, maxsteps=10 ** 6)
    print(f'N2 k = {kn}/{kd}: R = {mp.nstr(vals[0], 15)}, relation: {rel}')
    if rel is not None:
        mp.mp.dps = 620
        if real(rel, basis2(kn, kd, kpn)) and rel[0] != 0: ok = False
V['N2'] = ok

# N3
mp.mp.dps = 300
R90 = R_of(1 / mp.sqrt(2)); s2 = mp.sqrt(2)
rel_a = mp.pslq([R90, 1, mp.pi, 1 / mp.pi, s2, mp.log(1 + s2)], maxcoeff=10 ** 12, maxsteps=10 ** 6)
G = mp.gamma(mp.mpf(1) / 4) ** 2 / mp.pi ** 1.5
rel_b = mp.pslq([R90, G], maxcoeff=10 ** 12, maxsteps=10 ** 6)
print('N3 theta0 = 90 deg: R =', mp.nstr(R90, 15), ' elementary basis:', rel_a, ' with Gamma(1/4)^2/pi^1.5:', rel_b)
ok = rel_a is None and rel_b in ([2, -1], [-2, 1])
if rel_a is not None:
    mp.mp.dps = 620; s2 = mp.sqrt(2)
    ok = ok or not real(rel_a, [R_of(1 / s2), 1, mp.pi, 1 / mp.pi, s2, mp.log(1 + s2)])
V['N3'] = ok

# N4: the AGM of 1 and 4/5, each mean kept as (rational part known?) -- track squared values exactly while they are fractions
mp.mp.dps = 300
a, b = mp.mpf(1), mp.mpf(4) / 5
aq, bq = F(1), F(4, 5)          # exact while rational, None once a root has entered
ok, prev = True, None
n = 0
while abs(a - b) > mp.mpf(10) ** -280:
    n += 1
    a_new, b_new = (a + b) / 2, mp.sqrt(a * b)
    if aq is not None and bq is not None:
        p = aq * bq; root_rational = isqrt(p.numerator) ** 2 == p.numerator and isqrt(p.denominator) ** 2 == p.denominator
        aq_new = (aq + bq) / 2
        bq_new = F(isqrt(p.numerator), isqrt(p.denominator)) if root_rational else None
        print(f'N4 step {n}: arithmetic mean {aq_new} (a fraction), geometric mean ' + ('a fraction' if root_rational else f'sqrt({p}), a root'))
        aq, bq = aq_new, bq_new
    else:
        aq = bq = None
    a, b = a_new, b_new
    gap = abs(a - b)
    if n <= 6: print(f'   step {n}: gap {mp.nstr(gap, 4)}')
    if gap > mp.mpf(10) ** -280: ok &= gap > 0
    if prev is not None and gap > mp.mpf(10) ** -280: ok &= gap < prev ** 2 * 2
    prev = gap
print('   steps while the gap was above 1e-280:', n)
Ragm = 1 / a
print('   1/AGM(1, 4/5) - R(3/5):', mp.nstr(abs(Ragm - R_of(mp.mpf(3) / 5)), 3))
ok &= abs(Ragm - R_of(mp.mpf(3) / 5)) < mp.mpf(10) ** -250
V['N4'] = ok

# N5
mp.mp.dps = 60
ok, prev = True, None
for e in [1, 2, 3]:
    k = mp.mpf(10) ** -e; q = (R_of(k) - 1) / k ** 2; gap = abs(q - mp.mpf(1) / 4)
    print(f'N5 k = 1e-{e}: (R - 1)/k^2 = {mp.nstr(q, 12)}, gap from 1/4 {mp.nstr(gap, 3)}')
    if prev is not None: ok &= gap < prev
    prev = gap
ok &= prev < mp.mpf(10) ** -6
V['N5'] = ok

V['N6'] = V['N2']
print('verdicts:', {k: ('not killed' if v else 'KILLED') for k, v in V.items()})
