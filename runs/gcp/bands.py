"""GCP's bands (R1668): from the selected stars' parallax errors and the clusters' reference parallaxes alone, no star's
parallax read. Each kept cluster gets a scale k_c even in [1.0, 1.3], a truth error delta_c ~ N(0, 0.06) in distance and
an offset o_c ~ N(0, 0.011 mas); each star a parallax ref/(1 + delta_c) + o_c + k_c sigma N(0, 1). 2,000 whole samples;
the 0.5% and 99.5% points of each judged statistic are its band."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load, binof, BINS, JUDGED, K

kept, dropped = load(sys.argv[1])
print(f'clusters kept {len(kept)}, dropped after selection {len(dropped)}')
for d in dropped: print('   dropped', *d)
ref = np.concatenate([np.full(c['n'], c['ref']) for c in kept])
sig = np.concatenate([c['sig'] for c in kept])
cid = np.concatenate([np.full(c['n'], i) for i, c in enumerate(kept)])
f = sig / ref; bn = binof(f); nc = len(kept)
print(f'members {len(ref)}; by bin: ' + ', '.join(f'[{a}, {b}) {int((bn == i).sum())}' for i, (a, b) in enumerate(BINS)))
rng = np.random.default_rng(20261217)
S1, S2, S3 = [], [], []
for _ in range(2000):
    k = rng.uniform(1.0, 1.3, nc)[cid]; dl = rng.normal(0, 0.06, nc)[cid]; o = rng.normal(0, 0.011, nc)[cid]
    p = ref / (1 + dl) + o + k * sig * rng.standard_normal(len(ref))
    hold = np.abs(p - ref) <= K * sig
    inf = p - K * sig <= 0
    S1.append([hold[bn == i].mean() for i in JUDGED]); S2.append([inf[bn == i].mean() for i in JUDGED])
    miss = (f >= 1) & ~hold
    S3.append(((p - K * sig > ref) & miss).sum() / miss.sum())
S1, S2, S3 = map(np.array, (S1, S2, S3))
q = lambda a: (np.quantile(a, .005, axis=0), np.quantile(a, .995, axis=0))
for name, a in (('G1 the read covers', S1), ('G2 the read reaches infinity', S2)):
    lo, hi = q(a)
    print(name + ': ' + '  '.join(f'[{BINS[i][0]}, {BINS[i][1]}) {l:.4f} to {h:.4f}' for i, l, h in zip(JUDGED, lo, hi)))
lo, hi = q(S3)
print(f'G3 share of the read\'s misses at f >= 1 that are too near: {lo:.4f} to {hi:.4f}')
