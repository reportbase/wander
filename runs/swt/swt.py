#!/usr/bin/env python3
# SWT run 1b (plans/swt-plan.md; run 1 counted mpmath's own calls inside the node routine, which sat in the counted
# window, and so killed T4 and T5 by the instrument: here the nodes are made before counting starts): the sweep's total on the triangle h + v + v2 = 1 (D2, the octant, pi/2) and on the
# tetrahedron (D3, pi^2/8) by tensor Gauss-Legendre after the Duffy map, against the round trip through the hemisphere over
# its quarter disc (H2, which maps to SWD's 1D round trip on [0, 1]) and the library's constants.
import math, mpmath
mpmath.mp.dps = 50
REF2 = mpmath.pi / 2; REF3 = mpmath.pi ** 2 / 8          # the referees: completions, to 50 digits
F2, F3 = float(REF2), float(REF3)

def gl01(n):   # Gauss-Legendre on [0, 1]: nodes and weights to 50 digits (Newton on P_n, as SWD), then float64
    xs, ws = [], []
    for k in range(1, n + 1):
        x = mpmath.cos(mpmath.pi * (k - mpmath.mpf(1) / 4) / (n + mpmath.mpf(1) / 2))
        for _ in range(100):
            p0, p1 = mpmath.mpf(1), x
            for j in range(2, n + 1): p0, p1 = p1, ((2 * j - 1) * x * p1 - (j - 1) * p0) / j
            dp = n * (x * p1 - p0) / (x * x - 1)
            dx = p1 / dp; x -= dx
            if abs(dx) < mpmath.mpf(10) ** -45: break
        xs.append((x + 1) / 2); ws.append(1 / ((1 - x * x) * dp * dp))
    return [float(x) for x in xs], [float(w) for w in ws]

