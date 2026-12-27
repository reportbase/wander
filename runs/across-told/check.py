"""Is the rule for the place across told by a second vantage? (plans/across-told.md). Space, two vantages whose places
and facings are given. Each keeps its own record of one thing that holds still by the first page's write: home a
direction, each read along the line from home toward the place across, K places from home to the place across, home to
the middle of the place kept, the next K the first count whose places are no wider than that step (R1898). Then a rule
rolls the place across about the new home (R1783, R1910). One record read under two rules is two cells of directions; a
rule is caught where the two vantages' cells share no point. Made-up places, never evidence about the world. Seed 33."""
import math
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(33)
P, T = 400, 12
V = [np.zeros(3), np.array([0., 1., .4])]; FACE, ACROSS = np.array([1., 0, 0]), np.array([0., 1, 0])
RULES = {'a quarter roll every act': lambda t: math.pi/2, 'an eighth roll every act': lambda t: math.pi/4,
         'one radian every act': lambda t: 1.0, 'never rolled': lambda t: 0.0,
         'rolled from outside, drawn afresh': lambda t: rng.uniform(0, math.pi)}

def step(h, u, i, K, g):
    s = math.pi/K; phi = (i + .5)*s; h2 = math.cos(phi)*h + math.sin(phi)*u; u2 = -math.sin(phi)*h + math.cos(phi)*u
    n = np.cross(h2, u2); u3 = math.cos(g)*u2 + math.sin(g)*n
    return h2, u3, max(2, math.ceil(math.pi/abs(phi) - 1e-12))
def write(p, v, rule):
    h, u, K, rec, gs = FACE.copy(), ACROSS.copy(), 2, [], []
    for t in range(T):
        d = p - v; th = math.atan2(d @ u, d @ h); i = math.floor(th/(math.pi/K)); rec.append(i)
        g = rule(t); gs.append(g); h, u, K = step(h, u, i, K, g)
    return rec, gs
def cell(rec, v, gs):
    """the half-spaces a record leaves, read with the rolls gs: rows A, bounds b, A p <= b"""
    h, u, K, A = FACE.copy(), ACROSS.copy(), 2, []
    for t, i in enumerate(rec):
        lo, hi = i*math.pi/K, (i + 1)*math.pi/K
        A += [math.sin(lo)*h - math.cos(lo)*u, -math.sin(hi)*h + math.cos(hi)*u]; h, u, K = step(h, u, i, K, gs[t])
    A = np.array(A); return A, A @ v
def meet(cells):
    A = np.vstack([c[0] for c in cells] + [-FACE[None, :], -FACE[None, :]])
    b = np.concatenate([c[1] for c in cells] + [-(V[0] @ FACE + 1)*np.ones(1), -(V[1] @ FACE + 1)*np.ones(1)]) + 1e-9
    return linprog(np.zeros(3), A_ub=A, b_ub=b, bounds=[(None, None)]*3, method='highs').status == 0

things = np.column_stack([np.full(P, 10.), .3*rng.standard_normal(P), .3*rng.standard_normal(P)])
TRUE = RULES['a quarter roll every act']
print(f'Both records written with a quarter roll every act; {P} things about ten thumbs off; {T} acts each')
recs = [[write(p, v, TRUE) for v in V] for p in things]
caught, alone = {}, {}
def meet1(c, v):
    A = np.vstack([c[0], -FACE[None, :]]); b = np.concatenate([c[1], [-(v @ FACE + 1)]]) + 1e-9
    return linprog(np.zeros(3), A_ub=A, b_ub=b, bounds=[(None, None)]*3, method='highs').status == 0
for name, rule in RULES.items():
    c, a = [], []
    for p, ((r1, g1), (r2, g2)) in zip(things, recs):
        gs = g2 if name == 'a quarter roll every act' else [rule(t) for t in range(T)]
        c2 = cell(r2, V[1], gs); c.append(not meet([cell(r1, V[0], g1), c2])); a.append(not meet1(c2, V[1]))
    caught[name], alone[name] = np.mean(c), np.mean(a)
    want = {'a quarter roll every act': 'never (exact)', 'never rolled': 'fewer than the least of the three that narrow both ways, 0.3 to 0.9'}.get(name, '0.75 to 1')
    print(f'   the second record read with {name:34s}: caught with both {caught[name]:.4f}   (foretold {want}); by itself {alone[name]:.4f}   (shown, not foretold)')
