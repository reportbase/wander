"""SWB run 2, looked at after the fact (plans/swb-plan.md, "Run 2"): no verdict changes by this.
    python3 -W ignore -I runs/swb/run2_after.py DIR [made]
The kept byte three ways on the same thirty swings: as the plan had it; with the middle shifted until crossings one way and the
other take the same time; and with the plan's middle but the pace by the last there-and-back, two crossings halved."""
import os, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run2, swb
KEYS = [(L, C, t) for L in range(1, 6) for C in (1, 2, 3) for t in (2, 3)]; tops = run2.middle
def shifted(x, d):
    run2.middle = lambda y: tops(y) + d
    try: return run2.Swing(x)
    finally: run2.middle = tops
def longshort(S):
    """The long and short of the crossings, as degrees the middle is off: half the difference, by how fast the swing goes by there."""
    y = S.D / np.array([swb.swing_ratio(w) for w in S.top[:len(S.D)]]); n = np.arange(len(y)); y = y - np.polyval(np.polyfit(n, y, 3), n)
    return y * (-1.0) ** n * S.top[:len(y)] * np.pi / 2 / np.median(S.D) * S.sign[0]
def even(x):
    tried = []
    for g in (1, -1):
        d = 0.0
        for _ in range(4): d += g * np.median(longshort(shifted(x, np.radians(d))))
        tried.append((abs(np.median(longshort(shifted(x, np.radians(d))))), d))
    return min(tried)[1]
def bytes_(S, seed, back):
    rng = np.random.default_rng(seed); out = {}
    for i in range(2, len(S.D) - 13):
        b = next((b for b in run2.BAND if b[0] <= S.top[i] < b[1]), None)
        if b is None: continue
        for u in rng.random(24): out.setdefault(b, []).append((u, swb.kept(S, S.c[i] + u * S.D[i], (S.D[i - 1] + S.D[i - 2]) / 2 if back else S.D[i - 1])[0]))
    return out
def job(a):
    x, seed = a; d = even(x); P = run2.Swing(x); return d, bytes_(P, seed, False), bytes_(shifted(x, np.radians(d)), seed, False), bytes_(P, seed, True)
if __name__ == '__main__':
    if len(sys.argv) > 2:
        fits = [[run2.losses(sys.argv[1], L, C) for C in (1, 2, 3)] for L in range(1, 6)]; X, C, S = run2.made(fits, np.random.default_rng(3)); X = list(X.T[S < 4]); C = C[S < 4]
    else: X = [run2.load(sys.argv[1], *k) for k in KEYS]; C = np.array([k[1] - 1 for k in KEYS])
    with ProcessPoolExecutor(os.cpu_count()) as p: R = list(p.map(job, [(x, i) for i, x in enumerate(X)]))
    d = np.abs([r[0] for r in R]); print('made' if len(sys.argv) > 2 else 'measured', ' the middle off, degrees, middle and most:', '; '.join(f'{run2.AIR[c]} {np.median(d[C == c]):.2f}, {d[C == c].max():.2f}' for c in range(3)))
    for b in run2.BAND:
        for c in range(3):
            v = [swb.sums([r for g, k in zip(R, C) if k == c for r in g[w].get(b, [])]) for w in (1, 2, 3)]
            print(f'  {b[0]}-{b[1]} deg, {run2.AIR[c]:13s} miss (bits held):  as planned {v[0][0]:.2f} ({v[0][1]})   middle put right {v[1][0]:.2f} ({v[1][1]})   timed there and back {v[2][0]:.2f} ({v[2][1]})')
