"""TRC run 1's tallies (plans/trc-plan.md), from OUTDIR/ideals.npy written by trc.py: T1 to T6 and the cost.
Run: python3 -I runs/trc/stats.py OUTDIR"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import defaultdict
from gmpy2 import mpz
import geom, ring

BANDS = {'T5': {'median of U1': (0.499510, 0.500435), 'median of U2': (0.499565, 0.500490),
                 'corr(U1, U2)': (-0.000426, 0.000365)},
         'T6': {10**7: (0.303, 0.624, 0.831, 0.905), 10**8: (0.381, 0.663, 0.810, 0.896)}}   # bands.txt, before the run
D = np.load(os.path.join(sys.argv[1], 'ideals.npy'))
a, b, c, N, w, wm, tests, narrowed, t0, r0 = D.T
p = np.abs(N); X = int(sys.argv[2]) if len(sys.argv) > 2 else 10**8
print(f'ideals {len(D)}; to 10^5, 10^6, 10^7, 10^8: ' + ', '.join(str(int((p <= 10**k).sum())) for k in (5, 6, 7, 8)))

# T2: counts
s = np.ones(X + 1, bool); s[:2] = False
for i in range(2, int(X**0.5) + 1):
    if s[i]: s[i*i::i] = False
P = np.nonzero(s)[0]; spl = P[(P % 7 == 1) | (P % 7 == 6)]
cnt = np.bincount(p, minlength=X + 1)
bad_split = int((cnt[spl] != 3).sum()); other = int(cnt.sum() - cnt[spl].sum())
print(f'T2: split primes {len(spl)}, with a count other than 3: {bad_split}; generators for other primes: {other}')
ok2 = bad_split == 0 and other == 0

# T1: exact against the 50-digit route; float64 for all
m7 = p <= 10**7
dis = int((w[m7] != wm[m7]).sum())
print(f'T1: words against the 50-digit route to 10^7: {int(m7.sum())} compared, {dis} differ')
th = np.array([2*np.cos(2*np.pi*j/7) for j in (1, 2, 3)])
e = a[:, None] + b[:, None]*th + c[:, None]*th**2
x = np.log(np.abs(e))[:, :2] - np.log(p)[:, None] / 3
wf = geom.digits(x, 8)
print(f'   float64 route: {int((wf != w).sum())} of {len(w)} words differ')
ok1 = dis == 0

# T3: triples, in integers
byp = defaultdict(list)
for i in range(len(D)): byp[int(p[i])].append(i)
bad3 = 0
for q, ix in byp.items():
    if len(ix) != 3: continue
    G = [(mpz(int(a[i])), mpz(int(b[i])), mpz(int(c[i]))) for i in ix]
    pr = ring.mul(ring.mul(G[0], G[1]), G[2])
    if any(v % q for v in pr) or abs(ring.norm(tuple(v // q for v in pr))) != 1: bad3 += 1; continue
    for g in G:
        gg = ring.gal(g)
        if not any(all(v % q == 0 for v in ring.mul(gg, ring.adj(h))) for h in G): bad3 += 1; break
print(f'T3: triples checked {sum(len(v) == 3 for v in byp.values())}, failing {bad3}')
ok3 = bad3 == 0

# T4: largest deviation over 256 cells
dev = []
for k in (5, 6, 7, 8):
    m = p <= 10**k; h = np.bincount(w[m] >> 8, minlength=256); e0 = m.sum() / 256
    dev.append(np.abs(h / e0 - 1).max())
print('T4: largest deviation over 256 cells at 10^5..10^8: ' + ', '.join(f'{v:.4f}' for v in dev))
ok4 = all(dev[i + 1] < dev[i] for i in range(3))

# T5: U medians and correlation at 10^8
u = geom.U(x); m1, m2, co = np.median(u[:, 0]), np.median(u[:, 1]), np.corrcoef(u[:, 0], u[:, 1])[0, 1]
ok5 = True
for nm, v in (('median of U1', m1), ('median of U2', m2), ('corr(U1, U2)', co)):
    lo, hi = BANDS['T5'][nm]; g = lo <= v <= hi; ok5 &= g
    print(f'T5: {nm} {v:.6f} (band {lo:.6f} to {hi:.6f}) {"in" if g else "OUT"}')

# T6: Var/mean
ok6 = True
for X6 in (10**7, 10**8):
    m = p <= X6; n = m.sum(); vals = []
    for j, k in enumerate((2, 3, 4, 5)):
        h = np.bincount(w[m] >> (2 * (8 - k)), minlength=4**k); vm = h.var() / (n / 4**k)
        lim = BANDS['T6'][X6][j]; g = vm < lim; ok6 &= g; vals.append(f'K={4**k} {vm:.3f} (< {lim:.3f} {"yes" if g else "NO"})')
    print(f'T6 at {X6:.0e}: ' + '; '.join(vals))

# cost
print(f'cost: tests of size per digit {tests.sum() / (8 * len(D)):.3f} (largest for one ideal {tests.max()}); '
      f'tests needing the bounds on theta narrowed {narrowed.sum()} of {tests.sum()}; putting a generator in F {t0.mean():.2f} tests')
dig_hist = np.bincount(tests, minlength=1)
print('   tests for 8 digits, 5th/50th/95th percentiles', np.percentile(tests, [5, 50, 95]).tolist())
h = np.bincount(w[p <= 10**8] >> 8, minlength=256); e0 = len(w) / 256; z = (h - e0) / np.sqrt(e0)
print('reported: cells farthest from even (256): ' + ', '.join(f'{i} z {z[i]:+.2f}' for i in np.argsort(-np.abs(z))[:5]))
print('\n' + '  '.join(f'{k}: {"held" if v else "KILLED"}' for k, v in
      (('T1', ok1), ('T2', ok2), ('T3', ok3), ('T4', ok4), ('T5', ok5), ('T6', ok6))))
