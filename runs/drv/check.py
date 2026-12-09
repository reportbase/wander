# DRV: each identity the derivations use, checked exactly (sympy) or numerically to 1e-12 (mpmath, 30 digits).
import sympy as sp, mpmath as mp
mp.mp.dps = 30
ok = True
def rep(name, err, tol=1e-12):
    global ok; good = err < tol; ok &= good; print(f"{'ok ' if good else 'BAD'} {name}: {mp.nstr(err, 3)}")
x, s, t, y = sp.symbols('x s t y', real=True); g = sp.symbols('gamma', positive=True)
# A1: the Cauchy's characteristic function, C(0, gamma): e^(-gamma|t|) (t > 0 checked; even in t)
tp = sp.symbols('tp', positive=True)
cf = sp.integrate(g / sp.pi / (x**2 + g**2) * sp.cos(tp * x), (x, -sp.oo, sp.oo))
print('ok  A1 cf of C(0,gamma) at t>0:', sp.simplify(cf), '(exact)') if sp.simplify(cf - sp.exp(-g * tp)) == 0 else rep('A1', 1)
# A2: convolution of C(m1,g1) and C(m2,g2) is C(m1+m2, g1+g2), at several points
def cau(u, m, w): return w / mp.pi / ((u - m)**2 + w**2)
m1, g1, m2, g2 = mp.mpf('0.3'), mp.mpf('0.7'), mp.mpf('-1.1'), mp.mpf('0.25')
err = max(abs(mp.quad(lambda u: cau(u, m1, g1) * cau(yy - u, m2, g2), [-mp.inf, m1, yy - m2, mp.inf]) - cau(yy, m1 + m2, g1 + g2))
          for yy in [mp.mpf(v) for v in ('-3', '-0.8', '0', '0.5', '2.7')])
rep('A2 C(z1) * C(z2) = C(z1 + z2)', err)
# A3: the SHV's reading step: the Cauchy C(z2)'s average of w -> 1/(y - z1 - w) (holomorphic in the upper half plane) is its value at z2
z1, z2 = mp.mpc('0.3', '0.7'), mp.mpc('-1.1', '0.25')
err = max(abs(mp.quad(lambda u: cau(u, z2.real, z2.imag) / (yy - z1 - u), [-mp.inf, z2.real, mp.inf]) - 1 / (yy - z1 - z2))
          for yy in [mp.mpf(v) for v in ('-3', '0', '2.7')])
rep('A3 E_C(z2)[1/(y - z1 - X)] = 1/(y - z1 - z2)', err)
rep('A3b density of C(z) at y = (1/pi) Im 1/(y - z)', max(abs(mp.im(1 / (yy - z1)) / mp.pi - cau(yy, z1.real, z1.imag)) for yy in (mp.mpf(-3), mp.mpf(2))))
# B1: the 2D kernel's Hankel transform is e^(-c k) (oscillatory: mpmath's quadosc, period 2 pi / k)
def P(r, c): return c / (2 * mp.pi * (r**2 + c**2)**mp.mpf(1.5))
err = max(abs(mp.quadosc(lambda r: P(r, c) * mp.besselj(0, k * r) * 2 * mp.pi * r, [0, mp.inf], omega=k) - mp.exp(-c * k))
          for c in (mp.mpf('0.5'), mp.mpf(2)) for k in (mp.mpf('0.3'), mp.mpf(1), mp.mpf('2.5')))
rep('B1 Hankel(P_c)(k) = e^(-ck)', err, 1e-10)
# B2: the semigroup directly, at a point: (P_a * P_b)(r0) = P_(a+b)(r0), in polar coordinates on the plane
a, b, r0 = mp.mpf('0.6'), mp.mpf('1.3'), mp.mpf('0.9')
conv = mp.quad(lambda r, th: P(r, a) * P(mp.sqrt(r0**2 + r**2 - 2 * r0 * r * mp.cos(th)), b) * r, [0, 1, 5, mp.inf], [0, mp.pi]) * 2
rep('B2 P_a * P_b = P_(a+b) at r0', abs(conv - P(r0, a + b)), 1e-10)
# B3: the kernel is dOmega/2pi: a sheet element dA at horizontal r, depth c subtends dOmega = c dA / R^3
c_, r_ = sp.symbols('c r', positive=True); R = sp.sqrt(r_**2 + c_**2)
print('ok  B3 (c/R^3)/(2 pi) == P_c (exact)') if sp.simplify(c_ / R**3 / (2 * sp.pi) - c_ / (2 * sp.pi * (r_**2 + c_**2)**sp.Rational(3, 2))) == 0 else rep('B3', 1)
print('ok  B3b whole plane subtends 2 pi (exact):', sp.integrate(c_ / R**3 * 2 * sp.pi * r_, (r_, 0, sp.oo)))
# C1: the ratio of two independent N(0, sigma^2): density of Y/X is 1/(pi(1 + s^2))
sg = sp.symbols('sigma', positive=True)
phi = lambda u: sp.exp(-u**2 / (2 * sg**2)) / sp.sqrt(2 * sp.pi * sg**2)
xp = sp.symbols('xp', positive=True)
dens = sp.simplify(2 * sp.integrate(xp * phi(xp) * phi(s * xp), (xp, 0, sp.oo)))
print('ok  C1 density of Y/X:', dens, '(exact)') if sp.simplify(dens - 1 / (sp.pi * (1 + s**2))) == 0 else rep('C1', 1)
# C2: the slope chart's arc element: the direction (1, s)/sqrt(1 + s^2) moves by ds/(1 + s^2)
v = sp.Matrix([1, s]) / sp.sqrt(1 + s**2); dv = sp.simplify(sp.sqrt(sum(sp.diff(v, s).applyfunc(lambda e: e**2))))
print('ok  C2 arc element in s:', dv, '(exact)') if sp.simplify(dv - 1 / (1 + s**2)) == 0 else rep('C2', 1)
print('ALL OK' if ok else 'SOME BAD')
