# BKT bands (R1668), before any test data are read. Calibration data dir as argv[1]: cal_<station>.csv, NOAA hourly heights
# for 2024 (fetched for KDT run 2). Test year 2023, 8760 hours, 720 trimmed at each end, the KDT run 2 method.
# B1, buckets: two tidal constituents at one station, M2 and K1, each its own oscillation; the ratio of their heights.
# B2, one turn seen twice: M2 at two stations, two instruments driven by one phase; the ratio of their heights.
import sys, os, numpy as np, datetime as dt
D = sys.argv[1]; rng = np.random.default_rng(20261219); NS = 2000; N = 8760; TR = 720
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
    i = np.arange(n); m = np.isnan(v)
    if m.any(): v[m] = np.interp(i[m], i[~m], v[~m])
    return v - v.mean()
def fit(y, tt, f0):   # best constant sinusoid: amplitude, phase (y ~ a cos(2 pi f0 t - g)), and r
    A = np.column_stack([np.cos(2*np.pi*f0*tt), np.sin(2*np.pi*f0*tt)]); c, *_ = np.linalg.lstsq(A, y, rcond=None)
    fitv = A @ c; return np.hypot(*c), np.arctan2(c[1], c[0]), np.std(y - fitv)/np.std(fitv)
def line(f0, hw, r, phase, amp=1.0):   # a year of one constituent: the line plus band-limited noise at share r
    sig = amp*np.cos(2*np.pi*f0*t - phase)
    nz = bandpass(rng.normal(size=N), f, f0, hw); nz *= r*np.std(sig)/np.std(nz); return sig + nz
def ks(u):
    u = np.sort(u); n = len(u); return max(np.max(np.arange(1, n+1)/n - u), np.max(u - np.arange(n)/n))
def band(R, names):
    for j, nm in enumerate(names):
        lo, hi = np.quantile(R[:, j], [0.0005, 0.9995])
        print(f'   {nm:22s} {lo:+.4f} .. {hi:+.4f}   (all {R[:, j].min():+.4f} .. {R[:, j].max():+.4f})')

# the buckets' law, exact up to Monte Carlo: |cos a / cos b|, a and b independent and even; median 1 by s <-> 1/s
ref = np.sort(np.abs(np.cos(rng.uniform(0, 2*np.pi, 4*10**6))/np.cos(rng.uniform(0, 2*np.pi, 4*10**6))))
print('reference: |cos a/cos b| quartiles', *np.round(np.quantile(ref, [0.25, 0.5, 0.75]), 4),
      '; the turn (|Cauchy|) tan(pi/8), 1, tan(3pi/8) = 0.4142, 1, 2.4142')
def b1_stats(m2, k1):
    s = np.abs(k1/m2)[TR:N-TR]; med = np.median(s); u = s/med
    q1, q3 = np.quantile(u, [0.25, 0.75])
    return [q1, q3, ks(np.searchsorted(ref, u)/len(ref)), ks(2/np.pi*np.arctan(u))]

print('\nB1. buckets: K1/M2 at one station')
for st in ['9447130', '9410660']:
    x = load(os.path.join(D, f'cal_{st}.csv'), 2024); tt = np.arange(len(x))
    rs = []
    for f0, hw in [(fM2, hM2), (fK1, hK1)]:
        rs.append(fit(bandpass(x, np.fft.rfftfreq(len(x), 1.0), f0, hw)[TR:-TR], tt[TR:-TR], f0)[2])
    rows = [b1_stats(line(fM2, hM2, rs[0], rng.uniform(0, 2*np.pi)), line(fK1, hK1, rs[1], rng.uniform(0, 2*np.pi)))
            for _ in range(NS)]
    print(f' station {st}: 2024 r M2 {rs[0]:.4f}, K1 {rs[1]:.4f}')
    band(np.array(rows), ['q25/median of |s|', 'q75/median of |s|', 'KS against buckets', 'KS against the turn'])

print('\nB2. one turn seen twice: M2 at station B over M2 at station A')
cal = {}
for st in ['8443970', '9447130', '8665530']:
    x = load(os.path.join(D, f'cal_{st}.csv'), 2024); tt = np.arange(len(x))
    cal[st] = fit(bandpass(x, np.fft.rfftfreq(len(x), 1.0), fM2, hM2)[TR:-TR], tt[TR:-TR], fM2)
def b2_stats(a, b, z):
    s = (b/a)[TR:N-TR]; x0, y0 = z.real, abs(z.imag); q1, q2, q3 = np.quantile(s, [0.25, 0.5, 0.75])
    return [q2, (q3 - q1)/2, ks(np.arctan((s - x0)/y0)/np.pi + 0.5)]
for A, B in [('8443970', '9447130'), ('8443970', '8665530')]:
    (aA, gA, rA), (aB, gB, rB) = cal[A], cal[B]
    # s = (b/a) cos(th - phi)/cos th with th = wt - gA, phi = gB - gA: (b/a)(cos phi + sin phi tan th), the Cauchy at z
    z = aB/aA*np.exp(1j*(gB - gA))
    rows = []
    for _ in range(NS):   # the calibration's own error carried: z fitted on a simulated 2024, tested on a simulated 2023
        g0 = rng.uniform(0, 2*np.pi)
        ca, cb = line(fM2, hM2, rA, g0, aA), line(fM2, hM2, rB, g0 + gB - gA, aB)
        a1, g1, _ = fit(ca[TR:N-TR], t[TR:N-TR], fM2); b1, h1, _ = fit(cb[TR:N-TR], t[TR:N-TR], fM2)
        zs = b1/a1*np.exp(1j*(h1 - g1)); g0 = rng.uniform(0, 2*np.pi)
        ta, tb = line(fM2, hM2, rA, g0, aA), line(fM2, hM2, rB, g0 + gB - gA, aB)
        st_ = b2_stats(ta, tb, zs); rows.append([st_[0] - zs.real, st_[1] - abs(zs.imag), st_[2]])
    print(f' {B} over {A}: 2024 amplitudes {aA:.4f} and {aB:.4f} m, lag {np.degrees(gB - gA) % 360:.2f} deg, '
          f'r {rA:.4f} and {rB:.4f}; predicted z = {z.real:+.4f} {z.imag:+.4f}i')
    band(np.array(rows), ['median - Re z', 'half IQR - |Im z|', 'KS against Cauchy at z'])
