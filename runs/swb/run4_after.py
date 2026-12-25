"""SWB run 4, looked at after the fact (plans/swb-plan.md, "Run 4"): no verdict changes by this.
    python3 -I runs/swb/run4_after.py crane.zip
The run threw out every swing in which any one of the ways could not be read, and waits set beforehand want an eleventh crossing that
the crane's stop nearly always costs.  Here the same swings are read by the three paces alone, which want ten."""
import math, os, sys, zipfile
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run4, swb
def one(job):
    t, x, seed = job; us = np.random.default_rng(seed).random(24) / 2; out = {}; i = run4.START; wide = 0      # starts in the first half of the third crossing
    if np.ptp(x) < math.radians(5): return 0, out, None
    try:
        for o in run4.OFF:
            for side in ((1, -1) if o else (1,)):
                S = run4.Load(t, x, side * o); wide = S.wide
                if wide < 3 or len(S.c) < i + 8 or np.ptp(S.D[:9]) > 0.3 * np.median(S.D): return wide, {}, None     # a crossing missed by the finder
                if not o: y = S.D[:9]; n = np.arange(len(y)); e = float(np.median((y[1:-1] - (y[:-2] + y[2:]) / 2) * (-1.0) ** n[1:-1]) / np.median(y) / 2 * S.sign[0]) * math.pi / 2; first = (S.c[0] - t[0], S.sign[0], float(np.median(y)) * 1000)
                for u in us: out.setdefault(o, []).append((u, [swb.kept(S, S.c[i] + u * S.D[i], p)[0] for p in (S.D[i - 1], (S.D[i - 1] + S.D[i - 2]) / 2, (S.c[i + 7] - S.c[i]) / 7)]))
    except (IndexError, ValueError): return wide, {}, None
    return wide, out, (e, first)
if __name__ == '__main__':
    Z = zipfile.ZipFile(sys.argv[1]); jobs = []; camp = []
    for k, (n, _, e, _) in enumerate(run4.cells(Z)): t, x = run4.column(Z, n, 't_s', 'pend_j1_deg').T; a = t >= e + 0.15; jobs.append((t[a], np.radians(x[a]), k)); camp.append(n.split('/')[2])
    with ProcessPoolExecutor(os.cpu_count()) as pool: R = list(pool.map(one, jobs, chunksize=16))
    print(sum(bool(r[1]) for r in R), 'swings read by the three paces;  the first crossing comes', round(float(np.median([r[2][1][0] for r in R if r[2]])), 2), 's after the cut')
    for b in run4.BAND:
        G = [r for r in R if r[1] and b[0] <= r[0] < b[1]]
        for o in run4.OFF:
            q = [swb.sums([(u, g[k]) for r in G for u, g in r[1][o]]) for k in range(3)]
            print(f'{b[0]}-{b[1]} deg, {len(G)} swings, the line {"where the tops put it" if not o else "off by 1/%d" % round(1 / o):22s}  miss (bits held):  ' + '   '.join(f'{n} {m[0]:5.2f} ({m[1]})' for n, m in zip(run4.WAYS, q)) + f'   there and back over one {q[1][0] / q[0][0]:.2f}')
        e = np.array([r[2][0] for r in G]) * 100; s = np.array([r[2][1][1] for r in G]); print(f'      the line the crossings go by, off the tops\' in hundredths of the width: a swing {np.median(np.abs(e)):.2f}; with its side {np.median(e):.2f}; first crossing one way {np.median(e[s > 0]) if (s > 0).any() else float("nan"):.2f} ({(s > 0).sum()}), the other {np.median(e[s < 0]) if (s < 0).any() else float("nan"):.2f} ({(s < 0).sum()});  in degrees {np.median(e / 100 * np.array([r[0] for r in G])):.3f}')
