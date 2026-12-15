"""KMS run 1: K from a thing's own parts (plans/kms-plan.md).

Fermi GBM n0 TTE, two hourly files of 14 Aug 2019. Bins of length T inside the GTIs, starting at each interval's
start, partial last bin dropped. Each photon's face: the half of its bin it arrived in (t - start < T/2 is the first).
S = first - second; V = sum S^2 / sum n. M1 band 1 +- (4 sqrt(2/B) + 0.01). M2: Miller-Madow entropy of S | n against
H(Bin(n, 1/2)) for n-groups with >= 10,000 bins at T = 0.01, 0.1 s. M3: V > 2 at T = 300 s.
Spikes: n > mu + 5 sqrt(mu), mu the rate over the 60 s about the bin's centre times T.
Run: python3 -I runs/kms/kms.py /tmp/kms-cache
"""
import sys, os, hashlib, math
import numpy as np
from astropy.io import fits
from scipy.stats import binom

D = sys.argv[1] if len(sys.argv) > 1 else '/tmp/kms-cache'
FILES = ['glg_tte_n0_190814_01z_v00.fit.gz', 'glg_tte_n0_190814_02z_v00.fit.gz']
TS = [0.01, 0.1, 1, 10, 30, 100, 300]
CLAIM_M1 = [0.01, 0.1, 1, 10]

def band(B): return 4 * math.sqrt(2 / B) + 0.01

def hbin(n):
    k = np.arange(n + 1); p = binom.pmf(k, n, 0.5); p = p[p > 0]
    return float(-(p * np.log2(p)).sum())

def bins_of(t, gti, T):
    starts = []
    for a, b in gti:
        m = int(math.floor((b - a) / T + 1e-9))
        if m > 0: starts.append(a + T * np.arange(m))
    s0 = np.concatenate(starts)
    lo = np.searchsorted(t, s0, 'left')
    mid = np.searchsorted(t, s0 + T / 2, 'left')
    hi = np.searchsorted(t, s0 + T, 'left')
    return s0, mid - lo, hi - mid

kills = []
for f in FILES:
    path = os.path.join(D, f)
    sha = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    h = fits.open(path)
    t = np.asarray(h['EVENTS'].data['TIME'], dtype=np.float64)
    gti = [(float(a), float(b)) for a, b in h['GTI'].data]
    keep = np.zeros(len(t), bool)
    for a, b in gti: keep |= (t >= a) & (t < b)
    t = np.sort(t[keep])
    span = sum(b - a for a, b in gti)
    print(f'== {f}\n   sha256 {sha}\n   GTIs {[(round(a, 3), round(b, 3)) for a, b in gti]}')
    print(f'   photons in GTIs {len(t)}, {span:.1f} s, rate {len(t) / span:.1f} /s')
    for T in TS:
        s0, n1, n2 = bins_of(t, gti, T)
        n = n1 + n2; S = n1 - n2; B = len(n)
        V = float((S.astype(float) ** 2).sum() / n.sum())
        c = s0 + T / 2
        mu = (np.searchsorted(t, c + 30) - np.searchsorted(t, c - 30)) / 60.0 * T
        spike = n > mu + 5 * np.sqrt(mu)
        ok = ~spike
        Vns = float((S[ok].astype(float) ** 2).sum() / n[ok].sum()) if ok.any() else float('nan')
        bd = band(B); bdn = band(int(ok.sum()))
        tag = ''
        if T in CLAIM_M1:
            p = abs(V - 1) <= bd; tag = 'M1 ' + ('holds' if p else 'FAILS')
            if not p: kills.append(f'KMA {f} T={T}')
        if T == 300:
            p = V > 2; tag = 'M3 ' + ('holds' if p else 'FAILS')
            if not p: kills.append(f'KMC {f} T={T}')
        print(f'   T={T:>6}: B={B:>7} mean n={n.mean():10.2f}  V={V:.5f}  band +-{bd:.4f}  |V-1|={abs(V - 1):.5f}  {tag}')
        print(f'            spikes>5sig: {int(spike.sum())}; V without them {Vns:.5f} (band +-{bdn:.4f})')
        if T in (0.01, 0.1):
            vals, cnt = np.unique(n, return_counts=True)
            for nn, bb in zip(vals, cnt):
                if bb < 10000 or nn == 0: continue
                k = n1[n == nn]
                kc = np.bincount(k, minlength=nn + 1); p = kc[kc > 0] / bb
                Hp = float(-(p * np.log2(p)).sum()) + (len(p) - 1) / (2 * bb * math.log(2))
                Hb = hbin(int(nn)); d = Hp - Hb
                Ke, Kt = 2 ** Hp, math.sqrt(math.pi * math.e * nn / 2)
                good = abs(d) <= 0.04
                if not good: kills.append(f'KMB {f} T={T} n={nn}')
                kk = f'  K_eff {Ke:7.3f} vs sqrt(pi e n/2) {Kt:7.3f} ({(Ke / Kt - 1) * 100:+.2f}%)' if nn >= 16 else ''
                print(f'            M2 n={nn:4d} bins={bb:7d}  H^={Hp:.4f}  H(Bin)={Hb:.4f}  diff={d:+.4f} '
                      f'{"ok" if good else "FAIL"}{kk}')
print('\nKills:', kills if kills else 'none')
