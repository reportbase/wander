"""P2 of plans/mutual-curve.md again, with the pair of length one. Written after the run (28 Dec 2026).

The run's P2 composed a with b by (1, e), a pair of length 1 + k e^2, and left c as it was: that scales the a, b part of
<u, u> and not the c part, so it is no move of the curve, and P2 was false at k = +1 and -1. Here the pair is of length
one, (al, be) with al^2 + k be^2 = 1, put rationally: al = (1 - k u^2)/(1 + k u^2), be = 2u/(1 + k u^2). Its ratio
e = be/al is any composition. Run: python3 -I runs/mutual-curve/move.py
"""
import sympy as sp
x, y, u = sp.symbols('x y u', real=True)
for k in (1, 0, -1):
    w = 1 + k * (x**2 + y**2)
    g = sp.Matrix([[w - k * x**2, -k * x * y], [-k * x * y, w - k * y**2]]) / w**2
    al, be = (1 - k * u**2) / (1 + k * u**2), 2 * u / (1 + k * u**2)
    if k == 0:
        al, be = sp.Integer(1), u
    a2, b2, c2 = al - k * be * x, x * al + be, y
    X2, Y2 = b2 / a2, c2 / a2
    J = sp.Matrix([[sp.diff(X2, x), sp.diff(X2, y)], [sp.diff(Y2, x), sp.diff(Y2, y)]])
    keeps = sp.simplify(J.T * g.subs({x: X2, y: Y2}, simultaneous=True) * J - g) == sp.zeros(2, 2)
    e = be / al
    on_read = sp.simplify(X2.subs(y, 0) - (x + e) / (1 - k * x * e)) == 0
    form = sp.simplify((al - k * be * x)**2 + k * ((x * al + be)**2 + y**2) - (1 + k * (x**2 + y**2))) == 0
    print(f"k = {k:+d}: <u, u> kept {form}; the move keeps the curve {keeps}; on the read (s + e)/(1 - k s e) {on_read}")
