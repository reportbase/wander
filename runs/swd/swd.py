#!/usr/bin/env python3
# SWD run 1 (plans/swd-plan.md): the sweep's total by Gauss–Legendre on the chord (D), the corner split (D½), the round trip
# through the hemisphere's arc halved (H), the library's routes (L) and exact-rational Simpson on the chord (Q).
import math, mpmath
from fractions import Fraction
mpmath.mp.dps = 50
REF = mpmath.pi / 2                         # the referee: a completion, to 50 digits
REF_F = float(REF)

def gl_nodes(n):                           # Gauss–Legendre nodes and weights to 50 digits (Newton on P_n), then float64
    xs, ws = [], []
    for k in range(1, n + 1):
        x = mpmath.cos(mpmath.pi * (k - mpmath.mpf(1) / 4) / (n + mpmath.mpf(1) / 2))
        for _ in range(100):
            p0, p1 = mpmath.mpf(1), x
            for j in range(2, n + 1): p0, p1 = p1, ((2 * j - 1) * x * p1 - (j - 1) * p0) / j
            dp = n * (x * p1 - p0) / (x * x - 1)
            dx = p1 / dp; x -= dx
            if abs(dx) < mpmath.mpf(10) ** -45: break
        xs.append(x); ws.append(2 / ((1 - x * x) * dp * dp))
    return [float(x) for x in xs], [float(w) for w in ws]

def D(n, X, W):   # ∫0^1 dh/(h² + (1−h)²), h = (x + 1)/2
    s = 0.0
    for x, w in zip(X, W):
        h = (x + 1) / 2; v = 1 - h; s += (w / 2) / (h * h + v * v)
    return s
def Dhalf(n, X, W):   # 2·∫_{1/2}^1, h = 3/4 + x/4
    s = 0.0
    for x, w in zip(X, W):
        h = 0.75 + x / 4; v = 1 - h; s += (w / 4) / (h * h + v * v)
    return 2 * s
def H(n, X, W):   # (∫_{-1}^1 dx/√(1 − x²))/2
    s = 0.0
    for x, w in zip(X, W): s += w / math.sqrt(1 - x * x)
    return s / 2

rel = lambda y: float(abs(mpmath.mpf(y) - REF) / REF)
ulps = lambda y: abs(y - REF_F) / math.ulp(REF_F)
out = []; P = out.append
P('SWD run 1, 13 Dec 2026. Reference pi/2 to 50 digits (mpmath %s); float64 nearest = %r' % (mpmath.__version__, REF_F))
P(' n   D rel.err     D ulps   D½ rel.err   |D½−D| ulps   H rel.err')
res = {}
for n in range(2, 41, 2):
    X, W = gl_nodes(n)
    d, dh, hh = D(n, X, W), Dhalf(n, X, W), H(n, X, W)
    res[n] = (d, dh, hh)
    P('%2d  %.3e  %8.1f   %.3e   %8.1f      %.3e' % (n, rel(d), ulps(d), rel(dh), abs(dh - d) / math.ulp(REF_F), rel(hh)))

rho2 = (1 + math.sqrt(2)) ** -2
# W1: fitted rate per node over n = 4..16 (even n: the error at n+2 over n, so rate per node = (ratio)^(1/2))
ns = [n for n in range(4, 17, 2)]; ys = [math.log(rel(res[n][0])) for n in ns]
mn, my = sum(ns) / len(ns), sum(ys) / len(ys)
slope = sum((a - mn) * (b - my) for a, b in zip(ns, ys)) / sum((a - mn) ** 2 for a in ns)
rate = math.exp(slope)
last = max(n for n in res if rel(res[n][0]) > 50 * 2.2e-16)
ratios = [rel(res[n][0]) / rho2 ** n for n in range(4, last + 1, 2)]
spread = max(ratios) / min(ratios)
first15 = min([n for n in res if rel(res[n][0]) < 1e-15] or [None])
w1 = rel(res[22][0]) <= 1e-15 and abs(rate / rho2 - 1) <= 0.2
P('')
P('W1: D fitted rate per node (n 4..16) %.4f against (1+√2)^-2 = %.4f (%.1f%%); err·(1+√2)^(2n) spread %.1f over n 4..%d; first n under 1e-15: %s; at n=22 %.2e -> %s'
  % (rate, rho2, 100 * (rate / rho2 - 1), spread, last, first15, rel(res[22][0]), 'not killed' if w1 else 'KILLED'))
