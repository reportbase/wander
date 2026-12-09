"""VSK V2 (the noise turn's law and acceptance) and V3 (one noise-free step, both routes from the same state)."""
import numpy as np
from scipy.stats import kstest
import vicsek as V

print('V2  the noise turn as a pair, read back as an angle here only')
for eta in (0.1, 1.0, 2.9, 2 * np.pi):
    rng = np.random.default_rng(7)
    b = V.bound_pair(eta)
    p, q, tried = V.turn_pairs(rng, 10 ** 6, b)
    ang = np.arctan2(q, p)
    a = eta / 2
    ks = kstest(ang, 'uniform', args=(-a, 2 * a))
    acc, pred = V.acceptance_measured(np.random.default_rng(8), 10 ** 7, b), V.acceptance(eta)
    print('  eta %.4f  KS p %.3f  max|angle|/a %.6f  acceptance %.4f (predicted %.4f, off %.2f%%)  |pair|-1 max %.1e'
          % (eta, ks.pvalue, np.abs(ang).max() / a, acc, pred, 100 * abs(acc / pred - 1),
             np.abs(np.sqrt(p * p + q * q) - 1).max()))
print('  (acceptance: the share of 10^7 points in the box kept by the same test. The first version of this script\n'
      "   divided 10^6 by every point drawn, the batches' overshoot included, and printed 0.4545 = 1/2.2 at every eta;\n"
      '   that measured the batching, not the sampler, and is kept in checks-first-run.txt)')
ps = []
for eta in (0.1, 1.0, 2.9, 2 * np.pi):
    for seed in range(20):
        p, q, _ = V.turn_pairs(np.random.default_rng(1000 + seed), 10 ** 5, V.bound_pair(eta))
        ps.append(kstest(np.arctan2(q, p), 'uniform', args=(-eta / 2, eta)).pvalue)
ps = np.array(ps)
print('  beyond V2: 80 further KS tests (4 eta x 20 seeds, 10^5 draws): %d with p < 0.05, %d with p < 0.01 (null: 4 and 0.8)'
      % ((ps < 0.05).sum(), (ps < 0.01).sum()))

print('V3  one step at eta = 0, N = 400, L = 10, same positions and headings')
rng = np.random.default_rng(11)
N, L, v = 400, 10.0, 0.03
pos = rng.uniform(0, L, (N, 2)); th = rng.uniform(-np.pi, np.pi, N)
c, s = np.cos(th), np.sin(th)
pa, tha, _, _ = V.step_angle(pos, th, L, v, 0.0, np.random.default_rng(0))
pp, cp, sp, _, _ = V.step_pair(pos, c, s, L, v, V.bound_pair(0.0), np.random.default_rng(0))
print('  heading pairs: max |diff| %.2e   positions: max |diff| %.2e'
      % (max(np.abs(cp - np.cos(tha)).max(), np.abs(sp - np.sin(tha)).max()), np.abs(pp - pa).max()))
