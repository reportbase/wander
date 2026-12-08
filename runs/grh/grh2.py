# GRH run 2: remove-compute-restore. Global model (degrees 2-200) and residual terrain (RTM) removed at the surface,
# the residual carried to the flight by Poisson's integral (the 2D Cauchy at the heights' difference), both restored.
# Usage: python3 -I grh2.py DATADIR     (NGS Colorado files, the REFB coefficients, etopo.csv from ERDDAP etopo180)
import sys, os, math, numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import uniform_filter
D = sys.argv[1]
G, RHO = 6.67430e-11, 2670.0
a_e, f_e, m_e = 6378137.0, 1 / 298.257222101, 0.00344978600308
e2 = 0.00669438002290
def gamma(lat, h):
    s2 = np.sin(np.radians(lat))**2
    g0 = 978032.67715 * (1 + 0.001931851353 * s2) / np.sqrt(1 - e2 * s2)
    return g0 * (1 - 2 / a_e * (1 + f_e + m_e - 2 * f_e * s2) * h + 3 * h**2 / a_e**2)
# ---- the model, degrees 2..200, normal field removed
NMAX = 200; GM, AM = 3.986004415e14, 6378136.3
C = np.zeros((NMAX + 1, NMAX + 1)); S = np.zeros_like(C)
with open(os.path.join(D, 'Cnm_refB_v050317a_s2-2190zt_4')) as fh:
    for line in fh:
        p = line.replace('D', 'E').split(); n, m = int(p[0]), int(p[1])
        if n > NMAX: break
        C[n, m], S[n, m] = float(p[2]), float(p[3])
GMg, J2 = 3.986005e14, 0.00108263
for k in range(1, 5):
    J2n = (-1)**(k + 1) * 3 * e2**k / ((2 * k + 1) * (2 * k + 3)) * (1 - k + 5 * k * J2 / e2)
    C[2 * k, 0] -= -J2n / math.sqrt(4 * k + 1) * (GMg / GM) * (a_e / AM)**(2 * k)
C[0, 0] = 0; C[1, :] = 0; S[1, :] = 0
def model_dg(lat, lon, h):
    la, lo = np.radians(lat), np.radians(lon)
    Nn = a_e / np.sqrt(1 - e2 * np.sin(la)**2)
    X = (Nn + h) * np.cos(la) * np.cos(lo); Y = (Nn + h) * np.cos(la) * np.sin(lo); Z = (Nn * (1 - e2) + h) * np.sin(la)
    r = np.sqrt(X * X + Y * Y + Z * Z); t = Z / r; u = np.sqrt(1 - t * t); q = AM / r
    fac = (np.arange(NMAX + 1)[:, None] + 1) * q[None, :]**np.arange(NMAX + 1)[:, None]   # (n+1) q^n
    out = np.zeros_like(r); Pmm = np.ones_like(r)
    for m in range(NMAX + 1):
        if m == 1: Pmm = math.sqrt(3) * u
        elif m > 1: Pmm = Pmm * math.sqrt((2 * m + 1) / (2 * m)) * u
        Am = np.zeros_like(r); Bm = np.zeros_like(r)
        P2, P1 = None, Pmm
        for n in range(m, NMAX + 1):
            if n == m: P = Pmm
            elif n == m + 1: P = math.sqrt(2 * m + 3) * t * Pmm
            else:
                an = math.sqrt((2 * n - 1) * (2 * n + 1) / ((n - m) * (n + m)))
                bn = math.sqrt((2 * n + 1) * (n + m - 1) * (n - m - 1) / ((n - m) * (n + m) * (2 * n - 3)))
                P = an * t * P1 - bn * P2
            if n > m: P2, P1 = P1, P
            if n >= 2:
                Am += C[n, m] * fac[n] * P; Bm += S[n, m] * fac[n] * P
        out += Am * np.cos(m * lo) + Bm * np.sin(m * lo)
    return GM / r**2 * out * 1e5   # mGal
# ---- the DEM and the RTM
E = np.genfromtxt(os.path.join(D, 'etopo.csv'), delimiter=',', skip_header=2)
dla = np.unique(E[:, 0]); dlo = np.unique(E[:, 1])
H = np.full((len(dla), len(dlo)), np.nan)
H[np.searchsorted(dla, E[:, 0]), np.searchsorted(dlo, E[:, 1])] = E[:, 2]
ste = dla[1] - dla[0]
Href = uniform_filter(H, size=(61, int(round(61 / math.cos(math.radians(37.5))))), mode='nearest')
DLA, DLO = np.meshgrid(dla, dlo, indexing='ij'); DLA, DLO, Hf, Rf = DLA.ravel(), DLO.ravel(), H.ravel(), Href.ravel()
Rearth = 6371000.0
def prism(x1, x2, y1, y2, z1, z2):
    # vertical pull (downward positive) of a prism of unit G*rho, coordinates relative to the point, z up
    tot = 0
    for i, x in enumerate((x1, x2)):
        for j, y in enumerate((y1, y2)):
            for k, z in enumerate((z1, z2)):
                R = np.sqrt(x * x + y * y + z * z) + 1e-9
                zz = np.where(np.abs(z) < 1e-9, 1e-9, z)
                fv = x * np.log(y + R + 1e-9) + y * np.log(x + R + 1e-9) - zz * np.arctan(x * y / (zz * R))
                tot = tot + (-1)**(i + j + k) * fv
    return -tot
