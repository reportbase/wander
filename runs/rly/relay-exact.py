# Redundant check (R1425). The Cauchy's closure under addition is textbook: characteristic functions
# e^(imt - g|t|) multiply. RLY run 2 (runs/rly/rly2.py) already checked n rounds, with the turn, to 1e-41.
# This script checks two rounds only, without the turn: max difference 1.4e-42 at 40 digits.
from mpmath import mp, mpf, quad, pi, inf
mp.dps = 40
def C(x, m, g): return g/(pi*((x-m)**2+g**2))
g1, g2 = mpf(3)/2, mpf(5)/4
m1, m2 = mpf(1)/3, mpf(-2)/5
worst = 0
for z in [mpf(k)/7 for k in range(-21, 22)]:
    conv = quad(lambda y: C(y, m1, g1)*C(z-y, m2, g2), [-inf, z, inf])
    d = abs(conv - C(z, m1+m2, g1+g2))
    worst = max(worst, d)
print("max |conv - Cauchy(m1+m2, g1+g2)| over grid:", mp.nstr(worst, 5))
