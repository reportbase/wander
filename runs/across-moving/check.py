"""Is the rule for the place across told for a thing that moves? (plans/across-moving.md). The set-up of
runs/across-told/check.py, its two vantages, its write and its five rules, with the thing moving by a bell between acts
and no most it can move put in. Caught: by one record, where an act's kept place, read with a rule, holds no point a
thumb in front; by two, where the two vantages' places at the same act share none. Seed 34; made-up places and moves,
never evidence about the world."""
import importlib.util, io, contextlib, sys
import numpy as np
spec = importlib.util.spec_from_file_location('t', __file__.replace('across-moving', 'across-told'))
t = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(t)
from scipy.optimize import linprog
rng = np.random.default_rng(34); t.rng = rng
PATHS, SETTLE, KEPT, MOVE = int(sys.argv[1]) if len(sys.argv) > 1 else 40, 50, 100, .02
T = SETTLE + KEPT

def write(ps, v):
    h, u, K, rec = t.FACE.copy(), t.ACROSS.copy(), 2, []
    for p in ps:
        d = p - v; i = int(np.floor(np.arctan2(d @ u, d @ h)/(np.pi/K))); rec.append(i); h, u, K = t.step(h, u, i, K, np.pi/2)
    return rec
def places(rec, v, gs):
    h, u, K, out = t.FACE.copy(), t.ACROSS.copy(), 2, []
    for n, i in enumerate(rec):
        lo, hi = i*np.pi/K, (i + 1)*np.pi/K; A = np.array([np.sin(lo)*h - np.cos(lo)*u, -np.sin(hi)*h + np.cos(hi)*u])
        out.append((A, A @ v)); h, u, K = t.step(h, u, i, K, gs[n])
    return out
def holds(cs, vs):
    A = np.vstack([c[0] for c in cs] + [-t.FACE[None, :] for _ in vs])
    b = np.concatenate([c[1] for c in cs] + [[-(v @ t.FACE + 1)] for v in vs]) + 1e-9
    return linprog(np.zeros(3), A_ub=A, b_ub=b, bounds=[(None, None)]*3, method='highs').status == 0

print(f'{PATHS} paths, each thing about ten thumbs off moving by a bell of {MOVE} thumbs each way an act; {SETTLE} acts to settle and {KEPT} kept')
print('Both records written with a quarter roll every act; the second read under each rule')
res = {k: [[], [], []] for k in t.RULES}
for _ in range(PATHS):
    ps = np.array([10., .3*rng.standard_normal(), .3*rng.standard_normal()]) + np.cumsum(MOVE*rng.standard_normal((T, 3)), 0)
    r1, r2 = write(ps, t.V[0]), write(ps, t.V[1]); c1 = places(r1, t.V[0], [np.pi/2]*T)
    for name, rule in t.RULES.items():
        c2 = places(r2, t.V[1], [rule(n) for n in range(T)])
        alone = [not holds([c2[n]], [t.V[1]]) for n in range(SETTLE, T)]
        both = [not holds([c1[n], c2[n]], t.V) for n in range(SETTLE, T)]
        res[name][0].append(np.mean(alone)); res[name][1].append(np.mean(both)); res[name][2].append(any(both))
for name, (a, b, c) in res.items():
    right = name == 'a quarter roll every act'
    print(f'   {name:34s} acts caught by the record alone {np.mean(a):.4f} (foretold never); with both {np.mean(b):.4f} '
          f'(foretold {"never" if right else "0.02 to 0.6"}); paths with an act caught {np.mean(c):.4f} (foretold {"0" if right else "at least 0.95"})')
