"""What could fit home's step to a moving thing's own move (plans/fit-step.md).

K = 2 at home: each read keeps the side of home the thing is on. m is the thing's move between reads (root mean
square), small against a slot. Made-up streams: they show what the rules do and are no evidence about the world."""
import math
import numpy as np
rng = np.random.default_rng(1851)
P = 4000

def sides(u, v, m, T, s0, law='n', d0=.5, every=None):
    """The step grows by u when a side is kept twice running and shrinks by v when it turns. Distances before a read."""
    d = rng.uniform(-d0, d0, P); s = np.full(P, s0); last = np.zeros(P); out = []; same = []
    for t in range(T):
        mm = m(t) if callable(m) else m
        out.append(d.copy())
        side = np.where(d > 0, 1., -1.)
        if t:
            e = side == last; s = np.where(e, s * u, s * v); same.append(e.mean())
        d = d - side * s; last = side
        if mm: d = d + mm * (rng.standard_normal(P) if law == 'n' else math.sqrt(3) * rng.uniform(-1, 1, P))
    return out, same
rms = lambda a: math.sqrt(np.mean(np.square(a)))

RULES = ((1.33, .7), (1.5, .6), (1.6, .5))
print('1. A thing that moves: how far home is from it, in its own moves, with m given to no rule but the first')
o, e = sides(1, 1, 1 / 64, 500, 1 / 64, d0=1 / 64)
print(f'   the step m itself:                {rms(o[200:]) * 64:.2f}; a side kept twice running {np.mean(e[200:]):.2f} of the time')
for u, v in RULES:
    r = []
    for m in (1 / 16, 1 / 256, 1 / 4096):
        o, e = sides(u, v, m, 500, .25); r.append(f'{rms(o[250:]) / m:.2f}')
    print(f'   up by {u}, down to {v}:           {", ".join(r)} at m = 1/16, 1/256, 1/4096')
print('2. The same rules for a thing that holds still: bits a read')
for u, v in RULES:
    o, _ = sides(u, v, 0, 41, .25)
    print(f'   up by {u}, down to {v}: {(np.mean(np.log2(abs(o[10]))) - np.mean(np.log2(abs(o[40])))) / 30:.2f}')
o, _ = sides(1.33, .7, 0, 161, .25)
print('   the first of them, the worst of 4,000 starts after 10, 40, 80, 160 reads: ' + ', '.join(f'{abs(o[t]).max():.1e}' for t in (10, 40, 80, 160)))
o, _ = sides(1.5, 1 / 1.5, 0, 161, .25)
print('   shares each other\'s inverse, 1.5 and 1/1.5, the middle start after 10 and 160 reads: ' + ', '.join(f'{np.median(abs(o[t])):.3f}' for t in (10, 160)))
print('3. The thing\'s move grows sixteen times at read 300 and goes back at read 600 (up 1.33, down 0.7); home\'s distance in moves')
f = lambda t: 1 / 16 if 300 <= t < 600 else 1 / 256
o, _ = sides(1.33, .7, f, 900, 1 / 256, d0=1 / 256)
for t in (290, 305, 310, 320, 340, 590, 605, 610, 620, 640, 890): print(f'   read {t}: {rms(o[t]) / f(t - 1):.2f}', end=';')
print()
print('4. Up times down has to be under one')
for u, v in ((1.4, .7), (1.5, .7)):
    o, _ = sides(u, v, 1 / 64, 500, .25); a = rms(o[-1]) * 64
    print(f'   {u} and {v}, {u * v:.2f}: ' + (f'{a:.2f}' if a < 100 else 'runs away'))

print('5. Two like things that hop by a step each, one leaning to the other by the share (1 + d/w)/2: mean of d^2 over w m')
def hop(s, both, w=40, T=6000, Q=1500):
    d = np.zeros(Q); a = 0
    for t in range(T):
        d = d - np.where(rng.random(Q) < (1 + d / w) / 2, s, -s)
        d = d - np.where(rng.random(Q) < (1 + d / w) / 2, 1, -1) if both else d + rng.choice([-1., 1.], Q)
        if t >= 1000: a += np.mean(d * d)
    return a / (T - 1000) / w
for s in (.5, 1, 2):
    print(f'   home\'s hop {s} of the thing\'s: only home leans {hop(s, False):.2f} (worked out {(s + 1 / s) / 2:.2f});'
          f' both lean {hop(s, True):.2f} ({(s * s + 1) / (2 * (s + 1)):.2f})')

print('6. A piece halved at each read with the thing in it, whose ends the thing pushes on when it passes them')
def push(m, T=400):
    lo = np.zeros(P); hi = np.ones(P); x = rng.uniform(0, 1, P); W = []; E = []; held = True
    for t in range(T):
        mid = (lo + hi) / 2; up = x > mid; lo = np.where(up, mid, lo); hi = np.where(up, hi, mid)
        held &= bool(np.all((lo <= x) & (x <= hi)))
        if t > 60: W.append((hi - lo).mean()); E.append(np.mean((x - (lo + hi) / 2) ** 2))
        x = x + m * rng.standard_normal(P); lo = np.minimum(lo, x); hi = np.maximum(hi, x)
    return np.mean(W) / m, math.sqrt(np.mean(E)) / m, held
for m in (1 / 16, 1 / 4096):
    w, e, h = push(m); print(f'   m = 1/{round(1 / m)}: width after a read {w:.2f} m, home {e:.2f} m from the thing, held {h}')
o, _ = sides(1, 1, 1 / 64, 400, 1 / 64, d0=1 / 64); a = [abs(x) - 1 / 64 for x in o[100:]]
print(f'   by sides alone, after a read, the step m: {rms(a) * 64:.2f} m')
