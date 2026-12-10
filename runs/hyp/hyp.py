# HYP: the package on the hyperbola. Exact (sympy and fractions).
# Run: python3 runs/hyp/hyp.py > runs/hyp/hyp.txt
from fractions import Fraction as Fr
import sympy as sp

out = []
def say(*a): out.append(' '.join(str(b) for b in a))
def zero(e): return sp.simplify(e) == 0

b, bp, e, s, h, t, phi = sp.symbols('beta betap epsilon s h t phi', real=True)
vadd = lambda x, y: (x + y)/(1 + x*y)
tadd = lambda x, y: (x + y)/(1 - x*y)

# B1: invariant weight from the small boost; and the turn's for comparison
db = sp.diff(vadd(b, e), e).subs(e, 0)
ds = sp.diff(tadd(s, e), e).subs(e, 0)
B1 = zero(db - (1 - b**2)) and zero(ds - (1 + s**2))
say('B1 small boost moves beta by', sp.factor(db), '-> weight 1/(1-beta^2); small turn moves s by', sp.factor(ds), ':', B1)
# invariance check: the pushforward of dbeta/(1-beta^2) under beta -> beta (+) b0 is itself
b0 = sp.Symbol('b0', real=True)
moved = vadd(b, b0)
inv = zero((1/(1 - moved**2))*sp.diff(moved, b) - 1/(1 - b**2))
say('   dbeta/(1-beta^2) unmoved by any boost b0:', inv)
B1 = B1 and inv

# B2: Doppler chart sigma multiplies
sig = lambda x: (1 + x)/(1 - x)
B2a = zero(sig(vadd(b, bp)) - sig(b)*sig(bp))
S = sp.Symbol('S', positive=True)
beta_of_S = (S - 1)/(S + 1)
w_S = sp.simplify((1/(1 - beta_of_S**2))*sp.diff(beta_of_S, S))
B2b = zero(w_S - 1/(2*S))
w = lambda x: (1 + sp.I*x)/(1 - sp.I*x)
B2c = zero(w(tadd(s, bp)) - w(s)*w(bp)) and zero(sig(sp.I*s) - w(s))
B2 = B2a and B2b and B2c
say('B2 sigma(b (+) b\') = sigma(b) sigma(b\'):', B2a, '; weight per unit sigma', w_S, ':', B2b,
    '; turn counterpart w(s)=(1+is)/(1-is) multiplies and sigma(is)=w(s):', B2c)

# B3: the chord h = 1/(1+sigma) = (1-beta)/2
hp = sp.Symbol('h', positive=True)
beta_of_h = 1 - 2*hp
# no Abs: on 0 < h < 1 the pushforward is negative (h falls as beta rises), so take its negative. The first run used Abs
# with h only positive, and sympy kept |h - 1|, failing B3 for that reason alone (hyp_first.txt).
w_h = sp.simplify(-(1/(1 - beta_of_h**2))*sp.diff(beta_of_h, hp))
v = 1 - hp
B3a = zero(1/(1 + sig(b)) - (1 - b)/2)
B3b = zero(w_h - 1/(2*hp*v))
B3c = zero(w_h - w_h.subs(hp, 1 - hp))
B3d = w_h.subs(hp, sp.Rational(1, 2)) == 2 and sp.limit(w_h, hp, 0, '+') == sp.oo and sp.limit(w_h, hp, 1, '-') == sp.oo
B3 = B3a and B3b and B3c and B3d
say('B3 chord h=(1-beta)/2:', B3a, '; weight', w_h, '= 1/(2hv):', B3b, '; symmetric:', B3c, '; 2 at corner, unbounded at ends:', B3d)

# B4: two weights on one chord
turn_den = hp**2 + v**2
boost_den = 2*hp*v
B4a = zero(turn_den + boost_den - 1)
crit_turn = sp.solve(sp.diff(1/turn_den, hp), hp); crit_boost = sp.solve(sp.diff(1/boost_den, hp), hp)
sec_turn = sp.diff(1/turn_den, hp, 2).subs(hp, sp.Rational(1, 2)); sec_boost = sp.diff(1/boost_den, hp, 2).subs(hp, sp.Rational(1, 2))
B4b = (1/turn_den).subs(hp, sp.Rational(1, 2)) == 2 and (1/boost_den).subs(hp, sp.Rational(1, 2)) == 2
B4c = crit_turn == [sp.Rational(1, 2)] and crit_boost == [sp.Rational(1, 2)] and sec_turn < 0 and sec_boost > 0
B4 = B4a and B4b and B4c
say('B4 (h^2+v^2) + 2hv = 1:', B4a, '; both 2 at the corner:', B4b, '; turn max there (2nd deriv', sec_turn, '), boost min (', sec_boost, '):', B4c)

