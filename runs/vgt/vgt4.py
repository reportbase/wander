# VGT run 4: run 3 with the isolation rule matched to the window and depths predicted from the list. ESA SEOM-IAS CH4 FTS spectra (Zenodo 1009122), line list (Zenodo 1009126).
# Usage: python3 -I vgt4.py SPECTRA_DIR LINELIST.hit
import sys, os, glob, math, numpy as np
from scipy.special import wofz
from scipy.optimize import least_squares
D, HIT = sys.argv[1], sys.argv[2]; F = 418.0
k, c, amu = 1.380649e-23, 299792458.0, 1.66053907e-27; m = 16.0313 * amu
def info(f):
    d = {}
    for l in open(f):
        if '=' in l: a, b = l.strip().split('=', 1); d[a] = b.split()[0]
    return d
def profile(x, G, Lw):
    s = math.sqrt(math.log(2)) / G
    return (s / math.sqrt(math.pi)) * np.real(wofz(s * x + 1j * s * Lw))
def ils_kernel(ilsf, mopd, nu, dd):
    a = np.loadtxt(ilsf, skiprows=2); x = np.linspace(0, mopd, 4001)
    M = np.interp(x, a[:, 0], a[:, 1]); P = np.interp(x, a[:, 0], a[:, 2])
    M = M * np.sinc(nu * (0.5 / F)**2 / 2 * x)
    d = np.arange(-0.08, 0.08 + dd / 2, dd)
    K = np.trapezoid(M[None, :] * np.cos(2 * np.pi * d[:, None] * x[None, :] - P[None, :]), x, axis=1)
    return K / K.sum()
FINE = 0.0002
_C = {}
def load(f):
    # a few rows carry Fortran's overflow mark (****) in a column: read them as missing and leave the row out
    if f not in _C:
        a = np.genfromtxt(f, skip_header=2, invalid_raise=False); _C.clear(); _C[f] = a[np.isfinite(a).all(axis=1)]
    return _C[f]
def fit(f, nu):
    inf = info(f.replace('.dat', '_info.dat')); T0 = float(inf['temperature']); mopd = float(inf['mopd'])
    nuD = nu * math.sqrt(2 * k * T0 * math.log(2) / (m * c * c))
    dat = load(f)
    sel = np.abs(dat[:, 0] - nu) < 0.01; cen = dat[sel, 0][np.argmin(dat[sel, 1])]
    win = np.abs(dat[:, 0] - cen) < 0.08; xv, yv, sv = dat[win, 0], dat[win, 1], dat[win, 2]
    K = ils_kernel(f.replace('.dat', '_ils.dat'), mopd, nu, FINE)
    grid = np.arange(xv[0] - 0.1, xv[-1] + 0.1, FINE)
    def mod(p):
        T = np.exp(-p[1] * profile(grid - p[0], max(p[5], 1e-6), max(p[4], 0)))
        return np.convolve(T, K, mode='same')
    def r(p): return (np.interp(xv, grid, mod(p)) * (p[2] + p[3] * (xv - cen)) - yv) / sv
    A0 = -math.log(max(yv.min(), 1e-3) / yv.max()) / profile(0, nuD, 1e-4)
    sol = least_squares(r, [cen, A0, yv.max(), 0.0, 1e-4, nuD], bounds=([cen - .005, 0, 0, -10, 0, 0], [cen + .005, np.inf, 2, 10, .05, .05]),
                        x_scale='jac', max_nfev=4000)
    chi = float((sol.fun**2).sum() / (len(xv) - 6)); tmin = float(np.exp(-sol.x[1] * profile(0, sol.x[5], sol.x[4])))
    return dict(T=T0, P=float(inf['totalPressure']), nuD=nuD, G=sol.x[5], L=sol.x[4], chi=chi, tmin=tmin, file=os.path.basename(f))

