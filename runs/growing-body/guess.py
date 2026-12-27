"""One running guess and the whole list, on the same looks: a stick's end told only by its side, longer or shorter than the guess, each look jolted.
Three ways to go from the last step to the next, and three things that may move.  Lengths in jolts, the first guess one off by a bell curve.
For the page running-guess.html.  The list weighed is the likeliest length by all its answers and a bell eight jolts wide about the first guess.
Under a minute.   Run: python3 -I runs/growing-body/guess.py [--json]
"""
import json, sys
import numpy as np
from math import erf, pi, sqrt
RUNS, N, C, CREEP, JOLT, WIDE = 1500, 1000, sqrt(pi / 2), .01, .3, 8.
AT = [1, 2, 3, 5, 8, 12, 20, 32, 50, 80, 125, 200, 320, 500, 700, 1000]
Z = np.linspace(-9, 9, 18001); PHI = np.array([.5 * (1 + erf(z / sqrt(2))) for z in Z]); DEN = np.exp(-Z * Z / 2) / sqrt(2 * pi)
MILLS = np.where(Z < -6, -Z - 1 / np.minimum(Z, -1), DEN / np.maximum(PHI, 1e-300))        # the bell over its share
mills = lambda z: np.where(z < -9, -z - 1 / np.minimum(z, -1), np.interp(z, Z, MILLS))
def weighed(G, S, m):
    """the likeliest length, by each run's answers S (1 longer, -1 shorter) to its guesses G; one peak, so Newton's steps do"""
    for _ in range(25):
        z = S * (m - G); h = mills(z); d = (S * h).sum(0) - (m - G[0]) / WIDE ** 2; c = (h * (z + h)).sum(0) + 1 / WIDE ** 2; t = np.clip(d / c, -2, 2); m = m + t
        if np.abs(t).max() < 1e-9: break
    return m
NEXT = {'less': lambda s: s / (1 + s), 'half': lambda s: s / 2, 'same': lambda s: s}
def run(step, moves, start=None, seed=3):
    R = np.random.default_rng(seed); x = R.standard_normal(RUNS) if start is None else np.full(RUNS, float(start)); g = np.zeros(RUNS); J = np.zeros(RUNS); s = .5 if step != 'less' else 1.; G = np.empty((N, RUNS)); S = np.empty((N, RUNS)); two, lst = [], []; m = g
    for i in range(N):
        if moves == 'stick': x = x + CREEP
        if moves == 'guess': J = J + JOLT * R.standard_normal(RUNS)
        G[i] = g; S[i] = np.where(x + R.standard_normal(RUNS) > g + J, 1., -1.)
        if step == 'less' or i: s = NEXT[step](s)                                     # shares of the first push: all three begin at a half
        g = g + C * s * S[i]
        if i + 1 in AT: m = weighed(G[:i + 1], S[:i + 1], m); two.append(float(np.sqrt(np.mean((g + J - x) ** 2)))); lst.append(float(np.sqrt(np.mean((m + J - x) ** 2))))
    return two, lst
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    K = [(s, m) for m in ('none', 'stick', 'guess') for s in NEXT]
    with ProcessPoolExecutor(4) as p: O = dict(zip(K, p.map(run, *zip(*K)))); far = {d: p.submit(run, 'less', 'none', d) for d in (4, 8)}; far = {d: f.result() for d, f in far.items()}
    if '--json' in sys.argv: print(json.dumps({'at': AT, **{m: {s: [[round(v, 4) for v in w] for w in O[s, m]] for s in NEXT} for m in ('none', 'stick', 'guess')}})); sys.exit()
    pick = [AT.index(n) for n in (1, 12, 125, 1000)]; row = lambda w: '  '.join(f'{w[i]:7.4f}' for i in pick)
    print(f'Off by, in jolts, root of the mean square over {RUNS:,} sticks, after 1, 12, 125 and 1,000 looks: the guess and its last step; then the whole list of the same answers, weighed')
    say = {'none': 'nothing moves', 'stick': f'the stick grows by {CREEP} a look', 'guess': f'the guess is jolted too, by {JOLT} a look'}; nm = {'less': 's, then s/(1 + s)', 'half': 's, then s/2', 'same': 's, then s'}
    for m in say:
        print(say[m])
        for s in NEXT: print(f'   {nm[s]:18s} {row(O[s, m][0])}   |   {row(O[s, m][1])}')
    print(f'   the root of pi/2n  {"  ".join(f"{sqrt(pi / 2 / AT[i]):7.4f}" for i in pick)}')
    print('From far off, nothing moving, by s/(1 + s)'); [print(f'   {d} jolts off        {row(far[d][0])}   |   {row(far[d][1])}') for d in far]
