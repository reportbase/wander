# RPT run 1: what a slope walk reaches, by genus. Predictions in plans/rpt-plan.md, committed before this script.
# Exact integers and fractions throughout. Run: python3 runs/rpt/rpt.py
from fractions import Fraction as F
from math import gcd, isqrt, log
V = {}
def sq(n): return n >= 0 and isqrt(n) ** 2 == n
def fsq(q): q = F(q); return sq(q.numerator) and sq(q.denominator)

CURVES = {   # y^2 = P(x), coefficients lowest degree first
    'circle x^2+y^2=1':  [1, 0, -1],
    'hyperbola x^2-y^2=1': [-1, 0, 1],
    'conic y^2=1+4x^2':  [1, 0, 4],
    'y^2=1-x^4':         [1, 0, 0, 0, -1],
    'y^2=x^3-x':         [0, -1, 0, 1],
    'y^2=x^3-2':         [-2, 0, 0, 1],
    'y^2=x^5-x+1':       [1, -1, 0, 0, 0, 1],
}
def search(c, N):
    d = len(c) - 1; found = set()
    for b in range(1, N + 1):
        bp = [b ** (d - i) for i in range(d + 1)]
        for a in range(-N, N + 1):
            if gcd(a, b) != 1: continue
            Fv = 0; ap = 1
            for i in range(d + 1): Fv += c[i] * ap * bp[i]; ap *= a
            if sq(Fv if d % 2 == 0 else Fv * b): found.add(F(a, b))
    return found
counts = {}
for name, c in CURVES.items():
    counts[name] = {N: search(c, N) for N in (250, 500, 1000)}
    n = {N: len(s) for N, s in counts[name].items()}
    slope = log(n[1000] / n[250]) / log(4) if n[250] else float('nan')
    small = sorted(counts[name][1000], key=lambda x: (max(abs(x.numerator), x.denominator), x))[:8]
    print(f'{name}: x found at N = 250, 500, 1000: {n[250]}, {n[500]}, {n[1000]};  log-log slope {slope:.3f};  smallest {[str(x) for x in small]}')

# R1: the pencils
M = 40; ok = True; poles = {}
slopes = [F(p, q) for q in range(1, M + 1) for p in range(-M, M + 1) if gcd(p, q) == 1]
def circle(s):
    x = (1 - s * s) / (1 + s * s); y = s * (x + 1); return x * x + y * y == 1
def hyper(s):
    if s * s == 1: return None
    x = (1 + s * s) / (1 - s * s); y = s * (x + 1); return x * x - y * y == 1
def conic(s):
    if s * s == 4: return None
    x = 2 * s / (4 - s * s); y = 1 + s * x; return y * y == 1 + 4 * x * x
for name, f in [('circle', circle), ('hyperbola', hyper), ('conic', conic)]:
    res = [f(s) for s in slopes]
    poles[name] = res.count(None); bad = res.count(False)
    print(f'R1 pencil on the {name}: {len(slopes)} slopes, {res.count(True)} give a rational point, poles {poles[name]}, failures {bad}')
    ok &= bad == 0
for name in ['circle x^2+y^2=1', 'hyperbola x^2-y^2=1', 'conic y^2=1+4x^2']:
    n = counts[name]; sl = log(len(n[1000]) / len(n[250])) / log(4); ok &= 0.85 <= sl <= 1.15
V['R1'] = ok and poles == {'circle': 0, 'hyperbola': 2, 'conic': 2}

# R2: genus 1
ok = True
for name, want in [('y^2=1-x^4', {F(0), F(1), F(-1)}), ('y^2=x^3-x', {F(0), F(1), F(-1)}), ('y^2=x^3-2', {F(3), F(129, 100)})]:
    for N in (250, 500, 1000): ok &= counts[name][N] == want
hits = 0
for s in slopes:     # the line through (3, 5) with slope s on y^2 = x^3 - 2: x^2 + B x + C after dividing out x = 3
    B = 3 - s * s; C = 3 * B - 2 * s * (5 - 3 * s)
    if fsq(B * B - 4 * C): hits += 1
print(f'R2 slopes through (3, 5) meeting y^2 = x^3 - 2 again rationally: {hits} of {len(slopes)} ({100 * hits / len(slopes):.3f}%)')
ok &= hits < 0.01 * len(slopes)
V['R2'] = ok

# R3: the group's heights on y^2 = x^3 - 2
def add(P, Q):
    (x1, y1), (x2, y2) = P, Q
    lam = (3 * x1 * x1) / (2 * y1) if P == Q else (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2; return (x3, lam * (x1 - x3) - y1)
P = (F(3), F(5)); Q = P; dig = {}
for n in range(1, 13):
    if n > 1: Q = add(Q, P)
    assert Q[1] ** 2 == Q[0] ** 3 - 2
    dig[n] = len(str(max(abs(Q[0].numerator), Q[0].denominator)))
print('R3 digits of the height of x(nP), n = 1 .. 12:', [dig[n] for n in range(1, 13)], ' ratio 12 over 6:', round(dig[12] / dig[6], 3),
      ' digits/n^2 at 6, 12:', round(dig[6] / 36, 3), round(dig[12] / 144, 3))
V['R3'] = 3.5 <= dig[12] / dig[6] <= 4.5

# R4: genus 2
g2 = counts['y^2=x^5-x+1']
print('R4 genus 2 list:', sorted(str(x) for x in g2[1000]))
V['R4'] = g2[250] == g2[500] == g2[1000]

V['R5'] = all(V.values())
print('verdicts:', {k: ('not killed' if v else 'KILLED') for k, v in V.items()})
