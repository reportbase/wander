# GRH: surface gravity carried to the GRAV-D flight height by Poisson's integral (the 2D Cauchy at scale dz).
# Usage: python3 -I grh.py DATADIR      (NGS Colorado 1 cm geoid experiment files)
import sys, os, numpy as np
from scipy.spatial import cKDTree
D = sys.argv[1]
a, f, m = 6378137.0, 1 / 298.257222101, 0.00344978600308
def gamma(lat, h):
    s2 = np.sin(np.radians(lat))**2
    g0 = 978032.67715 * (1 + 0.001931851353 * s2) / np.sqrt(1 - 0.00669438002290 * s2)
    return g0 * (1 - 2 / a * (1 + f + m - 2 * f * s2) * h + 3 * h**2 / a**2)
# surface: lat, lon(E), H, g
S = np.loadtxt(os.path.join(D, 'Colorado_gravity_data.dat'), usecols=(0, 1, 2, 3))
B = np.genfromtxt(os.path.join(D, 'Colorado_GPSBM_v2.2_08Feb18.txt'), delimiter=',', skip_header=1, usecols=(1, 2, 3, 4))
B = B[np.isfinite(B).all(1)]
Nb = B[:, 2] - B[:, 3]
def xy(lat, lon): return np.c_[lat, (lon % 360) * np.cos(np.radians(37.5))]
_, ib = cKDTree(xy(B[:, 0], B[:, 1])).query(xy(S[:, 0], S[:, 1]))
N = Nb[ib]; hs = S[:, 2] + N
dgs = S[:, 3] - gamma(S[:, 0], hs)
print(f'surface points {len(S)}, N from {len(B)} marks: N {N.min():.1f}..{N.max():.1f} m, mean {N.mean():.2f}')
print(f'surface disturbance mean {dgs.mean():.2f} mGal, sd {dgs.std():.2f}')
# 1' grid
st = 1 / 60; la0, lo0 = 35.0, 250.0; nla, nlo = 300, 480
i = np.clip(((S[:, 0] - la0) / st).astype(int), 0, nla - 1); j = np.clip(((S[:, 1] - lo0) / st).astype(int), 0, nlo - 1)
k = i * nlo + j
cnt = np.bincount(k, minlength=nla * nlo); sv = np.bincount(k, dgs, nla * nlo); sh = np.bincount(k, hs, nla * nlo)
full = cnt > 0
glat = la0 + (np.arange(nla) + 0.5) * st; glon = lo0 + (np.arange(nlo) + 0.5) * st
GLA, GLO = np.meshgrid(glat, glon, indexing='ij'); GLA, GLO = GLA.ravel(), GLO.ravel()
val = np.zeros(nla * nlo); hh = np.zeros(nla * nlo)
val[full] = sv[full] / cnt[full]; hh[full] = sh[full] / cnt[full]
_, inn = cKDTree(xy(GLA[full], GLO[full])).query(xy(GLA[~full], GLO[~full]))
val[~full] = val[full][inn]; hh[~full] = hh[full][inn]
print(f'grid cells {nla*nlo}, filled from data {full.sum()} ({100*full.mean():.1f}%)')
mean0 = val.mean(); vr = val - mean0
# airborne
A = np.genfromtxt(os.path.join(D, 'GRAVD_ms05_median_debiased_1hz.txt'), delimiter=',', skip_header=1, usecols=(1, 2, 3, 4, 5, 6))
A[:, 3] %= 360
inside = (A[:, 2] > 35.5) & (A[:, 2] < 39.5) & (A[:, 3] > 250.5) & (A[:, 3] < 257.5)
print(f'airborne points {len(A)}, inside {inside.sum()}, lines {len(np.unique(A[:,0]))}, h {A[:,4].min():.0f}..{A[:,4].max():.0f} m')
R = 6371000.0; cap = 1.5; hw = 0.7664
out = []   # per subsampled point: line, measured, N0, P, P05, P2, G
for ln in np.unique(A[:, 0]):
    L = A[(A[:, 0] == ln) & inside]
    L = L[np.argsort(L[:, 1])][::10]
    if len(L) < 30: continue
    for la, lo, h, g in L[:, 2:6]:
        sel = (np.abs(GLA - la) < cap) & (np.abs(GLO - lo) < cap / np.cos(np.radians(la)))
        dy = (GLA[sel] - la) * np.pi / 180 * R; dx = (GLO[sel] - lo) * np.pi / 180 * R * np.cos(np.radians(la))
        r2 = dx * dx + dy * dy; inc = r2 < (cap * np.pi / 180 * R)**2
        r2 = r2[inc]; v = vr[sel][inc]; dz = np.maximum(h - hh[sel][inc], 100.0)
        area = (st * np.pi / 180 * R)**2 * np.cos(np.radians(GLA[sel][inc]))
        Rc = cap * np.pi / 180 * R; dzb = dz.mean()
        row = [ln, g - gamma(la, h)]
        n0 = np.argmin(r2); row.append(v[n0] + mean0)
        for sc in (1.0, 0.5, 2.0):
            z = dz * sc; w = z / (2 * np.pi * (r2 + z * z)**1.5) * area
            w *= (1 - dzb * sc / np.sqrt(Rc**2 + (dzb * sc)**2)) / w.sum()
            row.append((w * v).sum() + mean0)
        sg = 0.7664 * dz / np.sqrt(2 * np.log(2)); w = np.exp(-r2 / (2 * sg * sg)) / (2 * np.pi * sg * sg) * area
        w /= w.sum(); row.append((w * v).sum() + mean0)
        out.append(row)
O = np.array(out)
# same running mean of 15 points along each line, to all columns
sm = []
for ln in np.unique(O[:, 0]):
    X = O[O[:, 0] == ln][:, 1:]
    if len(X) < 15: continue
    kk = np.ones(15) / 15
    sm.append(np.column_stack([np.convolve(X[:, c], kk, 'valid') for c in range(X.shape[1])]))
Y = np.vstack(sm)
print(f'points compared after smoothing: {len(Y)}; measured airborne disturbance mean {Y[:,0].mean():.2f}, sd {Y[:,0].std():.2f}')
for c, nm in [(1, 'N0 no continuation'), (2, 'Poisson at dz'), (3, 'Poisson at 0.5 dz'), (4, 'Poisson at 2 dz'), (5, 'Gaussian, same HWHM')]:
    d = Y[:, c] - Y[:, 0]
    print(f'{nm:22s} mean diff {d.mean():+7.2f}  RMS after mean {d.std():6.2f} mGal  corr {np.corrcoef(Y[:,c],Y[:,0])[0,1]:.4f}')
