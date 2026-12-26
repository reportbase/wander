"""SWB run 7: how often its predictions would stand on one kind of sensor alone, the roughest or the finest (plans/swb-plan.md, "Run 7, planned").
    python3 -W ignore runs/swb/run7_worst.py "60 a second, as the timer" 31        or "60, with its own times" """
import os, sys; sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import run7, numpy as np
if __name__ == '__main__':
    name = sys.argv[1]; run7.LONG = 120; rng = np.random.default_rng(int(sys.argv[2])); N = 14; t, w, L = run7.made(N * 3, rng, (60, 80), 3); got = run7.pool([(t, w[:, j], run7.SENSORS[name], 500 + j) for j in range(N * 3)])
    J = [run7.judge(run7.sample(got[3 * j:3 * j + 3], rng)) for j in range(N)]; print(f'{name}: {N} hung up, on strings of {L.min():.1f} to {L.max():.1f} m, let go three times each')
    for k in ('G1', 'G2', 'G3'): v = [x[k][0] for x in J if x[k][0] is not None]; print(f'  {k} {np.median(v):.2f} ({min(v):.2f} to {max(v):.2f}), stands in {sum(x[k][1] is True for x in J)} of {len(v)}')
