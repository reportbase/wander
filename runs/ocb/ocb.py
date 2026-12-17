"""OCB run 1 (plans/ocb-plan.md): the read's interval, plx +- 1.1 sigma through the exchange, and Bailer-Jones et al.'s
[r_lo_geo, r_hi_geo], scored against each cluster's bright median, star by star in the test sets, pooled by f."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load, binof, BINS, JUDGED, K
from scipy.stats import norm
import importlib.metadata as md

BANDS = {  # from bands.txt, written before the run; bin index -> (O1 band, O2 band); [5, inf) not judged (33 stars)
    2: ((0.5741, 0.7394), (0.3279, 0.4176)),
    3: ((0.5781, 0.7467), (0.5768, 0.6575)),
    4: ((0.5670, 0.7600), (0.6730, 0.7983))}
O3BAND = (0.4493, 0.5666)

kept, dropped = load(sys.argv[1])
print(f'gaiadr3-zeropoint {md.version("gaiadr3-zeropoint")}; clusters kept {len(kept)}, dropped {len(dropped)}')
cat = lambda key: np.concatenate([c[key] for c in kept])
ref = np.concatenate([np.full(c['n'], c['ref']) for c in kept]); R = 1 / ref
cid = np.concatenate([np.full(c['n'], i) for i, c in enumerate(kept)])
p, s, lo, hi = cat('plx'), cat('sig'), cat('lo'), cat('hi')
f = s / ref; bn = binof(f)
hold = np.abs(p - ref) <= K * s
inf = p - K * s <= 0
bj = np.isfinite(lo) & np.isfinite(hi)
bjh = bj & (lo <= R) & (R <= hi)
print(f'test members {len(p)}; with a Bailer-Jones interval {int(bj.sum())}; zero point from the package for {sum(c["nzp"] for c in kept)}')

print('\n| bin f | N | read covers | reaches inf | error scale | BJ N | BJ covers | BJ misses short |')
print('| --- | --- | --- | --- | --- | --- | --- | --- |')
for i, (a, b) in enumerate(BINS):
    m = bn == i; mb = m & bj; mm = mb & ~bjh
    if not m.sum(): continue
    sc = K / norm.ppf((1 + hold[m].mean()) / 2)
    print(f'| [{a}, {b}) | {int(m.sum())} | {hold[m].mean():.2%} | {inf[m].mean():.2%} | {sc:.3f} | {int(mb.sum())} | '
          f'{bjh[mb].mean():.2%} | {((hi < R) & mm).sum() / max(mm.sum(), 1):.2%} |')

ok1 = ok2 = ok4 = True
for i in JUDGED:
    m = bn == i
    if i not in BANDS:
        print(f'bin {BINS[i]}: {int(m.sum())} stars, not judged'); continue
    c1, c2 = hold[m].mean(), inf[m].mean()
    (l1, h1), (l2, h2) = BANDS[i]
    g1 = l1 <= c1 <= h1; g2 = l2 <= c2 <= h2; ok1 &= g1; ok2 &= g2
    line = f'bin {BINS[i]}: O1 read covers {c1:.4f} (band {l1:.4f} to {h1:.4f}) {"in" if g1 else "OUT"}; ' \
           f'O2 reaches inf {c2:.4f} (band {l2:.4f} to {h2:.4f}) {"in" if g2 else "OUT"}'
    mb = m & bj; c4 = bjh[mb].mean()
    if BINS[i][0] >= 2:
        g4 = c4 < 0.533; ok4 &= g4; line += f'; O4 BJ covers {c4:.4f} (< 0.533) {"yes" if g4 else "NO"}'
    else:
        line += f'; BJ covers {c4:.4f} (reported)'
    print(line)
miss = (f >= 1) & ~hold
c3 = ((p - K * s > ref) & miss).sum() / miss.sum(); l3, h3 = O3BAND; ok3 = l3 <= c3 <= h3
print(f'O3: of {int(miss.sum())} read misses at f >= 1, too near {c3:.4f} (band {l3:.4f} to {h3:.4f}) {"in" if ok3 else "OUT"}')

print('\nper cluster: name, dist kpc, b, test members, field, read covers at f >= 0.5 (N), BJ covers at f >= 1 (N), '
      'BJ misses at f >= 1: N, share short')
ok5 = True
for i, c in enumerate(kept):
    m = cid == i; m5 = m & (f >= 0.5); m1 = m & (f >= 1) & bj; mm = m1 & ~bjh
    sh = ((hi < R) & mm).sum() / mm.sum() if mm.sum() else float('nan')
    tag = ''
    if mm.sum() >= 30:
        g5 = max(sh, 1 - sh) >= 0.8; ok5 &= g5; tag = '  O5 ' + ('yes' if g5 else 'NO')
    print(f"{c['name']:22s} {1 / c['ref']:5.2f} {c['b']:6.1f} {c['n']:6d} {c['field']:5.1f}  "
          f"{hold[m5].mean() if m5.sum() else float('nan'):.3f} ({int(m5.sum())})  "
          f"{bjh[m1].mean() if m1.sum() else float('nan'):.3f} ({int(m1.sum())})  {int(mm.sum())} {sh:.3f}{tag}")

print('\nreported: median width in ln d where finite, read against BJ, by bin')
for i, (a, b) in enumerate(BINS):
    m = (bn == i) & ~inf & bj
    if m.sum():
        wr = np.log((p[m] + K*s[m]) / (p[m] - K*s[m])); wb = np.log(hi[m] / lo[m])
        print(f'   [{a}, {b}): {int(m.sum())} finite, read {np.median(wr):.3f}, BJ {np.median(wb):.3f}')
neg = (p <= 0) & bj
if neg.sum():
    med = (lo + hi) / 2
    print(f'reported: {int((p <= 0).sum())} test members with plx <= 0; the midpoint of BJ interval for them median '
          f'{np.median(med[neg]):.2f} kpc, their clusters\' distance median {np.median(R[neg]):.2f}')
print('\n' + '  '.join(f'{k}: {"held" if v else "KILLED"}' for k, v in
      (('O1', ok1), ('O2', ok2), ('O3', ok3), ('O4', ok4), ('O5', ok5))))
