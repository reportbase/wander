"""SHS N4: draws with no pi. A point uniform in [-1,1]^3, kept if inside the unit ball (a comparison of squares), z != 0,
slopes (x/z, y/z) (both hemispheres folded onto the look's by the sign of z, which leaves the slopes as they are).
200 batches at each n = 10^2 .. 10^6: the median radial slope against sqrt(3), the median of |s1| against 1, and the
spread of the batch means of the radial slope."""
import numpy as np
rng = np.random.default_rng(20261209)
B = 200
def draw(n):
    parts = []; got = 0
    while got < n:
        k = int((n - got) * 2.0) + 64
        p = rng.uniform(-1, 1, (k, 3)); keep = (np.sum(p * p, 1) <= 1) & (p[:, 2] != 0)
        p = p[keep]; parts.append(p); got += len(p)
    p = np.concatenate(parts)[:n]
    return p[:, 0] / p[:, 2], p[:, 1] / p[:, 2]
ns = [10**2, 10**3, 10**4, 10**5, 10**6]
dr, d1, sp_mean, sdr = [], [], [], []
print(f'{"n":>8} {"|med r - sqrt3|":>16} {"|med |s1| - 1|":>15} {"sd(med r) sqrt n":>17} {"IQR of means":>13} {"median of means":>16}')
for n in ns:
    mr = np.empty(B); m1 = np.empty(B); mn = np.empty(B)
    for b in range(B):
        s1, s2 = draw(n); r = np.sqrt(s1 * s1 + s2 * s2)
        mr[b] = np.median(r); m1[b] = np.median(np.abs(s1)); mn[b] = r.mean()
    dr.append(np.median(np.abs(mr - np.sqrt(3)))); d1.append(np.median(np.abs(m1 - 1)))
    sp_mean.append(np.subtract(*np.percentile(mn, [75, 25]))); sdr.append(mr.std() * np.sqrt(n))
    print(f'{n:>8} {dr[-1]:>16.3e} {d1[-1]:>15.3e} {sdr[-1]:>17.4f} {sp_mean[-1]:>13.3f} {np.median(mn):>16.3f}')
fit = lambda y: np.polyfit(np.log(ns), np.log(y), 1)[0]
kr, k1, km = fit(dr), fit(d1), fit(sp_mean)
print(f'\nmedian radial slope: exponent {kr:.3f}; median |s1|: exponent {k1:.3f} (predicted -0.5 +- 0.1)')
print(f'batch means of the radial slope: spread exponent {km:.3f} (threshold: above -0.1)')
# the median's spread constant, for the record: the radial share's density at sqrt3 is r/(1+r^2)^(3/2) = sqrt3/8
print(f'sd(median r) sqrt n at 10^6: {sdr[-1]:.4f}; 1/(2 g(sqrt3)) = 4/sqrt3 = {4/np.sqrt(3):.4f} (algebraic: no pi on the sphere)')
ok = abs(kr + 0.5) <= 0.1 and abs(k1 + 0.5) <= 0.1 and km > -0.1
print('N4:', 'not killed' if ok else 'KILLED')
