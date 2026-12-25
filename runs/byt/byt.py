"""BYT: does a measured stream hold a byte? (plans/byt-plan.md)

The four deepest streams of the Jena file at 10 minutes, each read as a share: pressure, potential temperature and air
density against their medians, and the potential temperature against the temperature in kelvin. For each, MBM's law
depth n_m from the stream's own first passages (about 4,000 evenly spaced starts, slot widths in half bits, the scratch
method of the plan), and NTS run 2's moved-pivot cycle, its depth averaged after the first tenth.

Usage: python3 -I runs/byt/byt.py <jena zip>
"""
import sys, io, math, zipfile, hashlib, numpy as np
raw = open(sys.argv[1], 'rb').read()
assert hashlib.sha256(raw).hexdigest() == '63d757501e92284a7de7cdbef0337f03b24e13ead7ac2b5b8c86a18d8e38ba5b'
lines = zipfile.ZipFile(io.BytesIO(raw)).read('jena_climate_2009_2016.csv').decode().splitlines()
H = [h.strip('"') for h in lines[0].split(',')][1:]
X = np.array([[float(v) for v in l.split(',')[1:]] for l in lines[1:]]); c = {h: X[:, i] for i, h in enumerate(H)}
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
Jf = lambda K: 1 - (math.sin(math.pi / (2 * K)) / (math.pi / (2 * K))) ** 2

def nm(u):  # the law's depth: where the mean time to leave a slot from its middle meets pi^2 / (8 J(2^n))
    starts = np.arange(0, u.size - 5000, max(1, u.size // 4000)); ns = np.arange(1.0, 16.01, 0.5); g = []
    for n in ns:
        w = 2.0 ** -n; out = []
        for s in starts:
            L = 64
            while True:
                hit = np.nonzero(np.abs(u[s + 1:s + 1 + L] - u[s]) > w / 2)[0]
                if hit.size: out.append(hit[0] + 1); break
                if s + 1 + L >= u.size: out.append(u.size - s); break
                L *= 4
        g.append(np.log(np.mean(out)) - np.log(np.pi ** 2 / (8 * J(2 ** n))))
        if g[-1] < 0: break
    g = np.array(g); i = len(g) - 2
    return ns[i] - g[i] * (ns[i + 1] - ns[i]) / (g[i + 1] - g[i])

def cycle(u):  # NTS run 2's moved-pivot cycle; mean depth after the first tenth
    N = u.size; burn = N // 10; n = 0; p = 0.5; d = 0.0; tot = 0
    for t in range(N):
        x = float(u[t]); n2 = 2.0 ** n
        s2 = math.floor(((x - p) % 1) * 2 * n2); hold = (s2 == 0) or (s2 == 2 * n2 - 1); jn = Jf(n2)
        if t >= burn: tot += n
        dx = (x - p + 0.5) % 1 - 0.5
        if hold:
            d += jn / (1 - jn)
            if round(d) > n: p = (p + (1 / 2 ** (n + 2) if dx >= 0 else -1 / 2 ** (n + 2))) % 1; n += 1
        else:
            d = max(d - 1, 0.0); n -= 1
    return tot / (N - burn)

share = lambda x, y: 2 / np.pi * np.arctan(x / y)
S = {'pressure / median': share(c['p (mbar)'], np.median(c['p (mbar)'])),
     'Tpot / median': share(c['Tpot (K)'], np.median(c['Tpot (K)'])),
     'air density / median': share(c['rho (g/m**3)'], np.median(c['rho (g/m**3)'])),
     'Tpot / T_K': share(c['Tpot (K)'], c['T (degC)'] + 273.15)}
R = {}
print(f"{'stream':22s} {'rms step':>9s} {'n_m':>6s} {'depth':>6s} {'less n_m':>8s}")
for k, u in S.items():
    a, b = nm(u), cycle(u); R[k] = (a, b)
    print(f"{k:22s} {np.sqrt(np.mean(np.diff(u) ** 2)):9.2e} {a:6.3f} {b:6.3f} {b - a:+8.3f}")
gap_c = R['Tpot / T_K'][1] - R['pressure / median'][1]; gap_l = R['Tpot / T_K'][0] - R['pressure / median'][0]
print(f"Tpot/T_K less pressure: cycle {gap_c:+.3f}, law {gap_l:+.3f}")
V = {'Y1': all(a - 0.5 <= b <= a + 0.25 for a, b in R.values()), 'Y2': all(b < 8 for _, b in R.values()),
     'Y3': gap_c > 0 and abs(gap_c - gap_l) <= 0.75}
print(' '.join(f"{k} {'held' if v else 'killed'}" for k, v in V.items()))
