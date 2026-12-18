# KDT run 2 bands (R1668), before any test data of run 2 are read. Data dir as argv[1].
# Calibration reads only: the six stations' 2024 hourly heights (the year before the test year) and IERS 20 C04 polar
# motion for 1962-01-01 .. 1989-12-31 (before the test span 1990-01-01 .. 2015-12-31). From each it takes one number, r:
# the in-band spread left after the best constant sinusoid at the line's own frequency, as a share of that sinusoid's.
# Then whole samples of the test's size are simulated from the stated model (a pure turn plus in-band noise at r) and
# each statistic's band is its 0.05% .. 99.95% range over the samples. Seeded.
import sys, os, numpy as np, datetime as dt
D = sys.argv[1]; rng = np.random.default_rng(20261218)
NS = 2000

def bandpass(x, f, lo, hi):
    X = np.fft.rfft(x); X[(f < lo) | (f > hi)] = 0; return X

def resid_ratio(y, t, w):
    A = np.column_stack([np.cos(w*t), np.sin(w*t)]); c, *_ = np.linalg.lstsq(A, y, rcond=None); fit = A @ c
    return np.std(y - fit)/np.std(fit)

def ks_cauchy(s):
    u = np.sort(np.arctan(s)/np.pi + 0.5); n = len(u)
    return max(np.max(np.arange(1, n+1)/n - u), np.max(u - np.arange(n)/n))

def show(name, R, cols):
    out = {}
    for j, nm in enumerate(cols):
        lo, hi = np.quantile(R[:, j], [0.0005, 0.9995]); out[nm] = (lo, hi)
        print(f'   {nm:16s} {lo:+.4f} .. {hi:+.4f}   (all {R[:, j].min():+.4f} .. {R[:, j].max():+.4f})')
    return out

# ---------- A. the tide, 2025 ----------
fM2 = 1.9322736/24; w = 2*np.pi*fM2; hw = 0.012/24
print('A. tides: calibrate on 2024, simulate 2025 (8760 hours, 720 trimmed each end)')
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

def tide_stats(x):
    N = len(x); f = np.fft.rfftfreq(N, 1.0); X = bandpass(x, f, fM2 - hw, fM2 + hw)
    e = np.fft.irfft(X, N)[720:N-720]; d = np.fft.irfft(X*2j*np.pi*f, N)[720:N-720]; s = d/(w*e)
    qs = np.quantile(s, [0.25, 0.5, 0.75])
    zc = int(np.sum(np.signbit(e[1:]) != np.signbit(e[:-1])))
    k = np.mean((e - e.mean())**4)/np.var(e)**2 - 3
    return [*qs, ks_cauchy(s), zc, k], e

N25 = 8760; t25 = np.arange(N25); f25 = np.fft.rfftfreq(N25, 1.0)
for st in ['8443970', '8452660', '8418150', '8665530', '9410660', '9447130']:
    x, miss = load_tide(os.path.join(D, f'cal_{st}.csv'), 2024)
    _, e = tide_stats(x); r = resid_ratio(e, np.arange(720, len(x) - 720), w)
    def sim(g):
        sig = np.cos(w*t25 + rng.uniform(0, 2*np.pi))
        nz = np.fft.irfft(bandpass(rng.normal(size=N25), f25, fM2 - hw, fM2 + hw), N25)
        nz *= g*np.std(sig)/np.std(nz)
        st_, e_ = tide_stats(sig + nz); return st_, resid_ratio(e_, np.arange(720, N25 - 720), w)
    g = r
    for _ in range(2):   # set the noise's gain so the simulated samples' own r matches the data's
        g *= r/np.median([sim(g)[1] for _ in range(100)])
    rows, rs = [], []
    for _ in range(NS):
        a, b = sim(g); rows.append(a); rs.append(b)
    print(f' station {st}: 2024 {miss} missing, r = {r:.4f} (simulated samples give r {np.median(rs):.4f})')
    show(st, np.array(rows), ['q25', 'median', 'q75', 'KS', 'zero crossings', 'excess kurtosis'])

# ---------- E. polar motion, the Chandler wobble ----------
print('\nE. polar motion: calibrate on 1962-1989, simulate 1990-2015 (daily, 365 trimmed each end)')
fc = 1/433.0; lo, hi = 0.803/365.25, 0.883/365.25
def load_c04(path, a, b):
    rows = []
    for l in open(path):
        if l.startswith('#') or not l.strip(): continue
        c = l.split(); d = dt.date(int(c[0]), int(c[1]), int(c[2]))
        if a <= d <= b: rows.append((float(c[5]), float(c[6])))
    return np.array(rows)

def polar_stats(x, y):
    N = len(x); f = np.fft.rfftfreq(N, 1.0)
    xb = np.fft.irfft(bandpass(x - x.mean(), f, lo, hi), N)[365:N-365]
    yb = np.fft.irfft(bandpass(y - y.mean(), f, lo, hi), N)[365:N-365]
    s = yb/xb; qs = np.quantile(s, [0.25, 0.5, 0.75])
    zc = int(np.sum(np.signbit(xb[1:]) != np.signbit(xb[:-1])))
    return [*qs, ks_cauchy(s), zc], xb, yb

cal = load_c04(os.path.join(D, 'eopc04.txt'), dt.date(1962, 1, 1), dt.date(1989, 12, 31))
# Calibration: which sense the wobble turns in (the band's energy at +f or -f of x + iy), and nothing else. The
# axisymmetric kept form (KFM) says the free wobble is a turn in one sense only, a circle: the share y/x is then the
# Cauchy at i. The model's samples are band-limited complex noise in that one sense (a circle whose radius and pace
# wander as a narrow band's do), with no part turning the other way.
Nc = len(cal); fcx = np.fft.fftfreq(Nc, 1.0); Zc = np.fft.fft((cal[:, 0] - cal[:, 0].mean()) + 1j*(cal[:, 1] - cal[:, 1].mean()))
Ep = np.sum(np.abs(Zc[(fcx >= lo) & (fcx <= hi)])**2); Em = np.sum(np.abs(Zc[(-fcx >= lo) & (-fcx <= hi)])**2)
sense = 1 if Ep > Em else -1
NT = (dt.date(2015, 12, 31) - dt.date(1990, 1, 1)).days + 1; ft = np.fft.fftfreq(NT, 1.0)
inb = (sense*ft >= lo) & (sense*ft <= hi)
rows = []
for _ in range(NS):
    Z = np.zeros(NT, complex); Z[inb] = rng.normal(size=inb.sum()) + 1j*rng.normal(size=inb.sum())
    p = np.fft.ifft(Z); rows.append(polar_stats(p.real, p.imag)[0])
print(f' calibration 1962-1989: {Nc} days; the band turns with sense {sense:+d} (x + iy at {"+" if sense > 0 else "-"}f); '
      f'test span {NT} days, {NT - 730} shares, {(NT - 730)*fc:.1f} turns')
show('polar', np.array(rows), ['q25', 'median', 'q75', 'KS', 'zero crossings'])
