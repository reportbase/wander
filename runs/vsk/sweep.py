"""VSK V4-V7: v_a against eta (Fig. 2a, rho = 4; its caption prints 0.4)
and against rho (Fig. 2b, L = 20, eta = 2), both routes.
Usage: python3 sweep.py OUT.jsonl  (appends one line a run; a run already in OUT is skipped)."""
import json, sys, os
import numpy as np
from multiprocessing import Pool
import vicsek as V

ETA = [round(e, 3) for e in np.arange(0.5, 5.01, 0.25)]
FINE = [2.375, 2.625, 2.875, 3.125, 3.375]
TASKS = []
for route in ('angle', 'pair'):
    for eta in ETA:
        for seed in range(5):
            TASKS.append((route, 400, 10.0, eta, 100 + seed, 3000, 5000))
    for eta in sorted(ETA + FINE):
        for seed in range(4):
            TASKS.append((route, 4000, 31.6, eta, 200 + seed, 5000, 3000))
    for rho in (0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.75, 1, 1.5, 2, 3, 4, 6, 8, 10):
        for seed in range(3):
            TASKS.append((route, int(round(rho * 400)), 20.0, 2.0, 300 + seed, 3000, 3000))


def key(t):
    return '%s %d %g %g %d' % t[:5]


def one(t):
    o = V.run(*t)
    o['rho'] = t[1] / t[2] ** 2
    return o


if __name__ == '__main__':
    out = sys.argv[1]
    done = set()
    if os.path.exists(out):
        for line in open(out):
            o = json.loads(line)
            done.add('%s %d %g %g %d' % (o['route'], o['N'], o['L'], o['eta'], o['seed']))
    todo = [t for t in TASKS if key(t) not in done]
    todo.sort(key=lambda t: -t[1] * (t[5] + t[6]))     # largest first, so the pool ends together
    print(len(TASKS), 'runs,', len(todo), 'to do', flush=True)
    with Pool(4) as p, open(out, 'a') as f:
        for k, o in enumerate(p.imap_unordered(one, todo)):
            f.write(json.dumps(o) + '\n'); f.flush()
            if k % 20 == 0:
                print(k, o['route'], o['N'], o['eta'], round(o['va'], 4), flush=True)
