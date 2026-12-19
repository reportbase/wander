"""HND: the bands, sized from simulated whole samples before the paper's figure is opened (R1668).

    python3 runs/hnd/bands.py > runs/hnd/bands.txt

Higgins et al. (2007), Fig. 4: three series of six points, each point the Holevo standard deviation of 1,000 estimates.
Here each point is simulated as many samples of 1,000 estimates, at three settings of the contrast the paper states:
  full     1 at every number of passes (the paper's theory);
  typical  0.996 to 16 passes, 0.954 at 32 ("typically above 99.6%", "95.4%");
  lowest   0.981 to 16 passes, 0.954 at 32 ("all above 98.1%").
The record is kept as the paper's theory keeps it, at full contrast, whatever the contrast of the reads.
"""
import sys
from multiprocessing import Pool

import numpy as np

import kit

SETTINGS = {'full': lambda p: 1.0,
            'typical': lambda p: 0.954 if p == 32 else 0.996,
            'lowest': lambda p: 0.954 if p == 32 else 0.981}
SIZE = 1000


def task(a):
    series, K, setting, S, seed = a
    rng = np.random.default_rng(seed)
    v = SETTINGS[setting]
    out = []
    left = S * SIZE
    chunk = 20000 if series != 'standard' else 10000
    diffs = []
    while left > 0:
        b = min(chunk, left)
        if series == 'standard':
            diffs.append(kit.standard(b, 6 * (2 ** (K + 1) - 1), rng, v_true=v(1)))
        else:
            diffs.append(kit.estimates(b, 1 if series == 'M=1' else 6, K, rng, v_true=v))
        left -= b
    d = np.concatenate(diffs).reshape(S, SIZE)
    return series, K, setting, np.array([kit.holevo(row) for row in d])


if __name__ == '__main__':
    S_adapt, S_std = 400, 200
    tasks, seed = [], 20261219
    for series in ('M=1', 'M=6', 'standard'):
        for K in range(6):
            for setting in SETTINGS:
                seed += 1
                tasks.append((series, K, setting, S_std if series == 'standard' else S_adapt, seed))
    tasks.sort(key=lambda a: -(a[1] + (10 if a[0] == 'standard' else 0)))
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as pool:
        res = {(r[0], r[1], r[2]): r[3] for r in pool.imap_unordered(task, tasks)}
    print("HND bands: the Holevo standard deviation of 1,000 estimates, simulated; %d samples a point for the adaptive "
          "series, %d for the standard one" % (S_adapt, S_std))
    print("the 1%, 50% and 99% points of the samples at each setting of the contrast; the band used is from the 1% "
          "point at full contrast to the 99% point at the lowest stated")
    for series in ('M=1', 'M=6', 'standard'):
        print("\n%s" % series)
        print("  N      full: 1%      50%      99%   typical: 1%      50%      99%    lowest: 1%      50%      99%"
              "      band")
        for K in range(6):
            N = (1 if series == 'M=1' else 6) * (2 ** (K + 1) - 1)
            row = "  %-4d" % N
            for setting in SETTINGS:
                q = np.quantile(np.sqrt(res[(series, K, setting)]), [0.01, 0.5, 0.99])
                row += "   %.5f  %.5f  %.5f  " % tuple(q)
            lo = np.quantile(np.sqrt(res[(series, K, 'full')]), 0.01)
            hi = np.quantile(np.sqrt(res[(series, K, 'lowest')]), 0.99)
            print(row + "  %.5f to %.5f" % (lo, hi))
        # the slope of ln(standard deviation) on ln N across the six points, sample by sample
        row = "  slope on logs over the six points:"
        ends = []
        for setting in SETTINGS:
            S = len(res[(series, 0, setting)])
            x = np.log([(1 if series == 'M=1' else 6) * (2 ** (K + 1) - 1) for K in range(6)])
            y = np.array([0.5 * np.log(res[(series, K, setting)]) for K in range(6)])
            sl = np.array([np.polyfit(x, y[:, i], 1)[0] for i in range(S)])
            q = np.quantile(sl, [0.01, 0.5, 0.99])
            ends.append(q)
            row += "  %s %.4f, %.4f, %.4f;" % (setting, q[0], q[1], q[2])
        print(row + "  band %.4f to %.4f" % (min(e[0] for e in ends), max(e[2] for e in ends)))
        row = "  slope on logs over the last four points:"
        ends = []
        for setting in SETTINGS:
            S = len(res[(series, 0, setting)])
            x = np.log([(1 if series == 'M=1' else 6) * (2 ** (K + 1) - 1) for K in range(2, 6)])
            y = np.array([0.5 * np.log(res[(series, K, setting)]) for K in range(2, 6)])
            sl = np.array([np.polyfit(x, y[:, i], 1)[0] for i in range(S)])
            q = np.quantile(sl, [0.01, 0.5, 0.99])
            ends.append(q)
            row += "  %s %.4f, %.4f, %.4f;" % (setting, q[0], q[1], q[2])
        print(row + "  band %.4f to %.4f" % (min(e[0] for e in ends), max(e[2] for e in ends)))
