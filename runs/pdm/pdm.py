"""PDM: fit measured pendulum periods against R = (2/pi) K(k^2), k = sin(theta0/2).

Usage: python3 runs/pdm/pdm.py <dataset.json>
A row needs theta0_deg, period_s and either period_err_s (the error of the mean) or sd_s with n
(then the error of the mean is sd/sqrt(n)). The angle error is the dataset's angle_err_deg
(1 degree when absent, as the plan fixes). Models (plan): E elliptic, Q first correction,
C constant, E+d elliptic with a common angle offset. One free scale T0 in each.
"""
import json, math, sys

def R_exact(th):                       # 1/AGM(1, cos(th/2)), th in radians
    a, b = 1.0, math.cos(th / 2)
    for _ in range(60):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return 1.0 / a

def R_q(th):
    return 1 + math.sin(th / 2) ** 2 / 4

def R_3(th):
    k2 = math.sin(th / 2) ** 2
    return 1 + k2 / 4 + 9 * k2 * k2 / 64

def R_c(th):
    return 1.0

def deriv(f, th, h=1e-6):
    return (f(th + h) - f(th - h)) / (2 * h)

def fit_scale(rows, f, dth, off=0.0):
    """Weighted fit of T = T0 f(theta - off); errors include the angle term. Iterated (sigma depends on T0)."""
    T0 = rows[0]['T'] / f(rows[0]['th'] - off)
    for _ in range(20):
        w = []
        for r in rows:
            th = r['th'] - off
            sig2 = max(r['s'] ** 2 + (T0 * deriv(f, th) * dth) ** 2, 1e-30)  # model C with no timing error: no error at all
            w.append((f(th), r['T'], sig2))
        T0 = sum(fx * T / s2 for fx, T, s2 in w) / sum(fx * fx / s2 for fx, T, s2 in w)
    chi2 = sum((T - T0 * fx) ** 2 / s2 for fx, T, s2 in w)
    return T0, chi2, [(T - T0 * fx) / math.sqrt(s2) for fx, T, s2 in w]

def main(path, scatter=False):
    d = json.load(open(path))
    dth = math.radians(d.get('angle_err_deg') or 1.0)
    rows = []
    for r in d['rows']:
        if r.get('period_err_s') is not None:
            s = r['period_err_s']
        elif r.get('sd_s') is not None and r.get('n'):
            s = r['sd_s'] / math.sqrt(r['n'])
        else:
            s = 0.0
        rows.append({'th': math.radians(r['theta0_deg']), 'deg': r['theta0_deg'], 'T': r['period_s'], 's': s})
    if scatter:
        # POST HOC (not in the plan's predictions): no stated timing error, so one common timing error is taken
        # from the scatter, set so that model E has chi2/dof = 1 with the angle term included.
        lo_, hi_ = 1e-6, 1.0
        for _ in range(100):
            mid = (lo_ + hi_) / 2
            for r in rows: r['s'] = mid
            c = fit_scale(rows, R_exact, dth)[1] / (len(rows) - 1)
            lo_, hi_ = (mid, hi_) if c > 1 else (lo_, mid)
        print(f'POST HOC: common timing error from the scatter, {mid:.4f} s (E at chi2/dof = 1)')
    src = d['source'] if isinstance(d['source'], str) else d['source']['citation']
    print('source:', src[:160])
    print('rows:', len(rows), ' amplitudes', rows[0]['deg'], 'to', rows[-1]['deg'], 'deg;  angle error used',
          round(math.degrees(dth), 3), 'deg')
    n = len(rows)
    res = {}
    for name, f in [('E elliptic', R_exact), ('Q first correction', R_q), ('C constant', R_c),
                    ('S three-term series (post hoc reference)', R_3)]:
        T0, chi2, z = fit_scale(rows, f, dth)
        res[name] = (T0, chi2)
        print(f'\n{name}: T0 = {T0:.5f} s, chi2 = {chi2:.2f} on {n-1} dof, chi2/dof = {chi2/(n-1):.2f}')
        print('   pulls:', ' '.join(f'{x:+.2f}' for x in z))
    # E + offset: scan delta
    best = None
    for i in range(-2000, 2001):
        off = math.radians(i * 0.005)
        T0, chi2, z = fit_scale(rows, R_exact, dth, off)
        if best is None or chi2 < best[1]:
            best = (math.degrees(off), chi2, T0, z)
    off, chi2, T0, z = best
    # 1-sigma interval on delta (delta chi2 = 1)
    lo = hi = None
    for i in range(-2000, 2001):
        o = i * 0.005
        c = fit_scale(rows, R_exact, dth, math.radians(o))[1]
        if c <= chi2 + 1:
            lo = o if lo is None else lo
            hi = o
    print(f'\nE+delta: delta = {off:+.3f} deg (1-sigma {lo:+.3f} to {hi:+.3f}), T0 = {T0:.5f} s, chi2 = {chi2:.2f} on {n-2} dof')
    print('   pulls:', ' '.join(f'{x:+.2f}' for x in z))
    E, Q, C = res['E elliptic'][1], res['Q first correction'][1], res['C constant'][1]
    print(f'\nDelta chi2: Q - E = {Q-E:.2f},  C - E = {C-E:.2f}')
    if d.get('L_m') and d.get('g_ms2'):
        T0p = 2 * math.pi * math.sqrt(d['L_m'] / d['g_ms2'])
        print(f'P4: 2 pi sqrt(L/g) = {T0p:.5f} s against fitted T0 {res["E elliptic"][0]:.5f} s')
    print('\nscale test: R depends on theta0 alone; scaling L and g together or apart moves no R (by construction).')

if __name__ == '__main__':
    main(sys.argv[1], '--scatter' in sys.argv[2:])
