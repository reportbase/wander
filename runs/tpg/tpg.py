# TPG: two pivots A = (-1, 0), B = (1, 0); four rules on r1 = |PA|, r2 = |PB|.
# Which rule's curve has an elementary length?  Predictions in plans/tpg-plan.md.
from fractions import Fraction as F
import mpmath as mp
import sympy as sp

def basis():
    return [mp.mpf(1), mp.pi, mp.sqrt(2), mp.sqrt(3), mp.sqrt(5), mp.log(2), mp.log(3), mp.log(5),
            mp.pi*mp.sqrt(2), mp.gamma(mp.mpf(1)/4)**2/mp.sqrt(mp.pi)]
NAMES = ['X', '1', 'pi', 'sqrt2', 'sqrt3', 'sqrt5', 'ln2', 'ln3', 'ln5', 'pi*sqrt2', 'G(1/4)^2/sqrt(pi)']

def pieces(a, b, n=16):
    return [a + (b - a)*mp.mpf(k)/n for k in range(n + 1)]

# --- the quantities, each a function of the working precision ---
def ratio_len(q):
    q = mp.mpf(q)
    def r(phi):  # ray from A at angle phi meets r1/r2 = q
        c = mp.cos(phi); D = q*q*c*c + 1 - q*q
        return (-2*q*q*c + 2*q*mp.sqrt(D))/(1 - q*q)
    def dr(phi):
        c, s = mp.cos(phi), mp.sin(phi); D = q*q*c*c + 1 - q*q
        return (2*q*q*s - 2*q**3*c*s/mp.sqrt(D))/(1 - q*q)
    return mp.quad(lambda p: mp.sqrt(r(p)**2 + dr(p)**2), pieces(0, 2*mp.pi))

def ellipse_len(a, b):
    a, b = mp.mpf(a), mp.mpf(b)
    return mp.quad(lambda t: mp.sqrt(a*a*mp.sin(t)**2 + b*b*mp.cos(t)**2), pieces(0, 2*mp.pi))

def ellipse_area(a, b):  # by the rule: half the integral of x dy - y dx
    a, b = mp.mpf(a), mp.mpf(b)
    return mp.quad(lambda t: a*b*(mp.cos(t)**2 + mp.sin(t)**2)/2, pieces(0, 2*mp.pi, 4))

def hyper_arc(a, b, t1):
    a, b = mp.mpf(a), mp.mpf(b)
    return mp.quad(lambda t: mp.sqrt(a*a*mp.sinh(t)**2 + b*b*mp.cosh(t)**2), pieces(0, t1, 8))

def cassini_len(b4):
    b4 = mp.mpf(b4)
    def r2(t): return mp.cos(2*t) + mp.sqrt(b4 - mp.sin(2*t)**2)
    def dr2(t): return -2*mp.sin(2*t) - 2*mp.sin(2*t)*mp.cos(2*t)/mp.sqrt(b4 - mp.sin(2*t)**2)
    return mp.quad(lambda t: mp.sqrt(r2(t) + dr2(t)**2/(4*r2(t))), pieces(0, 2*mp.pi))

def cassini_area(b4):
    b4 = mp.mpf(b4)
    return mp.quad(lambda t: (mp.cos(2*t) + mp.sqrt(b4 - mp.sin(2*t)**2))/2, pieces(0, 2*mp.pi))

def lemn_len():  # r^2 = 2 cos 2t; ds = sqrt2 dt / sqrt(cos 2t); t = pi/4 - w^2
    W = mp.sqrt(mp.pi/4)
    return 4*mp.quad(lambda w: mp.sqrt(2)*2*w/mp.sqrt(mp.sin(2*w*w)) if w != 0 else mp.mpf(2), pieces(0, W, 8))

def lemn_area():  # two petals, r^2 = 2 cos 2t on |t| < pi/4
    return 2*mp.quad(lambda t: mp.cos(2*t), [-mp.pi/4, 0, mp.pi/4])

def check(name, fn, dps=300):
    mp.mp.dps = dps
    X = fn()
    rel = mp.pslq([X] + basis(), maxcoeff=10**12, maxsteps=10**6)
    print(f'{name}: {mp.nstr(X, 30)}')
    if rel is None:
        print('   no relation in the basis (coefficients up to 1e12, 300 digits)')
        return None
    terms = ' + '.join(f'{c}*{n}' for c, n in zip(rel, NAMES) if c)
    print(f'   relation: {terms} = 0')
    mp.mp.dps = 2*dps
    X2 = fn()
    res = abs(sum(c*v for c, v in zip(rel, [X2] + basis())))
    print(f'   at {2*dps} digits the relation leaves {mp.nstr(res, 5)}')
    mp.mp.dps = dps
    return rel

print('T1 the ratio (a read)')
check('ratio q = 1/2, length', lambda: ratio_len(F(1, 2).numerator/mp.mpf(F(1, 2).denominator)))
check('ratio q = 1/3, length', lambda: ratio_len(mp.mpf(1)/3))
print('\nT2 the sum (the string)')
check('sum a = 5/3, b = 4/3, area', lambda: ellipse_area(mp.mpf(5)/3, mp.mpf(4)/3))
check('sum a = 5/3, b = 4/3, perimeter', lambda: ellipse_len(mp.mpf(5)/3, mp.mpf(4)/3))
check('sum a = 5/4, b = 3/4, perimeter', lambda: ellipse_len(mp.mpf(5)/4, mp.mpf(3)/4))
print('\nT3 the difference')
check('difference a = 3/5, b = 4/5, arc to (3/4, 3/5)', lambda: hyper_arc(mp.mpf(3)/5, mp.mpf(4)/5, mp.log(2)))
print('\nT4 the product')
check('product beta = 1 (lemniscate), length', lemn_len)
check('product beta = 1 (lemniscate), area', lemn_area)
check('product beta^2 = 2, length', lambda: cassini_len(4))
check('product beta^2 = 4, length', lambda: cassini_len(16))
check('product beta^2 = 2, area', lambda: cassini_area(4))

print('\nT5 the curves themselves')
a2, b2 = F(25, 9), F(16, 9)
miss = 0; pts = set()
for q in range(1, 21):
    for p in range(-20, 21):
        s = F(p, q)
        # line y = s(x - 5/3) through (5/3, 0); x^2/a2 + s^2 (x - 5/3)^2/b2 = 1
        A = 1/a2 + s*s/b2; B = -2*s*s*F(5, 3)/b2; C = s*s*F(25, 9)/b2 - 1
        x = -B/A - F(5, 3)  # the other root
        y = s*(x - F(5, 3))
        if x*x/a2 + y*y/b2 != 1: miss += 1
        pts.add((x, y))
print(f'ellipse: {len(pts)} rational points from slopes |p|, q <= 20, {miss} slopes missing the curve')
t = sp.symbols('t')
x = (t + t**3)/(1 + t**4); y = (t - t**3)/(1 + t**4)
print('lemniscate a = 1, Bernoulli form, symbolically:', sp.simplify((x**2 + y**2)**2 - (x**2 - y**2)))
bad = 0
for p in range(-15, 16):
    for q in range(1, 16):
        tt = F(p, q); xx = (tt + tt**3)/(1 + tt**4); yy = (tt - tt**3)/(1 + tt**4)
        if (xx*xx + yy*yy)**2 != xx*xx - yy*yy: bad += 1
print(f'lemniscate at rational t (|p| <= 15, q <= 15): {bad} failures')
print('\nscale test: scaling the world by k leaves q, moves 2a by k and beta^2 by k^2 (by construction)')
