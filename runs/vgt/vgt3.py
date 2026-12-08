# VGT run 3: the Doppler width goes as sqrt(T). ESA SEOM-IAS CH4 FTS spectra (Zenodo 1009122), line list (Zenodo 1009126).
# Usage: python3 -I vgt3.py SPECTRA_DIR LINELIST.hit
import sys, os, glob, math, numpy as np
from scipy.special import wofz
from scipy.optimize import least_squares
D, HIT = sys.argv[1], sys.argv[2]; F = 418.0
k, c, amu = 1.380649e-23, 299792458.0, 1.66053907e-27; m = 16.0313 * amu
# the plan's rule: 12CH4 in 4200-4330, strongest first, no line within +-0.03 with >1% of its intensity; first eight
L = [(int(l[2]), float(l[3:15]), float(l[15:25])) for l in open(HIT)]
cand = sorted([x for x in L if x[0] == 1 and 4200 <= x[1] <= 4330], key=lambda x: -x[2])
LINES = []
for _, nu, S in cand:
    if any(abs(n2 - nu) <= 0.03 and (n2, S2) != (nu, S) and S2 > 0.01 * S for _, n2, S2 in L): continue
    LINES.append(nu)
    if len(LINES) == 8: break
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
files = {int(os.path.basename(f).split('_')[0]): f for f in glob.glob(os.path.join(D, '*_FTS_CH4_*.dat')) if not f.endswith(('_ils.dat', '_info.dat'))}
print('lines by the plan\'s rule:', ', '.join(f'{n:.4f}' for n in LINES))
R = {}
for i in [0, 1, 2, 3, 4, 8]:
    print(f'\n== {os.path.basename(files[i])}')
    for nu in LINES:
        o = fit(files[i], nu); R[(i, nu)] = o
        print(f"{nu:.4f}  T {o['T']:.2f} P {o['P']:.4f} mb  Dop {o['nuD']:.5f}  G/Dop {o['G']/o['nuD']:.4f}  L/Dop {o['L']/o['nuD']:.4f}"
              f"  chi2 {o['chi']:.2f}  peak T {o['tmin']:.3f}")
print('\n== verdicts')
ex = math.sqrt(R[(8, LINES[0])]['T'] / R[(1, LINES[0])]['T'])
d1 = d2 = d3 = d4 = True
for nu in LINES:
    a, b = R[(1, nu)], R[(8, nu)]
    ok1 = abs(a['G'] / a['nuD'] - 1) <= .03 and a['L'] < .2 * a['nuD']; d1 &= ok1
    ok2 = abs(b['G'] / b['nuD'] - 1) <= .03 and b['L'] < .2 * b['nuD']; d2 &= ok2
    rat = b['G'] / a['G']; ok3 = abs(rat / ex - 1) <= .02; d3 &= ok3
    kept = [R[(i, nu)]['G'] / R[(i, nu)]['nuD'] for i in range(5) if R[(i, nu)]['tmin'] >= .05]
    sp = (max(kept) - min(kept)) if len(kept) > 1 else 0.0; ok4 = sp <= .03; d4 &= ok4
    print(f"{nu:.4f}  D1 {'ok' if ok1 else 'MISS'}  D2 {'ok' if ok2 else 'MISS'}  D3 ratio {rat:.4f} vs {ex:.4f} ({100*(rat/ex-1):+.2f}%) {'ok' if ok3 else 'MISS'}"
          f"  D4 kept {len(kept)}/5 spread {100*sp:.2f}% {'ok' if ok4 else 'MISS'}")
for n, v in [('D1', d1), ('D2', d2), ('D3', d3), ('D4', d4)]: print(n, 'not killed' if v else 'KILLED')
