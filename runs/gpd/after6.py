"""GPD run 6, worked out after the run: T1's third comparison done as intended. The run compared W7[:len(W6)] with W6,
but the ideals of norm <= 1e6 are not the first ones in the 1e7 list (it runs by a, then b), so the run's count of
13,074 compared different ideals. Here each angle word at 1e7 is matched to its own integer word at 1e6."""
import math, os
import numpy as np
CACHE = os.environ.get('GPD_CACHE', '/tmp/gpd-cache')
z = np.load(os.path.join(CACHE, 'words20.npz')); W6, W7 = z['W6'], z['W7']
XMAX = 10**7
A, B = [], []
sieve = np.ones(XMAX + 1, bool); sieve[:2] = False
for i in range(2, int(XMAX**0.5) + 1):
    if sieve[i]: sieve[i*i::i] = False
for a in range(2, math.isqrt(XMAX) + 1):
    if a*a >= XMAX: break
    bmax = min(a - 1, math.isqrt(XMAX - a*a))
    b = np.arange(1, bmax + 1, dtype=np.int64); k = sieve[a*a + b*b]
    A.append(np.full(int(k.sum()), a, np.int64)); B.append(b[k])
A = np.concatenate(A); B = np.concatenate(B); NORM = A*A + B*B
assert len(A) == len(W7)
sel = NORM <= 10**6
print(f'{int(sel.sum())} ideals to 1e6: angle 20-bit words against the integer dial\'s 20-bit words: '
      f'{int(np.count_nonzero(W7[sel] != W6))} differ')
