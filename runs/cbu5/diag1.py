"""CBU run 5, diagnostic after the verdict (changes nothing): why I1's wrap branch came back False.
Prints what SymPy left, then the same push written without Abs (ds/dy = (1 + c^2)/(c - y)^2 > 0 for every y != c),
and the push evaluated at 50 digits on a grid of (c, y) with y < c."""
import sympy as sp, mpmath as mp
y, c = sp.symbols("y c", positive=True)
hc = lambda x: 2 / (sp.pi * (1 + x**2))
s2 = (1 + y * c) / (c - y)
d = sp.diff(s2, y)
print("ds/dy, factored:", sp.factor(d))
left = sp.simplify(sp.refine(sp.simplify(hc(s2) * sp.Abs(d) - hc(y)), sp.Q.positive(1 + y * c)))
print("what run 5 left for the wrap branch:", left)
plain = sp.simplify(hc(s2) * sp.factor(d) - hc(y))
print("the same push with ds/dy as factored (no Abs):", plain)
mp.mp.dps = 50
worst = 0
for cv in ["0.2", "0.4142", "1", "2.4142", "7"]:
    for fr in ["0.001", "0.3", "0.7", "0.999"]:
        cc = mp.mpf(cv); yy = cc * mp.mpf(fr); ss = (1 + yy * cc) / (cc - yy)
        g = 2 / (mp.pi * (1 + ss * ss)) * (1 + cc * cc) / (cc - yy)**2
        worst = max(worst, abs(g - 2 / (mp.pi * (1 + yy * yy))))
print("50 digits, 20 points with y < c: worst |push - half-Cauchy| =", mp.nstr(worst, 3))
