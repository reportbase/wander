# RWS: the predictions, worked from the theory alone before any stream is drawn (18 Dec 2026).
# For each stationary paint X = m*Z (Z's median 1) and each K, the cycle's pivot settles where the write's mean move is
# nothing: sum_j q_j(b) ln mid_j = 0, q_j(b) = P(e_j <= Z/b < e_{j+1}), e_j the stage's edges, mid_j each slot's middle
# (the writer's tan, used here to state the prediction; the reader builds them by roots). The gear is left out (it is
# symmetric in the two sides). At that balance point: the share of writes below the corner, F_Z(b), and the record's
# lean, log2 K - H(q(b)). Run: python3 -I runs/rws/predict.py > runs/rws/predict.txt
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq

def lognorm(s): return lambda z: norm.cdf(np.log(np.maximum(z, 1e-300)) / s) * (z > 0)
def F_exp(z): return np.where(np.isinf(z), 1.0, 1.0 - np.exp2(-np.minimum(z, 1e300)))
def F_heavy(z):
    z = np.asarray(z, float); L = lognorm(0.3)
    return 0.99 * L(z) + 0.005 * L(z / 1e4) + 0.005 * L(z * 1e4)
def F_cauchy(z): return np.where(np.isinf(z), 1.0, 2 / np.pi * np.arctan(z))
PAINTS = {'steady (lognormal 0.5)': lognorm(0.5), 'skew (exponential)': F_exp,
          'heavy (1 in 100 off by 1e4)': F_heavy, "the stage's own (Cauchy)": F_cauchy}

def shares(F, b, K):
    e = np.tan(np.arange(K + 1) * np.pi / (2 * K)); e[-1] = np.inf; e[0] = 0.0
    c = F(e * b); c[-1] = 1.0; return np.diff(c)

for K in (2, 16, 256):
    lnmid = np.log(np.tan((2 * np.arange(K) + 1) * np.pi / (4 * K)))
    print(f'K = {K}')
    for name, F in PAINTS.items():
        g = lambda lb: shares(F, np.exp(lb), K) @ lnmid
        lb = brentq(g, -6, 6, xtol=1e-12)
        q = shares(F, np.exp(lb), K); qq = q[q > 0]
        lean = np.log2(K) - (-(qq * np.log2(qq)).sum())
        print(f'  {name:30s} ln(b/m) = {lb:+.4f}   share below the corner = {F(np.array([np.exp(lb)]))[0]:.4f}   lean = {lean:.4f} bits')

# S3's band: the share of writes below the corner at K = 2 over n = 990,000 writes, were they a fair coin: 4 sd.
n = 990000
print(f'\nS3 band at K = 2: 0.5 +- {4 * 0.5 / np.sqrt(n):.4f} (4 sd of a fair coin over {n:,} writes; the loop makes the bits'
      ' anti-correlated, which narrows the spread, so the band is wide on that side)')
# S6's chance: Miller's shortfall at the run's count
for K in (16, 256): print(f'Miller at K = {K}, n = {n:,}: {(K - 1) / (2 * n * np.log(2)):.6f} bits')