def rtm(lat, lon, zP, below_ok):
    sel = (np.abs(DLA - lat) < 1.0) & (np.abs(DLO - lon) < 1.0 / math.cos(math.radians(lat)))
    dy = (DLA[sel] - lat) * math.pi / 180 * Rearth; dx = (DLO[sel] - lon) * math.pi / 180 * Rearth * math.cos(math.radians(lat))
    r2 = dx * dx + dy * dy; keep = r2 < (math.pi / 180 * Rearth)**2
    dx, dy, r2, Ht, Hr, cl = dx[keep], dy[keep], r2[keep], Hf[sel][keep], Rf[sel][keep], DLA[sel][keep]
    wy = ste * math.pi / 180 * Rearth; wx = wy * np.cos(np.radians(cl))
    near = r2 < 5000.0**2
    g = np.zeros(len(r2))
    A = wx * wy
    far = ~near
    g[far] = A[far] * (1 / np.sqrt(r2[far] + (zP - Ht[far])**2) - 1 / np.sqrt(r2[far] + (zP - Hr[far])**2))
    lo_, hi_ = np.minimum(Ht[near], Hr[near]), np.maximum(Ht[near], Hr[near]); sg = np.sign(Ht[near] - Hr[near])
    g[near] = sg * prism(dx[near] - wx[near] / 2, dx[near] + wx[near] / 2, dy[near] - wy / 2, dy[near] + wy / 2, lo_ - zP, hi_ - zP)
    val = G * RHO * g.sum() * 1e5
    if below_ok:   # harmonic correction for a point below the reference surface
        href = Rf[sel][keep][np.argmin(r2)]
        if zP < href: val += 4 * math.pi * G * RHO * (zP - href) * 1e5
    return val
# the prism check: a 200 km square plate 100 m thick just under the point
pl = G * RHO * prism(-1e5, 1e5, -1e5, 1e5, -100.0, 0.0) * 1e5
print(f'prism check: plate 100 m gives {pl:.4f} mGal (2 pi G rho t = {2*math.pi*G*RHO*100*1e5:.4f})')
# ---- data
S_ = np.loadtxt(os.path.join(D, 'Colorado_gravity_data.dat'), usecols=(0, 1, 2, 3))
B = np.genfromtxt(os.path.join(D, 'Colorado_GPSBM_v2.2_08Feb18.txt'), delimiter=',', skip_header=1, usecols=(1, 2, 3, 4))
B = B[np.isfinite(B).all(1)]; Nb = B[:, 2] - B[:, 3]
def xy(lat, lon): return np.c_[lat, (lon % 360) * np.cos(np.radians(37.5))]
treeB = cKDTree(xy(B[:, 0], B[:, 1]))
N = Nb[treeB.query(xy(S_[:, 0], S_[:, 1]))[1]]; hs = S_[:, 2] + N
dgs = S_[:, 3] - gamma(S_[:, 0], hs)
A_ = np.genfromtxt(os.path.join(D, 'GRAVD_ms05_median_debiased_1hz.txt'), delimiter=',', skip_header=1, usecols=(1, 2, 3, 4, 5, 6))
A_[:, 3] %= 360
inside = (A_[:, 2] > 35.5) & (A_[:, 2] < 39.5) & (A_[:, 3] > 250.5) & (A_[:, 3] < 257.5)
pts = []
for ln in np.unique(A_[:, 0]):
    L = A_[(A_[:, 0] == ln) & inside]; L = L[np.argsort(L[:, 1])][::10]
    if len(L) >= 30: pts.append(L)
