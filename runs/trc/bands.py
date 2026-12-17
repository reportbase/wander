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
if __name__ == '__main__': print('split primes to 10^5, 10^6, 10^7, 10^8:', [int((P <= 10**k).sum()) for k in (5, 6, 7, 8)],
      '; ideals', [3 * int((P <= 10**k).sum()) for k in (5, 6, 7, 8)])
KS = [2, 3, 4, 5]
def one(args):
    n, seed = args
    rng = np.random.default_rng(seed)
    x = uniformF(n, rng); y = reduce(galois(x)); z = reduce(galois(y))
    pts = np.vstack([x, y, z]); w = digits(pts, 5)
    vm = [np.var(np.bincount(w >> (2 * (5 - k)), minlength=4**k)) / (len(pts) / 4**k) for k in KS]
    u = U(pts)
    return vm, np.median(u[:, 0]), np.median(u[:, 1]), np.corrcoef(u[:, 0], u[:, 1])[0, 1]
if __name__ == '__main__':
    from multiprocessing import Pool
    seeds = np.random.SeedSequence(20261217).spawn(600)
    with Pool(4) as pool:
        for (X, S), sd in zip(((10**7, 400), (10**8, 200)), (seeds[:400], seeds[400:])):
            n = int((P <= X).sum())
            res = pool.map(one, [(n, s) for s in sd])
            VM = np.array([r[0] for r in res])
            print(f'X = {X:.0e}: Var/mean control 2.5% points, K = 16, 64, 256, 1024: ' + ', '.join(f'{v:.3f}' for v in np.quantile(VM, .025, axis=0)), flush=True)
            if X == 10**8:
                for j, nm in ((1, 'median of U1'), (2, 'median of U2'), (3, 'corr(U1, U2)')):
                    a = [r[j] for r in res]
                    print(f'   {nm}: 99% band {np.quantile(a, .005):.6f} to {np.quantile(a, .995):.6f}', flush=True)
