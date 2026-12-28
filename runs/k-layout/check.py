"""Which count follows from the noise: equal-width boxes against places of equal weight (plans/k-layout.md).

Written before the run. Fermi GBM n0 TTE, the two hourly files of 14 Aug 2019 that KMS read, checked against KMS's sha256.
Bins of length T inside the GTIs as in runs/kms/kms.py. In each bin, a = photons in its first half, b in its second, and
the share q = b/(a + b), the chord's coordinate (R1618). Noise: z = (q - 1/2) 2 sqrt(n), sigma_q = SD(z) / (2 sqrt(n)) on
the mean n. The finest width the noise allows: w_half, the box width at which the share of consecutive bins falls in the
same box half the time, boxes of width w laid from home (q = 0), averaged over 16 offsets of the grid, found by bisection.
Run: python3 -I runs/k-layout/check.py <directory holding the two files>
"""
import sys, os, hashlib, math
import numpy as np
from astropy.io import fits

D = sys.argv[1]
FILES = {'glg_tte_n0_190814_01z_v00.fit.gz': '6edb016908376eddf16a0294e072913ecc1bc0fd85f90133ff0c6282ed579195',
         'glg_tte_n0_190814_02z_v00.fit.gz': 'dae40479fe96eca3d52c5a0db9cc6206a259f6502c5202859ac699cea07e83bd'}
TS = [0.01, 0.1, 1]
C = 2.079462853151208   # w_half / sigma for two independent normal draws, worked out before the run


def bins_of(t, gti, T):
    starts = []
    for a, b in gti:
        m = int(math.floor((b - a) / T + 1e-9))
        if m > 0:
            starts.append(a + T * np.arange(m))
    s0 = np.concatenate(starts)
    lo = np.searchsorted(t, s0, 'left')
    mid = np.searchsorted(t, s0 + T / 2, 'left')
    hi = np.searchsorted(t, s0 + T, 'left')
    return mid - lo, hi - mid


def agree(q, w):
    p = 0.0
    for k in range(16):
        off = w * k / 16
        box = np.floor((q - off) / w)
        p += float(np.mean(box[1:] == box[:-1]))
    return p / 16


def w_half(q, sig):
    lo, hi = 0.2 * sig, 10 * sig
    for _ in range(50):
        m = (lo + hi) / 2
        if agree(q, m) < 0.5:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


ok = True
for f, want in FILES.items():
    path = os.path.join(D, f)
    sha = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    if sha != want:
        sys.exit(f'{f}: sha256 {sha} is not the one KMS read')
    h = fits.open(path)
    t = np.asarray(h['EVENTS'].data['TIME'], dtype=np.float64)
    gti = [(float(a), float(b)) for a, b in h['GTI'].data]
    keep = np.zeros(len(t), bool)
    for a, b in gti:
        keep |= (t >= a) & (t < b)
    t = np.sort(t[keep])
    print(f'== {f}  sha256 ok')
    for T in TS:
        n1, n2 = bins_of(t, gti, T)
        n = n1 + n2
        use = n > 0
        q = n2[use] / n[use]
        nm = float(n[use].mean())
        z = (q - 0.5) * 2 * np.sqrt(n[use])
        sig = float(z.std()) / (2 * math.sqrt(nm))
        w = w_half(q, sig)
        r = w / (C * sig)
        held = abs(r - 1) < 0.05
        ok &= held
        K_weight = math.pi / (4 * w)          # equal weight: angle width 2w at the nexus, K = (pi/2)/(2w)
        N_width = 1 / (2 * w * w) + 1          # equal width in the ratio: 4w wide at the nexus, 8/(4w)^2 + 1
        print(f'   T={T:>5}: bins={int(use.sum()):>7} mean n={nm:9.2f}  SD(z)={z.std():.4f}  sigma_q={sig:.5f}'
              f'  w_half={w:.5f}  w_half/(C sigma_q)={r:.4f} {"held" if held else "FAILED"}'
              f'  w sqrt(n)={w * math.sqrt(nm):.4f}  K_weight={K_weight:9.2f}  N_width={N_width:11.1f}')
print('P1 held' if ok else 'P1 FAILED')
