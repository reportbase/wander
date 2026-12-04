"""PEX X2: pooltool 0.6.0's han2005 on 200 seeded incoming states, in the page's units (R = 0.45, m = 1, h = 1.27 R,
e_c 0.85, f_c 0.2). Writes runs/pex/han_ref.json for runs/pex/pex.mjs han. Run with PTA's venv: python -I runs/pex/han_ref.py"""
import json, math, random, sys
import numpy as np
from pooltool.physics.resolve.ball_cushion.han_2005.model import han2005
R, m, h, e, f = 0.45, 1.0, 1.27 * 0.45, 0.85, 0.2
V0 = math.sqrt(154 * R)
rng = random.Random(20261204); out = []
for k in range(200):
    ang = rng.uniform(0, 2 * math.pi); n = np.array([math.cos(ang), math.sin(ang), 0.0])
    sp = rng.uniform(0.1, 6.0) / 0.5295 * V0          # 0.1–6 m/s in units of sqrt(g R), into this table's units
    inc = rng.uniform(-0.49, 0.49) * math.pi           # incidence over the half turn: the velocity's angle off the normal
    t = np.array([-n[1], n[0], 0.0])
    v = sp * (math.cos(inc) * n + math.sin(inc) * t)
    roll = sp / R
    w = np.array([rng.uniform(-3, 3) * roll, rng.uniform(-3, 3) * roll, rng.uniform(-3, 3) * roll])
    rvw = np.array([[0, 0, R], v, w], dtype=float)
    res = han2005(rvw.copy(), n[:2].copy(), R, m, h, e, f)
    out.append({'n': n[:2].tolist(), 'v': v.tolist(), 'w': w.tolist(), 'v2': res[1].tolist(), 'w2': res[2].tolist()})
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else 'runs/pex/han_ref.json', 'w'))
print('wrote', len(out))
