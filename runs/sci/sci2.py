# SCI run 2 (SPN R1512): the thumb's sphere x²+y²+z² = H², divided by x², is the read's Cauchy. Exact (sympy).
import sympy as sp
a, b, s, H = sp.symbols('a b s H', positive=True)
# space: the point on the thumb's sphere with slopes (a, b), x along the look
x = H / sp.sqrt(1 + a**2 + b**2)
X = sp.Matrix([x, a * x, b * x])
print('on the sphere:', sp.simplify(X.dot(X) - H**2) == 0)
n = X.diff(a).cross(X.diff(b)); target = H**2 / (1 + a**2 + b**2)**sp.Rational(3, 2)
print('dA = H² da db/(1+a²+b²)^(3/2) (squares compared):', sp.simplify(n.dot(n) - target**2) == 0)
dA = target
r, ph = sp.symbols('r phi', positive=True)
tot = sp.integrate(sp.integrate(H**2 * r / (1 + r**2)**sp.Rational(3, 2), (r, 0, sp.oo)), (ph, 0, 2 * sp.pi))
print('front hemisphere area:', tot, '= 2πH²:', sp.simplify(tot - 2 * sp.pi * H**2) == 0)
print('share per da db:', sp.simplify(dA / tot), '(H gone:', not sp.simplify(dA / tot).has(H), ')')
# the projection from P: the sphere's point goes to the screen at x = H along the same ray
print('projection lands at x = H, slopes kept:', sp.simplify((X * (H / x)) - sp.Matrix([H, a * H, b * H])) == sp.zeros(3, 1))
# the plane: x²+y² = H², s = y/x
xc = H / sp.sqrt(1 + s**2); Pc = sp.Matrix([xc, s * xc])
dl = sp.simplify(Pc.diff(s).norm())
print('arc element:', dl, ' share:', sp.simplify(dl / (sp.pi * H)), ' total', sp.integrate(dl / (sp.pi * H), (s, -sp.oo, sp.oo)))
# the near sphere through P (diameter PC): its even measure against the read's, at slope r
print('near sphere per read, at r:', 'sqrt(1+r^2)/2 (SCI run 1b)')
