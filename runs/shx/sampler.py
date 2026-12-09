"""SHX M4: draws with no pi. A point uniform in [-1,1]^2, kept if x^2 + y^2 <= 1 (a comparison of squares), its slope
|y/x|. 200 batches at each n = 10^2 .. 10^6. The median's distance from 1 against n (fitted exponent), and the spread
(interquartile range) of the batch means against n."""
import numpy as np
rng = np.random.default_rng(20261209)
B = 200
def draw(n):
    out = np.empty(0)
    while out.size < n:
        k = int((n - out.size) * 1.35) + 64
        x, y = rng.uniform(-1, 1, k), rng.uniform(-1, 1, k)
        keep = (x * x + y * y <= 1) & (x != 0)
        out = np.concatenate([out, np.abs(y[keep] / x[keep])])
    return out[:n]
ns = [10**2, 10**3, 10**4, 10**5, 10**6]
dev, spread_mean, med_sd, mean_med = [], [], [], []
print(f'{"n":>8} {"median |med-1|":>15} {"sd(med)*sqrt(n)":>16} {"IQR of means":>13} {"median of means":>16}')
for n in ns:
    meds = np.empty(B); means = np.empty(B)
    for b in range(B):
        x = draw(n); meds[b] = np.median(x); means[b] = x.mean()
    d = np.median(np.abs(meds - 1)); iqr = np.subtract(*np.percentile(means, [75, 25]))
    dev.append(d); spread_mean.append(iqr); med_sd.append(meds.std() * np.sqrt(n)); mean_med.append(np.median(means))
    print(f'{n:>8} {d:>15.3e} {med_sd[-1]:>16.4f} {iqr:>13.3f} {mean_med[-1]:>16.3f}')
k_med = np.polyfit(np.log(ns), np.log(dev), 1)[0]
k_mean = np.polyfit(np.log(ns), np.log(spread_mean), 1)[0]
print()
print(f'median: fitted exponent {k_med:.3f} (predicted -0.5 +- 0.1)')
print(f'batch means: fitted exponent of their spread {k_mean:.3f} (a mean that settled would give -0.5)')
print(f'the median spread constant sd*sqrt(n) at n = 10^6: {med_sd[-1]:.4f}; 1/(2 f(1)) = pi/2 = {np.pi/2:.4f} (a total: recorded, not a kill)')
ok_med = abs(k_med + 0.5) <= 0.1
ok_mean = k_mean > -0.1
print('M4:', 'not killed' if ok_med and ok_mean else 'KILLED')
