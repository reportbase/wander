# CLK run 1, post hoc (G3): is the scaled 3D Cauchy family closed under composing turns?
# A law of turns unchanged by conjugation composes by multiplying its character coefficients
# c_l = E[chi_l(theta)]/(2l+1), chi_l = sin((l+1/2)theta)/sin(theta/2), theta the turn's angle, |g| = tan(theta/2).
from mpmath import mp, mpf, quad, sin, cos, atan, pi, findroot
mp.dps = 30
def coef(l, gam):
    # Haar: theta density (1 - cos theta)/pi on [0, pi]; scaled law: |g| = gam * tan(thetaH/2)
    f = lambda th: ((1 - cos(th)) / pi) * sin((l + mpf(1)/2) * (2 * atan(gam * mp.tan(th / 2)))) / sin(atan(gam * mp.tan(th / 2)))
    return quad(f, [0, pi / 2, pi]) / (2 * l + 1)
for gam in [mpf('0.5'), mpf('0.05')]:
    sq = [coef(l, gam) ** 2 for l in range(1, 7)]
    c = findroot(lambda x: coef(1, x) - sq[0], 2 * gam / (1 + gam ** 2))
    print(f'gamma={gam}: the scale matching l=1 after composing: {mp.nstr(c, 8)} (plane: {mp.nstr(2*gam/(1+gam**2), 8)})')
    for l in range(1, 7):
        print(f'  l={l}: composed {mp.nstr(sq[l-1], 10)}  family at that scale {mp.nstr(coef(l, c), 10)}  '
              f'differ {mp.nstr(sq[l-1] - coef(l, c), 3)}')
