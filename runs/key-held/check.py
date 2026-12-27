"""Is the key complete for the move with K held, for a thing that moves? (plans/key-held.md). A pair's ring, K = 2,
places s = pi/2 wide, home an edge, as runs/key-complete/check.py has it. The move with K held (R1896, R1847): home at
the middle of what all the kept places leave together, that widened by m places either way after each act, m the most
the thing can move between acts, put in. Its steps are then R1847's, (1 + 2m)/4 and then half way between the last and m.
Records are places counted from home. Made-up places and moves, never evidence about the world. Seed 31."""
import math
from fractions import Fraction as Fr
import numpy as np
rng = np.random.default_rng(31)
s = math.pi/2; N, T = 100_000, 200; MT = 1/32; E = 1e-9
W = lambda d: (d + math.pi) % (2*math.pi) - math.pi

def write(x, m):
    """x: (n, T) the thing's place, not wrapped. Returns the record and whether the kept places held the thing."""
    n = len(x); h = np.zeros(n); lo = np.full(n, -np.inf); hi = np.full(n, np.inf); rec = np.empty((n, T), np.int64); held = np.empty((n, T), bool)
    for t in range(T):
        i = np.floor(W(x[:, t] - h)/s); rec[:, t] = i
        a = h + i*s; lo = np.maximum(lo, a); hi = np.minimum(hi, a + s); held[:, t] = (lo - E <= x[:, t]) & (x[:, t] <= hi + E)
        lo, hi = lo - m*s, hi + m*s; h = (lo + hi)/2
    return rec, held
def read(rec, x, m):
    """the kept places from the record and a key with m; whether they hold the thing"""
    n = len(rec); h = np.zeros(n); lo = np.full(n, -np.inf); hi = np.full(n, np.inf); held = np.empty((n, T), bool)
    for t in range(T):
        a = h + rec[:, t]*s; lo = np.maximum(lo, a); hi = np.minimum(hi, a + s); held[:, t] = (lo - E <= x[:, t]) & (x[:, t] <= hi + E)
        lo, hi = lo - m*s, hi + m*s; h = (lo + hi)/2
    return held
def path(law, mt):
    d = {'evenly within the most': rng.uniform(-mt, mt, (N, T - 1)), 'the most, either way': mt*rng.choice([-1., 1.], (N, T - 1)),
         'the most, one way': np.full((N, T - 1), mt)}[law]
    return rng.uniform(-math.pi, math.pi, N)[:, None] + s*np.cumsum(np.concatenate([np.zeros((N, 1)), d], 1), 1)
LAWS = ('evenly within the most', 'the most, either way', 'the most, one way')

print(f'1. NEEDED. The thing moves at most {MT} of a place between acts; the record written with m = 1/16, {N:,} things, {T} acts')
for law in LAWS:
    x = path(law, MT); rec, held = write(x, 1/16)
    print(f'   {law:22s}: the writer held the thing at every act: {held.all(1).mean():.4f}   (foretold 1.0000)')
    for mr in (1/16, 1/32, 1/8):
        h = read(rec, x, mr); want = '1.0000' if mr == 1/16 else 'under 0.01'
        print(f'      read with m = 1/{round(1/mr):<3d}: kept places held it at every act {h.all(1).mean():.4f}, at act 200 {h[:, -1].mean():.4f}   (every act foretold {want})')
x = path('evenly within the most', MT); r16 = write(x, 1/16)[0]
for mr, want in ((1/32, 0.96875), (1/8, 0.9375)):
    same = np.cumprod(r16 == write(x, mr)[0], axis=1).mean(0)
    print(f'   written with m = 1/16 and with 1/{round(1/mr)}: the same record through act 2 {same[1]:.4f} (foretold 1.0000), through act 3 {same[2]:.4f} (foretold {want} +- 0.004)')

print('2. TOLD, THE PAINT AND THE MOVES FREE')
def handover_makes(r):
    y = sum((Fr(int(i)) + Fr(1, 2))*Fr(1, 4**t) for t, i in enumerate(r)); out = []
    for _ in r:
        i = math.floor(y); out.append(i); y = 4*(y - i - Fr(1, 2))
    return out == [int(i) for i in r]
print(f'   every such record (10,000, the first 40 acts, exact) is the handover\'s at K = 2 of some place that holds still: share {np.mean([handover_makes(r[:40]) for r in r16[:10_000]]):.4f}   (foretold 1.0000)')

print('3. THE m PUT IN MUST BE AT LEAST THE MOST THE THING MOVES. The thing moves 1/32 of a place one way each act')
x = path('the most, one way', MT)
for mw, want in ((1/16, 'never'), (1/32, 'never'), (1/64, 'every thing, by act 200')):
    held = write(x, mw)[1]; lost = ~held.all(1); first = np.where(lost, np.argmin(held, 1) + 1, 0)
    print(f'   written with m = 1/{round(1/mw):<3d}: lost at some act {lost.mean():.4f}, the first loss by act {first.max() if lost.any() else "-"}   (foretold {want})')
