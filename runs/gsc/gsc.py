# GSC run 1: the sky about a star against the 2D Cauchy (plans/gsc-plan.md; predictions written before this script).
# Run from the repository: python3 -I runs/gsc/gsc.py > runs/gsc/run1.txt
import numpy as np, hashlib, os, sys

here = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(here, '..', '..', 'res', 'sky-stars.bin')
raw = open(path, 'rb').read()
print('sky-stars.bin sha256', hashlib.sha256(raw).hexdigest())
rec = np.frombuffer(raw, dtype=np.dtype([('ra', '<i4'), ('de', '<i4'), ('g', 'u1'), ('c', 'i1')]))
rec = rec[rec['g'] < 90]                                   # G < 9: the whole-sky layer (G stored x 10)
ra, de = np.radians(rec['ra'] / 1e5), np.radians(rec['de'] / 1e5)
gaia = np.stack([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)], 1)
print('stars with G < 9:', len(gaia))

def uniform(rng, m):
    z = rng.uniform(-1, 1, m); a = rng.uniform(0, 2 * np.pi, m); r = np.sqrt(1 - z * z)
    return np.stack([r * np.cos(a), r * np.sin(a), z], 1)

rng = np.random.default_rng(1)
F = uniform(rng, 4000)
turn = rng.uniform(0, 2 * np.pi, 4000)
even = uniform(np.random.default_rng(2), len(gaia))

# each focus's frame: east and north, then turned by a uniform angle about the focus
zax = np.array([0, 0, 1.0])
E = np.cross(zax, F); E /= np.linalg.norm(E, axis=1)[:, None]
N = np.cross(F, E)
c, s = np.cos(turn)[:, None], np.sin(turn)[:, None]
E, N = c * E + s * N, -s * E + c * N

# Galactic latitude of each focus (Hipparcos ICRS -> Galactic; the third row is the Galactic north pole)
AG = np.array([[-0.0548755604162154, -0.8734370902348850, -0.4838350155487132],
               [ 0.4941094278755837, -0.4448296299600112,  0.7469822444972189],
               [-0.8676661490190047, -0.1980763734312015,  0.4559837761750669]])
b = np.degrees(np.arcsin(np.clip(F @ AG[2], -1, 1)))

def read(sky, name):
    n = np.zeros(4000); q = np.zeros(4000); d = np.zeros(4000); xs = []; close = 0
    for k in range(0, 4000, 20):
        w = F[k:k + 20] @ sky.T
        x = (E[k:k + 20] @ sky.T); y = (N[k:k + 20] @ sky.T)
        ahead = w > 0
        close += int(np.sum(w > 1 - 1e-18))
        with np.errstate(divide='ignore', invalid='ignore'):
            xi, eta = x / w, y / w
        ax, ay = np.abs(xi), np.abs(eta)
        n[k:k + 20] = ahead.sum(1)
        q[k:k + 20] = (ahead & (ax < 1) & (ay < 1)).sum(1)
        d[k:k + 20] = (ahead & (ax * ax + ay * ay < 1)).sum(1)
        xs.append(ax[ahead][::50])                         # every 50th pair, for the pooled quartiles
    xs = np.concatenate(xs)
    Q, D = q / n, d / n
    qs = np.quantile(xs, [0.25, 0.5, 0.75])
    binom = np.sqrt(Q * (1 - Q) / n)
    print(f'\n== {name}: stars ahead per focus {n.mean():.1f} (min {n.min():.0f}, max {n.max():.0f}); at the focus {close}')
    print(f'pooled Q {q.sum() / n.sum():.6f}  (1/3: {100 * (q.sum() / n.sum() * 3 - 1):+.3f}%)')
    print(f'pooled D {d.sum() / n.sum():.6f}  (0.292893: {100 * (d.sum() / n.sum() / (1 - 2 ** -0.5) - 1):+.3f}%)')
    for v, t in zip(qs, [np.tan(np.pi / 8), 1.0, np.tan(3 * np.pi / 8)]):
        print(f'|xi| quantile {v:.6f} against {t:.6f} ({100 * (v / t - 1):+.3f}%)')
    print(f'pairs in the quartile sample {len(xs)}')
    print(f'per-focus sd of Q {Q.std():.6f}; mean binomial sd {binom.mean():.6f}; ratio {Q.std() / binom.mean():.3f}')
    return Q, D

Qe, De = read(even, 'the even sky (C0)')
Qg, Dg = read(gaia, 'Gaia, G < 9 (C1)')
print(f'\n== C2: sd of Q, Gaia over even sky: {Qg.std() / Qe.std():.2f}')
lo, hi = np.abs(b) < 10, np.abs(b) > 60
print(f'\n== C3, C4: foci at |b| < 10: {lo.sum()}; at |b| > 60: {hi.sum()}')
for name, X, t in [('D', Dg, 1 - 2 ** -0.5), ('Q', Qg, 1 / 3)]:
    for lab, m in [('|b| < 10', lo), ('|b| > 60', hi)]:
        mu, se = X[m].mean(), X[m].std() / np.sqrt(m.sum())
        print(f'{name} at {lab}: mean {mu:.6f}, se {se:.6f}, from {t:.6f} by {(mu - t) / se:+.1f} se')
print(f'C4: mean D at |b| < 10 over mean D at |b| > 60: {Dg[lo].mean() / Dg[hi].mean():.3f}')
# post hoc rows for the record (not predictions): mean D by |b| band
print('\nby |b| band (not predicted): band, foci, mean D, mean Q')
for a in range(0, 90, 10):
    m = (np.abs(b) >= a) & (np.abs(b) < a + 10)
    print(f'{a:2d}-{a + 10:2d}  {m.sum():4d}  {Dg[m].mean():.4f}  {Qg[m].mean():.4f}')
