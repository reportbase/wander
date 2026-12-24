"""plans/own-k.md: two counts, worked out. Run: python3 -I runs/own-k/count.py > runs/own-k/count.txt"""
from itertools import permutations, product
from math import gcd, pi
import numpy as np
print('1. A direction held in q even places against heat, on a sheet of turning stiffness J.')
print('   Two places apart by r, cos(q theta) falls as r^(-q^2 T/(2 pi J)); the places hold while q^2 T/(4 pi J) < 2, so q < sqrt(8 pi J/T).')
for T in (.1, .2):                                                   # the exponent, summed exactly on a 1024 sheet
    N = 1024; k = 2*np.pi*np.fft.fftfreq(N); E = 4-2*np.cos(k)[:, None]-2*np.cos(k)[None]; E[0, 0] = np.inf
    g = np.fft.ifft2(T/E).real; r = np.array([8, 64]); d = g[0, 0]-g[r, 0]                      # half the mean square turn between places r apart
    print(f'   T/J = {T}: fall for q = 1, summed {(d[1]-d[0])/np.log(8):.5f}, worked out T/(2 pi J) = {T/(2*pi):.5f}')
print('   times the spread sqrt(T/J), the finest q is sqrt(8 pi) =', round((8*pi)**.5, 3), '; where the order itself goes, J/T = 2/pi, q =', round((8*pi*2/pi)**.5, 6))
print('2. Faces of a flat crystal on a square lattice, held while the row spacing squared, 1/(a^2 + b^2), is above T/C.')
for L in (2, 10, 100, 1000, 10000):
    m = int(L**.5); c = sum(1 for a in range(-m, m+1) for b in range(-m, m+1) if 0 < a*a+b*b <= L and gcd(a, b) == 1)
    print(f'   C/T = {L:6}: {c:6} faces round, {c/L:.3f} C/T (6/pi = {6/pi:.3f})')
print('3. Helium-3\'s body-centred lattice: face types by spacing, widest first, 1/d^2 in units of the cell; and heat by d^2 alone from (110) at 100 mK.')
f = {}
for h in range(1, 30):
    for i in range(h+1):
        for l in range(i+1):
            if gcd(gcd(h, i), l) == 1: s = h*h+i*i+l*l; f[h, i, l] = s if (h+i+l) % 2 == 0 else 4*s
o = sorted(f.items(), key=lambda x: x[1])
print('  ', ', '.join(f"({''.join(map(str, k))}) {v}: {200/v:.0f} mK" for k, v in o[:8]))
print('   types that would hold at 0.55 mK by d^2 alone:', sum(v <= 200/.55 for v in f.values()), '; seen, 11')
