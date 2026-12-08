# VGT run 2: the Doppler layer where collisions are few. ESA SEOM-IAS CO 2-0 FTS spectra (Zenodo 1009122).
# Usage: python3 -I vgt2.py DATADIR [FOCAL_MM]   (FOCAL_MM 0 = no aperture self-apodization)
import sys, os, glob, math, numpy as np
from scipy.special import wofz
from scipy.optimize import least_squares
D = sys.argv[1]; F = float(sys.argv[2]) if len(sys.argv) > 2 else 418.0
k, c, amu = 1.380649e-23, 299792458.0, 1.66053907e-27; m = 27.99491 * amu
n0, B0, B2 = 4260.0627, 1.92253, 1.88753
LINES = [('R3', 'R', 3), ('R6', 'R', 6), ('R9', 'R', 9), ('P3', 'P', 3), ('P6', 'P', 6), ('P9', 'P', 9)]
def pos(b, J): return n0 + B2*(J+1)*(J+2) - B0*J*(J+1) if b == 'R' else n0 + B2*J*(J-1) - B0*J*(J+1)
def info(f):
    d = {}
    for l in open(f):
        if '=' in l: a, b = l.strip().split('=', 1); d[a] = b.split()[0]
    return d
def profile(x, G, L, beta=0.0):
    # area-normalized Rautian (beta = 0: Voigt), G = Doppler HWHM, L = Lorentz HWHM, beta = narrowing, all cm^-1
    s = math.sqrt(math.log(2)) / G
    w = wofz(s * x + 1j * s * (L + beta))
    return (s / math.sqrt(math.pi)) * np.real(w / (1 - math.sqrt(math.pi) * s * beta * w))
def ils_kernel(ilsf, mopd, nu, dd):
    a = np.loadtxt(ilsf, skiprows=2)
    x = np.linspace(0, mopd, 4001)
    M = np.interp(x, a[:, 0], a[:, 1]); P = np.interp(x, a[:, 0], a[:, 2])
    if F > 0:
        alpha = 0.5 / F; wdt = nu * alpha**2 / 2          # 1 mm aperture: half-angle 0.5/F
        M = M * np.sinc(wdt * x)                          # np.sinc(t) = sin(pi t)/(pi t)
    d = np.arange(-0.08, 0.08 + dd / 2, dd)
    K = np.trapezoid(M[None, :] * np.cos(2 * np.pi * d[:, None] * x[None, :] - P[None, :]), x, axis=1)
    return K / K.sum()
FINE = 0.0002
def model(p, kind, nuD, grid, K):
    c0, A, a0, a1, L = p[:5]
    G = p[5] if kind == 'b' else nuD
    beta = p[5] if kind == 'c' else 0.0
    T = np.exp(-A * profile(grid - c0, max(G, 1e-6), max(L, 0), max(beta, 0)))
    T = np.convolve(T, K, mode='same')
    return T
spec = sorted(glob.glob(os.path.join(D, '*_FTS_CO_*0.dat')))
print('aperture focal length assumed (mm):', F if F > 0 else 'none (no self-apodization)')
res = {}
for f in spec:
    inf = info(f.replace('.dat', '_info.dat')); P = float(inf['totalPressure']); mopd = float(inf['mopd'])
    T0 = float(inf['temperature']); dat = np.loadtxt(f, skiprows=2)
    print(f"\n== {os.path.basename(f)}  total {P:.2f} mb, CO {float(inf['partPressure']):.4f} mb, MOPD {mopd} cm, T {T0} K")
    for nm, b, J in LINES:
        nu = pos(b, J); nuD = nu * math.sqrt(2 * k * T0 * math.log(2) / (m * c * c))
        sel = np.abs(dat[:, 0] - nu) < 0.1; i0 = np.argmin(dat[sel, 1]); cen = dat[sel, 0][i0]
        Lg = 0.07 * P / 1013.25 + 1e-4
        half = 0.15 + 10 * Lg
        win = np.abs(dat[:, 0] - cen) < half; xv, yv, sv = dat[win, 0], dat[win, 1], dat[win, 2]
        K = ils_kernel(f.replace('.dat', '_ils.dat'), mopd, nu, FINE)
        grid = np.arange(xv[0] - 0.1, xv[-1] + 0.1, FINE)
        out = {}
        for kind in ['a', 'b', 'c']:
            p0 = [cen, -math.log(max(yv.min(), 1e-3) / yv.max()) / profile(0, nuD, Lg), yv.max(), 0.0, Lg]
            lo = [cen - 0.02, 0, 0, -10, 0]; hi = [cen + 0.02, np.inf, 2, 10, 1]
            if kind != 'a': p0.append(nuD if kind == 'b' else 0.001); lo.append(0); hi.append(0.1)
            def r(p):
                Tm = model(p, kind, nuD, grid, K)
                return (np.interp(xv, grid, Tm) * (p[2] + p[3] * (xv - cen)) / 1.0 - yv) / sv
            # baseline multiplies transmittance; model() returns line part only
            sol = least_squares(r, p0, bounds=(lo, hi), x_scale='jac', max_nfev=4000)
            chi = float((sol.fun**2).sum() / (len(xv) - len(p0)))
            resid = sol.fun * sv; depth = 1 - (np.interp(xv, grid, model(sol.x, kind, nuD, grid, K))).min()
            out[kind] = dict(p=sol.x, chi=chi, worst=float(np.abs(resid).max() / max(depth, 1e-9) / sol.x[2]))
        a, bb, cc = out['a'], out['b'], out['c']
        print(f"{nm} nu {nu:.3f} Dop {nuD:.5f} | (a) L {a['p'][4]:.5f} chi2 {a['chi']:.3f} worst {100*a['worst']:.2f}%"
              f" | (b) G/Dop {bb['p'][5]/nuD:.3f} L {bb['p'][4]:.5f} L/Dop {bb['p'][4]/nuD:.3f} chi2 {bb['chi']:.3f}"
              f" | (c) L {cc['p'][4]:.5f} beta {cc['p'][5]:.5f} chi2 {cc['chi']:.3f}")
        res.setdefault(nm, []).append((P, nuD, a['p'][4], bb['p'][5], bb['p'][4], cc['p'][4], cc['p'][5]))
print('\n== summary')
for nm in res:
    rows = res[nm]; air = [r for r in rows if r[0] > 10]
    Ps = np.array([r[0] for r in air]) / 1013.25
    for col, lab in [(2, '(a)'), (5, '(c)')]:
        Ls = np.array([r[col] for r in air]); sl, ic = np.polyfit(Ps, Ls, 1)
        dev = np.max(np.abs(Ls - (ic + sl * Ps)) / Ls)
        print(f"{nm} {lab} L = {ic:+.5f} + {sl:.4f} P(atm), worst {100*dev:.2f}%")
    print(f"{nm} W1 0.2 mb: G/Dop {rows[0][3]/rows[0][1]:.3f}, L/Dop {rows[0][4]/rows[0][1]:.3f}")
    print(f"{nm} W2 air G/Dop at 30,101,303,1001 mb: " + ', '.join(f"{r[3]/r[1]:.3f}" for r in air))
    print(f"{nm} W4 beta at 30,101,303,1001 mb: " + ', '.join(f"{r[6]:.5f}" for r in air))
