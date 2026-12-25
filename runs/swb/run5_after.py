"""SWB run 5, how much rests on repeat takes (plans/swb-plan.md, "Run 5, run"): no verdict changes by this.
    python3 -W ignore -I runs/swb/run5_after.py crane.zip
The crane made each command about three times, and the takes are near copies.  So: one take of each command, drawn 60 times; and the
commands drawn afresh with their takes, 200 times.  Half a minute."""
import math, os, sys, zipfile
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run5
def judged(a):
    R, picks = a; return [run5.judge(run5.table([R[i] for i in p])) for p in picks]
if __name__ == '__main__':
    Z = zipfile.ZipFile(sys.argv[1]); C = run5.cells(Z); jobs = []; rng = np.random.default_rng(4); S = sorted({c[1] for c in C}); of = {s: [i for i, c in enumerate(C) if c[1] == s] for s in S}
    for k, (n, _, e, _) in enumerate(C): t, x = run5.column(Z, n, 't_s', 'pend_j1_deg').T; a = t >= e + 0.15; jobs.append((t[a], np.radians(x[a]), k))
    with ProcessPoolExecutor(os.cpu_count()) as pool:
        R = list(pool.map(run5.one, jobs, chunksize=16)); print('commands behind the swings read:', {f'{b[0]}-{b[1]} deg': len({c[1] for c, r in zip(C, R) if r[1] and b[0] <= r[0] < b[1]}) for b in run5.BAND})
        for name, picks in (('one take a command, 60 draws', [[rng.choice(of[s]) for s in S] for _ in range(60)]), ('the commands drawn afresh, 200 draws', [[i for s in rng.choice(S, len(S)) for i in of[s]] for _ in range(200)])):
            V = [v for q in pool.map(judged, [(R, picks[k::8]) for k in range(8)]) for v in q]; print(name + '; stand, killed, void:', {k: [sum(v[k] is w for v in V) for w in (True, False, None)] for k in V[0]})