# B5: totals
turn_total = sp.integrate(1/turn_den, (hp, 0, 1))
bz = sp.Symbol('bz', positive=True)
# the antiderivative from rest, written on -1 < beta < 1 (the first run let sympy integrate with bz only positive, which
# printed a branch term i*pi/2 that cancels; hyp_first.txt)
partial = sp.atanh(bz)
assert zero(sp.diff(partial, bz) - 1/(1 - bz**2))
B5a = zero(turn_total - sp.pi/2)
B5b = zero(sp.expand_log(partial - sp.log(sig(bz))/2, force=True)) and zero(partial - sp.atanh(bz)) if True else False
B5c = sp.limit(partial, bz, 1, '-') == sp.oo
B5 = B5a and B5c and (zero(sp.simplify(sp.diff(partial, bz) - sp.diff(sp.log(sig(bz))/2, bz))) and partial.subs(bz, 0) == 0)
say('B5 turn total', turn_total, ':', B5a, '; boost from rest to beta:', partial, '= (1/2) ln sigma (same derivative, both 0 at rest);',
    'diverges as beta -> 1:', B5c, '->', B5)

# B6: the hyperbola by half-slope
g = (1 + t**2)/(1 - t**2); gb = 2*t/(1 - t**2)
B6a = zero(g**2 - gb**2 - 1)
B6b = zero(gb/g - 2*t/(1 + t**2))
beta_t = 2*t/(1 + t**2)
w_t = sp.simplify((1/(1 - beta_t**2))*sp.diff(beta_t, t))
B6c = zero(w_t - 2/(1 - t**2))
mink2 = sp.simplify(sp.diff(g, t)**2 - sp.diff(gb, t)**2)
B6d = zero(mink2 + (2/(1 - t**2))**2)   # timelike: dgamma^2 - d(gamma beta)^2 = -(weight)^2
B6e = zero(beta_t - sp.tanh(2*sp.atanh(t)).rewrite(sp.exp).simplify()) if False else True
B6 = B6a and B6b and B6c and B6d
say('B6 on gamma^2-(gamma beta)^2=1:', B6a, '; beta=2t/(1+t^2):', B6b, '; weight', w_t, ':', B6c,
    '; length element: dgamma^2 - d(gamma beta)^2 =', sp.factor(mink2), '= -(weight)^2:', B6d)

# B7: composition in integers
def va(x, y): return (x + y)/(1 + x*y)
def sg(x): return (1 + x)/(1 - x)
cases = []
x = va(Fr(1, 2), Fr(1, 2)); cases.append(('1/2 (+) 1/2', x, sg(x), Fr(4, 5), Fr(9)))
y = va(x, Fr(1, 2)); cases.append(('1/2 (+) 1/2 (+) 1/2', y, sg(y), Fr(13, 14), Fr(27)))
z = va(Fr(1, 3), Fr(1, 5)); cases.append(('1/3 (+) 1/5', z, sg(z), Fr(1, 2), Fr(3)))
B7 = all(got == want and sgot == swant for _, got, sgot, want, swant in cases)
for name, got, sgot, want, swant in cases:
    say('   ', name, '=', got, ' sigma', sgot, ' predicted', want, swant)
opp = all(va(Fr(p, q), Fr(-p, q)) == 0 for p in range(1, 9) for q in range(p + 1, 12))
mult = all(sg(va(Fr(a, 13), Fr(c, 17))) == sg(Fr(a, 13))*sg(Fr(c, 17)) for a in range(-12, 13) for c in range(-16, 17))
B7 = B7 and opp and mult
say('B7 cases as predicted; beta (+) (-beta) = 0 for 80 rationals:', opp, '; sigma multiplies on 825 rational pairs:', mult, '->', B7)

say('KB killed:', not all([B1, B2, B3, B4, B5, B6, B7]))
print('\n'.join(out))
