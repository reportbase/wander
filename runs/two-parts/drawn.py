"""The body of check.py, following a sheet that moves by chance: each move made in one jump between two reads, as there,
or drawn out evenly over the time from read to read. The sheet stands in the same places at the reads either way. Streams
made for it, no evidence about the world."""
import sys
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, 'runs/two-parts')
from check import fall
def off(a):
    keep, sig, out = a; P, T = 1500, 1200; r = np.random.default_rng(5); d = np.zeros(P); v = np.zeros(P); u = np.zeros(P); s = 0.
    for i in range(T):
        m = sig*r.normal(size=P)
        if out: v = v + u - m; u = m; d, v = fall(d, v, keep, 1)       # the pull and the loss are against the sheet
        else: d, v = fall(d, v, keep, 1); d = d - m
        if i >= T//2: s += np.mean(d*d)
    return np.sqrt(s/(T - T//2))/sig
if __name__ == '__main__':
    S = (1, 4, 16, 64); jobs = [(k, s, o) for o in (0, 1) for k in (.9, .75, .5, .25, 0.) for s in S]
    with Pool(4) as p: got = p.map(off, jobs, chunksize=1)
    print("off before a read, in spreads of the move, the spread being 1, 4, 16, 64 times the way gone in one read from rest")
    for j in range(0, len(jobs), 4): print(f"   {'drawn out over the read' if jobs[j][2] else 'made in one jump'}, {jobs[j][0]:g} of the speed left at a passage:", ', '.join(f'{x:.2f}' for x in got[j:j + 4]))
