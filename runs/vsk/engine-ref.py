"""VSK run 3, the Python side for engine-check.mjs.
  python3 engine-ref.py state OUT.json    a seeded state (N 400, L 10), and the angle route run 200 steps at eta = 0
  python3 engine-ref.py order OUT.json    v_a, steps 1000-2000, angle route, N 400, L 10, eta 2, seeds 0-7"""
import sys, json, numpy as np
from vicsek import step_angle, run
mode, out = sys.argv[1], sys.argv[2]
if mode == 'state':
    rng = np.random.default_rng(42); N, L = 400, 10.0
    pos = rng.uniform(0, L, (N, 2)); th = rng.uniform(-np.pi, np.pi, N)
    start = dict(x=pos[:, 0].tolist(), y=pos[:, 1].tolist(), c=np.cos(th).tolist(), s=np.sin(th).tolist())
    p, t = pos.copy(), th.copy()
    for _ in range(200):
        p, t, _, _ = step_angle(p, t, L, 0.03, 0.0, rng)
    p = np.mod(p, L)
    json.dump(dict(start=start, end=dict(x=p[:, 0].tolist(), y=p[:, 1].tolist(), c=np.cos(t).tolist(), s=np.sin(t).tolist())), open(out, 'w'))
else:
    r = [run('angle', 400, 10.0, 2.0, seed, 1000, 1000)['va'] for seed in range(8)]
    json.dump(dict(va=r), open(out, 'w'))
