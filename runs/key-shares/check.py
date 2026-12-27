"""With K held, do the two shares that stand in for m go in the key? (plans/key-shares.md). The rule of R1852 as
runs/fit-step/check.py has it: on a line, K = 2 at home, each read keeps the side of home the thing is on, home goes a
step toward it, the step grows by u when the side kept is the same as the last and shrinks by v when it turns. The thing
moves between reads by a bell of spread m. The record is the sides kept. Made-up places and moves, never evidence about
the world. Seed 32."""
import math
from fractions import Fraction as Fr
import numpy as np
rng = np.random.default_rng(32)
P, T, S0 = 20_000, 500, .25

def write(x, u, v):
    """x: (P, T) the thing's place. Returns the sides kept and home before each read."""
    h = np.zeros(P); s = np.full(P, S0); last = np.zeros(P); side = np.empty((P, T)); home = np.empty((P, T))
    for t in range(T):
        home[:, t] = h; sd = np.where(x[:, t] > h, 1., -1.); side[:, t] = sd
        if t: s = np.where(sd == last, s*u, s*v)
        h = h + sd*s; last = sd
    return side, home
def read(side, u, v):
    """home before each read, from the record and a key with shares u and v"""
    h = np.zeros(P); s = np.full(P, S0); home = np.empty((P, T))
    for t in range(T):
        home[:, t] = h
        if t: s = np.where(side[:, t] == side[:, t - 1], s*u, s*v)
        h = h + side[:, t]*s
    return home
def path(m):
    return rng.uniform(-.5, .5, P)[:, None] + np.cumsum(np.concatenate([np.zeros((P, 1)), m*rng.standard_normal((P, T - 1))], 1), 1)
rms = lambda a: math.sqrt(np.mean(np.square(a)))

U, V = 1.33, .7; m = 1/256
print(f'1. NEEDED. Written with shares {U} and {V}; a thing moving by a bell of {m:.6f}; {P:,} things, {T} reads; home\'s distance from it, root mean square over reads 250 to 500, in moves')
x = path(m); side, home = write(x, U, V)
f = np.mean(side[:, 251:] == side[:, 250:-1])
print(f'   the side kept the same as the last, reads 250 to 500: {f:.4f}   (foretold {math.log(1/V)/math.log(U/V):.4f} +- 0.01)')
print(f'   the writer: {rms(x[:, 250:] - home[:, 250:])/m:.2f} moves   (foretold 1.45 +- 0.05)')
for u, v in ((U, V), (1.5, .7), (1.2, .7), (U, .6), (U, .8)):
    hr = read(side, u, v); d = rms(x[:, 250:] - hr[:, 250:])/m
    drift = f*math.log(u/U) + (1 - f)*math.log(v/V)
    want = 'the writer\'s homes, exactly' if (u, v) == (U, V) else ('over 1000 moves' if drift > 0 else 'over 10 moves')
    same = np.array_equal(hr, home)
    print(f'   read with {u} and {v}: {d:.3g} moves; homes the writer\'s exactly: {same}; the step drifts by {drift:+.4f} a read on the log   (foretold {want})')

print('2. TOLD, THE PAINT AND THE MOVES FREE')
def handover_makes(r):
    y = sum((Fr(int(i)) + Fr(1, 2))*Fr(1, 4**t) for t, i in enumerate(r)); out = []
    for _ in r:
        i = math.floor(y); out.append(i); y = 4*(y - i - Fr(1, 2))
    return out == [int(i) for i in r]
rec = np.where(side > 0, 0, -1)
print(f'   every record of sides (10,000, the first 40 reads, exact) is the handover\'s at K = 2 of some place that holds still: share {np.mean([handover_makes(r[:40]) for r in rec[:10_000]]):.4f}   (foretold 1.0000)')

print('3. THE SHARES HAVE NO SIZE. The same shares, things of three speeds; home\'s distance in moves')
for mm in (1/16, 1/256, 1/4096):
    x = path(mm); _, home = write(x, U, V)
    print(f'   m = 1/{round(1/mm):<5d}: {rms(x[:, 250:] - home[:, 250:])/mm:.2f}   (foretold 1.45 +- 0.05)')
