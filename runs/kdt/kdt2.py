# KDT run 2 (plans/kdt2-plan.md), run exactly as planned. Data dir as argv[1]: test_<station>.csv (NOAA hourly heights,
# 2025) and eopc04.txt (IERS EOP 20 C04). The methods are bands2.py's tide_stats and polar_stats, copied unchanged.
import sys, os, numpy as np, datetime as dt
D = sys.argv[1]

def bandpass(x, f, lo, hi):
    X = np.fft.rfft(x); X[(f < lo) | (f > hi)] = 0; return X

def ks_cauchy(s):
    u = np.sort(np.arctan(s)/np.pi + 0.5); n = len(u)
    return max(np.max(np.arange(1, n+1)/n - u), np.max(u - np.arange(n)/n))

def load_tide(path, year):
    t0 = dt.datetime(year, 1, 1); N = (dt.datetime(year + 1, 1, 1) - t0).days*24
    v = np.full(N, np.nan)
    for l in open(path).read().splitlines()[1:]:
        c = l.split(',')
        if len(c) < 2 or not c[1].strip(): continue
        k = int((dt.datetime.strptime(c[0].strip(), '%Y-%m-%d %H:%M') - t0).total_seconds()//3600)
        if 0 <= k < N: v[k] = float(c[1])
    miss = int(np.isnan(v).sum()); i = np.arange(N)
    if miss: v[np.isnan(v)] = np.interp(i[np.isnan(v)], i[~np.isnan(v)], v[~np.isnan(v)])
    return v - v.mean(), miss

fM2 = 1.9322736/24; w = 2*np.pi*fM2; hw = 0.012/24
def tide_stats(x):
    N = len(x); f = np.fft.rfftfreq(N, 1.0); X = bandpass(x, f, fM2 - hw, fM2 + hw)
    e = np.fft.irfft(X, N)[720:N-720]; d = np.fft.irfft(X*2j*np.pi*f, N)[720:N-720]; s = d/(w*e)
    qs = np.quantile(s, [0.25, 0.5, 0.75])
    zc = int(np.sum(np.signbit(e[1:]) != np.signbit(e[:-1])))
    k = np.mean((e - e.mean())**4)/np.var(e)**2 - 3
    return [*qs, ks_cauchy(s), zc, k], e

BANDS = {  # plans/kdt2-plan.md, A2: q25, median, q75, KS max, crossings, kurtosis
 '8443970': [(-1.0075, -0.9898), (-0.0042, 0.0044), (0.9909, 1.0075), (0, 0.0022), (1178, 1179), (-1.4969, -1.4843)],
 '8452660': [(-1.0079, -0.9909), (-0.0043, 0.0038), (0.9907, 1.0077), (0, 0.0021), (1178, 1179), (-1.4971, -1.4847)],
 '8418150': [(-1.0079, -0.9910), (-0.0041, 0.0038), (0.9903, 1.0077), (0, 0.0022), (1178, 1179), (-1.4968, -1.4834)],
 '8665530': [(-1.0080, -0.9910), (-0.0044, 0.0039), (0.9908, 1.0079), (0, 0.0022), (1178, 1179), (-1.4981, -1.4783)],
 '9410660': [(-1.0078, -0.9891), (-0.0037, 0.0042), (0.9909, 1.0079), (0, 0.0021), (1178, 1179), (-1.4970, -1.4840)],
 '9447130': [(-1.0080, -0.9899), (-0.0040, 0.0038), (0.9915, 1.0075), (0, 0.0020), (1178, 1179), (-1.4968, -1.4829)]}
NAMES = ['q25', 'median', 'q75', 'KS', 'zero crossings', 'excess kurtosis']

def judge(vals, bands):
    bad = []
    for nm, v, (lo, hi) in zip(NAMES, vals, bands):
        ok = lo <= v <= hi; bad += [] if ok else [nm]
        print(f'   {nm:16s} {v:+.4f}   band {lo:+.4f} .. {hi:+.4f}   {"in" if ok else "OUT"}')
    return bad

print('A2. the tide, 2025')
judged, killA = 0, []
for st, b in BANDS.items():
    x, miss = load_tide(os.path.join(D, f'test_{st}.csv'), 2025)
    if miss > 0.01*len(x):
        print(f' station {st}: {miss} hours missing, left out'); continue
    vals, e = tide_stats(x); judged += 1
    print(f' station {st}: {miss} hours missing (filled), M2 band r.m.s. {np.std(e):.3f} m, share of variance {np.var(e)/np.var(x):.3f}')
    bad = judge(vals, b); killA += [(st, n) for n in bad]
print(f' A2: {judged} stations judged; ' + ('void (fewer than four)' if judged < 4 else
      ('killed: ' + ', '.join(f'{s} {n}' for s, n in killA)) if killA else 'not killed'))

print('\nE. the pole, 1990-2015')
lo, hi = 0.803/365.25, 0.883/365.25
def load_c04(path, a, b):
    rows = []
    for l in open(path):
        if l.startswith('#') or not l.strip(): continue
        c = l.split(); d = dt.date(int(c[0]), int(c[1]), int(c[2]))
        if a <= d <= b: rows.append((d, float(c[5]), float(c[6])))
    return rows
def polar_stats(x, y):
    N = len(x); f = np.fft.rfftfreq(N, 1.0)
    xb = np.fft.irfft(bandpass(x - x.mean(), f, lo, hi), N)[365:N-365]
    yb = np.fft.irfft(bandpass(y - y.mean(), f, lo, hi), N)[365:N-365]
    s = yb/xb; qs = np.quantile(s, [0.25, 0.5, 0.75])
    zc = int(np.sum(np.signbit(xb[1:]) != np.signbit(xb[:-1])))
    return [*qs, ks_cauchy(s), zc], xb, yb
rows = load_c04(os.path.join(D, 'eopc04.txt'), dt.date(1990, 1, 1), dt.date(2015, 12, 31))
days = [r[0] for r in rows]; gaps = sum((b - a).days != 1 for a, b in zip(days, days[1:]))
x = np.array([r[1] for r in rows]); y = np.array([r[2] for r in rows])
vals, xb, yb = polar_stats(x, y)
print(f' {len(rows)} days, {gaps} gaps; band amplitude: x r.m.s. {np.std(xb)*1000:.1f} mas, y {np.std(yb)*1000:.1f} mas')
badE = judge(vals, [(-1.0714, -0.9475), (-0.0432, 0.0364), (0.9478, 1.0671), (0, 0.0170), (38, 41)])
print(' E: ' + ('killed: ' + ', '.join(badE) if badE else 'not killed'))
