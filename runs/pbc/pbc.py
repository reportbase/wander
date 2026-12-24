"""PBC run 1: the ring's reads drawn one by one, no chance worked out (plans/pbc-plan.md). As runs/pob/pob.py: parts even
on the ring, each read laid about any home; the whole read in two slots against its lumped parts; the last part read
twice with a jitter. bands.txt is the same design drawn from law.py's chain. Run: python3 -I runs/pbc/pbc.py [bands]"""
import sys, os
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from law import CASES, NS, chain, rest, set, KS
KW, RINGS = 2, 64
T = {'one count between the ends': (600, 600, 600), 'none': (200, 200, 200), 'two': (400, 800, 1600)}
JOBS = [(c, n, t) for c in CASES for n, t in zip(NS[c], T[c])]
START = np.repeat([5, 6], RINGS//2)
def score(H):                                                        # H: blocks x rings of counts
    late = H[len(H)//2:]; out = [np.mean(late == 5), np.mean(late == 6), abs(np.mean(late[:, :RINGS//2])-np.mean(late[:, RINGS//2:]))]
    for K in (5, 6): at = H[:-1] == K; left = (at & (H[1:] != K)).sum(); out.append(at.sum()/left if left else np.inf)
    spans = []                                                       # whole stays at 5: begun and ended while watched
    for ring in H.T:
        cut = np.flatnonzero(np.diff(ring))+1; spans += [b-a for a, b in zip(cut, cut[1:]) if ring[a] == 5]
    out.append(np.std(spans)/np.mean(spans) if len(spans) > 9 else np.nan); return out
def drawn(i):
    c, n, t = JOBS[i]; q, s = set(*CASES[c]); r = np.random.default_rng(900+i); K = START.copy(); H = [K]; U = lambda: r.random((RINGS, n), np.float32)
    for _ in range(t-1):
        k = K[:, None].astype(np.float32); w = np.zeros((RINGS, n), np.float32); e = w.copy()
        for part in range(4): x, h = U(), U(); w += x; e += (np.floor((x-h)*k)+.5)/k+h
        coarse = np.floor(w*KW) % KW != np.floor(e*KW) % KW
        a, b = (np.floor((x-h+s*r.standard_normal((RINGS, n), np.float32))*k) % k for _ in 'ab')
        K = K+(coarse.sum(1) > q*n)-((a != b).sum(1) > q*n).astype(int); H.append(K)
    return score(np.array(H))
def law_only(i):
    c, n, t = JOBS[i]; C = chain(*CASES[c], n).cumsum(1); r = np.random.default_rng(50+i); A = []
    for _ in range(300):
        K = START-KS[0]; H = [K]
        for _ in range(t-1): K = (r.random(RINGS)[:, None] > C[K]).sum(1); H.append(K)
        A.append(score(np.array(H)+KS[0]))
    return np.nanpercentile(A, [.5, 50, 99.5], axis=0)
if __name__ == '__main__':
    bands = 'bands' in sys.argv; order = sorted(range(len(JOBS)), key=lambda i: -JOBS[i][1]*JOBS[i][2])
    with Pool(4) as p: out = dict(zip(order, p.map(law_only if bands else drawn, order, 1)))
    print('second half: share at 5; at 6; how far the two pasts stand apart | mean stay at 5; at 6 | whole stays at 5, spread over mean')
    for i, (c, n, t) in enumerate(JOBS):
        print(f'{c}, {n} acts, {t} blocks')
        for tag, row in zip(('  low', '  mid', '  high') if bands else ('  drawn',), out[i] if bands else [out[i]]): print(tag, ' '.join(f'{x:.3g}' for x in row))