P_ = np.vstack(pts)
NA = Nb[treeB.query(xy(P_[:, 2], P_[:, 3]))[1]]
print(f'surface points {len(S_)}, flight points used {len(P_)} on {len(pts)} lines')
gMs = model_dg(S_[:, 0], S_[:, 1], hs); gMa = model_dg(P_[:, 2], P_[:, 3], P_[:, 4])
print(f'model (2-200) at surface: mean {gMs.mean():.2f} sd {gMs.std():.2f}; at flight: mean {gMa.mean():.2f} sd {gMa.std():.2f}')
lonW = lambda lo: np.where(lo > 180, lo - 360, lo)
gTs = np.array([rtm(la, lo, z, True) for la, lo, z in zip(S_[:, 0], lonW(S_[:, 1]), S_[:, 2])])
gTa = np.array([rtm(la, lo, z, False) for la, lo, z in zip(P_[:, 2], lonW(P_[:, 3]), P_[:, 4] - NA)])
print(f'RTM at surface: mean {gTs.mean():.2f} sd {gTs.std():.2f}; at flight: mean {gTa.mean():.2f} sd {gTa.std():.2f}')
meas = P_[:, 5] - gamma(P_[:, 2], P_[:, 4])
# ---- grid and carry, as run 1
st = 1 / 60; la0, lo0 = 35.0, 250.0; nla, nlo = 300, 480
gi = np.clip(((S_[:, 0] - la0) / st).astype(int), 0, nla - 1); gj = np.clip(((S_[:, 1] - lo0) / st).astype(int), 0, nlo - 1)
kk = gi * nlo + gj; cnt = np.bincount(kk, minlength=nla * nlo); full = cnt > 0
glat = la0 + (np.arange(nla) + 0.5) * st; glon = lo0 + (np.arange(nlo) + 0.5) * st
GLA, GLO = np.meshgrid(glat, glon, indexing='ij'); GLA, GLO = GLA.ravel(), GLO.ravel()
_, inn = cKDTree(xy(GLA[full], GLO[full])).query(xy(GLA[~full], GLO[~full]))
def grid(v):
    g = np.zeros(nla * nlo); g[full] = np.bincount(kk, v, nla * nlo)[full] / cnt[full]; g[~full] = g[full][inn]; return g
hh = grid(hs)
def carry(res, restore, label):
    val = grid(res); mean0 = val.mean(); vr = val - mean0
    R = 6371000.0; cap = 1.5; Rc = cap * math.pi / 180 * R
    rows = []
    for (ln, tm, la, lo, h, g), rs, mv in zip(P_, restore, meas):
        sel = (np.abs(GLA - la) < cap) & (np.abs(GLO - lo) < cap / math.cos(math.radians(la)))
        dy = (GLA[sel] - la) * math.pi / 180 * R; dx = (GLO[sel] - lo) * math.pi / 180 * R * math.cos(math.radians(la))
        r2 = dx * dx + dy * dy; inc = r2 < Rc**2
        r2 = r2[inc]; v = vr[sel][inc]; dz = np.maximum(h - hh[sel][inc], 100.0)
        area = (st * math.pi / 180 * R)**2 * np.cos(np.radians(GLA[sel][inc])); dzb = dz.mean()
        row = [ln, mv, v[np.argmin(r2)] + mean0 + rs]
        for sc in (1.0, 0.5, 2.0):
            z = dz * sc; w = z / (2 * math.pi * (r2 + z * z)**1.5) * area
            w *= (1 - dzb * sc / math.sqrt(Rc**2 + (dzb * sc)**2)) / w.sum(); row.append((w * v).sum() + mean0 + rs)
        sg = 0.7664 * dz / math.sqrt(2 * math.log(2)); w = np.exp(-r2 / (2 * sg * sg)) / (2 * math.pi * sg * sg) * area
        w /= w.sum(); row.append((w * v).sum() + mean0 + rs)
        rows.append(row)
    O = np.array(rows); sm = []
    for ln in np.unique(O[:, 0]):
        X = O[O[:, 0] == ln][:, 1:]
        if len(X) < 15: continue
        sm.append(np.column_stack([np.convolve(X[:, c], np.ones(15) / 15, 'valid') for c in range(X.shape[1])]))
    Y = np.vstack(sm)
    print(f'\n== stage {label}: {len(Y)} points compared; measured mean {Y[:,0].mean():.2f} sd {Y[:,0].std():.2f}')
    for c, nm in [(1, 'N0 no continuation'), (2, 'Poisson at dz'), (3, 'Poisson at 0.5 dz'), (4, 'Poisson at 2 dz'), (5, 'Gaussian, same HWHM')]:
        d = Y[:, c] - Y[:, 0]
        print(f'{nm:22s} mean diff {d.mean():+7.2f}  RMS after mean {d.std():6.2f} mGal  corr {np.corrcoef(Y[:,c],Y[:,0])[0,1]:.4f}')
carry(dgs, np.zeros(len(P_)), '0 (run 1 again, this script)')
carry(dgs - gMs, gMa, 'A (model 2-200)')
carry(dgs - gMs - gTs, gMa + gTa, 'B (model 2-200 and RTM)')
