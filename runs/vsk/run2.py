"""VSK run 2 (V4b): 16 new seeds a route at the two eta that parted in run 1. Output run2.jsonl, run2.txt."""
import json
import numpy as np
from multiprocessing import Pool
import vicsek as V

T = [(r, 4000, 31.6, e, 500 + s, 5000, 3000) for r in ('angle', 'pair') for e in (2.375, 3.375) for s in range(16)]
if __name__ == '__main__':
    with Pool(4) as p:
        res = p.starmap(V.run, T)
    with open('run2.jsonl', 'w') as f:
        for o in res:
            f.write(json.dumps(o) + '\n')
    out = []
    for e in (2.375, 3.375):
        a = np.array([o['va'] for o in res if o['route'] == 'angle' and o['eta'] == e])
        b = np.array([o['va'] for o in res if o['route'] == 'pair' and o['eta'] == e])
        sa, sb = a.std(ddof=1) / 4, b.std(ddof=1) / 4
        z = (a.mean() - b.mean()) / np.hypot(sa, sb)
        out.append('eta %.3f  angle %.4f (%.4f)  pair %.4f (%.4f)  z %+.2f  sd of a seed: angle %.4f, pair %.4f'
                   % (e, a.mean(), sa, b.mean(), sb, z, a.std(ddof=1), b.std(ddof=1)))
    out.append('pair trig calls in steps: %s' % sorted({tuple(sorted(o['calls'].items())) for o in res if o['route'] == 'pair'}))
    open('run2.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
