# KFM run 2: P7b and P9c again, with the assumptions run 1's script left out (omega0 > gamma; the derivative and value of
# the two sides instead of sympy's simplify on atanh against log). Nothing else changed.
import sympy as sp
s = sp.symbols('s')
g, nu = sp.symbols('gamma nu', positive=True)
w0 = sp.sqrt(g**2 + nu**2)                       # omega0 > gamma, omega_d = nu
Q = -(s**2 + 2*g*s + w0**2)
roots = sp.solve(Q, s)
ok1 = any(sp.simplify(x - (-g + sp.I*nu)) == 0 for x in roots)
M = sp.Matrix([[0, 1], [-w0**2, -2*g]])
eig = [sp.simplify(l) for l in M.eigenvals()]
ok1b = any(sp.simplify(l - (-g + sp.I*nu)) == 0 for l in eig)
print(('PASS' if ok1 and ok1b else 'FAIL'), ' P7b z = -gamma + i omega_d, a root of Q(1,z) and an eigenvalue of M', roots, eig)
b = sp.symbols('beta', real=True)
P = (1 + b)/2
lhs, rhs = sp.atanh(b), sp.log(P/(1 - P))/2
ok2 = sp.simplify(sp.diff(lhs, b) - sp.diff(rhs, b)) == 0 and sp.simplify((lhs - rhs).subs(b, 0)) == 0
print(('PASS' if ok2 else 'FAIL'), ' P9c rapidity = half the log-odds (same derivative 1/(1-beta^2), equal at beta = 0)')
