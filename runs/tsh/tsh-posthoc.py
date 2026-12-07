"""TSH post hoc (after the kills; not a prediction): where the heat of the family lies against m = t2/t1."""
import numpy as np
src = open('runs/tsh/tsh.py').read()
exec(src.split('# ---- H1')[0])
for m in (0.9231, 0.8, 0.6, 0.3846, 0.1):
    lns, S = family_lns(1.0, m)
    q1, q2, q3 = np.percentile(lns, [25, 50, 75])
    h, e = np.histogram(lns, 40)
    k = np.argmax(h)
    print(f'm={m}: ln m={np.log(m):+.4f}; range {lns.min():+.4f} {lns.max():+.4f}; quartiles {q1:+.4f} {q3:+.4f}; '
          f'median {q2:+.4f}; densest of 40 bins at {(e[k] + e[k + 1]) / 2:+.3f}; share within |ln s|<0.05: '
          f'{np.mean(np.abs(lns) < 0.05):.3f}')
