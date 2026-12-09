"""VSK V1, V4-V7 from sweep.jsonl. The straightness procedure, fixed before the sweep's numbers were read:
beta: for each candidate eta_c(L) in [2.5, 3.8] (step 0.005), fit log v_a = beta log x + k over the points with
eta < eta_c and x = (eta_c - eta)/eta_c <= 0.5 (at least 5 points); eta_c(L) is the candidate with the least RMS
residual. delta: the same over rho_c in [0.02, 1.5] (step 0.002), the points with rho > rho_c, x = (rho - rho_c)/rho_c,
all of them (at least 5). The fitted exponent's error is the fit's standard error at that choice."""
import json, sys
import numpy as np
from collections import defaultdict

runs = [json.loads(l) for l in open(sys.argv[1] if len(sys.argv) > 1 else 'sweep.jsonl')]
G = defaultdict(list)
for o in runs:
    G[(o['route'], o['N'], o['L'], o['eta'])].append(o)


def table(route, sel):
    rows = []
    for k in sorted(G):
        if k[0] == route and sel(k):
            v = np.array([o['va'] for o in G[k]])
            rows.append((k, v.mean(), v.std(ddof=1) / np.sqrt(len(v)) if len(v) > 1 else 0, len(v)))
    return rows


def straightest(xs, ys, grid, side):
    best = None
    for c in grid:
        if side == 'below':
            m = (xs < c) & ((c - xs) / c <= 0.5); x = (c - xs[m]) / c
        else:
            m = xs > c; x = (xs[m] - c) / c
        if m.sum() < 5:
            continue
        X, Y = np.log(x), np.log(ys[m])
        A = np.vstack([X, np.ones_like(X)]).T
        coef, res, *_ = np.linalg.lstsq(A, Y, rcond=None)
        r = Y - A @ coef
        rms = np.sqrt((r ** 2).mean())
        se = np.sqrt((r ** 2).sum() / (len(X) - 2) / ((X - X.mean()) ** 2).sum())
        if best is None or rms < best[0]:
            best = (rms, c, coef[0], se, int(m.sum()))
    return best


out = []
P = lambda *a: out.append(' '.join(str(x) for x in a))

P('V1  trigonometric calls (elements evaluated, whole run)')
for route in ('angle', 'pair'):
    cs = defaultdict(int); steps = 0
    for o in runs:
        if o['route'] == route:
            for k, v in o['calls'].items():
                cs[k] += v
            steps += o['N'] * (o['T0'] + o['T1'])
    P('  %-5s %s  per particle-step %.4f  (%d runs)' % (route, dict(cs), sum(cs.values()) / steps,
                                                       sum(o['route'] == route for o in runs)))

for N, L, lab in ((400, 10.0, 'N = 400, L = 10'), (4000, 31.6, 'N = 4000, L = 31.6')):
    P('\nV4  v_a against eta, rho = 0.4, %s: mean over seeds (standard error), both routes' % lab)
    A = table('angle', lambda k: k[1] == N and k[2] == L); B = table('pair', lambda k: k[1] == N and k[2] == L)
    parts = 0
    for (ka, ma, sa, na), (kb, mb, sb, nb) in zip(A, B):
        z = (ma - mb) / np.hypot(sa, sb) if sa + sb > 0 else 0
        parts += abs(z) > 3
        P('  eta %.3f  angle %.4f (%.4f)  pair %.4f (%.4f)  z %+.2f  %s' % (ka[3], ma, sa, mb, sb, z, '<- parts' if abs(z) > 3 else ''))
    P('  points parting by more than 3 standard errors: %d of %d' % (parts, len(A)))
    if N == 4000:
        for route, T in (('angle', A), ('pair', B)):
            d = {k[3]: m for k, m, s, n in T}
            P('  %s: v_a(0.5) = %.4f (>= 0.9?), v_a(5) = %.4f (<= 0.15?)' % (route, d[0.5], d[5.0]))
    for route, T in (('angle', A), ('pair', B)):
        xs = np.array([k[3] for k, *_ in T]); ys = np.array([m for k, m, *_ in T])
        b = straightest(xs, ys, np.arange(2.5, 3.8001, 0.005), 'below')
        P('  V5 %s: eta_c(L) %.3f  beta %.3f +- %.3f  (%d points, RMS residual %.4f)' % (route, b[1], b[2], b[3], b[4], b[0]))

P('\nV6  v_a against rho, L = 20, eta = 2')
A = table('angle', lambda k: k[2] == 20.0); B = table('pair', lambda k: k[2] == 20.0)
parts = 0
for (ka, ma, sa, na), (kb, mb, sb, nb) in zip(A, B):
    z = (ma - mb) / np.hypot(sa, sb) if sa + sb > 0 else 0
    parts += abs(z) > 3
    P('  rho %.3f  angle %.4f (%.4f)  pair %.4f (%.4f)  z %+.2f  %s' % (ka[1] / 400, ma, sa, mb, sb, z, '<- parts' if abs(z) > 3 else ''))
P('  points parting by more than 3 standard errors: %d of %d' % (parts, len(A)))
for route, T in (('angle', A), ('pair', B)):
    xs = np.array([k[1] / 400 for k, *_ in T]); ys = np.array([m for k, m, *_ in T])
    b = straightest(xs, ys, np.arange(0.02, 1.5, 0.002), 'above')
    P('  %s: rho_c(L) %.3f  delta %.3f +- %.3f  (%d points, RMS residual %.4f)' % (route, b[1], b[2], b[3], b[4], b[0]))

P('\nV7  exact 0/0 (C = S = 0): angle %d, pair %d' % (sum(o['zeros'] for o in runs if o['route'] == 'angle'),
                                                     sum(o['zeros'] for o in runs if o['route'] == 'pair')))
print('\n'.join(out))
