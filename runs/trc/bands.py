"""TRC's bands (R1668), from the design alone: the count of fully split primes p = +-1 (mod 7) up to X, each giving three
ideals at x, Rx, R^2 x on the torus (Galois), x even on the torus. No generator, no word of a prime. 400 whole samples
at 10^7, 200 at 10^8."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import uniformF, reduce, galois, digits, U

def split_primes(X):
    s = np.ones(X + 1, bool); s[:2] = False
    for i in range(2, int(X**0.5) + 1):
        if s[i]: s[i*i::i] = False
    p = np.nonzero(s)[0]; return p[(p % 7 == 1) | (p % 7 == 6)]
P = split_primes(10**8)
print('split primes to 10^5, 10^6, 10^7, 10^8:', [int((P <= 10**k).sum()) for k in (5, 6, 7, 8)],
      '; ideals', [3 * int((P <= 10**k).sum()) for k in (5, 6, 7, 8)])
rng = np.random.default_rng(20261217)
KS = [2, 3, 4, 5]
for X, S in ((10**7, 400), (10**8, 200)):
    n = int((P <= X).sum())
    VM, MED1, MED2, COR = [], [], [], []
    for _ in range(S):
        x = uniformF(n, rng); y = reduce(galois(x)); z = reduce(galois(y))
        pts = np.vstack([x, y, z]); w = digits(pts, 5)
        VM.append([np.var(np.bincount(w >> (2 * (5 - k)), minlength=4**k)) / (len(pts) / 4**k) for k in KS])
        u = U(pts); MED1.append(np.median(u[:, 0])); MED2.append(np.median(u[:, 1])); COR.append(np.corrcoef(u[:, 0], u[:, 1])[0, 1])
    VM = np.array(VM)
    print(f'X = {X:.0e}: Var/mean control 2.5% points, K = 16, 64, 256, 1024: ' + ', '.join(f'{v:.3f}' for v in np.quantile(VM, .025, axis=0)))
    if X == 10**8:
        for nm, a in (('median of U1', MED1), ('median of U2', MED2), ('corr(U1, U2)', COR)):
            print(f'   {nm}: 99% band {np.quantile(a, .005):.6f} to {np.quantile(a, .995):.6f}')
