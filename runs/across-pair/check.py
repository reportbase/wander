"""Does a still second thing tell a moving thing's rule for the place across? (plans/across-pair.md). One vantage, at
the origin facing along the first axis, reads two things by the first page's write in space, as runs/across-told/check.py
writes a record: S, about ten thumbs off, which holds still or drifts by a bell of SIGMA thumbs each way an act, and M,
which moves as in runs/across-moving/check.py. Each keeps its own record, home and K; one rule rolls the place across
for both at every act (put in). A rule is caught for the pair where S's record, read with it over its first 12 acts,
leaves no point a thumb in front; M's own record, read act by act, is the control. Seed 35; made-up places and
moves, never evidence about the world."""
import importlib.util, io, contextlib, math, sys
import numpy as np
here = __file__
def load(name):
    spec = importlib.util.spec_from_file_location(name.replace('-', '_'), here.replace('across-pair', name))
    m = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
    return m
t = load('across-told')
from scipy.optimize import linprog
rng = np.random.default_rng(35); t.rng = rng
P, T, SIGMAS = int(sys.argv[2]) if len(sys.argv) > 2 else 400, 12, (0., 1e-4, 1e-3, 1e-2)
V = t.V[0]

def write_path(ps):
    h, u, K, rec = t.FACE.copy(), t.ACROSS.copy(), 2, []
    for p in ps:
        d = p - V; th = math.atan2(d @ u, d @ h); i = math.floor(th/(math.pi/K)); rec.append(i); h, u, K = t.step(h, u, i, K, math.pi/2)
    return rec
def holds1(c):
    A = np.vstack([c[0], -t.FACE[None, :]]); b = np.concatenate([c[1], [-(V @ t.FACE + 1)]]) + 1e-9
    return linprog(np.zeros(3), A_ub=A, b_ub=b, bounds=[(None, None)]*3, method='highs').status == 0

print(f'1. The still second thing: {P} pairs, S about ten thumbs off, its record over {T} acts; one rule for both')
rules = [(n, r) for n, r in t.RULES.items()]
starts = np.column_stack([np.full(P, 10.), .3*rng.standard_normal(P), .3*rng.standard_normal(P)])
for sigma in SIGMAS:
    paths = starts[:, None, :] + np.cumsum(np.concatenate([np.zeros((P, 1, 3)), sigma*rng.standard_normal((P, T - 1, 3))], 1), 1)
    recs = [write_path(ps) for ps in paths]
    out = []
    for name, rule in rules:
        caught = []
        for rec in recs:
            gs = [rule(k) for k in range(T)]          # one draw a pair, shared by S and M
            caught.append(not holds1(t.cell(rec, V, gs)))
        out.append(f'{np.mean(caught):.4f}')
    print(f'   S drifting {sigma:<7g} caught, by rule ({", ".join(n for n, _ in rules)}): {"  ".join(out)}')

print('\n2. The moving thing alone (control): its own record, each act\'s place read with the rule, 50 acts to settle and 100 kept')
SETTLE, KEPT, MOVE = 50, 100, .02       # as runs/across-moving/check.py
def places(rec, gs):
    h, u, K, out = t.FACE.copy(), t.ACROSS.copy(), 2, []
    for n, i in enumerate(rec):
        lo, hi = i*math.pi/K, (i + 1)*math.pi/K; A = np.array([math.sin(lo)*h - math.cos(lo)*u, -math.sin(hi)*h + math.cos(hi)*u])
        out.append((A, A @ V)); h, u, K = t.step(h, u, i, K, gs[n])
    return out
PATHS = int(sys.argv[1]) if len(sys.argv) > 1 else 40
res = {n: [] for n, _ in rules}
for _ in range(PATHS):
    ps = np.array([10., .3*rng.standard_normal(), .3*rng.standard_normal()]) + np.cumsum(MOVE*rng.standard_normal((SETTLE + KEPT, 3)), 0)
    r = write_path(ps)
    for name, rule in rules:
        c = places(r, [rule(n) for n in range(SETTLE + KEPT)])
        res[name].append(np.mean([not holds1(c[n]) for n in range(SETTLE, SETTLE + KEPT)]))
for name, _ in rules: print(f'   {name:34s} acts caught by M\'s record alone {np.mean(res[name]):.4f}')
