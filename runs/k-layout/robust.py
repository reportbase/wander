"""Written after the run (plans/k-layout.md, Results): at each T, the noise read robustly, 1.4826 x the median absolute
deviation of z, beside SD(z), and w_half against C times each. Same files, bins and w_half as check.py.
Run: python3 -I runs/k-layout/robust.py <directory holding the two files>
"""
import sys, os, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from astropy.io import fits
D = sys.argv[1]
C = 2.079462853151208
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check.py')).read()
ns = {}
exec(src.split('ok = True')[0].replace('D = sys.argv[1]', ''), ns)
for f in ns['FILES']:
    h = fits.open(os.path.join(D, f))
    t = np.asarray(h['EVENTS'].data['TIME'], dtype=np.float64)
    gti = [(float(a), float(b)) for a, b in h['GTI'].data]
    keep = np.zeros(len(t), bool)
    for a, b in gti:
        keep |= (t >= a) & (t < b)
    t = np.sort(t[keep])
    print(f'== {f}')
    for T in ns['TS']:
        n1, n2 = ns['bins_of'](t, gti, T)
        n = n1 + n2; use = n > 0
        q = n2[use] / n[use]; nm = float(n[use].mean())
        z = (q - 0.5) * 2 * np.sqrt(n[use])
        sd = float(z.std()); mad = 1.4826 * float(np.median(np.abs(z - np.median(z))))
        sig_sd, sig_mad = sd / (2 * math.sqrt(nm)), mad / (2 * math.sqrt(nm))
        w = ns['w_half'](q, sig_sd)
        print(f'   T={T:>5}: SD(z)={sd:.4f} 1.4826 MAD(z)={mad:.4f} |z|>5: {int((np.abs(z) > 5).sum())}'
              f'  w_half/(C sigma by SD)={w / (C * sig_sd):.4f}  w_half/(C sigma by MAD)={w / (C * sig_mad):.4f}')
