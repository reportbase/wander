# FRM part D: one weight in every chart, pi paid once. Exact (sympy and fractions).
# Run: python3 runs/frm/frm_d.py > runs/frm/frm_d.txt
from fractions import Fraction as Fr
import sympy as sp

out = []
def say(*a): out.append(' '.join(str(b) for b in a))

s, h, t, th = sp.symbols('s h t theta', positive=True)
w_s = 1/(1 + s**2)

def carried(s_of_x, x):
    """the weight per unit x, by the chain rule, from ds/(1+s^2)"""
    return sp.simplify(sp.Abs(sp.simplify(w_s.subs(s, s_of_x) * sp.diff(s_of_x, x))))

# D1
w_chord = sp.simplify(carried((1 - h)/h, h))          # s = v/h with v = 1 - h
w_half = sp.simplify(carried(2*t/(1 - t**2), t))
w_ang = sp.simplify(w_s.subs(s, sp.tan(th)) * sp.diff(sp.tan(th), th))
d1 = [sp.simplify(w_chord - 1/(h**2 + (1 - h)**2)) == 0,
      sp.simplify(w_half - 2/(1 + t**2)) == 0,
      sp.simplify(w_ang - 1) == 0]
rational = [w.is_rational_function(x) for w, x in [(w_s, s), (w_chord, h), (w_half, t)]]
say('D1 chain rule: chord dh/(h^2+v^2)', d1[0], '; half-slope 2dt/(1+t^2)', d1[1], '; angle dtheta (flat)', d1[2])
say('   rational densities (slope, chord, half-slope):', rational, '; angle coordinate theta = atan(s), transcendental')
D1 = all(d1) and all(rational)

# D2
tots = [sp.integrate(w_s, (s, 0, sp.oo)), sp.integrate(w_chord, (h, 0, 1)), sp.integrate(2/(1 + t**2), (t, 0, 1)),
        sp.integrate(sp.Integer(1), (th, 0, sp.pi/2))]
D2 = all(sp.simplify(x - sp.pi/2) == 0 for x in tots)
say('D2 totals (slope, chord, half-slope, angle):', tots, '->', D2)

# D3 Madhava-Leibniz
near = sp.integrate(w_s, (s, 0, 1))
parts, acc = [], Fr(0)
for k in range(10):
    acc += Fr((-1)**k, 2*k + 1); parts.append(acc)
alt = all(((p - Fr(sp.Rational(sp.N(sp.pi/4, 40)).p, sp.Rational(sp.N(sp.pi/4, 40)).q)) > 0) == (k % 2 == 0) for k, p in enumerate(parts))
D3 = sp.simplify(near - sp.pi/4) == 0 and alt
say('D3 near-field total', near, '; partial sums', [str(p) for p in parts[:5]], '... alternate about pi/4:', alt, '->', D3)

# D4 Archimedes: the quarter arc's length in the half-slope chart
hh = (1 - t**2)/(1 + t**2); vv = 2*t/(1 + t**2)
on_arc = sp.simplify(hh**2 + vv**2 - 1) == 0
ds_len = sp.simplify(sp.sqrt(sp.diff(hh, t)**2 + sp.diff(vv, t)**2))
# both sides positive, so compare squares: sympy leaves sqrt(t^4 + 2t^2 + 1) unfactored (the first run printed False
# for that reason alone; frm_d_first.txt)
D4 = on_arc and sp.simplify(ds_len**2 - (2/(1 + t**2))**2) == 0
say('D4 on the arc:', on_arc, '; length element', ds_len, '= the weight 2dt/(1+t^2):', D4)

# D5 Machin in integers
def add(a, b): return (a + b)/(1 - a*b)
def sub(a, b): return (a - b)/(1 + a*b)
x = Fr(1, 5); steps = [x]
for _ in range(3):
    x = add(x, Fr(1, 5)); steps.append(x)
final = sub(x, Fr(1, 239))
D5 = final == 1
say('D5 1/5 four times:', [str(z) for z in steps], '; less 1/239 ->', final, '->', D5)
say('   the last step in integers: (120*239 - 119)/(119*239 + 120) =', 120*239 - 119, '/', 119*239 + 120)

say('KD killed:', not all([D1, D2, D3, D4, D5]))
print('\n'.join(out))