L = [(int(l[2]), float(l[3:15]), float(l[15:25]), float(l[45:55])) for l in open(HIT)]
files = {int(os.path.basename(f).split('_')[0]): f for f in glob.glob(os.path.join(D, '*_FTS_CH4_*.dat')) if not f.endswith(('_ils.dat', '_info.dat'))}
c2 = 1.4387769  # cm K
def tau(nu, S, E, i):
    inf = info(files[i].replace('.dat', '_info.dat')); T = float(inf['temperature'])
    ST = S * (296.0 / T)**1.5 * math.exp(-c2 * E / T) / math.exp(-c2 * E / 296.0) * (1 - math.exp(-c2 * nu / T)) / (1 - math.exp(-c2 * nu / 296.0))
    N = float(inf['partPressure']) * 100 / (k * T) * 1e-6 * float(inf['absPath'])   # molecules cm^-2
    gD = nu * math.sqrt(2 * k * T * math.log(2) / (m * c * c))
    return ST * N * math.sqrt(math.log(2) / math.pi) / gD
iso = []
for t in sorted([x for x in L if x[0] == 1 and 4200 <= x[1] <= 4330], key=lambda x: -x[2]):
    if any(abs(n2 - t[1]) <= 0.08 and n2 != t[1] and S2 > 0.01 * t[2] for _, n2, S2, _ in L): continue
    iso.append(t)
def pT(t, i): return math.exp(-tau(t[1], t[2], t[3], i))
A = [t for t in iso if 0.1 <= pT(t, 1) <= 0.8 and 0.1 <= pT(t, 8) <= 0.8][:8]
B = [t for t in iso if 0.1 <= pT(t, 4) <= 0.8][:8]
RUN3 = [4315.6847, 4239.2507, 4244.8188, 4216.4729, 4254.4801, 4253.5181, 4219.1577, 4272.8263]
print(f'isolated within +-0.08: {len(iso)} lines')
print('set A:', ', '.join(f'{t[1]:.4f}' for t in A), '| of run 3\'s lines:', sum(any(abs(t[1]-r) < 1e-3 for r in RUN3) for t in A))
print('set B:', ', '.join(f'{t[1]:.4f}' for t in B), '| of run 3\'s lines:', sum(any(abs(t[1]-r) < 1e-3 for r in RUN3) for t in B))
def show(o, nu, pred):
    print(f"{nu:.4f}  T {o['T']:.2f}  Dop {o['nuD']:.5f}  G/Dop {o['G']/o['nuD']:.4f}  L/Dop {o['L']/o['nuD']:.4f}  chi2 {o['chi']:.2f}  peak T {o['tmin']:.3f} (predicted {pred:.3f})")
R = {}
for i in [1, 8]:
    print(f'\n== set A, {os.path.basename(files[i])}')
    for t in A: o = fit(files[i], t[1]); R[(i, t[1])] = o; show(o, t[1], pT(t, i))
ex = math.sqrt(R[(8, A[0][1])]['T'] / R[(1, A[0][1])]['T'])
e1 = e2 = e3 = e4 = True
print('\n== set A verdicts')
for t in A:
    a, b = R[(1, t[1])], R[(8, t[1])]
    o1 = abs(a['G']/a['nuD'] - 1) <= .03 and a['L'] < .2*a['nuD']; o2 = abs(b['G']/b['nuD'] - 1) <= .03 and b['L'] < .2*b['nuD']
    rat = b['G']/a['G']; o3 = abs(rat/ex - 1) <= .02; e1 &= o1; e2 &= o2; e3 &= o3
    print(f"{t[1]:.4f}  E1 {'ok' if o1 else 'MISS'}  E2 {'ok' if o2 else 'MISS'}  E3 {rat:.4f} vs {ex:.4f} ({100*(rat/ex-1):+.2f}%) {'ok' if o3 else 'MISS'}")
print('\n== set B')
for t in B:
    use = [i for i in range(5) if 0.1 <= pT(t, i) <= 0.95]
    if len(use) < 2: print(f"{t[1]:.4f}  fewer than two files ({use}); left out of E4"); continue
    g = []
    for i in use: o = fit(files[i], t[1]); g.append(o['G']/o['nuD']); print(f'  file {i}: ', end=''); show(o, t[1], pT(t, i))
    sp = max(g) - min(g); ok = sp <= .03 and all(abs(x - 1) <= .03 for x in g); e4 &= ok
    print(f"{t[1]:.4f}  E4 files {use} G/Dop {min(g):.4f}-{max(g):.4f} spread {100*sp:.2f}% {'ok' if ok else 'MISS'}")
for n, v in [('E1', e1), ('E2', e2), ('E3', e3), ('E4', e4)]: print(n, 'not killed' if v else 'KILLED')
