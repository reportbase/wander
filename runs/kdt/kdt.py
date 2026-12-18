# KDT run 1: the plan's three parts on the data, exactly as written in plans/kdt-plan.md. Data dir as argv[1].
import sys, os, numpy as np, datetime as dt
D = sys.argv[1]
print('A. tides')
fM2 = 1.9322736/24; w = 2*np.pi*fM2
for st in ['8443970', '8452660']:
    rows = [l.strip().split(',') for l in open(os.path.join(D, f'tide_{st}.csv')).read().splitlines()[1:]]
    v = np.array([float(r[1]) if r[1].strip() else np.nan for r in rows]); N = len(v)
    miss = np.isnan(v).sum(); idx = np.arange(N)
    if miss: v[np.isnan(v)] = np.interp(idx[np.isnan(v)], idx[~np.isnan(v)], v[~np.isnan(v)])
    x = v - v.mean(); f = np.fft.rfftfreq(N, 1.0); band = np.abs(f - fM2) <= 0.012/24
    X = np.fft.rfft(x); X[~band] = 0
    eta = np.fft.irfft(X, N); deta = np.fft.irfft(X*2j*np.pi*f, N)
    e, d = eta[720:N-720], deta[720:N-720]; s = d/(w*e)
    qs = np.quantile(s, [0.25, 0.5, 0.75])
    u = np.sort(np.arctan(s)/np.pi + 0.5); n = len(u)
    ks = max(np.max(np.arange(1, n+1)/n - u), np.max(u - np.arange(n)/n))
    zc = np.sum(np.signbit(e[1:]) != np.signbit(e[:-1]))/(len(e)/24)
    k = np.mean((e - e.mean())**4)/np.var(e)**2 - 3
    inband = np.sum(np.abs(X)**2)/np.sum(np.abs(np.fft.rfft(x))**2)
    bands = dict(q25=(-1.0111, -0.9864), med=(-0.0076, 0.0070), q75=(0.9895, 1.0112), ks=(0, 0.0037), zc=(3.8627, 3.8660), kurt=(-1.4985, -1.2485))
    vals = dict(q25=qs[0], med=qs[1], q75=qs[2], ks=ks, zc=zc, kurt=k)
    print(f' station {st}: {N} hours, {miss} missing (interpolated), M2 band holds {inband:.3f} of the variance, M2 rms {np.std(e):.4f} m, {n} shares')
    for key, (lo, hi) in bands.items():
        print(f'   {key:5s} {vals[key]:+.4f}  band {lo:+.4f} .. {hi:+.4f}  {"in" if lo <= vals[key] <= hi else "OUT (killed)"}')

print('\nB. Cs-134 / Cs-137')
lines = open(os.path.join(D, 'cs.tab'), encoding='utf-8').read().split('*/\n', 1)[1].splitlines()
hdr = lines[0].split('\t'); i137, i134, idt = hdr.index('137Cs [Bq/kg]'), hdr.index('134Cs [Bq/kg]'), hdr.index('Date/Time')
t0 = dt.date(2011, 3, 11); recs = []
for l in lines[1:]:
    c = l.split('\t')
    try: a137, a134 = float(c[i137]), float(c[i134])
    except (ValueError, IndexError): continue
    if a137 > 0 and a134 > 0:
        recs.append(((dt.date.fromisoformat(c[idt][:10]) - t0).days/365.25, a137, a134))
