"""SWB, the reader's own middle, looked at after the fact (plans/swb-plan.md): why home moved once did worse than made swings said.  No verdict changes by it.
    python3 -W ignore -I runs/swb/own_home_after.py PEND
How far home is off, ten crossings at a time, along each swing; and home put right afresh before every byte, from the last ten crossings."""
import os, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import math, run3, swb
from own_home import kept, beforehand
from own_home_seen import sums, LONG
def spot(S, i):
    """Where the middle is by the ten crossings before the i-th."""
    D = S.D[i - 10:i]; a, b = D[0::2].mean(), D[1::2].mean(); j = i - 10 + (0 if a > b else 1); return float(np.mean(np.interp(S.c[j:i:2] + abs(a - b) / 4, np.arange(len(S.x)), S.x)))
def one(job):
    t, x, seed, least = job; swb.READS = 8; S = run3.Swing(t, x); rng = np.random.default_rng(seed); out = [[], [], [], []]; w = [i for i in range(10, len(S.D) - 13) if S.top[i] >= least]; e = [spot(S, i) for i in range(10, len(S.D), 10)]
    for i in w[::max(1, len(w) // 40)]:
        M = run3.Swing(t, x - spot(S, i)); j = int(np.argmin(np.abs(M.c - S.c[i])))
        if j < 10 or j > len(M.D) - 13: continue
        P = (M.c[j] - M.c[j - 10]) / 10; D = S.D[:i][::-1]; A, B = D[1:10:2].mean(), D[0:10:2].mean()
        for u in rng.random(run3.STARTS):
            s = M.c[j] + u * M.D[j]; out[0].append((u, kept(M, s, P, P))); out[1].append((u, beforehand(M, s, P, P))); s = S.c[i] + u * S.D[i]; out[2].append((u, kept(S, s, A, B))); out[3].append((u, beforehand(S, s, A, B)))
    return out, e, float(S.top.max())
if __name__ == '__main__':
    N = [*run3.TEST, LONG[0]]; J = [(*run3.load(os.path.join(sys.argv[1], n)), i, 4 if n == LONG[0] else run3.LEAST) for i, n in enumerate(N)]
    with ProcessPoolExecutor(os.cpu_count()) as pool: got = list(pool.map(one, J))
    print('home put right afresh before each byte: kept, beforehand; the waits put right: kept, beforehand; then where the middle is, degrees from the app\'s zero, ten crossings at a time')
    for n, g in zip(N, got): print('  ' + ' '.join(f'{sums(r)[0]:5.1f}' if len(r) >= 6 * run3.STARTS else '    -' for r in g[0]), '  ', ' '.join(f'{v:+.2f}' for v in g[1][:12]), '..' if len(g[1]) > 12 else '', f'  widest {g[2]:.0f}  {n[:-4]}')
    T = [sums([r for g in got[:-1] for r in g[0][k]]) for k in range(4)]; print('the thirteen:', ' '.join(f'{m[0]:.1f} (bits {m[1]})' for m in T), '; keeping wins, home afresh', sum(sums(g[0][0])[0] < sums(g[0][1])[0] for g in got[:-1] if len(g[0][0]) >= 6 * run3.STARTS), 'of', sum(len(g[0][0]) >= 6 * run3.STARTS for g in got[:-1]))
