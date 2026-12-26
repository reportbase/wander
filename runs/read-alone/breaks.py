"""Five ways a pair's read was broken on the pages of 25 December 2026, each held against the same claims (*Reads and Writes* §3, "What breaks
with what"; essay 69).  Mathematics alone; no evidence about the world.  x is the way from home to all b, 0 to pi/2, s = b/a = tan x; a law is its density in x, the relation's own being 1.
   buckets  1/(1 + sin 2x), which is 1/(1 + s)^2 per unit of s   (any-centre.html)
   a name   one a counted as two b, a thumb of 2                 (tipping.html)
   a place  1 + sin 2x, more of the weight near the nexus        (any-centre.html)
   a wave   1 + cos(16 x)/2, the wave of 8                       (swing.html)
   the cut  the relation's own law, and the last place no next   (join.html)
Run: python3 -I runs/read-alone/breaks.py   (some seconds)"""
import sympy as sp
x, p, q, r = sp.symbols('x p q r', real=True); H = sp.pi/2
LAW = {'the relation': sp.Integer(1), 'two buckets': 1/(1 + sp.sin(2*x)), 'a name preferred': 2/(4*sp.cos(x)**2 + sp.sin(x)**2),
       'a place preferred': 1 + sp.sin(2*x), 'a wave of 8': 1 + sp.cos(16*x)/2}
# the weight from home up to x, in closed form, each checked below by its slope
UP = {'the relation': x, 'two buckets': sp.sin(x)/(sp.sin(x) + sp.cos(x)), 'a name preferred': sp.atan(sp.tan(x)/2),
      'a place preferred': x + (1 - sp.cos(2*x))/2, 'a wave of 8': x + sp.sin(16*x)/32}
WHOLE = {'the relation': H, 'two buckets': 1, 'a name preferred': H, 'a place preferred': H + 1, 'a wave of 8': H}
def zero(e, tries=[sp.Rational(k, 7) for k in (1, 3, 5, 7, 10)]): return all(abs(sp.N(e.subs(x, v), 40)) < 1e-30 for v in tries) if e.has(x) else abs(sp.N(e, 40)) < 1e-30
def upto(n, v): return UP[n].subs(x, v) if v != H else WHOLE[n]
for n, w in LAW.items():
    assert zero(sp.diff(UP[n], x) - w), n
    names = zero(w.subs(x, H - x) - w)
    half = zero(sp.sympify(upto(n, sp.pi/4)) - sp.sympify(WHOLE[n])/2)
    # a family of steps that recombine a and b and keep the weight has a pace of p + q cos 2x + r sin 2x, and pace times density the same everywhere
    pace = 1/w; pts = [sp.Rational(k, 7) for k in range(1, 9)]
    M = sp.Matrix([[1, sp.N(sp.cos(2*v), 40), sp.N(sp.sin(2*v), 40), sp.N(pace.subs(x, v), 40)] for v in pts])
    fit = M[:3, :3].LUsolve(M[:3, 3]); steps = all(abs((M[i, :3]*fit)[0] - M[i, 3]) < 1e-25 for i in range(3, 8))
    # 1/(1 + al s + g s^2): the density in s is w/(1 + s^2), so 1 + al s + g s^2 = w(0) (1 + s^2) / w
    if steps:
        al, g = [sp.Rational(round(v*1000), 1000) for v in (2*fit[2]/(fit[0] + fit[1]), (fit[0] - fit[1])/(fit[0] + fit[1]))]
        law = f"1/(1 + {al} s + {g} s^2)"; peak = al == 0 and g > 0; only = al == 0 and g == 1
    else: law, peak, only = "no such law", False, False
    level = [K for K in range(2, 33) if all(abs(sp.N(upto(n, sp.pi*j/(2*K)) - sp.sympify(WHOLE[n])*j/K, 20)) < 1e-15 for j in range(1, K))]
    print(f"{n}: {law}\n   the names swapped change nothing: {names};  half the weight at the nexus: {half};  steps that take any place on to any other: {steps}")
    print(f"   densest at the centre from every centre: {peak};  on past the last place, only the names change: {only};  the relation's K places weigh alike, K = 2 to 32, at: "
          + ("every one" if len(level) == 31 else ", ".join(map(str, level)) or "none"))
for n, w in LAW.items():
    keep = [K for K in range(2, 33) if zero(w.subs(x, x + sp.pi/(2*K)) - w)]
    print(f"{n}: a turn by one K-th of the way keeps the law, K = 2 to 32, at: " + ("every one" if len(keep) == 31 else ", ".join(map(str, keep)) or "none"))
# past K = 32 by the first place alone: for every K to 5000 but those named above, it does not weigh 1/K
from math import tan, sin, cos, atan, pi
F = {'two buckets': lambda v: sin(v)/(sin(v) + cos(v)), 'a name preferred': lambda v: atan(tan(v)/2)/(pi/2),
     'a place preferred': lambda v: (v + (1 - cos(2*v))/2)/(pi/2 + 1), 'a wave of 8': lambda v: (v + sin(16*v)/32)/(pi/2)}
for n, f in F.items():
    named = (2, 4, 8) if n == 'a wave of 8' else () if n == 'a name preferred' else (2,)
    print(f"{n}: at no other K to 5000 does the first place weigh 1/K: {all(abs(K*f(pi/(2*K)) - 1) > 1e-9 for K in range(2, 5001) if K not in named)}")
print("the join cut: the relation's law, so the names, the nexus and the K places at every K stand as they were; but the first place has none before it and the")
print("   last none after, so the steps stop at the ends, a centre there has one side, and nothing goes on past the last place")