R = np.array(recs); print(f' rows {len(lines)-1}, both positive {len(R)}')
slope_pred = -(np.log(2)/2.0652 - np.log(2)/30.08)
table = [(50, -0.3291, -0.2957), (100, -0.3242, -0.3019), (200, -0.3197, -0.3041), (400, -0.3181, -0.3067), (800, -0.3169, -0.3083)]
for name, sel in [('selected, Cs-137 >= 1000 Bq/kg (counted)', R[:, 1] >= 1000), ('every sample (reported, not counted)', np.ones(len(R), bool))]:
    t, a137, a134 = R[sel, 0], R[sel, 1], R[sel, 2]; y = np.log(a134/a137); n = len(t)
    b, a = np.polyfit(t, y, 1); res = y - (a + b*t)
    row = [r for r in table if r[0] <= n]
    s = a134/a137; bs, as_ = np.polyfit(t, s, 1); r = s - (as_ + bs*t); o = np.argsort(t); fth = n//5
    U = (r[o[:fth]].mean(), r[o[2*fth:3*fth]].mean(), r[o[-fth:]].mean())
    Uln = (res[o[:fth]].mean(), res[o[2*fth:3*fth]].mean(), res[o[-fth:]].mean())
    print(f' {name}: n = {n}, dates {t.min()+2011.19:.2f} .. {t.max()+2011.19:.2f}')
    print(f'   slope {b:.5f} /yr (predicted {slope_pred:.5f})' + (f', band n={row[-1][0]}: {row[-1][1]} .. {row[-1][2]} -> {"in" if row[-1][1] <= b <= row[-1][2] else "OUT (killed)"}' if row else ', n < 50: not run'))
    print(f'   R0 = {np.exp(a):.4f} (0.85 .. 1.10 -> {"in" if 0.85 <= np.exp(a) <= 1.10 else "OUT"}); scatter of ln s about the line {np.std(res):.4f}')
    print(f'   line in s: mean residual first/middle/last fifth {U[0]:+.4f} {U[1]:+.4f} {U[2]:+.4f} -> U {"present" if U[0] > 0 and U[2] > 0 and U[1] < 0 else "ABSENT"}')
    print(f'   line in ln s (reading): {Uln[0]:+.4f} {Uln[1]:+.4f} {Uln[2]:+.4f}')
    # reading: slope with the predicted slope fixed, per campaign year
    for yr in sorted(set(np.floor(t + 2011.19).astype(int))):
        m = np.floor(t + 2011.19).astype(int) == yr
        print(f'     {yr}: n {m.sum():4d}  mean ln s - predicted line {np.mean(y[m] - slope_pred*t[m]):+.4f}  (ln R0 if the slope is right)')

print('\nC. GPS')
steps = {}
for l in open(os.path.join(D, 'steps.txt')):
    p = l.split()
    if len(p) >= 3 and p[2] in ('1', '2'):
        steps.setdefault(p[0], []).append((dt.datetime.strptime(p[1], '%y%b%d').date(), p[2]))
for stn in ['ALGO', 'TIDB']:
    L = [l.split() for l in open(os.path.join(D, f'{stn}.tenv3')).read().splitlines()[1:]]
    yr = np.array([float(p[2]) for p in L]); E = np.array([float(p[7]) + float(p[8]) for p in L]); Nn = np.array([float(p[9]) + float(p[10]) for p in L])
    m = (yr >= 2015.0) & (yr < 2025.0); yr, E, Nn = yr[m], E[m]*1000, Nn[m]*1000
    st = sorted(set(d for d, k in steps.get(stn, []) if 2015 <= d.year + (d.timetuple().tm_yday - 1)/365.25 < 2025))
    eq = [d for d, k in steps.get(stn, []) if k == '2' and 2015 <= d.year < 2025]
    tt = yr - 2020.0
    cols = [np.ones_like(tt), tt, tt**2, np.cos(2*np.pi*tt), np.sin(2*np.pi*tt), np.cos(4*np.pi*tt), np.sin(4*np.pi*tt)]
    for d in st:
        dy = d.year + (d.timetuple().tm_yday - 0.5)/365.25 - 2020.0; cols.append((tt > dy).astype(float))
    A = np.column_stack(cols)
    print(f' {stn}: {len(tt)} days, equipment steps in window {[str(d) for d in st]}, earthquake steps {eq}')
    for comp, y in [('east', E), ('north', Nn)]:
        c, *_ = np.linalg.lstsq(A, y, rcond=None); acc = 2*c[2]; rms = np.std(y - A@c)
        print(f'   {comp}: velocity {c[1]:+.2f} mm/yr, acceleration {acc:+.3f} mm/yr^2 (band -0.466 .. +0.419 -> {"in" if -0.466 <= acc <= 0.419 else "OUT (killed)"}), residual rms {rms:.2f} mm (<= 3.10 -> {"in" if rms <= 3.10 else "OUT (killed)"})')
