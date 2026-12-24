"""PBC: are the law's two chances right, and do the two failures come independently? Ends 5.25 and 5.75."""
import sys, os
import numpy as np
from math import sqrt, pi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from law import set
q, s = set(5.25, 5.75); r = np.random.default_rng(3); N, M = 2_000_000, 10
print('K: too coarse, drawn and by the law; too fine, drawn and by the law; how the two go together (0 is not at all); error of a chance', f'{sqrt(.2*.8/N/M):.5f}')
for K in (5, 6):
    A = np.zeros(4)
    for _ in range(M):
        w = np.zeros(N); e = w.copy()
        for part in range(4): x, h = r.random(N), r.random(N); w += x; e += (np.floor((x-h)*K)+.5)/K+h
        c = np.floor(w*2) % 2 != np.floor(e*2) % 2; a, b = (np.floor((x-h+s*r.standard_normal(N))*K) % K for _ in 'ab'); f = a != b
        A += [c.mean()/M, f.mean()/M, (c & f).mean()/M, 0]
    pc, pf, both, _ = A; print(f'  {K}: {pc:.5f} {14/15/K:.5f}; {pf:.5f} {2*s*K/sqrt(pi):.5f}; {(both-pc*pf)/sqrt(pc*(1-pc)*pf*(1-pf)):.5f}')
