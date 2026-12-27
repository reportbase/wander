"""Is the record's key complete? (plans/key-complete.md). A pair's ring, once round 2 pi, 2K even places right round,
read from home, which is an edge; things that hold still, spread evenly on the ring. Three ways to take the next read
(R1896): the handover (H, the kept place laid over the whole ring, home at its middle), a move with K held (M, home at
the middle of what all the kept places leave together), a move with K free (F, the first page's write: home at the
middle of the last kept place, the next places f times as wide as that step, as runs/find-k/check.py has it). A record
is the list of kept places, each written as its place counted from home: 0 the first one way round, -1 the first the
other. Made-up places, never evidence about the world. Seed 29."""
import math
import numpy as np
rng = np.random.default_rng(29)
N, T = 1_000_000, 12
W = lambda x: (x + math.pi) % (2*math.pi) - math.pi

def H(x, K):
    s = math.pi/K; x = x.copy(); out = np.empty((len(x), T), np.int64)
    for t in range(T):
        i = np.clip(np.floor(x/s), -K, K-1); out[:, t] = i; x = 2*K*(x - (i + .5)*s)
    return out
def M(x, K):
    s = math.pi/K; lo = np.full(len(x), -math.pi); hi = -lo; h = np.zeros(len(x)); out = np.empty((len(x), T), np.int64)
    for t in range(T):
        i = np.floor(W(x - h)/s); out[:, t] = i; a = h + i*s; lo = np.maximum(lo, a); hi = np.minimum(hi, a + s); h = (lo + hi)/2
    return out
def F(x, K0, f):
    d = x.copy(); k = np.full(len(x), float(K0)); out = np.empty((len(x), T), np.int64)
    for t in range(T):
        K = np.maximum(2, np.round(k)); s = math.pi/K; i = np.floor(W(d)/s); out[:, t] = i
        st = (i + .5)*s; d = W(d - st); k = np.minimum(math.pi/(f*np.abs(st)), 1e12)
    return out
WAY = {'H2': lambda x: H(x, 2), 'H4': lambda x: H(x, 4), 'M2': lambda x: M(x, 2), 'M4': lambda x: M(x, 4),
       'F2,1/2': lambda x: F(x, 2, .5), 'F2,1': lambda x: F(x, 2, 1.), 'F4,1/2': lambda x: F(x, 4, .5)}
even = lambda: rng.uniform(-math.pi, math.pi, N)

print('1. NEEDED: the share of things whose record, read by the other way, still holds them (the same record by both), through acts 1, 2 and 12')
x = even(); R = {k: f(x) for k, f in WAY.items()}
for a, b, want in (('H2', 'M2', '1, 0.5000, < 0.001'), ('H4', 'M4', '1, 0.2500, < 0.0001'), ('H2', 'F2,1/2', '1, 0.7500, at most 0.0920'),
                   ('F2,1/2', 'F2,1', '1, 0.7500, < 0.01'), ('F2,1/2', 'F4,1/2', '0.2500 at act 1, < 0.01')):
    s = np.cumprod(R[a] == R[b], axis=1).mean(0)
    print(f'   {a:7s} against {b:7s}: {s[0]:.4f}, {s[1]:.4f}, {s[-1]:.6f}   (foretold {want})')

print('2. TOLD, THE PAINT EVEN AND KNOWN: two samples of a million each, the first four kept places; chi2 against its band, dof +- 5 sqrt(2 dof)')
def table(r): return np.bincount(((r[:, :4] + 8)*16**np.arange(4)).sum(1), minlength=16**4)
for a, b in (('H2', 'H2'), ('M2', 'M2'), ('F2,1/2', 'F2,1/2'), ('H2', 'M2'), ('H4', 'M4'), ('H2', 'F2,1/2'), ('F2,1/2', 'F2,1'), ('F2,1/2', 'F4,1/2')):
    p, q = table(WAY[a](even())), table(WAY[b](even())); m = p + q > 0; X = ((p - q)**2/(p + q))[m].sum(); dof = m.sum() - 1
    print(f'   {a:7s} against {b:7s}: chi2 {X:12.0f} on {dof:5d}, band {dof - 5*(2*dof)**.5:.0f} to {dof + 5*(2*dof)**.5:.0f}: {"within" if abs(X - dof) <= 5*(2*dof)**.5 else "beyond"}')

print('3. TOLD, THE PAINT FREE')
def place(r, K):
    s = math.pi/K; return ((r + .5)*s*(2.*K)**-np.arange(T)).sum(1)
for b, K in (('M2', 2), ('M4', 4), ('F2,1/2', 2), ('F2,1', 2), ('F4,1/2', 4)):
    print(f'   every record {b:7s} makes is the handover\'s at K = {K} of some place: share {np.mean((H(place(R[b], K), K) == R[b]).all(1)):.4f}   (foretold 1.0000)')
bb = lambda r: ((np.isin(r[:, :-1], (-2, 1)) & np.isin(r[:, 1:], (-2, 1))).any(1)).mean()
out = lambda r: (~np.isin(r[:, 1:], (-1, 0))).any(1).mean()
print(f'   records with a step of one and a half places twice running (-2 or 1, then -2 or 1): H2 {bb(R["H2"]):.4f} (foretold 0.9080), F2,1/2 {bb(R["F2,1/2"]):.4f} (foretold 0)')
print(f'   records with a place other than the two next to home after the first act: H2 {out(R["H2"]):.4f} (foretold 0.9995), M2 {out(R["M2"]):.4f} (foretold 0)')
