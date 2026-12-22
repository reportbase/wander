"""R1772: a read in space is one relation, and the hemisphere is every read across taken together.
The hemisphere's density in the two slopes s = b/a, t = c/a is (1 + s^2 + t^2)^(-3/2) / (2 pi); read along a line
across means the place along that line, the rest left free. Exact, in symbols, but for the draws in part 4 (seed 5)."""
import numpy as np
import sympy as sp

s, t, r, m = sp.symbols('s t r m', positive=True)
p = sp.symbols('phi', real=True)
D = (1 + s**2 + t**2) ** sp.Rational(-3, 2)

print('1. ALONG ONE LINE, the rest left free')
F = t / ((1 + s**2) * sp.sqrt(1 + s**2 + t**2))
print('   the antiderivative holds:', sp.simplify(sp.diff(F, t) - D) == 0)
print('   the whole line gives', sp.factor(2 * sp.limit(F, t, sp.oo)), ', the Cauchy, its middle 1')
x, y = s * sp.cos(p) - t * sp.sin(p), s * sp.sin(p) + t * sp.cos(p)
print('   the same along every line, the density unmoved by a roll:', sp.simplify(x**2 + y**2 - s**2 - t**2) == 0)

print('2. ALL TAKEN TOGETHER, the hemisphere')
G = 1 - 1 / sp.sqrt(1 + r**2)
print('   share within r:', G, '; it is r dr/(1+r^2)^(3/2):', sp.simplify(sp.diff(G, r) - r / (1 + r**2) ** sp.Rational(3, 2)) == 0)
print('   its middle:', sp.solve(sp.Eq(G, sp.Rational(1, 2)), r))

print('3. AVERAGED ROUND THE RING INSTEAD, one read a direction, evenly')
print('   middle', sp.solve(sp.Eq(sp.atan(r) * 2 / sp.pi, sp.Rational(1, 2)), r), '; density by area over the hemisphere\'s, at r -> 0:',
      sp.limit((1 / (sp.pi**2 * r * (1 + r**2))) / ((1 + r**2) ** sp.Rational(-3, 2) / (2 * sp.pi)), r, 0, '+'))

print('4. DRAWS, two million directions, evenly over the hemisphere in front')
v = np.random.default_rng(5).normal(size=(2_000_000, 3))
a = np.abs(v[:, 0])
for d in (0, 30, 77, 140):
    q = np.radians(d)
    print(f'   the read at {d:3d} round the ring: middle {np.median(np.abs(v[:, 1] * np.cos(q) + v[:, 2] * np.sin(q)) / a):.4f}')
print(f'   the hemisphere: middle {np.median(np.hypot(v[:, 1], v[:, 2]) / a):.4f}')
