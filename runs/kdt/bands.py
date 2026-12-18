# KDT bands (R1668): every band on a statistic of draws sized from whole samples of the data's size, simulated from the
# stated model before any data are read. Seeded; no data file is opened here.
import numpy as np
rng = np.random.default_rng(20261218)
q = lambda x, lo=0.0005, hi=0.9995: (np.quantile(x, lo), np.quantile(x, hi))

# ---- A: a tide's height and its rate, M2 band, hourly, one year (2024: 8784 h), 30 days dropped at each end -------------
fM2 = 1.9322736/24          # cycles per hour
N = 8784; t = np.arange(N); w = 2*np.pi*fM2
f = np.fft.rfftfreq(N, 1.0); band = np.abs(f - fM2) <= 0.012/24
keep = slice(720, N - 720)
def share_stats(x):
    X = np.fft.rfft(x); X[~band] = 0
    eta = np.fft.irfft(X, N); deta = np.fft.irfft(X*2j*np.pi*f, N)
    e, d = eta[keep], deta[keep]
    s = d/(w*e)
    qs = np.quantile(s, [0.25, 0.5, 0.75])
    u = np.sort(np.arctan(s)/np.pi + 0.5); n = len(u)
    ks = max(np.max(np.arange(1, n+1)/n - u), np.max(u - np.arange(n)/n))
    zc = np.sum(np.signbit(e[1:]) != np.signbit(e[:-1]))/(len(e)/24)
    k = np.mean((e - e.mean())**4)/np.var(e)**2 - 3
    return [*qs, ks, zc, k]
out = {0.05: [], 0.20: []}
for eps in out:
    for i in range(1000):
        sig = np.cos(w*t + rng.uniform(0, 2*np.pi)) * (1 + 0.03*np.cos(2*np.pi*t/8766 + rng.uniform(0, 2*np.pi)))
        nz = rng.normal(size=N); Z = np.fft.rfft(nz); Z[~band] = 0; nz = np.fft.irfft(Z, N)
        nz *= eps*np.std(sig)/np.std(nz)
        out[eps].append(share_stats(sig + nz))
names = ['q25', 'median', 'q75', 'KS(arctan)', 'zero crossings/day', 'excess kurtosis']
print('A: tide share s = eta\'/(omega eta), 1000 simulated years each; 99.9% ranges')
for eps, rows in out.items():
    r = np.array(rows); print(f'  noise in band {eps:.2f} of M2 rms:')
    for j, nm in enumerate(names): lo, hi = q(r[:, j]); print(f'    {nm:20s} {lo:+.4f} .. {hi:+.4f}')

# ---- B: Cs-134/Cs-137, ln ratio against years since 2011-03-11 ------------------------------------------------------------
l134, l137 = np.log(2)/2.0652, np.log(2)/30.08
slope = -(l134 - l137)
print(f'\nB: predicted slope of ln(A134/A137) = {slope:.5f} per year (T1/2 2.0652 y, 30.08 y)')
def dates(n):
    k = int(0.4*n)
    return np.concatenate([rng.uniform(0.69, 1.80, k), rng.uniform(1.80, 9.64, n - k)])   # 2011-11-17 .. 2020-10-31
for n in [50, 100, 200, 400, 800]:
    sl, cur = [], []
    for i in range(2000):
        tt = dates(n); y = np.log(0.97) + slope*tt + rng.normal(0, 0.10, n)
        b, a = np.polyfit(tt, y, 1); sl.append(b)
        s = np.exp(y); bs, as_ = np.polyfit(tt, s, 1); r = s - (as_ + bs*tt)
        o = np.argsort(tt); fifth = n//5
        cur.append((r[o[:fifth]].mean() > 0) and (r[o[-fifth:]].mean() > 0) and (r[o[2*fifth:3*fifth]].mean() < 0))
    lo, hi = q(np.array(sl))
    print(f'  n = {n:4d}: slope 99.9% range {lo:.4f} .. {hi:.4f}; linear-in-s fit leaves the U shape in {np.mean(cur):.4f} of samples')

# ---- C: a GPS station's east and north, daily, 2015.0-2025.0, white 1.5 mm + flicker 3 mm/yr^0.25 ------------------------
def flicker(n, amp_mm, rng):
    fr = np.fft.rfftfreq(n, 1/365.25); S = np.zeros_like(fr); S[1:] = 1/fr[1:]
    Z = (rng.normal(size=len(fr)) + 1j*rng.normal(size=len(fr)))*np.sqrt(S); x = np.fft.irfft(Z, n)
    return x/np.std(x)*amp_mm*(n/365.25)**0.25 / 2.0   # scaled so its drift over the span is of the stated order
n = 3653; tt = np.arange(n)/365.25 - 5.0
A = np.column_stack([np.ones(n), tt, tt**2, np.cos(2*np.pi*tt), np.sin(2*np.pi*tt), np.cos(4*np.pi*tt), np.sin(4*np.pi*tt)])
acc = []; rms = []
for i in range(2000):
    y = 15*tt + rng.normal(0, 1.5, n) + flicker(n, 3.0, rng) + 2*np.cos(2*np.pi*tt + 1)
    c, *_ = np.linalg.lstsq(A, y, rcond=None); acc.append(2*c[2])
    rms.append(np.std(y - A@c))
lo, hi = q(np.array(acc))
print(f'\nC: GPS acceleration 2*c2, 2000 simulated decades: 99.9% range {lo:.3f} .. {hi:.3f} mm/yr^2; residual rms 99.9% <= {np.quantile(rms, 0.9995):.2f} mm')
