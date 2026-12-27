"""A slope's run and rise beside a swing's height and rate (Reads and Writes, section 1, "A slope and a swing, side by
side"; 27 Dec 2026). Exact, by symbols, but for the last part, which is computed. Classical throughout: this shows what
the passage says and is evidence of nothing about the world.
Run: python3 -I runs/slope-and-swing/check.py"""
import sympy as sp
from mpmath import mp, mpf, sqrt, findroot, ellipfun, ellipk

s, t = sp.symbols('s t', positive=True)
k, A, L, u, v = sp.symbols('k A L u v', positive=True)
half, third = sp.Rational(1, 2), sp.Rational(1, 3)
rule = lambda a, b: (a + b) / (1 - a * b)

print('1. A slope: run and rise (L, L s), tilted on by a slope t')
run, rise = sp.Matrix([[1, -t], [t, 1]]) * sp.Matrix([L, L * s])
r = sp.simplify(rise / run)
print('   rise over run after it :', r, ' the rule (s + t)/(1 - s t):', sp.simplify(r - rule(s, t)) == 0,
      ' its length L is gone:', L not in r.free_symbols)
print('   1/2 tilted on by 1/3   :', r.subs({s: half, t: third}))

print("2. A swing whose pull is in proportion, height'' = -k^2 height, let go from a top of height A")
x = A * sp.cos(k * u)
print('   it obeys its pull      :', sp.simplify(sp.diff(x, u, 2) + k**2 * x) == 0)
a, b = x / A, -sp.diff(x, u) / (A * k)                     # each as a part of its greatest
q = sp.simplify(b / a)
print('   rate over height       :', q, '; how wide it swings, A, is gone:', A not in q.free_symbols)
later = sp.tan(k * (u + v)).expand(trig=True)
print('   after two times together the rule holds, at any pace k:',
      sp.simplify(later - rule(sp.tan(k * u), sp.tan(k * v))) == 0)
print('   1/2 after one time and 1/3 after another give, after both:', rule(half, third))

print('3. a^2 + b^2')
print('   a slope: ', sp.factor(L**2 + (L * s)**2), '= the length of the slant, squared')
E = sp.diff(x, u)**2 / 2 + k**2 * x**2 / 2
print('   a swing: ', sp.simplify(a**2 + b**2), 'as parts; its energy is', sp.simplify(E), 'at every time')

print("4. A swing whose pull grows as the cube, height'' = -height^3, from a top of height 1 (computed)")
mp.dps = 30
m = mpf(1) / 2
height = lambda w: ellipfun('cn')(w, m=m)
Q = ellipk(m)                                              # from a top to the middle
rate = lambda w: sqrt(1 - height(w)**4)                    # as a part of its greatest
for name, f in (('rate over height', lambda w: rate(w) / height(w)),
                ('the height a quarter round on, over the height', lambda w: height(Q - w) / height(w))):
    p = findroot(lambda w: f(w) - mpf(1) / 2, Q * mpf('.3'))
    g = findroot(lambda w: f(w) - mpf(1) / 3, Q * mpf('.2'))
    print('  ', name + ': 1/2 and 1/3 give', mp.nstr(f(p + g), 6), 'and not 1')
