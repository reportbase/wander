# BKT run 1 (plans/bkt-plan.md), run as planned. argv[1]: calibration dir (cal_<st>.csv, 2024); argv[2]: test dir
# (test_<st>.csv, 2023). Functions as in runs/bkt/bands.py; the reference law rebuilt with its seed.
import sys, os, numpy as np, datetime as dt
C, T = sys.argv[1], sys.argv[2]; rng = np.random.default_rng(20261219); N = 8760; TR = 720
f = np.fft.rfftfreq(N, 1.0); t = np.arange(N)
fM2, hM2 = 1.9322736/24, 0.012/24
fK1, hK1 = 1.0027379/24, 0.004/24
def bandpass(x, ff, f0, hw):
    X = np.fft.rfft(x); X[np.abs(ff - f0) > hw] = 0; return np.fft.irfft(X, len(x))
def load(path, year):
    t0 = dt.datetime(year, 1, 1); n = (dt.datetime(year + 1, 1, 1) - t0).days*24; v = np.full(n, np.nan)
    for l in open(path).read().splitlines()[1:]:
        c = l.split(',')
        if len(c) < 2 or not c[1].strip(): continue
        k = int((dt.datetime.strptime(c[0].strip(), '%Y-%m-%d %H:%M') - t0).total_seconds()//3600)
        if 0 <= k < n: v[k] = float(c[1])
    i = np.arange(n); m = np.isnan(v); miss = int(m.sum())
    if m.any(): v[m] = np.interp(i[m], i[~m], v[~m])
    return v - v.mean(), miss
def fit(y, tt, f0):
    A = np.column_stack([np.cos(2*np.pi*f0*tt), np.sin(2*np.pi*f0*tt)]); c, *_ = np.linalg.lstsq(A, y, rcond=None)
    fitv = A @ c; return np.hypot(*c), np.arctan2(c[1], c[0]), np.std(y - fitv)/np.std(fitv)
def ks(u):
    u = np.sort(u); n = len(u); return max(np.max(np.arange(1, n+1)/n - u), np.max(u - np.arange(n)/n))
ref = np.sort(np.abs(np.cos(rng.uniform(0, 2*np.pi, 4*10**6))/np.cos(rng.uniform(0, 2*np.pi, 4*10**6))))
def judge(names, vals, bands):
    bad = []
    for nm, v, (lo, hi) in zip(names, vals, bands):
        ok = lo <= v <= hi; bad += [] if ok else [nm]
        print(f'   {nm:24s} {v:+.4f}   band {lo:+.4f} .. {hi:+.4f}   {"in" if ok else "OUT"}')
    return bad

print('B1. buckets: K1/M2 at one station, 2023')
B1 = {'9447130': [(0.5827, 0.5970), (1.6485, 1.7394), (0, 0.0125), (0.0889, 0.0977)],
      '9410660': [(0.5827, 0.5976), (1.6442, 1.7470), (0, 0.0125), (0.0889, 0.0982)]}
killB1 = []
for st, b in B1.items():
    x, miss = load(os.path.join(T, f'test_{st}.csv'), 2023)
    m2 = bandpass(x, f, fM2, hM2); k1 = bandpass(x, f, fK1, hK1)
    s = np.abs(k1/m2)[TR:N-TR]; med = np.median(s); u = s/med; q1, q3 = np.quantile(u, [0.25, 0.75])
    vals = [q1, q3, ks(np.searchsorted(ref, u)/len(ref)), ks(2/np.pi*np.arctan(u))]
    print(f' station {st}: {miss} hours missing; amplitudes M2 {fit(m2[TR:N-TR], t[TR:N-TR], fM2)[0]:.4f}, '
          f'K1 {fit(k1[TR:N-TR], t[TR:N-TR], fK1)[0]:.4f} m; median |s| {med:.4f}')
    killB1 += [(st, n) for n in judge(['q25/median of |s|', 'q75/median of |s|', 'KS against buckets', 'KS against the turn'], vals, b)]
print(' B1: ' + ('killed: ' + ', '.join(f'{a} {n}' for a, n in killB1) if killB1 else 'not killed'))

print('\nB2. one turn seen twice: M2 at B over M2 at A, 2023, z from 2024')
cal = {}
for st in ['8443970', '9447130', '8665530']:
    x, _ = load(os.path.join(C, f'cal_{st}.csv'), 2024); tt = np.arange(len(x))
    cal[st] = fit(bandpass(x, np.fft.rfftfreq(len(x), 1.0), fM2, hM2)[TR:-TR], tt[TR:-TR], fM2)
B2 = {('8443970', '9447130'): [(-0.0651, 0.0726), (-0.0639, 0.0620), (0, 0.0315)],
      ('8443970', '8665530'): [(-0.0468, 0.0476), (-0.0550, 0.0497), (0, 0.0304)]}
killB2 = []; tst = {}
for st in ['8443970', '9447130', '8665530']:
    x, miss = load(os.path.join(T, f'test_{st}.csv'), 2023); tst[st] = bandpass(x, f, fM2, hM2)
    print(f' station {st}: 2023 {miss} hours missing')
for (A, B), b in B2.items():
    (aA, gA, _), (aB, gB, _) = cal[A], cal[B]; z = aB/aA*np.exp(1j*(gB - gA))
    s = (tst[B]/tst[A])[TR:N-TR]; q1, q2, q3 = np.quantile(s, [0.25, 0.5, 0.75])
    vals = [q2 - z.real, (q3 - q1)/2 - abs(z.imag), ks(np.arctan((s - z.real)/abs(z.imag))/np.pi + 0.5)]
    a3, g3, _ = fit(tst[A][TR:N-TR], t[TR:N-TR], fM2); b3, h3, _ = fit(tst[B][TR:N-TR], t[TR:N-TR], fM2)
    z3 = b3/a3*np.exp(1j*(h3 - g3))
    print(f' {B} over {A}: predicted z {z.real:+.4f} {z.imag:+.4f}i; 2023 median {q2:+.4f}, half IQR {(q3-q1)/2:.4f}; '
          f'(reading: z fitted on 2023 {z3.real:+.4f} {z3.imag:+.4f}i)')
    u = np.abs(s - np.median(s)); u = u/np.median(u)
    print(f'   (reading: KS of |s - median|/its median against the buckets\' law {ks(np.searchsorted(ref, u)/len(ref)):.4f})')
    killB2 += [(B, n) for n in judge(['median - Re z', 'half IQR - |Im z|', 'KS against Cauchy at z'], vals, b)]
print(' B2: ' + ('killed: ' + ', '.join(f'{a} {n}' for a, n in killB2) if killB2 else 'not killed'))
