"""SWN run 1's bands (R1668), computed from 2017 and 2018 only and committed with the plan, before 2019 is read.

The model: a year of solar wind is 2017 and 2018 rearranged by solar rotations. The valid hours of 2017 and 2018, in
order, are cut into consecutive blocks of 648 hours (27 days, one rotation as seen from Earth); a simulated year is 14
blocks drawn with replacement, joined, and cut to 8,760 hours. 2,000 simulated years (numpy seed 20261219). For each:
every keeper's balance A, imbalance I and ratio R (swn_common.py). A band is the least and greatest of the 2,000. Also
the values on 2017 and on 2018 themselves.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from swn_common import density, all_stats, KEEPERS

lines = []
def say(s=''): print(s, flush=True); lines.append(s)
x17, x18 = density(2017), density(2018)
say(f'SWN run 1 bands: training hours 2017 {len(x17)}, 2018 {len(x18)}; 2,000 simulated years of 14 rotations (648 h) from them')
for y, x in ((2017, x17), (2018, x18)):
    s = all_stats(x)
    say(f'{y}: ' + '; '.join(f'{k} A {s[k][0]:+.5f} I {s[k][1]:.5f} R {s[k][2]:.5f}' for k in KEEPERS))
tr = np.concatenate([x17, x18]); B = 648; nb = len(tr) // B
blocks = [tr[i * B:(i + 1) * B] for i in range(nb)]
rng = np.random.default_rng(20261219)
S = []
for i in range(2000):
    pick = rng.integers(0, nb, 14)
    S.append(all_stats(np.concatenate([blocks[j] for j in pick])[:8760]))
say(f'blocks available: {nb}')
for k in KEEPERS:
    A = np.array([s[k][0] for s in S]); I = np.array([s[k][1] for s in S]); R = np.array([s[k][2] for s in S])
    say(f'{k:>8}: A band [{A.min():+.5f}, {A.max():+.5f}] median {np.median(A):+.5f}; '
        f'I band [{I.min():.5f}, {I.max():.5f}] median {np.median(I):.5f}; R band [{R.min():.5f}, {R.max():.5f}] median {np.median(R):.5f}')
open(os.path.join(HERE, 'band1.txt'), 'w').write('\n'.join(lines) + '\n')
