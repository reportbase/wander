# KDT run 1 readings, not counted: what lies behind the three kills. Data dir argv[1].
import sys, os, numpy as np, datetime as dt
D = sys.argv[1]
# A: the zero-crossing count at Newport as a whole number
fM2 = 1.9322736/24
for st in ['8443970', '8452660']:
    v = np.array([float(l.split(',')[1]) for l in open(os.path.join(D, f'tide_{st}.csv')).read().splitlines()[1:]]); N = len(v)
    f = np.fft.rfftfreq(N, 1.0); X = np.fft.rfft(v - v.mean()); X[np.abs(f - fM2) > 0.012/24] = 0
    e = np.fft.irfft(X, N)[720:N-720]; c = np.sum(np.signbit(e[1:]) != np.signbit(e[:-1]))
    print(f'A {st}: {c} zero crossings in {len(e)/24:.0f} days = {c/(len(e)/24):.6f}/day; 2 f_M2 x days = {2*1.9322736*len(e)/24:.1f}')
# B: the two date columns
lines = open(os.path.join(D, 'cs.tab'), encoding='utf-8').read().split('*/\n', 1)[1].splitlines()
hdr = lines[0].split('\t'); i137, i134, i1, i2 = hdr.index('137Cs [Bq/kg]'), hdr.index('134Cs [Bq/kg]'), hdr.index('Date/Time'), hdr.index('Date')
t0 = dt.date(2011, 3, 11); R = []
for l in lines[1:]:
    c = l.split('\t'); a137, a134 = float(c[i137]), float(c[i134])
    d1 = dt.date.fromisoformat(c[i1][:10]); d2 = dt.date.fromisoformat(c[i2][:10]) if c[i2].strip() else None
    if a137 >= 1000 and a134 > 0: R.append(((d1 - t0).days/365.25, (d2 - t0).days/365.25 if d2 else np.nan, np.log(a134/a137), d1.year))
R = np.array(R, float); pred = -(np.log(2)/2.0652 - np.log(2)/30.08)
gap = R[:, 1] - R[:, 0]
print(f'\nB: "Date" minus "Date/Time" (years): median {np.nanmedian(gap):.3f}, range {np.nanmin(gap):.3f} .. {np.nanmax(gap):.3f}, missing {np.isnan(gap).sum()}')
for yr in sorted(set(R[:, 3].astype(int))):
    m = R[:, 3] == yr
    print(f'  {yr}: n {m.sum():3d}  median gap {np.nanmedian(gap[m]):+.3f} y   ln s - pred line at Date/Time {np.mean(R[m,2] - pred*R[m,0]):+.4f}   at Date {np.nanmean(R[m,2] - pred*R[m,1]):+.4f}')
ok = ~np.isnan(R[:, 1]); b, a = np.polyfit(R[ok, 1], R[ok, 2], 1)
print(f'  slope against "Date": {b:.5f}/yr, R0 {np.exp(a):.4f}, scatter {np.std(R[ok,2] - a - b*R[ok,1]):.4f}')
b2, a2 = np.polyfit(R[:, 0], R[:, 2], 1)
early = R[:, 3] <= 2017; b3, a3 = np.polyfit(R[early, 0], R[early, 2], 1)
print(f'  slope against "Date/Time", samples 2011-2017 only: {b3:.5f}/yr, R0 {np.exp(a3):.4f}')
