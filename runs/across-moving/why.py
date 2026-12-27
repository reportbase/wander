"""Written after check.py ran (plans/across-moving.md, results): where a wrong reading puts home, and how the acts
caught with both vantages fall across paths. Same seed and paths as check.py."""
import importlib.util, io, contextlib
import numpy as np
spec = importlib.util.spec_from_file_location('m', __file__.replace('why.py', 'check.py')); m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
t, rng = m.t, np.random.default_rng(34); t.rng = rng
def homes(rec, gs):
    h, u, K, out = t.FACE.copy(), t.ACROSS.copy(), 2, []
    for n, i in enumerate(rec): h, u, K = t.step(h, u, i, K, gs[n]); out.append(h @ t.FACE)
    return np.array(out)
rows = {k: [] for k in t.RULES}; front = {k: [] for k in t.RULES}; lean = []
for _ in range(m.PATHS):
    ps = np.array([10., .3*rng.standard_normal(), .3*rng.standard_normal()]) + np.cumsum(m.MOVE*rng.standard_normal((m.T, 3)), 0)
    r1, r2 = m.write(ps, t.V[0]), m.write(ps, t.V[1]); c1 = m.places(r1, t.V[0], [np.pi/2]*m.T); lean.append(np.mean(np.array(r2) + .5))
    for name, rule in t.RULES.items():
        gs = [rule(n) for n in range(m.T)]; c2 = m.places(r2, t.V[1], gs)
        rows[name].append(np.mean([not m.holds([c1[n], c2[n]], t.V) for n in range(m.SETTLE, m.T)]))
        front[name].append(homes(r2, gs)[-1])
print(f'the second record\'s kept places, on the mean, {np.mean(lean):+.3f} of a place to one side of home (0 if alike to either side)')
for name in t.RULES:
    r = np.array(rows[name]); f = np.array(front[name])
    print(f'{name:34s} home faces the way the vantage faces, at the last act, by cos: median {np.median(f):+.3f}, behind (under 0) on {np.mean(f < 0):.3f} of paths; '
          f'share of acts caught with both, by path: none {np.mean(r == 0):.3f}, under 0.1 {np.mean((r > 0) & (r < .1)):.3f}, 0.1 or more {np.mean(r >= .1):.3f}')