# W2: H at n = 40; log-log against semilog straightness (R² of each fit over n = 4..40)
def r2(xs_, ys_):
    mx, my_ = sum(xs_) / len(xs_), sum(ys_) / len(ys_); sxy = sum((a - mx) * (b - my_) for a, b in zip(xs_, ys_)); sxx = sum((a - mx) ** 2 for a in xs_); syy = sum((b - my_) ** 2 for b in ys_)
    return sxy * sxy / (sxx * syy), sxy / sxx
hn = list(range(4, 41, 2)); he = [math.log(rel(res[n][2])) for n in hn]
r2ll, sll = r2([math.log(n) for n in hn], he); r2sl, _ = r2(hn, he)
w2 = rel(res[40][2]) > 1e-3 and r2ll > r2sl
P('W2: H rel.err at n=40 %.3e; log-log R² %.5f (slope %.3f) against semilog R² %.5f -> %s' % (rel(res[40][2]), r2ll, sll, r2sl, 'not killed' if w2 else 'KILLED'))
# W3: best of D, D½, and the library routes, within 4 ulps
bestD = min(res, key=lambda n: ulps(res[n][0])); bestDh = min(res, key=lambda n: ulps(res[n][1]))
lib = {'Math.PI/2 (math.pi/2)': math.pi / 2, '2*atan(1)': 2 * math.atan(1), 'atan2(1,0)': math.atan2(1, 0)}
w3vals = {'D (n=%d)' % bestD: res[bestD][0], 'D½ (n=%d)' % bestDh: res[bestDh][1], **lib}
w3 = all(ulps(v) <= 4 for v in w3vals.values())
P('W3: ' + '; '.join('%s %r, %.1f ulps' % (k, v, ulps(v)) for k, v in w3vals.items()) + ' -> ' + ('not killed' if w3 else 'KILLED'))
# W4: Simpson in exact rationals on the chord
f = lambda h: 1 / (h * h + (1 - h) * (1 - h))
qm, qe = [], []
P('Q: exact Simpson on the chord (Fraction):')
for k in range(1, 11):
    m = 2 ** k; hstep = Fraction(1, m)
    s = f(Fraction(0)) + f(Fraction(1)) + sum((4 if i % 2 else 2) * f(i * hstep) for i in range(1, m))
    q = s * hstep / 3
    e = abs(mpmath.mpf(q.numerator) / q.denominator - REF) / REF
    qm.append(m); qe.append(float(e))
    P('  m=%4d  rel.err %.3e  (denominator %d digits)' % (m, float(e), len(str(q.denominator))))
sel = [(m, e) for m, e in zip(qm, qe) if m >= 8]
_, expo = r2([math.log(m) for m, _ in sel], [math.log(e) for _, e in sel])
w4 = -4.4 <= expo <= -3.6
P('W4: Q fitted exponent in m over 8..1024: %.3f -> %s' % (expo, 'not killed' if w4 else 'KILLED'))
# W5: |D½ − D| for n ≥ 22
d5 = max(abs(res[n][1] - res[n][0]) / math.ulp(REF_F) for n in res if n >= 22)
w5 = d5 <= 2
P('W5: largest |D½ − D| for n 22..40: %.1f ulps -> %s' % (d5, 'not killed' if w5 else 'KILLED'))
# counts to reach under 1e-15 (or best)
nH = min([n for n in res if rel(res[n][2]) < 1e-15] or [None])
P('Counts: D to under 1e-15: n=%s, %s divisions (one a node), 0 roots, 0 transcendental calls; H: %s; L: atan(1) and atan2 one transcendental call each, math.pi a stored constant'
  % (first15, first15, 'never under 1e-15 by n=40 (best %.2e, %d roots and %d divisions at n=40)' % (rel(res[40][2]), 40, 40) if nH is None else 'n=%d' % nH))
P('KW: ' + ('not killed' if all([w1, w2, w3, w4, w5]) else 'KILLED by ' + ', '.join(k for k, v in zip(['W1', 'W2', 'W3', 'W4', 'W5'], [w1, w2, w3, w4, w5]) if not v)))
print('\n'.join(out))
