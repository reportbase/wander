"""Written after the run (plans/across-pair.md, Results). Two things the plan got wrong: (1) how wide S's last places
are when it drifts, since the write follows a drift and its places stop halving; (2) one radian caught for 0.99 of
pairs, not 0.70 to 0.90, the band having been taken from across-told's second vantage, where this run reads from the
first. Same set-up as check.py; seed 36."""
import importlib.util, io, contextlib, math
import numpy as np
spec = importlib.util.spec_from_file_location('ap', __file__.replace('why.py', 'check.py'))
import sys; sys.argv = ['x', '1', '1']
ap = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(ap)
t = ap.t; rng = np.random.default_rng(36); P, T = 400, 12
starts = np.column_stack([np.full(P, 10.), .3*rng.standard_normal(P), .3*rng.standard_normal(P)])
print("1. S's place width at act 12, in thumbs at ten thumbs off, median over pairs (the plan took 0.0038 at every drift)")
for sigma in (0., 1e-4, 1e-3, 1e-2):
    w = []
    for s in starts:
        ps = s + np.cumsum(np.vstack([np.zeros(3), sigma*rng.standard_normal((T - 1, 3))]), 0)
        h, u, K = t.FACE.copy(), t.ACROSS.copy(), 2
        for p in ps:
            d = p; i = math.floor(math.atan2(d @ u, d @ h)/(math.pi/K)); h, u, K = t.step(h, u, i, K, math.pi/2)
        w.append(10*math.pi/K)
    print(f'   drift {sigma:<7g} median width {np.median(w):.4g}, smallest {min(w):.4g}')
print('\n2. One radian every act, S still, its record read from each vantage: share of things caught over 12 acts')
for k, v in enumerate(t.V):
    c = []
    for s in starts:
        h, u, K, rec = t.FACE.copy(), t.ACROSS.copy(), 2, []
        for _ in range(T):
            d = s - v; i = math.floor(math.atan2(d @ u, d @ h)/(math.pi/K)); rec.append(i); h, u, K = t.step(h, u, i, K, math.pi/2)
        cl = t.cell(rec, v, [1.0]*T); A = np.vstack([cl[0], -t.FACE[None, :]]); b = np.concatenate([cl[1], [-(v @ t.FACE + 1)]]) + 1e-9
        c.append(ap.linprog(np.zeros(3), A_ub=A, b_ub=b, bounds=[(None, None)]*3, method='highs').status != 0)
    print(f'   vantage {k + 1} at {v}: {np.mean(c):.4f}')
