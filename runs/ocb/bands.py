"""OCB's bands (plans/ocb-plan.md, R1668), repaired from GCP's: a scale shared by every star, k_g even in [1.0, 1.3],
and each cluster's own, k_c = k_g exp(N(0, 0.05)); each cluster's true parallax its bright median as measured, its
bright members drawn again and their median the sample's truth; each test star truth + o_c + k_c sigma N(0, 1), o_c ~
N(0, 0.011 mas); the control's share of test stars drawn as field, truth U(0, 3) + k_c sigma N(0, 1). No test star's
parallax is read. 2,000 whole samples; the 0.5% and 99.5% points are the bands."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load, binof, BINS, JUDGED, K

kept, dropped = load(sys.argv[1])
print(f'clusters kept {len(kept)}, dropped after selection {len(dropped)}')
for d in dropped: print('   dropped', *d)
for c in kept: print(f"   kept {c['name']:22s} {c['dist']:.2f} kpc  b {c['b']:6.1f}  truth {c['ref']:.4f} +- {c['terr']:.4f} mas from {c['nb']}  test {c['n']}  field {c['field']:.1f}")
nc = len(kept)
ref = np.concatenate([np.full(c['n'], c['ref']) for c in kept])
sig = np.concatenate([c['sig'] for c in kept])
cid = np.concatenate([np.full(c['n'], i) for i, c in enumerate(kept)])
f = sig / ref; bn = binof(f)
print(f'test members {len(ref)}; by bin: ' + ', '.join(f'[{a}, {b}) {int((bn == i).sum())}' for i, (a, b) in enumerate(BINS)))
judged = [i for i in JUDGED if (bn == i).sum() >= 200]
print('judged bins: ' + ', '.join(str(BINS[i]) for i in judged))
rng = np.random.default_rng(20261217)
S1, S2, S3 = [], [], []
for _ in range(2000):
    kc = rng.uniform(1.0, 1.3) * np.exp(rng.normal(0, 0.05, nc))
    tr = np.array([np.median(c['ref'] + kc[i] * c['bsig'] * rng.standard_normal(c['nb'])) for i, c in enumerate(kept)])
    o = rng.normal(0, 0.011, nc)
    true = ref.copy()
    fld = np.concatenate([rng.random(c['n']) < c['field'] / c['n'] for c in kept])
    true[fld] = ref[fld] * rng.uniform(0, 3, fld.sum())
    p = true + o[cid] + kc[cid] * sig * rng.standard_normal(len(ref))
    t = tr[cid]
    hold = np.abs(p - t) <= K * sig
    inf = p - K * sig <= 0
    S1.append([hold[bn == i].mean() for i in judged]); S2.append([inf[bn == i].mean() for i in judged])
    miss = (sig / t >= 1) & ~hold
    S3.append(((p - K * sig > t) & miss).sum() / miss.sum())
S1, S2, S3 = map(np.array, (S1, S2, S3))
q = lambda a: (np.quantile(a, .005, axis=0), np.quantile(a, .995, axis=0))
for name, a in (('O1 the read covers', S1), ('O2 the read reaches infinity', S2)):
    lo, hi = q(a)
    print(name + ': ' + '  '.join(f'[{BINS[i][0]}, {BINS[i][1]}) {l:.4f} to {h:.4f}' for i, l, h in zip(judged, lo, hi)))
lo, hi = q(S3)
print(f"O3 share of the read's misses at f >= 1 that are too near: {lo:.4f} to {hi:.4f}")
