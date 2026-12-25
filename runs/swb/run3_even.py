"""SWB run 3, the thirteen read again with home put right (plans/swb-plan.md, "Run 3 with home put right"): after the fact, no verdict changes by it.
    python3 -W ignore -I runs/swb/run3_even.py DIR
Home goes to the line on which a crossing one way takes as long as one the other.  That line is known only from the whole swing, so this is a
floor and no way of reading.  A quarter of a minute."""
import os, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run3
from run3 import BACK, FIVE, BEFORE, STARTS, Swing, sums
def lean(S):
    D = S.D; n = np.arange(len(D)); return np.linalg.lstsq(np.c_[np.ones(len(D)), n, n * n, S.sign[:-1]], D, rcond=None)[0][3] / np.median(D) * 512
def even(t, x):
    """The even line nearest the app's zero: tried at steps of a tenth of a degree, then between two."""
    o = np.arange(-2.5, 2.55, 0.1); v = np.array([lean(Swing(t, x - a)) for a in o]); k = np.flatnonzero(np.sign(v[:-1]) != np.sign(v[1:])); k = k[np.argmin(np.abs(o[k]))]
    return o[k] + 0.1 * v[k] / (v[k] - v[k + 1])
def one(job):
    t, x, seed = job; o = even(t, x); return o, run3.table(Swing(t, x), seed), run3.table(Swing(t, x - o), seed)
if __name__ == '__main__':
    with ProcessPoolExecutor(os.cpu_count()) as pool: got = list(pool.map(one, [(*run3.load(os.path.join(sys.argv[1], n)), i) for i, n in enumerate(run3.TEST)]))
    W = (BACK, FIVE, BEFORE); f = lambda T: ' '.join(f'{sums(T[w])[0]:5.1f}' for w in W) + f' {len(T[FIVE]) // STARTS:4d}' if T[FIVE] else '                  0   '
    print("the app's zero off by, degrees; the miss there and back, by five kept, by five beforehand, crossings begun in: from the app's zero | from the even line")
    for n, (o, a, b) in zip(run3.TEST, got): print(f'  {n[:-4]:32s} {o:+.2f}   {f(a)}  | {f(b)}')
    for name, i in (("the app's zero", 1), ('the even line', 2)):
        room = [g[i] for g in got if g[i][FIVE]]; print(f'from {name}:', ', '.join(f'{w} {q[0]:.1f} (bits {q[1]})' for w in W for q in [sums([r for T in room for r in T[w]])]) + f'; keeping misses less in {sum(sums(T[FIVE])[0] < sums(T[BEFORE])[0] for T in room)} of {len(room)}')