# counting: every square root and every transcendental call made while an integrand runs
COUNT = {'sqrt': 0, 'trans': 0}
_sqrt = math.sqrt
def sqrt(x): COUNT['sqrt'] += 1; return _sqrt(x)
TRANS = ['exp', 'log', 'log2', 'log10', 'sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'atan2', 'sinh', 'cosh', 'tanh', 'pow']
_orig = {}
def instrument(on):
    for name in TRANS:
        if on:
            _orig[name] = getattr(math, name)
            def wrap(*a, _f=_orig[name]): COUNT['trans'] += 1; return _f(*a)
            setattr(math, name, wrap)
        else: setattr(math, name, _orig[name])

def D2(n, NODES):   # the triangle: h = u, v = (1-u)w, v2 = (1-u)(1-w); integrand (1-u)/Q^(3/2), Q = h² + v² + v2²
    U, W = NODES; terms = []
    for u, wu in zip(U, W):
        for w, ww in zip(U, W):
            h = u; v = (1 - u) * w; v2 = (1 - u) * (1 - w)
            q = h * h + v * v + v2 * v2
            terms.append(wu * ww * (1 - u) / (q * sqrt(q)))
    return math.fsum(terms)
def H2(n, NODES):   # the quarter disc mapped: x = u, y = sqrt(1-u²) w; integrand 1/sqrt(1 - w²)
    U, W = NODES; terms = []
    for u, wu in zip(U, W):
        for w, ww in zip(U, W):
            terms.append(wu * ww / sqrt(1 - w * w))
    return math.fsum(terms)
def D3(n, NODES):   # the tetrahedron: h = u, v = (1-u)w, v2 = (1-u)(1-w)t, v3 = (1-u)(1-w)(1-t); Jacobian (1-u)²(1-w); integrand J/S²
    U, W = NODES; terms = []
    for u, wu in zip(U, W):
        for w, ww in zip(U, W):
            a = (1 - u) * w; b = (1 - u) * (1 - w); jac = (1 - u) * (1 - u) * (1 - w)
            for t, wt in zip(U, W):
                v2 = b * t; v3 = b * (1 - t)
                s = u * u + a * a + v2 * v2 + v3 * v3
                terms.append(wu * ww * wt * jac / (s * s))
    return math.fsum(terms)

rel = lambda y, R: float(abs(mpmath.mpf(y) - R) / R)
ulps = lambda y, F: abs(y - F) / math.ulp(F)
def fit(xs, ys):
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    sxx = sum((a - mx) ** 2 for a in xs); sxy = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    k = sxy / sxx; c = my - k * mx
    ss = sum((b - my) ** 2 for b in ys); sr = sum((b - (k * a + c)) ** 2 for a, b in zip(xs, ys))
    return k, 1 - sr / ss

out = []; P = out.append
P('SWT run 1b, 13 Dec 2026. mpmath %s. References pi/2 = %r, pi^2/8 = %r (float64 nearest)' % (mpmath.__version__, F2, F3))
P(' n   D2 rel.err   D2 ulps    H2 rel.err   (sqrt, trans) in D2')
d2, h2, cnt = {}, {}, {}
for n in range(2, 41, 2):
    NODES = gl01(n); COUNT.update(sqrt=0, trans=0); instrument(True); d2[n] = D2(n, NODES); instrument(False); cnt[n] = dict(COUNT)
    h2[n] = H2(n, NODES)
    P('%2d  %.3e  %8.1f    %.3e   (%d, %d)' % (n, rel(d2[n], REF2), ulps(d2[n], F2), rel(h2[n], REF2), cnt[n]['sqrt'], cnt[n]['trans']))
P('')
P(' n   D3 rel.err   D3 ulps   (sqrt, trans) in D3')
d3, c3 = {}, {}
for n in range(2, 25, 2):
    NODES = gl01(n); COUNT.update(sqrt=0, trans=0); instrument(True); d3[n] = D3(n, NODES); instrument(False); c3[n] = dict(COUNT)
    P('%2d  %.3e  %8.1f   (%d, %d)' % (n, rel(d3[n], REF3), ulps(d3[n], F3), c3[n]['sqrt'], c3[n]['trans']))
P('')

def geo(res, R, lo=4, floor=1e-14):
    ns = [n for n in sorted(res) if n >= lo and rel(res[n], R) > floor]
    ys = [math.log(rel(res[n], R)) for n in ns]
    k, r2s = fit(ns, ys); _, r2l = fit([math.log(n) for n in ns], ys)
    return ns, math.exp(k), r2s, r2l

# T1
ns, rate, r2s, r2l = geo(d2, REF2)
first14 = min([n for n in d2 if rel(d2[n], REF2) < 1e-14] or [None])
t1 = 0.14 <= rate <= 0.24 and r2s > r2l and first14 is not None and first14 <= 30
P('T1  D2 fitted factor a point %.4f over n = %d..%d (predicted 0.14-0.24, hand estimate ~0.19); semilog R² %.5f, log-log R² %.5f; first n under 1e-14: %s  -> %s'
  % (rate, ns[0], ns[-1], r2s, r2l, first14, 'not killed' if t1 else 'KILLED'))
# T2
hn = sorted(h2); ys = [math.log(rel(h2[n], REF2)) for n in hn]
ks, r2s2 = fit(hn, ys); kl, r2l2 = fit([math.log(n) for n in hn], ys)
t2 = rel(h2[40], REF2) > 1e-3 and r2l2 > r2s2 and -1.2 <= kl <= -0.8
P('T2  H2 at n = 40: %.3e; log-log R² %.5f slope %.3f, semilog R² %.5f  -> %s' % (rel(h2[40], REF2), r2l2, kl, r2s2, 'not killed' if t2 else 'KILLED'))
# T3
best3 = min(d3, key=lambda n: rel(d3[n], REF3))
u2 = ulps(d2[30], F2); u3 = ulps(d3[best3], F3)
t3 = u2 <= 8 and u3 <= 8
P('T3  D2(30) = %r, %.1f ulps from math.pi/2 = %r; D3 best (n = %d) = %r, %.1f ulps from math.pi**2/8 = %r  -> %s'
  % (d2[30], u2, math.pi / 2, best3, d3[best3], u3, math.pi ** 2 / 8, 'not killed' if t3 else 'KILLED'))
# T4
t4 = all(cnt[n]['sqrt'] == n * n and cnt[n]['trans'] == 0 for n in cnt)
P('T4  D2 counts: sqrt = n² at every n: %s; transcendental calls 0 at every n: %s  -> %s'
  % (all(cnt[n]['sqrt'] == n * n for n in cnt), all(cnt[n]['trans'] == 0 for n in cnt), 'not killed' if t4 else 'KILLED'))
# T5
ns3, rate3, r2s3, r2l3 = geo(d3, REF3, floor=1e-13)
zero = all(c3[n]['sqrt'] == 0 and c3[n]['trans'] == 0 for n in c3)
first12 = min([n for n in d3 if rel(d3[n], REF3) < 1e-12] or [None])
t5 = zero and r2s3 > r2l3 and first12 is not None and first12 <= 24
P('T5  D3 roots and transcendental calls 0 at every n: %s; factor a point %.4f over n = %d..%d, semilog R² %.5f, log-log R² %.5f; first n under 1e-12: %s  -> %s'
  % (zero, rate3, ns3[0], ns3[-1], r2s3, r2l3, first12, 'not killed' if t5 else 'KILLED'))
kt = not (t1 and t2 and t3 and t4 and t5)
P('KT  %s' % ('KILLED' if kt else 'not killed'))
print('\n'.join(out))
