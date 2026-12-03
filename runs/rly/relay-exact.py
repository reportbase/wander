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
