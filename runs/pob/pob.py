"""POB run 1: two pasts at one setting, drawn and not worked out (plans/pob-plan.md; numbers first in predict.txt).
Parts even on the ring, each read laid about any home, as in runs/tek/tek.py. Run: python3 -I runs/pob/pob.py"""
from multiprocessing import Pool
import numpy as np
KW, C = 8, 40
ENDS = {(4, .001): (19, 177), (4, .002): (19, 89), (4, .003): (19, 59), (4, .004): (19, 44), (16, .002): (37, 89)}
JOBS = [(4, .002, n, 1000) for n in (25, 50, 100, 200, 400)] + [(4, s, 100, 1000) for s in (.001, .003, .004)]
JOBS += [(4, .002, 100, 100), (4, .002, 100, 10000), (4, .001, 10, 1000), (4, .004, 1000, 1000), (16, .002, 30, 1000), (16, .002, 600, 1000)]
def run(job):
    i, (m, s, n, blocks) = job; r = np.random.default_rng(700+i); lo, hi = ENDS[m, s]; K = np.repeat([lo, hi], C).astype(np.int64)
    if blocks > 1000: K = K.reshape(2, C)[:, :20].ravel()
    for _ in range(blocks):
        k = K[:, None].astype(np.float32); w = np.zeros((len(K), n), np.float32); e = w.copy()
        for part in range(m):
            x, h = r.random(w.shape, np.float32), r.random(w.shape, np.float32); w += x; e += (np.floor((x-h)*k) + .5)/k + h
        coarse = np.floor(w*KW) % KW != np.floor(e*KW) % KW
        a, b = (np.floor((x-h+s*r.standard_normal(w.shape, np.float32))*k) % k for _ in 'ab')
        K = np.maximum(2, K + (5*coarse.sum(1) > n) - (5*(a != b).sum(1) > n).astype(int))
    g = K.reshape(2, -1); return g.mean(1), g.std(1)/np.sqrt(g.shape[1])
if __name__ == '__main__':
    order = sorted(enumerate(JOBS), key=lambda j: -j[1][0]*j[1][2]*j[1][3])
    with Pool(4) as p: out = dict(zip([i for i, _ in order], p.map(run, order, 1)))
    print('parts, jitter, n, blocks: where the two pasts stand (error of the mean); what is left of the band')
    for i, (m, s, n, t) in enumerate(JOBS):
        (a, b), (ea, eb) = out[i]; lo, hi = ENDS[m, s]
        print(f'  {m:2d} {s} {n:5d} {t:6d}: {a:.1f} ({ea:.1f}), {b:.1f} ({eb:.1f})  {(b-a)/(hi-lo):.3f}')
