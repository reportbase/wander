"""Is the key complete for a thing that moves? (plans/key-moving.md). Part 1: one record, the first page's write (F,
K free) on a pair's ring as runs/key-complete/check.py has it, the thing moving between acts. Part 2: one thing read
from two or three vantages, each keeping its own record by F; which act of one record goes with which of another.
Made-up places and moves, never evidence about the world. Seed 30."""
import math
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(30)
W = lambda x: (x + math.pi) % (2*math.pi) - math.pi

def F(ang, K0=2, f=.5):
    """ang: (n, T) the thing's place on the ring at each act. Returns the record and the kept places (lo, width)."""
    n, T = ang.shape; h = np.zeros(n); k = np.full(n, float(K0)); rec = np.empty((n, T), np.int64); lo = np.empty((n, T)); wd = np.empty((n, T))
    for t in range(T):
        K = np.maximum(2, np.round(k)); s = math.pi/K; i = np.floor(W(ang[:, t] - h)/s)
        rec[:, t] = i; lo[:, t] = h + i*s; wd[:, t] = s; st = (i + .5)*s; h = h + st; k = np.minimum(math.pi/(f*np.abs(st)), 1e12)
    return rec, lo, wd
def read(rec, K0=2, f=.5):
    """the kept places from the record and its key alone"""
    n, T = rec.shape; h = np.zeros(n); k = np.full(n, float(K0)); lo = np.empty((n, T)); wd = np.empty((n, T))
    for t in range(T):
        K = np.maximum(2, np.round(k)); s = math.pi/K; i = rec[:, t]; lo[:, t] = h + i*s; wd[:, t] = s
        st = (i + .5)*s; h = h + st; k = np.minimum(math.pi/(f*np.abs(st)), 1e12)
    return lo, wd
def H(x, K, T):
    s = math.pi/K; x = x.copy(); out = np.empty((len(x), T), np.int64)
    for t in range(T):
        i = np.clip(np.floor(x/s), -K, K-1); out[:, t] = i; x = 2*K*(x - (i + .5)*s)
    return out
def moves(law, m, n, T):
    if law == 'a bell': return m*rng.standard_normal((n, T))
    if law == 'one size': return m*rng.choice([-1., 1.], (n, T))
    if law == 'rests 9 in 10': return (rng.random((n, T)) < .1)*m/.1**.5*rng.standard_normal((n, T))
    if law == 'one way, no change': return np.full((n, T), m)
def path(law, m=.002, n=100_000, T=200):
    return W(rng.uniform(-math.pi, math.pi, n)[:, None] + np.cumsum(np.concatenate([np.zeros((n, 1)), moves(law, m, n, T - 1)], 1), 1))

print('1. ONE RECORD OF A THING THAT MOVES, the first page\'s write (first K 2, ratio 1/2); moves of 0.002 of a turn\'s 2 pi, 200 acts')
for law in ('a bell', 'one size', 'rests 9 in 10', 'one way, no change'):
    a = path(law); rec, _, _ = F(a); lo, wd = read(rec); inside = (W(a - lo) >= 0) & (W(a - lo) < wd)
    print(f'   {law:20s}: read from the record and its key alone, the place held the thing at {inside.mean():.4f} of acts   (foretold 1.0000)')
a = path('a bell', T=12); r1, r2 = F(a, 2, .5)[0], F(a, 2, 1.)[0]; s = np.cumprod(r1 == r2, axis=1).mean(0)
print(f'   ratio 1/2 against 1, a bell: the same record through act 2 {s[1]:.4f} (foretold 0.7500 +- 0.008), through act 12 {s[-1]:.6f} (foretold < 0.01)')
from fractions import Fraction as Fr
def handover_makes(r, K):
    """exact: the place, in places, whose handover record at K is r; then its record by the handover, worked again"""
    y = sum((Fr(int(i)) + Fr(1, 2))*Fr(1, (2*K)**t) for t, i in enumerate(r)); out = []
    for _ in r:
        i = math.floor(y); out.append(i); y = 2*K*(y - i - Fr(1, 2))
    return out == [int(i) for i in r]
sub = r1[:10_000]; Kh = max(2, int(max(-sub.min(), sub.max() + 1)))
print(f'   every such record (10,000 of them, exact) is the handover\'s at K = {Kh} of some place that holds still: share {np.mean([handover_makes(r, Kh) for r in sub]):.4f}   (foretold 1.0000)')

print('2. WHICH ACTS GO TOGETHER. One thing, ten from the vantages, moving by a bell of 0.02 each way an act; 40 paths, 50 acts to settle and 100 kept')
def cone(v, lo, hi, a, b, dim):
    """the place a read kept, as two half-spaces: its pair is coordinates a and b"""
    A = np.zeros((2, dim)); A[0, a], A[0, b] = math.sin(lo), -math.cos(lo); A[1, a], A[1, b] = -math.sin(hi), math.cos(hi)
    return A, A@v
def meet(cones, dim):
    A = np.vstack([c[0] for c in cones]); b = np.concatenate([c[1] for c in cones]) + 1e-12
    return linprog(np.zeros(dim), A_ub=A, b_ub=b, bounds=[(None, None)]*dim, method='highs').status == 0
SET = {'the plane, two vantages': (2, [(0, 0), (0, 1)], [(0, 1)]),
       'the plane, three vantages': (2, [(0, 0), (0, 1), (.5, -.8)], [(0, 1)]),
       'space, two vantages': (3, [(0, 0, 0), (0, 1, .4)], [(0, 1), (0, 2)])}
P, B, T = 40, 50, 150
for name, (dim, V, pairs) in SET.items():
    V = np.array(V, float); caught = {s: [] for s in (-2, -1, 0, 1, 2)}
    for _ in range(P):
        start = np.zeros(dim); start[0] = 10; start[1:] = rng.normal(size=dim - 1)*.3
        p = start + np.cumsum(np.vstack([np.zeros(dim), .02*rng.standard_normal((T - 1, dim))]), 0)
        K = {}
        for j, v in enumerate(V):
            d = p - v; ang = np.array([np.arctan2(d[:, b], d[:, a]) for a, b in pairs])
            _, lo, wd = F(ang); K[j] = (lo, lo + wd)
        for s in caught:
            row = []
            for t in range(B, T - 2):
                cs = []
                for j, v in enumerate(V):
                    u = t + s if j == 1 else t
                    cs += [cone(v, K[j][0][q, u], K[j][1][q, u], a, b, dim) for q, (a, b) in enumerate(pairs)]
                row.append(not meet(cs, dim))
            caught[s].append(row)
    for s, rows in caught.items():
        rows = np.array(rows)
        want = 'never' if s == 0 or name.endswith('plane, two vantages') else ('0.05 to 0.95 of acts; paths at least 0.95' if abs(s) == 1 else 'more than at the same sign of 1; paths at least 0.95')
        print(f'   {name:26s} the second vantage {s:+d} acts: acts caught {rows.mean():.4f}, paths with an act caught {rows.any(1).mean():.4f}   (foretold {want})')
