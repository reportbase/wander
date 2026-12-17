"""After XTL run 1: X2 missed 0.480. Test: the ratio with X0 held fixed (resample the tail alone), and the exact
small-sample ratio from simulated exponential tails of the same size. python -I runs/xtl/after1.py FILE"""
import sys, runpy, math
import numpy as np
sys.argv = [sys.argv[0], sys.argv[1]]
src = open('runs/xtl/xtl.py').read().split("M, Bb, rs = []")[0]
g = {}; exec(compile(src.replace('print(', 'pass; (lambda *a, **k: None)('), 'xtl', 'exec'), g)
t, Lm, lik, bit = g['t'], g['Lm'], g['lik'], g['bit']; n = len(t)
rs = []
for seed in range(10):
    rng = np.random.default_rng(seed); R = rng.integers(0, n, (1000, n))
    m = np.array([lik(t[r]) for r in R]); b = np.array([bit(t[r]) for r in R]); rs.append(m.var()/b.var())
print(f'X0 fixed, tail resampled ({n} events): ratio {np.mean(rs):.3f} +- {np.std(rs, ddof=1)/math.sqrt(10):.3f}')
rng = np.random.default_rng(99); S = rng.exponential(Lm, (20000, n))
m = S.mean(axis=1); b = np.array([bit(s) for s in S])
print(f'simulated exponential tails of {n}: ratio {m.var()/b.var():.3f} (asymptotic 0.480)')
x = g['x']; X = []
for seed in range(3):
    rng = np.random.default_rng(seed)
    for _ in range(1000):
        y = x[rng.integers(0, len(x), len(x))]; X.append(np.quantile(y, 0.8))
print(f'X0 over resamples: sd {np.std(X):.2f} g/cm2, against the likelihood sd {Lm/math.sqrt(n):.2f}')
print(f'tail: mean {t.mean():.2f}, sd {t.std():.2f} (an exponential has sd = mean), median/ln2 {np.median(t)/math.log(2):.2f}')
# the bootstrap's ratio itself varies from sample to sample: 100 simulated exponential samples of the tail's size,
# each bootstrapped 500 times
rr = []
rng = np.random.default_rng(7)
for _ in range(100):
    s = rng.exponential(Lm, n); R = rng.integers(0, n, (500, n))
    rr.append(np.array([lik(s[r]) for r in R]).var()/np.array([bit(s[r]) for r in R]).var())
rr = np.array(rr)
print(f'bootstrap ratio over 100 exponential samples of {n}: mean {rr.mean():.3f}, sd {rr.std():.3f}; share at or above 0.530: {(rr >= 0.530).mean():.2f}')
