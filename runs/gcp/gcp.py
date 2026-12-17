"""GCP run 1 (plans/gcp-plan.md): the read's interval, plx +- 1.1 sigma through the exchange, and Bailer-Jones et al.'s
[r_lo_geo, r_hi_geo], scored against Harris's distance, star by star, every kept globular cluster pooled by f."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load, binof, BINS, JUDGED, K
import importlib.metadata as md

BANDS = {  # from bands.txt, written before the run
    'G1': [(0.6202, 0.7030), (0.6280, 0.6961), (0.6374, 0.6871), (0.6395, 0.6840)],
    'G2': [(0.3460, 0.4415), (0.6059, 0.6523), (0.7338, 0.7599), (0.7877, 0.8128)],
    'G3': (0.4820, 0.5219)}

kept, dropped = load(sys.argv[1])
print(f'gaiadr3-zeropoint {md.version("gaiadr3-zeropoint")}; clusters kept {len(kept)}, dropped {len(dropped)}')
cat = lambda key: np.concatenate([c[key] for c in kept])
ref = np.concatenate([np.full(c['n'], c['ref']) for c in kept]); R = 1 / ref
cid = np.concatenate([np.full(c['n'], i) for i, c in enumerate(kept)])
p, s, lo, hi, med = cat('plx'), cat('sig'), cat('lo'), cat('hi'), cat('med')
f = s / ref; bn = binof(f)
hold = np.abs(p - ref) <= K * s
inf = p - K * s <= 0
bj = np.isfinite(lo) & np.isfinite(hi)
bjh = bj & (lo <= R) & (R <= hi)
print(f'members {len(p)}; with a Bailer-Jones interval {int(bj.sum())}; zero point from the package for {sum(c["nzp"] for c in kept)}')

pred_inf = lambda m: float(np.mean(__import__('scipy.stats', fromlist=['norm']).norm.cdf(1 - 1 / (K * f[m]))))
print('\n| bin f | N | read covers | reaches inf | BJ N | BJ covers | BJ misses short |')
print('| --- | --- | --- | --- | --- | --- | --- |')
for i, (a, b) in enumerate(BINS):
    m = bn == i; mb = m & bj; mm = mb & ~bjh
    print(f'| [{a}, {b}) | {int(m.sum())} | {hold[m].mean():.2%} | {inf[m].mean():.2%} | {int(mb.sum())} | '
          f'{bjh[mb].mean():.2%} | {((hi < R) & mm).sum() / max(mm.sum(), 1):.2%} |')

ok1 = ok2 = ok4 = True
for j, i in enumerate(JUDGED):
    m = bn == i
    if m.sum() < 200:
        print(f'bin {BINS[i]}: {int(m.sum())} stars, not judged'); continue
    c1, c2 = hold[m].mean(), inf[m].mean()
    l1, h1 = BANDS['G1'][j]; l2, h2 = BANDS['G2'][j]
    g1 = l1 <= c1 <= h1; g2 = l2 <= c2 <= h2
    ok1 &= g1; ok2 &= g2
    line = f'bin {BINS[i]}: G1 read covers {c1:.4f} (band {l1:.4f} to {h1:.4f}) {"in" if g1 else "OUT"}; ' \
           f'G2 reaches inf {c2:.4f} (band {l2:.4f} to {h2:.4f}) {"in" if g2 else "OUT"}'
    if BINS[i][0] >= 1:
        mb = m & bj; c4 = bjh[mb].mean(); g4 = c4 < 0.533; ok4 &= g4
        line += f'; G4 BJ covers {c4:.4f} (< 0.533) {"yes" if g4 else "NO"}'
    print(line)
miss = (f >= 1) & ~hold
c3 = ((p - K * s > ref) & miss).sum() / miss.sum(); l3, h3 = BANDS['G3']; ok3 = l3 <= c3 <= h3
print(f'G3: of {int(miss.sum())} read misses at f >= 1, too near {c3:.4f} (band {l3:.4f} to {h3:.4f}) {"in" if ok3 else "OUT"}')

print('\nper cluster: name, R_sun kpc, b, members, field, read covers at f >= 0.5 (N), BJ covers at f >= 1 (N), '
      'BJ misses at f >= 1: N, share short')
ok5 = True
for i, c in enumerate(kept):
    m = cid == i; m5 = m & (f >= 0.5); m1 = m & (f >= 1) & bj; mm = m1 & ~bjh
    sh = ((hi < R) & mm).sum() / mm.sum() if mm.sum() else float('nan')
    tag = ''
    if c['Rsun'] >= 6 and mm.sum() >= 30:
        g5 = sh >= 0.8; ok5 &= g5; tag = '  G5 ' + ('yes' if g5 else 'NO')
    print(f"{c['name']:10s} {c['Rsun']:5.1f} {c['b']:6.1f} {c['n']:6d} {c['field']:6.1f}  "
          f"{hold[m5].mean() if m5.sum() else float('nan'):.3f} ({int(m5.sum())})  "
          f"{bjh[m1].mean() if m1.sum() else float('nan'):.3f} ({int(m1.sum())})  {int(mm.sum())} {sh:.3f}{tag}")

print('\nreported: median width in ln d where finite, read against BJ, by bin')
for i, (a, b) in enumerate(BINS):
    m = (bn == i) & ~inf & bj
    if m.sum():
        wr = np.log((p[m] + K*s[m]) / (p[m] - K*s[m])); wb = np.log(hi[m] / lo[m])
        print(f'   [{a}, {b}): {int(m.sum())} finite, read {np.median(wr):.3f}, BJ {np.median(wb):.3f}')
neg = (p <= 0) & bj
print(f'reported: {int((p <= 0).sum())} members with plx <= 0 (no positive distance in the read); BJ medians for them '
      f'{np.median(med[neg]):.2f} kpc (16-84%: {np.quantile(med[neg], .16):.2f} to {np.quantile(med[neg], .84):.2f}), '
      f'R_sun of their clusters median {np.median(R[neg]):.2f}')
print('\n' + '  '.join(f'{k}: {"held" if v else "KILLED"}' for k, v in
      (('G1', ok1), ('G2', ok2), ('G3', ok3), ('G4', ok4), ('G5', ok5))))
