"""BAF: how many stays it takes to tell even ones from ones left by chance (plans/baf-plan.md). Stays without memory spread
as much as their mean; the clock's of runs/pbc/ by 0.11 to 0.61. For m stays, 200,000 sets: how often chance looks even
(spread under 0.5), and how often an even set of true spread 0.35 (gamma) looks like chance (over 0.75)."""
import numpy as np
r = np.random.default_rng(7); cv = lambda x: x.std(1, ddof=1)/x.mean(1)
print('stays: chance looks even; even looks like chance; middle spread of chance; of even')
for m in (3, 4, 5, 6, 8, 10, 15, 20, 30):
    a, b = cv(r.exponential(1, (200000, m))), cv(r.gamma(1/.35**2, 1, (200000, m)))
    print(f'{m:3d}: {(a<.5).mean():.4f} {(b>.75).mean():.4f} {np.median(a):.2f} {np.median(b):.2f}')
