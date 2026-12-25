"""A body pulled toward a flat sheet, alike at any distance: how far off it stays from a sheet that moves (plans/two-parts.md).
Its speed keeps the pulls added up. At each crossing it loses a share of its speed, or it is dragged on all the way.
The length is the way it goes in one read from rest. Streams made for it, no evidence about the world."""
import sys
import numpy as np
from fractions import Fraction as F
from multiprocessing import Pool
sys.path.insert(0, 'runs/what-pushes')
def fall(d, v, keep, t):
    """d = home less the thing, v its speed; pull 2 toward 0 for the time t; the speed is times keep at each crossing."""
    t = np.full(d.shape, float(t)); done = np.zeros(d.shape, bool)
    for _ in range(400):
        s = np.where(d != 0, np.sign(d), np.sign(v)); D, V = abs(d), v * s          # out is up: D + V t - t^2
        hit = (V + np.sqrt(V * V + 4 * D)) / 2; go = ~done & (hit >= t); more = ~done & ~go
        d = np.where(go, s * (D + V * t - t * t), d); v = np.where(go, s * (V - 2 * t), v); done |= go
        d = np.where(more, 0., d); v = np.where(more, s * (V - 2 * hit) * keep, v); t = np.where(more, t - hit, t)
        rest = more & (abs(v) < 1e-7); v = np.where(rest, 0., v); done |= rest       # crossings without end in a finite time
        if done.all(): break
    return d, v
def drag(d, v, c, t, n=400):
    h = t / n
    for _ in range(n):
        v = (v - 2 * h * np.sign(d)) * np.exp(-c * h); e = d + v * h
        d = np.where((np.sign(e) != np.sign(d)) & (abs(v) < 3 * h), 0., e)
    return d, v
def jump(law, r, P):
    if law == 'bell': return r.normal(size=P)
    if law == 'one': return r.choice([-1., 1.], P)
    if law == 'even': return r.uniform(-3 ** .5, 3 ** .5, P)
    return r.normal(size=P) * 10 ** .5 * (r.random(P) < .1)
def run(kind, k, sig, law='bell', P=400, T=1600, seed=3):
    r = np.random.default_rng(seed); d = np.zeros(P); v = np.zeros(P); out = []
    if kind == 'drag': P, T = 200, 500; d = d[:P]; v = v[:P]
    for t in range(T):
        d = d - sig * jump(law, r, P)
        if t >= T // 3: out.append(np.mean(d * d))
        d, v = fall(d, v, 1 - k, 1) if kind == 'cross' else drag(d, v, k, 1)
    n = len(out) // 2; return np.sqrt(np.mean(out)) / sig, np.sqrt(np.mean(out[n:]) / np.mean(out[:n]))
def rub(sig):
    from check import Rub                                                             # R1859's contacts, all kept
    P, T = 60, 4000; r = np.random.default_rng(8); y = np.zeros(P); x = np.zeros(P); U = np.zeros(P); out = []
    g = Rub(P, int(60 + 5 * sig ** (2 / 3)))
    for t in range(T):
        y = y + sig * r.normal(size=P)
        if t > T // 4: out.append(np.mean((y - x) ** 2))
        U = U + np.sign(y - x); x = g.to(U)
    n = len(out) // 2; return np.sqrt(np.mean(out)) / sig, np.sqrt(np.mean(out[n:]) / np.mean(out[:n]))
if __name__ == '__main__':
    x = v = F(0); w = []
    for _ in range(5): w.append(x + v + 1 - x); x, v = x + v + 1, v + 2
    print('From rest, the way gone in each read, the pull the same way:', *w)
    for e in (F(9, 10), F(1, 2)):
        h = F(1); a = []
        for _ in range(4): a.append(h); h *= e * e
        print(f'A sheet that holds still, {e} of the speed left at a crossing: farthest off after each,', *a)
    S = (1 / 16, .25, 1, 4, 16, 64, 256, 1024)
    jobs = [('cross', k, s) for k in (1, .5, .3, .1, .03, .01) for s in S] + [('drag', c, s) for c in (.3, 1, 3) for s in S[2:7]]
    jobs += [('cross', .3, s, l) for l in ('one', 'even', 'rests') for s in S]
    with Pool(4) as pool: got = dict(zip(jobs, pool.starmap(run, jobs, chunksize=1))); con = pool.map(rub, (16, 64, 256, 1024, 4096), chunksize=1)
    print('Off before a read, in spreads of the move (late half of the run over early half), at a spread of', *S)
    show = lambda key, S: ''.join(f'{got[key + (s,)][0]:7.2f} ({got[key + (s,)][1]:.2f})' if len(key) == 2 else f'{got[key[:2] + (s, key[2])][0]:7.2f}' for s in S)
    for k in (1, .5, .3, .1, .03, .01): print(f'  loses {k} of its speed at each crossing ', show(('cross', k), S))
    for l in ('one', 'even', 'rests'): print(f'  loses 0.3, moves: {l:6s}', show(('cross', .3, l), S))
    print('Dragged all the way, at', *S[2:7])
    for c in (.3, 1, 3): print(f'  no faster than {2 / c:.2f} a read', show(('drag', c), S[2:7]))
    print('Held by contacts (R1859), at 16 64 256 1024 4096:', *(f'{a:.2f} ({b:.2f})' for a, b in con))
    print('  each over the last:', *(f'{b[0] / a[0]:.2f}' for a, b in zip(con, con[1:])), '; a third root gives', round(4 ** (1 / 3), 2), ', a fourth', round(4 ** .25, 2))
